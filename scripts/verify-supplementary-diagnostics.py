#!/usr/bin/env python3
"""Verify the supplementary evidence package and recompute existing observations.

Uses Python 3.10+ standard library only. No VM, download, compiler, or benchmark.
"""
import argparse
import csv
import hashlib
import io
import json
import math
import os
from pathlib import Path, PurePosixPath
import subprocess
import sys
import tarfile
import tempfile
import importlib.util
import runpy
from types import SimpleNamespace
from unittest.mock import patch

sys.dont_write_bytecode = True
NAME = "asan-supplementary-v0.0"
MAIN = ("run-20261118t170939z-exp-001-a01", "run-20261118t171144z-exp-001-a02", "run-20261118t171349z-exp-001-a03")
MST = ("run-20261126t060655z-diagnostic-mst-scaling-001-a04", "run-20261126t060856z-diagnostic-mst-scaling-001-a05", "run-20261126t061103z-diagnostic-mst-scaling-001-a06")
TREE = ("run-20261126t135040z-diagnostic-treeadd-001-a02", "run-20261126t135248z-diagnostic-treeadd-001-a03", "run-20261126t135448z-diagnostic-treeadd-001-a04")
RESULTS = {"sensitivity": "analysis-001-20261125t210036z-a02", "mst": "diagnostic-mst-scaling-001-20261126t053538z", "treeadd": "diagnostic-treeadd-001-20261126t131353z"}
TESTS = ("test_main_sensitivity.py", "test_mst_scaling_oracle.py", "test_mst_scaling_host.py", "test_mst_scaling_guest.py", "test_analyze_mst_scaling.py", "test_treeadd_diagnostic.py", "test_run_treeadd_diagnostic.py", "test_llvm_asan_treeadd.py", "test_analyze_asan_formal.py")

def require(ok, message):
    if not ok:
        raise ValueError(message)

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def safe(logical):
    p = PurePosixPath(logical)
    require(p.parts and not p.is_absolute() and ".." not in p.parts and "\\" not in logical and p.as_posix() == logical, "Unsafe member path")
    require(all(x not in (".git", ".local", "__pycache__") for x in p.parts), "Private package member")
    return p

def verify_members(root, manifest):
    entries = manifest["files"]
    expected = {e["path"] for e in entries}
    require(len(entries) == len(expected), "Duplicate package member")
    actual = set()
    for path in root.rglob("*"):
        require(not path.is_symlink(), "Package symlink")
        if path.is_file():
            actual.add(path.relative_to(root).as_posix())
    require(actual == expected | {"FILE_MANIFEST.json"}, "Extracted package inventory differs")
    for e in entries:
        logical = safe(e["path"])
        path = root.joinpath(*logical.parts)
        require(path.stat().st_size == e["bytes"] and sha(path) == e["sha256"], "Package member changed: " + e["path"])
    return len(entries)

def compare(a, b, path="result"):
    require(type(a) is type(b), "Result type differs: " + path)
    if isinstance(a, dict):
        require(set(a) == set(b), "Result keys differ: " + path)
        for k in a:
            compare(a[k], b[k], path + "/" + k)
    elif isinstance(a, list):
        require(len(a) == len(b), "Result list length differs: " + path)
        for i, (x, y) in enumerate(zip(a, b)):
            compare(x, y, path + "/" + str(i))
    elif isinstance(a, float):
        require(math.isfinite(a) and math.isfinite(b) and math.isclose(a, b, rel_tol=1e-12, abs_tol=1e-15), "Result number differs: " + path)
    else:
        require(a == b, "Result differs: " + path)

def command(root, args, output, logname, env):
    proc = subprocess.run([sys.executable, "-B", *args], cwd=root, env=env, capture_output=True, text=True, timeout=180)
    (output / logname).write_text(proc.stdout + proc.stderr, encoding="utf-8")
    require(proc.returncode == 0, "Offline check failed: " + logname)
    return proc.stdout + proc.stderr

def verify(root, output):
    require(not output.exists(), "Refusing existing verification output")
    require(output.is_relative_to(Path("/tmp").resolve()), "Verification output must be under the system temporary directory")
    require(not output.is_relative_to(root), "Verification output must be outside the package")
    manifest = load(root / "FILE_MANIFEST.json")
    count = verify_members(root, manifest)
    output.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", TREEADD_PROJECT_ROOT=str(root))
    receipt = {"status": "running", "package_version": "v0.0", "files_verified": count,
               "new_measurements": 0, "network_used": False, "vm_started": False,
               "statistical_unit": "independent VM batch; n=3 for each across-batch summary", "analyses": {}}
    script = "scripts/analyze-main-sensitivity.py"
    command(root, [script, "--root", str(root), "--output", str(output / "sensitivity")], output, "sensitivity.log", env)
    command(root, ["scripts/analyze-mst-scaling.py", "--root", str(root), "--campaign-id", "mst-scaling-20261126t053538z", "--output", str(output / "mst"), *[str(root / "runs" / r) for r in MST]], output, "mst.log", env)
    command(root, ["scripts/verify-supplementary-diagnostics.py", "--offline-treeadd", "--root", str(root), "--output", str(output / "treeadd")], output, "treeadd.log", env)
    for name in RESULTS:
        expected = root / "results" / RESULTS[name]
        derived = output / name
        compare(load(derived / "summary.json"), load(expected / "summary.json"), name + "/summary")
        csvs = sorted(p.name for p in derived.glob("*.csv"))
        for filename in csvs:
            with (derived / filename).open(newline="") as f:
                actual_rows = list(csv.DictReader(f))
            with (expected / filename).open(newline="") as f:
                expected_rows = list(csv.DictReader(f))
            require(len(actual_rows) == len(expected_rows), "CSV row count differs")
            for actual, original in zip(actual_rows, expected_rows):
                require(set(actual) == set(original), "CSV columns differ")
                for key in actual:
                    if actual[key] != original[key]:
                        try:
                            x, y = float(actual[key]), float(original[key])
                        except ValueError as e:
                            raise ValueError("CSV field differs: " + filename + "/" + key) from e
                        require(math.isfinite(x) and math.isfinite(y) and math.isclose(x,y,rel_tol=1e-12,abs_tol=1e-15), "CSV number differs")
        receipt["analyses"][name] = {"summary": "matched", "csv_files": csvs, "source_audit": "passed", "new_measurements": 0}
    tests = []
    import re
    for filename in TESTS:
        log = command(root, ["-m", "unittest", "discover", "-s", "tests", "-p", filename], output, filename + ".log", env)
        matched = re.search(r"Ran (\d+) tests?", log)
        require(matched is not None, "Missing test count")
        tests.append({"file": filename, "passed": int(matched.group(1))})
    verify_members(root, manifest)
    receipt.update(status="pass", tests=tests, total_tests=sum(x["passed"] for x in tests), source_bytes_unchanged=True,
                   limitations="Recalculation audits stored small evidence and statistical definitions. It does not re-run measurements, re-hash absent VM images, establish numerical SPEC replication, or isolate allocator/cache/checking costs.")
    (output / "verification.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt

def offline_treeadd(root, output):
    """Adapt only the execution-workspace guard for read-only package replay.

    All executed source, two-layer seals, work gate, raw-output validation,
    frozen bindings and arithmetic remain in the byte-preserved analyzer.
    """
    manifest = load(root / "FILE_MANIFEST.json")
    verify_members(root, manifest)
    path = root / "scripts/analyze-treeadd-diagnostic.py"
    spec = importlib.util.spec_from_file_location("sealed_treeadd_analyzer", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    original_run_path = runpy.run_path
    guards = []
    def readonly_zone(candidate):
        require(Path(candidate).resolve() == root, "Read-only package root differs")
        require(not (root / ".git").exists() and not (root / ".local").exists(), "Expected extracted evidence without Git/private metadata")
        verify_members(root, manifest)
        guards.append("package-member inventory and checksums verified")
        return "offline-package; no Git operation or execution authorization"
    def load_helper(path, *args, **kwargs):
        namespace = original_run_path(path, *args, **kwargs)
        if Path(path).name == "run-arm64-pilot.py":
            namespace["verify_zone"] = readonly_zone
        return namespace
    args = SimpleNamespace(root=root, output=output, campaign_id="treeadd-diagnostic-20261126t131353z", runs=[root / "runs" / r for r in TREE])
    with patch.object(module.runpy, "run_path", side_effect=load_helper):
        result = module.execute(args)
    require(len(guards) == 3, "Expected one read-only workspace guard per batch")
    result["portability_adapter"] = "Replaced execution-workspace Git/role check with exact read-only package identity/member checks; all scientific source-audit checks retained"
    print(json.dumps(result, indent=2))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--offline-treeadd", action="store_true", help="Internal read-only portability adapter")
    parser.add_argument("--root", type=Path, help="An already extracted package root")
    parser.add_argument("--output", type=Path, help="A new directory under the system temporary directory")
    args = parser.parse_args()
    if args.offline_treeadd:
        require(args.root is not None and args.output is not None, "Adapter requires root and output")
        offline_treeadd(args.root.resolve(), args.output.resolve())
        return
    with tempfile.TemporaryDirectory(prefix="asan-supplementary-", dir="/tmp") as directory:
        temp = Path(directory).resolve()
        output = args.output.resolve() if args.output else temp / "verification"
        if args.root:
            root = args.root.resolve()
        else:
            repo = Path(__file__).resolve().parents[1]
            archive = repo / "packages" / (NAME + ".tar.gz")
            checksum = (repo / "packages" / (NAME + ".sha256")).read_text().split()
            require(checksum == [sha(archive), NAME + ".tar.gz"], "Archive checksum mismatch")
            manifest_path = repo / "packages" / (NAME + ".manifest.json")
            public_manifest = load(manifest_path)
            root = temp / NAME
            root.mkdir()
            with tarfile.open(archive, "r:gz") as tar:
                members = tar.getmembers()
                require(len(members) < 10000 and sum(m.size for m in members) < 100_000_000, "Archive exceeds limits")
                seen = set()
                for member in members:
                    logical = safe(member.name)
                    require(member.isfile() and member.size <= 50_000_000 and member.name not in seen, "Unsafe or repeated archive member")
                    seen.add(member.name)
                    target = root.joinpath(*logical.parts)
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with tar.extractfile(member) as source, target.open("xb") as dest:
                        dest.write(source.read())
            require(load(root / "FILE_MANIFEST.json") == public_manifest, "Inner and public manifests differ")
        result = verify(root, output)
        print(json.dumps(result, indent=2))
        if args.output:
            print("Verification receipt: " + str(output / "verification.json"))

if __name__ == "__main__":
    main()

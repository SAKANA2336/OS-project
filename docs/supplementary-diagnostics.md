# Discrepancy analysis and supplementary diagnostics

Version v0.0. Prepared on 2026-11-29 (Asia/Shanghai).

Contributor: Zhang Hanyang (Student ID: 1240036026).

Download the [source/evidence archive](../packages/asan-supplementary-v0.0.tar.gz),
[checksum](../packages/asan-supplementary-v0.0.sha256), and
[complete member manifest](../packages/asan-supplementary-v0.0.manifest.json).
The paths discussed below are inside that archive unless stated otherwise.

The downloadable package preserves the completed sensitivity analysis, MST scale diagnostic,
and treeadd mechanism diagnostic, including failed attempts and the original
main batches needed to audit the sensitivity calculation. It contains source,
small text raw evidence, configuration snapshots, reviews, numerical tables,
checksums and notices. There are no VM images, downloaded operating-system
inputs, executable/object files, private keys or authentication state.

## Offline verification

Python 3.10+ and its standard library are sufficient. From the release repository root:

```sh
python3 -B scripts/verify-supplementary-diagnostics.py
```

To retain derived outputs and a verification receipt, use an absent directory
under the system temporary directory:

```sh
python3 -B scripts/verify-supplementary-diagnostics.py --output /tmp/asan-supplementary-check
```

The treeadd analyzer originally requires a Git work repository for its execution
workspace check. The offline wrapper replaces only that guard with exact
read-only package-root and member-hash checks; all scientific source, seal,
work-gate, output and numerical checks remain in the original analyzer.
No Git repository or commit is created.

The wrapper validates every packaged member, rechecks source seals through the
original analyzers, recomputes all three supplementary summaries and their CSVs,
and runs bounded synthetic/fixture tests. It does not compile, download, start a
VM or execute a benchmark. Derived output is separate from preserved evidence.
The full check normally takes less than one minute on the project host; this is
an observed verification workload, not a new measurement campaign.

## Evidence and interpretation

- Main experiment: the original six-program arithmetic mean ratio is
  2.270457 +/- 0.015098x across three independent VM batches. Its original
  verdict and all valid observations remain unchanged.
- Sensitivity: removing MST gives 2.363722 +/- 0.015430x; geometric aggregation
  gives 2.061309 +/- 0.011018x. Removing treeadd gives
  1.795918 +/- 0.008677x. The original arithmetic result remains primary.
  The full omission analysis is post hoc except the prespecified MST omission;
  its cases share data and are not independent measurements.
- MST: N=1000/1500/2000 ratios are 1.798603 +/- 0.028387x,
  1.945370 +/- 0.003768x and 1.763392 +/- 0.016638x. There are 90 measured
  processes and 18 excluded warmups across three new VM batches. N changes
  graph instances, including shared-vertex weights; no monotonic trend or
  isolated startup/cache/allocator mechanism is established.
- Treeadd: 45 measured processes and nine excluded warmups across three new
  VM batches. Optimized original and phase arms retain one complete traversal
  and construction of 4194303 nodes. Runtime-linked/baseline is
  4.704822 +/- 0.032579x; full-ASan/baseline is 4.779503 +/- 0.051529x.
  Construction accounts for most of the observed increase. Identical-object
  runtime linking is a combined runtime/interceptor/allocation/layout contrast,
  not an allocator-only measurement; ASan/runtime is not pure checking cost.

All +/- values above are sample standard deviations across three VM-batch
statistics (n=3), not standard errors or deviations of pooled process samples.
These descriptive diagnostics add no new paper-claim verdict and do not
establish numerical replication of the paper's SPEC CPU2006 result. They do
not alter the original main or redzone extension criteria, samples or verdicts.

## Historical records, language and licenses

Current publication instructions are English. Original sealed logs, code,
plans, JSON fields and historical snapshots remain byte-identical, including
historical Chinese text and creation-time activation records. Those records
explain past execution only; they grant no new execution authority. Logical
.local paths in those records reference excluded historical assets. Replaying
new measurements would require fresh assets, an applicable plan and budget.

The original local protocol lineage v0.12-v0.17 and its version archive are
preserved under archive/historical-protocol/. Their original paths are listed
in FILE_MANIFEST.json. Relative links and current-role labels in snapshots
apply only when restoring their original path context. They are not active
instructions for this extracted package. The public release's independent
v0.12 lineage remains in Git history; later integration must reconcile it
explicitly instead of overwriting either history.

The LLVM source version is llvmorg-18.1.3, commit
72a946a42cbce06afef68b2326ff6c3869d09799. Only two pinned Olden text fixtures
are included at their historical logical checkout paths for offline source and
reference tests; this is not a complete upstream checkout. Preserve
third_party/llvm-test-suite/LICENSE.TXT and OLDEN-LICENSE.TXT. The Olden
conditions include restrictions on commercial distribution. Source hashes and
acquisition metadata are retained in workloads/llvm-suite-lock.json and run
provenance. The original paper/course PDFs and private translation are absent.

The packaged FILE_MANIFEST.json records every packaged source path, exact byte count and
SHA-256; PACKAGE.json and VERSION_ARCHIVE.json maintain this package's separate
v0.0 object and recovery history. No source evidence was translated in place.

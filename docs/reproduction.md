# ASan English reproduction package v0.3

This English-only handoff includes current collection code, all available public per-process measurement/output data, final results and seven offline reanalyses. Non-English historical narratives and working-tree patches are omitted; necessary metadata and explanatory text are English derivatives. The numerical records, timings, RSS and program outputs used for analysis retain their original bytes. The derivation manifest identifies copied, translated, generated and omitted material by hashes.

## Verify and recompute existing data

Use Python 3.9 or later. No download, VM, Git repository or third-party Python package is needed for data reanalysis.

```sh
python3 -B scripts/recompute-english-evidence.py --root . --check-only
python3 -B -m unittest discover -s tests
analysis_parent="$(mktemp -d /tmp/asan-analysis-XXXXXX)"
python3 -B scripts/recompute-english-evidence.py --root . --output "$analysis_parent/reanalysis"
```

The reanalysis validates the new package inventory and unchanged raw measurement/command/output hashes, then independently recomputes main, original redzone-time extension, three-redzone time/RSS extension, sensitivity, MST scaling, treeadd phases and independent clean-main acceptance. It compares numeric fields against retained results using exact IDs/counts and finite-float tolerance. This is English-derived data validation, not revalidation of the original complete historical seals. Old source seal text is provenance only. Original-language files and encoded serial archives are not included.

## Prepare a fresh collection workspace

The supported collection host is Apple Silicon/macOS with Apple Virtualization.framework, Python >=3.9, Xcode Command Line Tools, Git, curl, hdiutil and codesign. Linux/Windows/Intel Mac hosts are outside this collection entry. Keep AC power, normal memory pressure and at least20GiB free storage.

Extract into a new OS-project-local directory, then:

```sh
git init
mkdir -p .local
printf '%s
' work > .local/workspace-role
bash scripts/check-workspace-zone.sh work
python3 -B scripts/asan-reproduce.py --root . check
```

This is a new independent remote-free work repository. No initial commit is required; code identity is recorded by file hashes. Never initialize over another project's files. Every new collection needs the operator's own applicable scope and cumulative resource budget; historical approvals are translated provenance, not permission.

## Acquire, prepare, freeze, collect and verify

The example below illustrates a separately authorized main-only session, with total activity <=7200s, fetch <=1800s, prepare <=900s and campaign <=3600s. Failed activity stays charged. IDs and outputs are create-only.

```sh
python3 -B scripts/asan-reproduce.py --root . fetch --session replay-main-a01 --activity-limit-seconds 1800 --total-budget-seconds 7200
python3 -B scripts/asan-reproduce.py --root . prepare --session replay-main-a01 --activity-limit-seconds 900
python3 -B scripts/asan-reproduce.py --root . freeze --session replay-main-a01 --experiment exp-001 --campaign replay-main-campaign-a01 --activity-limit-seconds 3600
python3 -B scripts/asan-reproduce.py --root . run --config .local/asan-reproduction/sessions/replay-main-a01/replay-main-campaign-a01.json
python3 -B scripts/asan-reproduce.py --root . verify --campaign replay-main-campaign-a01
```

Fetch verifies pinned Ubuntu noble/20261017 inputs and all222 locked LLVM source files at commit72a946a42cbce06afef68b2326ff6c3869d09799 (llvmorg-18.1.3). A transient acquisition failure can use fetch --resume in the same session with the remaining fetch/total balance. Preserve failed receipts. Do not weaken checks or reset budget with a new ID.

Preparation compiles/signs a local launcher and provisions a fresh pinned Ubuntu24.04.5/aarch64 base: Linux6.8.0-147-generic, Clang/compiler-rt18.1.3, CMake3.28.3 and Ninja1.11.1. Dependencies and new asset hashes are recorded. Measurement uses a fresh VM per batch, no network device/host shares/incoming ports,2vCPU/3GiB/per-disk30GiB cap; measured processes have2CPU quota/2GiB/no swap/128PIDs/768MiB tmpfs,2 build jobs and core dumps disabled. Stop on exhausted budget, source/environment drift, isolation failure, output mismatch, unexpected ASan report, I/O/OOM or unsafe host resources.

For the original time-only redzone extension, freeze --experiment exp-002 in an independently budgeted session after that session's main campaign has passed; then run and verify its new config/campaign. For the latest time/RSS extension, use a separately budgeted prepared session and freeze --experiment exp-003, followed by the same run/verify stages. Each two-arm campaign collects180 timings/36warmups across3fresh VMs; exp-003 collects270timings/54warmups. Every redzone arm shares one ASan binary per workload and batch. Never pool historical campaigns.

See docs/methods.md for fixed inputs/options/statistics and docs/reproduction-evidence.md for data scope. Linux peakRSS (ru_maxrss,KiB) differs from paper VmPeak. Requested malloc_context_size=0 resolves to effective1 in the pinned runtime and is checked explicitly. Fixed32/64/128B policies differ from adaptive defaults. No detection-distance measurement or isolated allocator/cache/checking cause is established.

## Acceptance and limits

The original clean-main route completed180 measurements/36warmups and three normal shutdowns on one M1 host:2.273131+/-0.006420x. This is separate from original main2.270457+/-0.015098x. Portable exp-003 has offline engineering checks, not a new-machine end-to-end acceptance. Cross-machine human replay and the course-registration receipt remain pending. No new measurements were collected while preparing this English package.

The original-language archive is intentionally not nested here. English-derived inventories cannot certify the byte identity of omitted historical metadata. The mapping records original hashes for traceability, not a claim that the old seals pass on translated files. Fresh collection produces its own new English evidence and its normal new-run verification. LLVM/Olden notices are retained under third_party/llvm-test-suite/. Images, VMs, downloaded checkouts, binaries, credentials and private study files are excluded.

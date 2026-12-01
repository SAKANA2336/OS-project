# Replicating AddressSanitizer: A Fast Address Sanity Checker

| Field | Value |
| --- | --- |
| Controlled object | `report` |
| Version | `v0.4` |
| Status | Prepared for v1.0 integrated delivery |
| Freeze state | `not_frozen` |
| Updated | 2026-12-02 (UTC+08:00) |
| Course | CS340 Research Paper Replication, AY2026-2027 |
| Version archive | [Report revision history](VERSION_ARCHIVE.md) |

This English edition integrates the completed formal experiments, supplementary diagnostics, the three-redzone time/peak-RSS extension and the confirmed contribution allocation for the v1.0 delivery package. The [PDF edition](output/pdf/asan-replication-report-v0.4.pdf) and [rebuild instructions](README.md) use this same source. Report integration does not imply that course submission, an administrative receipt or cross-machine human replay has occurred.

## 1. Introduction and claim

AddressSanitizer (ASan) uses compiler instrumentation and a runtime library to detect memory errors in C and C++ programs. The 2012 paper reports mean runtime overhead of 73% on SPEC CPU2006 in Section 4, Figure 2. We reproduce the method by comparing an instrumented build against a baseline build of the same workload. Our frozen claim, `claim-004`, asks whether enabling ASan increases the equally weighted mean wall-clock time ratio across six LLVM Olden programs in three independent ARM64 VM batches. The paper's 1.73× value provides a descriptive reference. [Paper, Section 4 and Figure 2](https://www.usenix.org/system/files/conference/atc12/atc12-final39.pdf#page=6)

The project records confirmation from a group member that the instructor approved substituting the LLVM test suite for SPEC CPU2006. The formal measurement covers the specified Olden workloads and the deployment described below. Earlier project results for runtime, memory and detection are retained with their evidence limitations in Section 4. [Formal experiment records](../docs/arm64-formal-results.md)

## 2. Reproduction setup

| Setting | Formal measurement |
| --- | --- |
| Hardware and virtualization | Apple Silicon host and Apple Virtualization.framework. Each batch used a fresh native ARM64 VM from the same verified dependency base. |
| Guest | Ubuntu 24.04.5 LTS, Linux 6.8.0-147-generic, 2 vCPUs and 3 GiB RAM. Measurements ran serially on one logical vCPU. |
| Toolchain | Clang and compiler-rt 18.1.3, CMake 3.28.3 and Ninja 1.11.1. Both builds used the same sources, inputs and common compiler options, including `-O2`. The ASan build added address instrumentation at compile and link time. |
| Workload | LLVM Test Suite `llvmorg-18.1.3` at commit `72a946a42cbce06afef68b2326ff6c3869d09799`. Programs were bisort, em3d, mst, perimeter, treeadd and tsp. The 222-entry source lock binds source bytes and reference outputs. |
| ASan configuration | The minimum and maximum heap redzones were both 32 B. Global and thread-local quarantine were disabled. The runtime resolved the requested allocation stack context size of zero to its effective minimum of one. |
| Measurement | Wall-clock seconds from `timeit` include process startup, initialization and program output. Building and reference output validation were outside the timing window. |

Each batch had one warm-up and five measured runs per program and arm. The two arms ran in adjacent pairs with predetermined ordering and program rotation. We divided the mean ASan time by the mean baseline time for each program, averaged the six ratios with equal weights within each batch, and calculated the mean and sample standard deviation across the three batch values. Output comparison against locked references was part of the eligibility checks. [Formal setup, timing and evidence](../docs/arm64-formal-results.md)

## 3. Formal results

Three batches completed, with 180 valid measurements and 36 warm-ups. The main ratio was **2.270457× ± 0.015098×** (mean ± sample standard deviation across batches). The three batch ratios were 2.279290×, 2.279056× and 2.253024×. All exceeded 1.0, satisfying the frozen directional rule for a verdict of `supported`. [Main experiment summary](../results/exp-001-v0-2-20261118t170938z/summary.json)

| Program | ASan / baseline mean ratio | Sample SD across batches |
| --- | ---: | ---: |
| bisort | 1.542140× | 0.004036× |
| em3d | 1.335647× | 0.013812× |
| mst | 1.804131× | 0.038161× |
| perimeter | 2.561974× | 0.006956× |
| treeadd | 4.643152× | 0.063008× |
| tsp | 1.735697× | 0.007598× |

The prespecified geometric mean was 2.061309× ± 0.011018×. The arithmetic mean excluding the short-running mst workload was 2.363722× ± 0.015430×. The primary result includes all six programs. The batch identifiers, individual timing records and checksums are listed in the formal experiment records. [Formal results and batch evidence](../docs/arm64-formal-results.md)

## 4. Analysis of discrepancies

The mean ratio exceeded the paper's 1.73× reference by **0.540457×**, or **31.24%** relative to that reference. Expressed as overhead, the formal measurement was 127.05% and the paper reported 73%, a difference of **54.05 percentage points**. [Measured absolute and relative differences](../results/exp-001-v0-2-20261118t170938z/summary.json)

| Factor | Paper | Formal measurement | Implication |
| --- | --- | --- | --- |
| Workload | SPEC CPU2006 | Six LLVM Olden programs | Each suite gives different weight to program behavior. |
| Platform | 64-bit Linux on a dual Xeon E5620 HP Z600 | Linux in an ARM64 VM on Apple Silicon | Architecture, host resources and virtualization vary together. |
| Compiler and runtime | 2012 ASan implementation and its contemporary toolchain | Clang and compiler-rt 18.1.3 | Instrumentation and runtime behavior may differ between releases. |
| Timing and aggregation | Figure 2 gives an average. The publication leaves repetition, timing boundaries and aggregation detail unspecified. | Process wall time, fixed pairs and an equal-weight mean across program ratios | The published number is a descriptive reference for the new estimates. |

The run design controls the ASan treatment within the formal environment. Differences between the publication and the formal environment varied together, so the available evidence cannot assign the 0.540457× gap to a specific factor. The project did not measure Valgrind or Dr. Memory in these formal batches.

### Sensitivity to aggregation and program composition

The supplementary reanalysis uses the original three main batches and adds no measurements. The primary arithmetic mean and the two prespecified sensitivities remain unchanged. Leaving out each program in turn gives the following three-batch summaries. The mst omission was prespecified; the other five omissions were proposed after seeing the main results. [Supplementary diagnostics and reproducible evidence package](../docs/supplementary-diagnostics.md)

| Omitted program | Mean ratio | Sample SD | Analysis status |
| --- | ---: | ---: | --- |
| bisort | 2.416120x | 0.018228x | Post hoc |
| em3d | 2.457419x | 0.017178x | Post hoc |
| mst | 2.363722x | 0.015430x | Prespecified sensitivity |
| perimeter | 2.212153x | 0.017646x | Post hoc |
| treeadd | 1.795918x | 0.008677x | Post hoc |
| tsp | 2.377409x | 0.017042x | Post hoc |

All 18 omission-by-batch means exceeded one. Omitting treeadd reduced the mean ratio by about 20.90%, the largest change among the six omissions. These overlapping calculations share the same observations, so they do not constitute six independent experiments. They describe sensitivity to suite composition and do not justify deleting a program from the formal result or identify a cost mechanism.

### Supplementary mst scale diagnostic

The short mst measurement motivated a separate diagnostic at N=1000, 1500 and 2000. Three fresh VM batches produced 90 valid timed executions and 18 excluded warmups. Each size and arm had one warmup and five measurements in each batch; source-C graph checks and two independent minimum-spanning-tree algorithms validated the references. Readiness samples and original experiment samples are excluded from these statistics. The two failed host-validation readiness attempts and the later passing readiness are preserved in the evidence package.

| N | Baseline mean time, ms | ASan mean time, ms | ASan / baseline mean ratio |
| --- | ---: | ---: | ---: |
| 1000 | 32.693 +/- 0.577 | 58.793 +/- 0.584 | 1.798603 +/- 0.028387x |
| 1500 | 209.573 +/- 1.815 | 407.693 +/- 2.785 | 1.945370 +/- 0.003768x |
| 2000 | 189.327 +/- 1.660 | 333.840 +/- 1.184 | 1.763392 +/- 0.016638x |

Entries report means and sample SDs across three batch summaries. Both arms exceed 50 ms at the larger sizes, while the N=1000 baseline remains short. N=1500 took longer than N=2000 in both arms in every batch. Increasing N also changes the deterministic graph instance, including weights on shared vertices; it does not give nested enlargements of the same graph. The data establish neither a monotonic scale trend nor an isolated startup, cache or allocator explanation. [Diagnostic provenance and recomputation](../docs/supplementary-diagnostics.md)

### Supplementary treeadd phase and runtime control diagnostic

The treeadd diagnostic first inspected optimized source, IR, assembly and final executables. All original and phase-timed arms retained one complete top-level traversal and construction of 4,194,303 nodes, even though the source requested 100 traversals. A difference of 100 versus one executed traversal therefore does not explain the diagnostic contrasts. Construction includes separate malloc(24) calls and initialization for each node; traversal reads the existing tree.

Three new VM batches compared an ordinary baseline, a runtime-linked control reusing the identical unsanitized benchmark objects, and full ASan. The design collected 45 measured processes and nine excluded warmups; six small-input inspection checks are excluded. Phase timers measured construction and traversal within each process. The following values are means and sample SDs of the three batch means.

| Arm | Whole-process time, ms | Construction time, ms | Traversal time, ms |
| --- | ---: | ---: | ---: |
| Baseline | 130.820 +/- 0.242 | 108.300 +/- 0.230 | 16.836 +/- 0.028 |
| Runtime-linked | 615.480 +/- 3.236 | 583.882 +/- 3.534 | 17.982 +/- 0.141 |
| Full ASan | 625.247 +/- 5.643 | 593.164 +/- 5.934 | 18.523 +/- 0.171 |

Relative to baseline, full ASan added 494.427 +/- 5.871 ms to whole-process time. Construction accounted for 484.864 +/- 6.143 ms of the increase and traversal for 1.687 +/- 0.197 ms. The whole-process runtime-linked/baseline ratio was 4.704822 +/- 0.032579x; full-ASan/baseline was 4.779503 +/- 0.051529x; full-ASan/runtime-linked was 1.015855 +/- 0.003997x.

Most of the observed increase was already present with the ASan runtime linked to unsanitized objects. This identifies the construction phase and a combined runtime-linked effect under these conditions. It does not isolate allocator internals, cache behavior, shadow operations or pure checking cost. Full-ASan versus runtime-linked also includes resulting optimization and layout interactions. The difference between external time and the two phase times remains unattributed; phase timers themselves may perturb timing. The diagnostic uses fresh samples and does not replace the original treeadd ratio or main verdict. [Diagnostic interpretation, source bindings and raw evidence](../docs/supplementary-diagnostics.md)

### Earlier results

| Record | Observed result | Evidence limit |
| --- | --- | --- |
| [x86_64 Olden pilot](../results/run-20261114t130529z-exp-001-a01-ce70aa/README.md) | 1.898806× geometric mean ratio | Exploratory result from one x86_64 pilot. The statistic differs from the formal primary arithmetic mean. |
| ARM64 Olden pilot | 2.086758× geometric mean ratio | Exploratory result from one ARM64 pilot. The formal analysis uses fresh batches. |
| [C-001 runtime benchmark](../runs/bench-20261114t171000z/README.md) | 2.22× mean slowdown across six other programs, registered as `partially_supported` | The six published program ratios give a mean of 2.215215×. Individual timings and exact workload revision remain unavailable in the repository, so the reported per-program statistics cannot be independently recomputed. |
| [C-002 memory benchmark](../runs/bench-mem-20261115t033100z/README.md) | 2.58× mean maximum RSS ratio, registered as `partially_supported` | The six published program ratios give a mean of 2.584668×. Individual observations remain unavailable in the repository. Maximum RSS and the paper's peak virtual memory are different quantities, so the two ratios do not support a like-for-like verdict. |
| [C-003 x86_64 functionality](../runs/env-20261108t013027z-6c0e488a/validation/summary.json) | Seven checks passed, including four memory error classes, registered as `supported` | The original build record uses `-O1`, while the earlier method description lists `-O2`. These finite checks support detection on the tested cases. |

The ARM64 environment separately passed seven functional checks. The two environment checks establish behavior on their tested inputs and platforms. The claim that false positives never occur remains beyond the scope of these checks. [ARM64 validation record](../docs/arm64-formal-results.md)

## 5. Extension experiments

### Original two-size time extension (exp-002)

The extension asked whether a 64 B heap redzone increases wall-clock time relative to a 32 B heap redzone. Each pair ran the same ASan-instrumented binary and changed the configured minimum and maximum redzone together as one factor. Input, compiler, remaining runtime options and VM settings were held fixed. The three extension batches used fresh VMs and new measurements for both sizes. The primary statistic used the same per-program and per-batch aggregation as the main experiment. [Extension setup and evidence](../docs/arm64-formal-results.md)

Three batches completed, with 180 valid measurements and 36 warm-ups. The mean 64 B / 32 B ratio was **1.079945× ± 0.003477×**, or approximately **7.99%** higher wall-clock time across the six programs. The batch ratios were 1.077104×, 1.078907× and 1.083822×. All exceeded 1.0, satisfying the frozen directional rule for a verdict of `supported`. [Extension summary](../results/exp-002-v0-2-20261118t170938z/summary.json)

| Program | 64 B / 32 B mean ratio | Sample SD across batches |
| --- | ---: | ---: |
| bisort | 1.066332× | 0.010808× |
| em3d | 0.991305× | 0.019238× |
| mst | 0.999294× | 0.011803× |
| perimeter | 1.105898× | 0.026029× |
| treeadd | 1.075118× | 0.031249× |
| tsp | 1.241720× | 0.003330× |

The change varied by workload. Tsp showed the highest mean ratio and two program means were below 1.0. The primary extension result applies to wall-clock time at the two tested settings. Memory consumption and detection behavior were outside this original exp-002 campaign. The later, independent exp-003 campaign below measures peak RSS as well as time; its observations are not pooled with exp-002.

### Three-size time and peak-RSS extension (exp-003)

The supplementary resource question asked how fixed heap-redzone policies of 32, 64 and 128 B change wall-clock time and Linux peak resident memory. The new plan was frozen before its own sampling on December 1, 2026, after the earlier main and exp-002 outcomes were known. Three fresh independent ARM64 VM batches used the same six fixed Olden inputs and the same ASan binary per workload within each batch. Only the requested minimum/maximum redzone policy changed among arms; compiler flags, other runtime options, affinity, output validation and isolation stayed fixed. Each workload/arm/batch had one excluded warmup and five measurements, yielding **270 valid measured processes and 54 excluded warmups**, with no failed collection batch. This is an additional resource experiment, not a replacement for the original formal observations. [Exp-003 results and source evidence](../results/exp-003-v0-0-20261201t061536z/README.md)

Peak RSS is `getrusage(RUSAGE_CHILDREN).ru_maxrss` in KiB from one target process per fresh timer invocation. A three-line, Linux-only output patch to the pinned LLVM timeit appends this value after the original wait/getrusage path without changing the wall-time boundary. In every batch, 16/64 MiB touched-memory controls and an exit-7 control passed before collection. Full timer source/patch hashes, effective runtime options, output/reference checks and inner/outer evidence seals were independently checked. Requested allocation-stack depth zero still resolves to effective depth one in the pinned runtime. Peak RSS is distinct from the paper's peak virtual memory (VmPeak).

For each contrast, ratios divide the five-measurement arm means within workload and batch, average the six ratios equally, then report mean and sample SD across three batch aggregates (n=3). The 128/64 row is a descriptive secondary contrast. Relative change is 100 times (mean ratio minus one).

| Redzone contrast | Runtime ratio | Runtime change | Peak RSS ratio | RSS change |
| --- | ---: | ---: | ---: | ---: |
| 64 / 32 B | 1.083094 +/- 0.006798x | +8.31% | 1.273750 +/- 0.000000x | +27.38% |
| 128 / 32 B | 1.247833 +/- 0.019410x | +24.78% | 1.822781 +/- 0.000000x | +82.28% |
| 128 / 64 B | 1.147281 +/- 0.007647x | +14.73% | 1.387413 +/- 0.000000x | +38.74% |

Both primary contrasts (64/32 and 128/32) received `supported` for increases in suite-average time and peak RSS under their frozen directional rules. This is a suite-level verdict for these fixed policies, not a claim that every workload increases. The per-program means are heterogeneous: em3d and mst do not show the same time trend as the more responsive programs. The following tables report mean +/- sample SD of the three batch means; time is milliseconds, and memory is MiB (1024 KiB). Memory entries average per-process high-watermarks, rather than taking the campaign maximum.

| Program | 32 B time, ms | 64 B time, ms | 128 B time, ms |
| --- | ---: | ---: | ---: |
| bisort | 627.353 +/- 14.376 | 678.313 +/- 27.547 | 779.860 +/- 58.526 |
| em3d | 3131.227 +/- 95.503 | 3093.287 +/- 120.825 | 3061.427 +/- 46.747 |
| mst | 60.860 +/- 2.284 | 60.360 +/- 0.327 | 60.033 +/- 0.964 |
| perimeter | 303.147 +/- 6.967 | 335.680 +/- 7.521 | 401.120 +/- 12.578 |
| treeadd | 621.513 +/- 18.216 | 679.080 +/- 48.575 | 951.113 +/- 44.171 |
| tsp | 638.107 +/- 2.004 | 789.913 +/- 4.547 | 910.407 +/- 38.853 |

| Program | 32 B peak RSS, MiB | 64 B peak RSS, MiB | 128 B peak RSS, MiB |
| --- | ---: | ---: | ---: |
| bisort | 40.375 +/- 0.000 | 58.375 +/- 0.000 | 94.375 +/- 0.000 |
| em3d | 58.875 +/- 0.000 | 58.875 +/- 0.000 | 59.375 +/- 0.000 |
| mst | 36.250 +/- 0.000 | 36.200 +/- 0.000 | 36.125 +/- 0.000 |
| perimeter | 124.500 +/- 0.000 | 172.500 +/- 0.000 | 268.500 +/- 0.000 |
| treeadd | 292.375 +/- 0.000 | 436.375 +/- 0.000 | 724.375 +/- 0.000 |
| tsp | 112.500 +/- 0.000 | 148.500 +/- 0.000 | 220.500 +/- 0.000 |

The three batch RSS means are identical at the recorded precision, giving sample SD=0 for suite RSS ratios. Across 15 measured processes per workload/arm, 17 of 18 conditions have one recorded RSS value; mst/64 B has 36992 and 37120 KiB with equal counts in each batch, so its batch means are also equal. Distinct timestamps, raw time/CPU/RSS tuples, fresh VM/build paths and the touched-memory controls support independent execution. This observation does not establish zero uncertainty outside the fixed environment, or a universal measurement granularity. [RSS repeatability audit](../results/exp-003-v0-0-20261201t061536z/verification/rss-repeatability-audit.json)

The curves describe these three requested fixed policies, which differ from adaptive modern defaults. They do not establish a linear cost law, an optimal redzone size, isolated allocator/cache mechanisms or detection benefits. No detection-distance experiment was run. The original exp-001/exp-002 statistics, verdicts and raw evidence remain unchanged. The [curve, per-program CSV and suite CSV](../results/exp-003-v0-0-20261201t061536z/README.md) and the independent analyzer preserve full-precision values.

## 6. Conclusion

Sensitivity analysis shows that the direction of the six-program aggregate remains above one under every single-program omission, while its magnitude depends on suite composition. The separate mst diagnostic does not support a simple monotonic scale explanation. The treeadd diagnostic locates most extra time in construction and shows a large combined runtime-linked effect. These findings narrow the local explanation without attributing the gap from the paper to one cause.


The formal runs reproduce the direction of Figure 2 on the specified Olden workloads with a newer compiler and an ARM64 VM. Enabling ASan increased the mean wall-clock ratio in every batch. The measured 2.270457× and the paper's 1.73× describe different experimental settings. In the extension, the equal-weight mean of the per-program 64 B/32 B runtime ratios was 1.079945, corresponding to about 7.99% above one. Both results can be recomputed from their individual timing records. The independent three-policy resource extension found suite-average time/RSS ratios of 1.083094/1.273750 for 64/32 B and 1.247833/1.822781 for 128/32 B. The larger requested redzones increased aggregate resource cost in this environment, with workload-dependent responses. These findings do not measure detection improvements or reproduce the paper's VmPeak result.

## References

1. Konstantin Serebryany, Derek Bruening, Alexander Potapenko, and Dmitry Vyukov. *AddressSanitizer: A Fast Address Sanity Checker.* USENIX Annual Technical Conference, 2012. [Publication and paper](https://www.usenix.org/conference/atc12/addresssanitizer-fast-address-sanity-checker)
2. LLVM Project. *AddressSanitizer*, Clang 18.1.3. [Documentation at the tagged revision](https://github.com/llvm/llvm-project/blob/llvmorg-18.1.3/clang/docs/AddressSanitizer.rst)
3. LLVM Project. *LLVM Test Suite*, `llvmorg-18.1.3`. [Pinned source revision](https://github.com/llvm/llvm-test-suite/tree/72a946a42cbce06afef68b2326ff6c3869d09799)

## Contributions

| Member | Student ID | Recorded contributions |
| --- | --- | --- |
| Zhang Hanyang | 1240036026 | Project governance and dual-workspace setup; ARM64 main replication experiment; discrepancy analysis and supplementary mst/treeadd diagnostics; original 32/64 B and later 32/64/128 B time/peak-RSS redzone experiments; presentation planning and materials; reproduction-package integration and maintenance; final report integration. |
| Wang Bowen | 1240026080 | x86_64 LLVM Olden pilot, source and evidence handoff, and member records. |
| Cheng Haoyang | 1240026250 | Independent environment rebuilding, earlier x86_64 runtime, memory and functional measurements, and claim registration. |
| Chen Zhuokang | 1240026110 | Candidate claims, early experiment plans and the original report draft. |

The user confirmed Zhang Hanyang's experiment/presentation allocation on November 29 and additionally confirmed responsibility for exp-003, updated reproduction-package maintenance and final report integration on December 2, 2026. The [contribution register](../docs/CONTRIBUTIONS.md) records the account mappings and historical attribution corrections. Earlier members' distinct experiments, proposals and original drafting remain separately credited. The report uses English transliterations and student IDs. This statement records actual contribution allocation; it neither assigns percentages nor rewrites Git authorship.

## AI usage

AI assistance was used for planning, implementation, debugging, statistical calculations, drafting, translation, report generation and presentation materials. Machine-readable outputs and recorded commands support the numerical results; human contribution ownership is recorded separately. Original formal statistics and the supplementary analyses were independently checked against their per-batch records. The updated report source, evidence bindings, PDF builder and validation receipt are versioned. Human review of the report and AI-use wording remains a group responsibility; no unrecorded review is asserted.

## Reproduction and evidence

The current [English-derived reproduction package](../docs/reproduction-package.md), version v0.3, is provided with the [root-level v1.0 delivery entry](../v1.0/README.md). It includes executable sources, locked workload metadata, licenses, numeric observations, results and English descriptions of the evidence. Files that already meet the English requirement may retain their bytes; files requiring translation or language-field repair are explicitly marked derivatives. Original measurement values, units, sample IDs, run IDs and analysis distinctions must remain unchanged.

From a fresh extraction, `python3 -B scripts/recompute-delivery.py --root . --check-only` verifies current package members. Its documented reanalysis command writes to a new directory under `/tmp` and covers seven analyses without a VM or network: original main, exp-002, exp-003, sensitivity, MST, treeadd and independent clean-main. Types, IDs, counts and structures are exact; finite floats use relative tolerance 1e-12 and absolute tolerance 1e-15. The final English-derived package records its own validation, numeric-equivalence checks and member hashes in a [versioned receipt](../packages/reproduction-v0.3/validation.json). These checks concern the transformed delivery bytes and their calculations, not a claim that every original seal is enclosed.

Fresh collection uses the staged `check`, `fetch`, `prepare`, `freeze`, `run` and `verify` commands in `scripts/asan-reproduce.py`, with new operator-approved budgets, assets, campaign IDs and runs. The supported host is Apple Silicon/macOS with Apple Virtualization.framework, Python >=3.9 and Xcode Command Line Tools; new main, exp-002 and exp-003 batches use the documented pinned guest environment. Historical decisions/configs are evidence, never a fresh execution grant. VM disks, downloaded checkout metadata, executables and credentials remain outside the source package. Network availability and pinned package availability are practical dependencies.

A separate clean-main engineering acceptance completed three new batches on one host: 2.273131x +/- 0.006420x, 180 timings and 36 warmups. Those observations are not pooled with the original formal campaign. Another member's cross-machine human replay remains pending. The portable exp-003 adaptation has offline checks only; the original exp-003 campaign is the evidence for the measured resource results. The package's MST/treeadd collection sources retain their distinct historical scope, while its English-derived evidence path supports offline reanalysis.

The [report evidence index](source/evidence-index-v0.4.json) binds the displayed statistics to original logical source paths and SHA-256 digests. Those original bindings can be checked against a complete local original-evidence directory. The public all-English archive is an English-derived evidence edition: translated text, repaired language fields, regenerated derived manifests or changed paths have new hashes. A derived or regenerated checksum inventory is not the original run seal. The package lineage/handling records identify source-to-derivative mappings and exclusions, including omitted personal-path diagnostics. Original and derived records must not be mixed when checking seals. [Evidence-handling guide](../docs/reproduction-evidence.md)

This reporting revision changes no original measurement, scientific method, raw archive or verdict. Complete original sealed records remain outside the English-only delivery where needed; the current report states their limits rather than claiming the public derivative provides byte-identical archival recovery. Numeric reanalysis establishes consistency of reported calculations within its declared scope, not independent experimental repetition or a universal integrity guarantee.

The final presentation entry is [group6 v0.5](../v1.0/presentation/group6.pptx), an 18-slide deck including the new resource table and curve, with a [matching PDF](../v1.0/presentation/group6.pdf). The integrated delivery uses only the selected current deck and its matching export, rather than the earlier module compilations. Presentation content is distinct from evidence of live rehearsal or participation.

## Remaining administration and independent validation

- Course group/repository registration requires an actual receipt; this report does not assert one was obtained.
- Another member's cross-machine replay and recorded final human review are not established by the local automated checks.
- Rehearsal and course submission are group activities, separate from this integrated artifact.
- The final Git release tag requires the explicit authorization and verified delivery conditions in the project rules.

# Project status

Last verified on 2026-11-29 (Asia/Shanghai).

The project replicates the method of *AddressSanitizer: A Fast Address Sanity Checker* (USENIX ATC 2012) with a modern LLVM toolchain. Both formal ARM64 experiments completed under the frozen v0.2 plans. [The protocol](PROTOCOL.md) distinguishes the formal experiments from earlier results and pilot runs.

| Work | Verified outcome |
| --- | --- |
| x86_64 environment | Ubuntu 24.04.5 and Clang/LLVM 18.1.3 under Docker Desktop/WSL2 passed seven functional checks. The successful run and two earlier failed attempts remain under `runs/`. |
| ARM64 environment | Ubuntu 24.04.5, Linux 6.8.0-147-generic, and Clang/LLVM 18.1.3 passed seven checks and shut down normally. Local seal `run-20261114t185606z-env-arm64-001-a03` verified 111 host files. Two earlier attempts stopped or failed before the checks. |
| Olden pilot | Earlier x86_64 pilot had a slowdown geometric mean of 1.898806×. Independent ARM64 pilot `run-20261118t151453z-pilot-arm64-001-a02` had 60 valid measurements, 12 warmups, and a slowdown geometric mean of 2.086758×. Its 829-file host seal verified. Workload, platform, and collection scope limit comparisons across pilot and formal runs. |
| Formal main experiment, `exp-001` | Three batches and 180 valid measurements. ASan/baseline wall-clock ratio **2.270457× ± 0.015098×**. `supported` for the direction of overhead on ARM64 Olden. The comparison with Figure 2 is descriptive. |
| Formal extension, `exp-002` | Three batches and 180 valid measurements. 64 B/32 B heap redzone wall-clock ratio **1.079945× ± 0.003477×**. The predeclared directional criterion was met under the frozen settings. |

The six formal batches were independently rehashed and recomputed. See the [public results and per-batch evidence](arm64-formal-results.md). The original sealed run directories, failed attempts, and execution records remain in controlled local storage.

The historical x86_64 benchmark series registered C-001 (2.22× time), C-002 (2.58× peak RSS), and C-003 (seven functional checks). The first two ratios can be recovered from the published six-row summaries. Missing per-trial records prevent recomputing the original variability. The memory result uses a different metric from the paper's peak virtual memory. For C-003, the recorded compilation used `-O1` while the register says `-O2`. The checks establish the observed behavior for their specific test cases. [Earlier claims](CLAIMS.md)

Four members are documented in [the contribution record](CONTRIBUTIONS.md). The formal results are integrated into the [English report draft](../report/report.md). The updated English report draft and its PDF, contribution register and AI-use statement are included. The separate Presentation Instruction has been verified and indexed by the presentation plan. Final team review, timed presentation rehearsal, speaker allocation, cross-machine replay and the course-registration receipt remain pending. No final tag has been approved.

The independent daily and release repositories were verified. Publication decisions, evidence scope, and authorship are recorded in [DECISIONS.md](DECISIONS.md). The [handoff](HANDOFF.md) lists the remaining report and evidence work.


## Standalone reproduction handoff

The [source integration package v0.1](reproduction-package.md) provides a complete fresh-machine acquisition, preparation, collection and verification entry. The published archive has 47 members and a checked SHA-256/file manifest. It passed 37 packaged offline tests and clean-main acceptance on one M1 host: three new VMs, 180 timed observations, 36 warmups, 2.273131x ± 0.006420x. Complete original raw evidence remains local; small recomputable CSVs and provenance are inside the package. Another member's cross-machine verification remains pending. This handoff does not change the earlier formal results or create a final tag.


## Archived presentation modules

The [presentation archive](../presentation/README.md) contains module 3 (five current figures and five-page English notes, index v0.2) and module 4 (two current figures and two-page English notes, index v0.3), with retained earlier exports, bilingual sources, generators and review/version records. All 46 existing module files are byte-identical to the authorized local archives and listed by size/SHA-256 in the publication manifest. Historical local provenance and figure-generator dependencies are explained at the entry. The integrated deck and final presentation approval remain pending. Scientific results and protocols are unchanged. See D-034.


## Supplementary diagnostic evidence

The [English diagnostic guide](supplementary-diagnostics.md) indexes the source/evidence package and offline verification. Sensitivity analysis reuses the three original main batches and adds no measurements. It includes the preplanned geometric/without-MST summaries and all six program omissions, with the additional omissions identified as post hoc. The primary result remains 2.270457 +/- 0.015098x; excluding MST gives 2.363722 +/- 0.015430x and the geometric summary gives 2.061309 +/- 0.011018x.

The separate MST campaign completed three new batches, 90 valid timings and 18 excluded warmups. N1000, N1500 and N2000 ratios are 1.798603 +/- 0.028387x, 1.945370 +/- 0.003768x and 1.763392 +/- 0.016638x. Two host-validator readiness failures are retained. Different sizes change graph instances, so the observations do not isolate a startup, cache or allocation mechanism.

The separate treeadd diagnostic completed three new batches, 45 valid measurements and 9 excluded warmups after work-equivalence inspection. Runtime-linked/baseline is 4.704822 +/- 0.032579x; full-ASan/baseline is 4.779503 +/- 0.051529x. The full-ASan construction increase is 484.864 +/- 6.143 ms. All arms retain one optimized full traversal and the same 4,194,303-node construction. The runtime-linked contrast combines runtime, interception, allocation and layout effects; it does not isolate a pure allocator or instrumentation cost.

All deviations above use mean +/- sample SD across three batches. Original samples, experimental criteria and verdicts remain unchanged. Contributor for the ARM64 main experiment, discrepancy analyses and diagnostics, redzone extension, and presentation planning/materials: Zhang Hanyang (student ID 1240036026), as confirmed by the user on 2026-11-29. Earlier contributions remain in the member register.


## Complete presentation materials and draft delivery plan

All seven approved modules are indexed by the [presentation entry](../presentation/README.md). Newly published Modules 1, 2, 5, 6 and 7 complement the unchanged Modules 3 and 4. The two [sixteen-page compilations](../presentation/compilations/seven-modules/compilation.json) provide figures with right-side English narration and figures alone; source image bytes and individual module archives are preserved. The [presentation plan v0.0](../presentation/PLAN.md) records the English five-minute presentation plus two-minute Q&A requirements verified from the course instruction, source hash and page references, a proposed timing split and pending rehearsal/speaker allocation. This is a complete materials collection and a draft delivery plan. It does not record a rehearsed final talk. Contributor: Zhang Hanyang (student ID 1240036026).


## English records and report update

The [contribution register](CONTRIBUTIONS.md) preserves all four members and their historical work, and records the user's confirmed Zhang Hanyang attribution for the ARM64 main experiment, discrepancy analysis/diagnostics, redzone extension and presentation planning/materials. The [English report v0.2](../report/report.md) and its [PDF](../report/output/pdf/asan-replication-report-v0.2.pdf) incorporate the supplementary results while retaining the original formal statistics and claim boundaries. The report remains an updated draft for team review. Source/builder, numerical provenance and visual QA accompany the PDF.

The current protocol index is v0.18. Its [append-only archive](PROTOCOL_VERSION_ARCHIVE.md) reconciles the independent public v0.12 and local v0.12-v0.17 histories using exact recovery hashes; the original frozen experiments remain v0.2. This release completes the authorized evidence/materials/English-record publication sequence, without a new scientific run or a final tag.

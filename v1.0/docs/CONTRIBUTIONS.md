# Members and contributions

Verified update: 2026-11-29 (Asia/Shanghai). The 2026-11-08 contribution record is preserved in Git history at `b427cbd:docs/CONTRIBUTIONS.md`; this English edition retains its substantive attribution and historical corrections. The user confirmed the ARM64 experiment and presentation allocation below on 2026-11-29.

## Confirmed members

| Official name | English transliteration | Student ID | GitHub account and basis |
| --- | --- | --- | --- |
| Zhang Hanyang | Zhang Hanyang | 1240036026 | `SAKANA2336` publication identity recorded for the recent releases in D-030/D-034; initial membership and student ID are in D-008. |
| Wang Bowen | Wang Bowen | 1240026080 | `wbw374`; the user explicitly confirmed this account, name and student ID. |
| Cheng Haoyang | Cheng Haoyang | 1240026250 | `chenghaoyang733-ctrl`; the user explicitly confirmed this account, name and student ID. |
| Chen Zhuokang | Chen Zhuokang | 1240026110 | `chenzhuokang0429`; the user confirmed the mapping on 2026-11-08. |

The four members remain distinct. This register records observed and user-confirmed contributions; course group/repository registration still requires an actual receipt. English transliterations do not replace the official names or student IDs in historical records.

## Zhang Hanyang's ARM64 experiments and presentation work

**Contributor: Zhang Hanyang (Zhang Hanyang), Student ID: 1240036026.**

| Contribution | Scope and evidence entry |
| --- | --- |
| Main replication experiment | Frozen ARM64 `exp-001 v0.2`, six LLVM Olden programs, three independent VM batches; [formal method and results](arm64-formal-results.md). |
| Discrepancy analysis and diagnostic experiments | Prespecified sensitivity and full program-omission reanalysis, supplementary mst scale diagnostic, and treeadd phase/runtime-control diagnostic; [data, source and evidence guide](supplementary-diagnostics.md). |
| Heap-redzone extension experiment | Frozen ARM64 `exp-002 v0.2`, controlled 32 B/64 B heap-redzone comparison with the same ASan binary per program/batch; [extension evidence](arm64-formal-results.md). |
| Presentation planning and materials | Seven-module structure, reviewed figures and English narration, complete material compilations and [presentation plan](../presentation/PLAN.md); [archive entry](../presentation/README.md). |

The user explicitly assigned these four scopes on 2026-11-29. They concern the modern ARM64 work and presentation materials. Earlier experiment proposals, the separate x86_64 measurements and other members' report drafting retain their original attribution. The full materials are archived; final time-edited delivery and rehearsal remain pending.

Zhang Hanyang also contributed project governance and the independent work/release repository setup. Historical publication metadata and the environment attribution correction are retained below; the new allocation does not rewrite old commits.

## Shared environment preparation and evidence

The recorded preparation stage adopted the modern ASan route, built the container in PowerShell and performed seven functional checks. AI assisted with scripts, documentation and log review. The environment-stage publication and identity corrections are described under D-013 through D-015 rather than being inferred from the repository owner's account.

| Checkable material | Evidence |
| --- | --- |
| Ubuntu 24.04 / Clang-LLVM 18 and dependencies | [Dockerfile](../outputs/asan-environment/Dockerfile) |
| Acquisition, build, isolation and run-record creation | [setup.ps1](../outputs/asan-environment/setup.ps1) |
| Acceptance rules and failure-path checks | [verify.py](../outputs/asan-environment/verify.py) and [tests](../outputs/asan-environment/tests/test_verify.py) |
| Three normal checks and four error classes, seven passes | [raw summary](../runs/env-20261108t013027z-6c0e488a/validation/summary.json) |
| Package versions, compilation and per-case diagnostics | [successful run](../runs/env-20261108t013027z-6c0e488a/README.md) |
| Earlier image-download and engine-access failures | [download failure](../runs/env-20261108t005237z-5e6fe72f/README.md) and [access failure](../runs/env-20261108t012755z-7026d8b6/README.md) |
| Rebuild steps, limits and local image reuse | [environment guide](../outputs/asan-environment/README.md) |

Original environment materials were published in `2c4a89badee35dd8ae50442894c7a296d2e7eacf`. At that stage the work established environment preparation and functional acceptance; it did not produce formal performance claims.

## Wang Bowen's pilot and handoff work

Wang Bowen (1240026080) contributed the x86_64 LLVM Olden pilot, source and evidence handoff, and member records. The [pilot evidence](../results/run-20261114t130529z-exp-001-a01-ce70aa/README.md) and preserved commit history identify its separate observations. The pilot's geometric-mean summary is not the ARM64 formal primary arithmetic-mean result.

## Cheng Haoyang's environment rebuilding

Cheng Haoyang (1240026250) completed Docker Desktop/WSL2 installation, domestic mirror configuration and troubleshooting of host accelerator/proxy interference on 2026-11-08. A separate local rebuild recorded `env-20261108t125852z-c0c3afe7` and `PASS: 7/7 functional checks`. The original published environment materials and evidence retain their own run identifiers.

## Cheng Haoyang's earlier performance and memory experiments

On 2026-11-15, Cheng Haoyang contributed the earlier C-001 runtime and C-002 memory series on six LLVM benchmarks. The historical record reports 2.22x mean slowdown and 2.58x mean maximum-RSS ratio, each registered as `partially_supported`. The member record cited instructor email approval for LLVM as a SPEC CPU2006 substitute. [Claim register](CLAIMS.md), [runtime series](../runs/bench-20261114t171000z/README.md), [memory series](../runs/bench-mem-20261115t033100z/README.md).

Current evidence review preserves these as earlier source claims: six-row summary ratios can be recomputed, but the original per-trial observations are unavailable in the published records. Maximum RSS and the paper's peak virtual memory differ. These limits do not erase the contribution, and the new ARM64 evidence does not supply the missing old measurements.

## Historical submission identity correction

The original environment publication used Zhang Hanyang as author/committer name and the `SAKANA2336` noreply email, while the actual push used the authenticated `wbw374` account. Commit metadata, push authentication and contribution ownership are distinct facts. The user then selected the existing local Git name/email for `wbw374`; D-014 initially associated this with the wrong member name.

D-015 corrected the mapping after the user supplied Wang Bowen, 1240026080, for `wbw374`. Wang Bowen's record was added beside Zhang Hanyang's; neither the original acceptance evidence nor published commit history was rewritten. Historical titles and author metadata remain as recorded. The 2026-11-08 review did not verify that the configured email was linked to the GitHub profile, so login success alone was not treated as proof of contribution-graph association.

Recent D-030/D-034 releases used the separately recorded Zhang Hanyang / SAKANA2336 identity. This update keeps the two people distinct and does not retroactively rename another member's commits.

## Chen Zhuokang's early experiment proposals

On 2026-11-08, Chen Zhuokang (1240026110) proposed candidate `claim-001` through `claim-003` and the early `exp-001`/`exp-002` drafts. These covered metric definitions, paper/project setting comparisons, workload substitution, timing/statistics, the four verdicts, resource ceilings and stop conditions. [Main plan](../experiments/exp-001/PLAN.md), [extension plan](../experiments/exp-002/PLAN.md), [main archive](../experiments/exp-001/VERSION_ARCHIVE.md), [extension archive](../experiments/exp-002/VERSION_ARCHIVE.md).

That stage proposed methods and claims only: it ran no confirmatory experiment, created no run ID and reported no new measurement. Exploratory WSL2/Ubuntu 22.04/Clang 14 observations described in those drafts differed from the prescribed verified-image environment and did not adjudicate a claim. The protocol at that time, v0.3, still left claims pending. Later ARM64 plans and collection retain their own adoption/freeze history; later execution is separately credited above.

## Chen Zhuokang's original report draft

On 2026-11-15, Chen Zhuokang prepared `report/report.md v0.0`, with Introduction and Claims, Reproduction Setup, Results, Analysis of Discrepancies, Extension and Conclusion, plus references, contributions and AI use. The draft linked claims to paper anchors, gave an 11-item setting-deviation table and mapped reported numbers to the existing run series. It explicitly listed incomplete provenance, figure-generation and controlled-rerun work.

The original draft drew its values from the published runtime, memory and functionality records. It changed no protocol/claim/status object, launched no new experiment and created no run ID. The [report version archive](../report/VERSION_ARCHIVE.md) preserves the exact original draft recovery reference; the current report integrates later ARM64 results without transferring that earlier drafting credit.

## AI assistance and final review

AI assisted with implementation, validation, analysis, translation and document/presentation preparation. Human contribution allocation and actual Git authorship remain recorded separately. Final report wording, course submission, time-limited presentation and the final contribution/AI-use statement require the remaining group review described in the project status.


## Final integration attribution confirmed on2026-12-02

The user explicitly confirmed Zhang Hanyang(StudentID1240036026) as responsible for the32/64/128B time/peak-RSS extension exp-003,the updated reproduction-package integration/maintenance,and final report integration. Exp-003 and the English package are verified separately;the current integrated English report isv0.4. Earlier member work,including Chen Zhuokang's original report draft,retains its credit. AI assistance is disclosed separately;this statement neither assigns percentages nor rewrites Git authorship. Final course submission/group review and cross-machine replay are not inferred from publication.

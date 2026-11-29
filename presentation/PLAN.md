# AddressSanitizer presentation plan

| Field | Value |
| --- | --- |
| `controlled_object_id` | `presentation-plan` |
| `exact_version` | `v0.0` |
| `status` | `draft` |
| `document_role` | `current_presentation_plan` |
| `created_date` | `2026-11-29 (Asia/Shanghai)` |
| `contributor` | Zhang Hanyang (张瀚洋), Student ID 1240036026 |
| `archive_ref` | [VERSION_ARCHIVE.md#v00](VERSION_ARCHIVE.md#v00) |
| `recovery_snapshot` | [versions/presentation-plan-v0.0.md.snapshot](versions/presentation-plan-v0.0.md.snapshot) |
| `next_allowed_version` | `v0.1` |
| `major_version_authorization` | `absent` |

This draft organizes the completed AddressSanitizer replication materials into a proposed five-minute English presentation and two-minute English Q&A. The seven-module [complete material collections](README.md#complete-seven-module-documents) preserve all 16 approved figure pages and their English narration. Timing, final page selection and rehearsal remain pending.

## Verified course requirements

The local course handout, *Presentation Instruction, CS340 - Operating Systems, Academic Year 2026-2027*, specifies five minutes for the presentation followed by two minutes for Q&A. Both must be in English, every group member must participate, and a PPT or PDF must include page numbers. The instruction also asks groups to test any demos, recordings or VM examples and the classroom HDMI or U-disk connection in advance. These requirements occur on physical PDF page 2 (printed page 1 of 2).

Physical PDF page 3 (printed page 2 of 2) gives assessment weights: technical accuracy 25%, analytical depth 25%, presentation efficiency 25%, Q&A competence 15%, and systems context 10%. Its five-minute framework is guidance; the allocation below is a project proposal within that limit.

| Source asset field | Verified value |
| --- | --- |
| Local logical source | `2609_CS340_Presentation_Instruction.pdf` |
| Source status | Existing user-supplied local course handout; original preserved and excluded from publication |
| Public source URL and acquisition date | Not recorded |
| Official version | Academic Year 2026-2027; no separate revision identifier shown |
| Byte count | 132924 |
| SHA-256 | `57dcc6287bad7cc5896ecd32938c9e51c9f2aa10594a9cae5cf5567a7576a69c` |
| Pages | 3 physical PDF pages, including cover |
| Verification date | 2026-11-29 (Asia/Shanghai), complete text extracted from all three pages |
| Redistribution license | Not verified; no source PDF is included |
| Intended use | Derive presentation constraints and prepare this English plan |

## Proposed five-minute sequence

| Part | Proposed seconds | Purpose and existing material |
| --- | ---: | --- |
| 1 Introduction and claims | 30 | Module 1: memory-error motivation, paper contribution and the two project questions |
| 2 How AddressSanitizer works | 45 | Module 2: explain shadow memory, checks and runtime allocator with the shared object example |
| 3 Reproduction setup and methodology | 45 | Module 3: changed platform and workloads, controlled comparisons and independent VM batches |
| 4 Main experiment results | 60 | Module 4: original six-program result, paper comparison and workload variation |
| 5 Discrepancy analysis and diagnostics | 45 | Module 5: treeadd phase/runtime-linked evidence, changed hardware/compiler and causal limits |
| 6 Heap-redzone extension | 45 | Module 6: same-binary 32 B/64 B comparison and workload-dependent responses |
| 7 Conclusions and lessons | 30 | Module 7: bounded answers, limitations and reproducibility lessons |
| Total presentation | 300 | Five minutes; Q&A has a separate 120-second allocation |

Use the archived figures and English notes to prepare a shorter spoken script and selected presentation pages. The existing 16-page collections remain unabridged references. No timed script, shortened deck or rehearsal result is asserted by this draft.

## Scientific statements to preserve

The main comparison is ASan versus baseline wall-clock runtime for six Olden workloads in the original ARM64 VM campaign. Its equal-weight suite ratio is **2.270457 +/- 0.015098x** across three independent VM batch summaries. The paper's 1.73x reference comes from different workloads, hardware and toolchain; the presentation must retain that comparison boundary. Source: [original formal results](../docs/arm64-formal-results.md) and [exp-001 summary](../results/exp-001-v0-2-20261118t170938z/summary.json).

The extension compares requested `redzone` and `max_redzone` values of 64 B versus 32 B using the same ASan binary within each program/batch. Its equal-weight suite ratio is **1.079945 +/- 0.003477x**, approximately **7.99%** higher, across three independent VM batch summaries. Preserve workload variation and the 32 B ASan denominator. Source: [exp-002 summary](../results/exp-002-v0-2-20261118t170938z/summary.json) and Module 6's [English notes](modules/module-06/output/pdf/module-06-speaker-notes-en-v0.0.pdf).

The discrepancy discussion distinguishes correlated sensitivity calculations from fresh diagnostic measurements. The treeadd phase/runtime-linked contrasts locate a construction-phase and combined runtime-linked effect; they do not isolate an allocator, cache or pure instrumentation cost. Modern hardware/compiler differences remain multiple changed factors. Source: Module 5's [English notes](modules/module-05/output/pdf/module-05-speaker-notes-en-v0.0.pdf) and [current project state](../docs/PROJECT_STATE.md).

## Demonstration and Q&A preparation

The proposed delivery uses the existing figures and recorded results. Any demonstration excerpt should come from already preserved commands and outputs, with its source run identified. Whether to include a code/log excerpt, recording or live demonstration is pending rehearsal and group selection; no new benchmark or VM execution is part of this publication plan.

Prepare short English answers on the SPEC-to-LLVM substitution, independent batch statistics, ASan runtime options, short-running mst, sensitivity versus causal evidence, the treeadd runtime-linked control, and the extension's runtime-only scope. Keep complete data and extra mechanism figures available as backup references.

## Contributors and remaining delivery work

**Zhang Hanyang (张瀚洋), Student ID 1240036026, contributed to presentation planning and preparation of the archived presentation materials.** The user confirmed this attribution on November 29, 2026. The [project contribution record](../docs/CONTRIBUTIONS.md) preserves the other members' earlier work and actual Git authorship.

The four registered group members must each take part in the presentation. Their speaking assignments, handoffs and Q&A roles remain to be allocated; planning attribution does not assign every speaking role to one person.

Before course delivery, prepare the selected pages and shortened English narration, assign all four speaking roles, rehearse against the 300-second presentation limit, check any chosen demonstration and classroom connections, and review expected Q&A answers. Record the rehearsal duration and defects actually observed. Until these steps have evidence, this plan remains draft and course-ready delivery remains pending.

Publication of the existing materials and this plan changes no frozen scientific protocol, original sample, result or verdict. AI assistance in figure production, translation, layout and checking is disclosed in the retained module records.

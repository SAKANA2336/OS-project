# Archived presentation materials

These reviewed AddressSanitizer replication materials cover all seven modules, with English figures and speaker notes. The complete collections preserve 16 approved pages. The [presentation plan](PLAN.md) is a draft for a five-minute English presentation and two-minute Q&A; final page selection, speaker assignments and rehearsal remain pending.

## Complete seven-module documents

- [Figures with right-side English speaker notes, 16 pages](compilations/seven-modules/output/pdf/seven-modules-with-speaker-notes-en-v0.0.pdf)
- [Figures only, 16 pages](compilations/seven-modules/output/pdf/seven-modules-figures-only-v0.0.pdf)

Both use Modules 1-7 in order and the same 16-page mapping, continuous page numbers and module/figure bookmarks. The notes edition retains the reviewed A3 landscape layouts. The figures edition places one complete original PNG on each 16:9 page using a uniform scale, preserving its proportions. These are unabridged material collections; a shorter, rehearsed course presentation remains subsequent work. The [compilation record](compilations/seven-modules/compilation.json) binds the exact source artifacts, outputs, builder, validation and separate version archive.

## Individual module archives

| Module | English speaker notes | Current figures | Versioned index |
| --- | --- | --- | --- |
| 1: Introduction and claims | [One-page PDF](modules/module-01/output/pdf/module-01-speaker-notes-en-v0.0.pdf) | [Motivation and study questions](modules/module-01/assets/module-01-motivation-and-questions-v0.1.png) | [v0.0](modules/module-01/module.json) |
| 2: How AddressSanitizer works | [Three-page PDF](modules/module-02/output/pdf/module-02-speaker-notes-en-v0.0.pdf) | [Shadow memory](modules/module-02/assets/module-02-shadow-memory-v0.1.png), [instrumentation](modules/module-02/assets/module-02-instrumentation-v0.1.png), [runtime allocator](modules/module-02/assets/module-02-runtime-allocator-v0.1.png) | [v0.0](modules/module-02/module.json) |
| 3: Reproduction setup and methodology | [Five-page PDF](modules/module-03/output/pdf/module-03-speaker-notes-en-v0.0.pdf) | [Workflow](modules/module-03/assets/module-03-experimental-workflow-v0.0.png), [settings](modules/module-03/assets/module-03-settings-comparison-v0.0.png), [sampling](modules/module-03/assets/module-03-sampling-structure-v0.0.png), [aggregation](modules/module-03/assets/module-03-statistical-aggregation-v0.0.png), [workloads](modules/module-03/assets/module-03-olden-workloads-v0.0.png) | [v0.2](modules/module-03/module.json) |
| 4: Main results | [Two-page PDF](modules/module-04/output/pdf/module-04-speaker-notes-en-v0.0.pdf) | [Batch summary and paper comparison](modules/module-04/assets/module-04-main-batch-summary-v0.1.png), [program ratios](modules/module-04/assets/module-04-program-runtime-ratios-v0.0.png) | [v0.3](modules/module-04/module.json) |
| 5: Discrepancy analysis and limitations | [Two-page PDF](modules/module-05/output/pdf/module-05-speaker-notes-en-v0.0.pdf) | [Combined treeadd analysis](modules/module-05/assets/module-05-treeadd-evidence-v0.2.png), [hardware and compiler differences](modules/module-05/assets/module-05-hardware-compiler-v0.1.png) | [v0.0](modules/module-05/module.json) |
| 6: Heap-redzone extension | [Two-page PDF](modules/module-06/output/pdf/module-06-speaker-notes-en-v0.0.pdf) | [Controlled comparison and summary](modules/module-06/assets/module-06-design-and-summary-v0.1.png), [workload effects](modules/module-06/assets/module-06-program-effects-v0.1.png) | [v0.0](modules/module-06/module.json) |
| 7: Conclusions and lessons | [One-page PDF](modules/module-07/output/pdf/module-07-speaker-notes-en-v0.0.pdf) | [Conclusions and lessons](modules/module-07/assets/module-07-conclusions-and-lessons-v0.1.png) | [v0.0](modules/module-07/module.json) |

Each notes page pairs one figure with its complete English narration. The archives include bilingual narration sources, generation scripts, plotted/conceptual data, review records and separate version histories. Module 4 retains its earlier table PNG, SVG and PDF as historical artifacts.

## Publication scope and attribution

Modules 3 and 4 were published in commit `b427cbd6630f7a95691cf76122deab927dce26d6`. Their [v0.0 publication manifest](archive-manifest-v0.0.json) remains unchanged and records 46 files with 13,889,647 bytes. The additive [v0.1 publication manifest](archive-manifest-v0.1.json) lists exact hashes and sizes for Modules 1, 2, 5, 6 and 7, the complete compilation and new presentation documentation; it separately references the reused Modules 3-4 inventory. All existing module and compilation files retain their original bytes.

**Zhang Hanyang (张瀚洋), Student ID 1240036026, contributed to presentation planning and preparation of these archived materials.** The user's November 29, 2026 attribution also covers the main experiment, discrepancy experiments and extension; the [contribution record](../docs/CONTRIBUTIONS.md) distinguishes that work from other members' earlier contributions and preserves actual Git authorship.

The figures and narration are project-created, with AI assistance disclosed in the module records. Paper-derived facts cite AddressSanitizer (USENIX ATC 2012). The original paper, course instructions, private study translation, unapproved previews, VM state and credentials are excluded. See the [paper citation and scope](../docs/PROTOCOL.md#paper-and-reproduction-scope), [formal results and public evidence](../docs/arm64-formal-results.md), and the [draft presentation plan](PLAN.md) for verified course requirements and remaining delivery work.

## Integrity and reproducibility

Module-owned image files and English-notes PDFs are the reading entry points. Existing records of translation, full-page visual review, exact embedded image/text checks, fonts and byte-identical rebuilding remain beside those artifacts. The complete compilation has its own [integrity inventory](compilations/seven-modules/integrity-v0.0.json) and [acceptance record](compilations/seven-modules/validation/root-acceptance-v0.0.json). Publication rechecks their recorded hashes; it adds no new experimental observations.

To rebuild the two complete PDFs from the archived module inputs into a fresh directory:

```sh
python3 presentation/compilations/seven-modules/source/build-seven-module-compilation-v0.0.py --root . --manifest presentation/compilations/seven-modules/source/source-manifest-v0.0.json --out /tmp/seven-modules-rebuilt
```

The recorded builder uses Python 3, pypdf, ReportLab, Pillow and the footer font whose hash is in the source manifest; supply an identical file using `--font-file` when needed. This operation uses only the pinned module artifacts and requires no original paper/course PDF, VM or experiment execution. Reading the published PDFs needs no generator dependencies. Fonts are referenced by hash and are not redistributed here.

Individual note builders use their module-owned PNGs, narration source and recorded fonts. Figure generators retain the original workflow and dependencies: some require the complete original evidence tree, source-paper/course PDF or private study-translation metadata at historical logical paths. Public CSVs alone are not all renderers' inputs. Module 4's v0.1 summary builder also requires the local source-paper PDF; Module 5 requires its sensitivity/diagnostic source records; Module 6 binds original exp-002 records. Inspect each generation record before rebuilding figures. No downloaded or restricted source is implicitly included.

Historical `local-only` fields, Chinese authorization quotations and bilingual sources describe creation time and are preserved as immutable provenance. They do not override the current English publication entry. Logical `.local/` paths identify excluded inputs, and public English plan revisions have different hashes from the original source-bound plans. Duplicate shared-image paths in historical records are not additional reading dependencies.

The original formal results remain separate from clean-entry acceptance, sensitivity calculations and later diagnostics. Scientific protocols, original samples and verdicts are unchanged. Final report delivery, a rehearsed course presentation and the `v1.0` release remain separate milestones.

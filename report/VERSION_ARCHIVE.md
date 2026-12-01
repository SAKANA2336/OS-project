# Report version archive

| Field | Value |
| --- | --- |
| Controlled object | `report` |
| Document role | Append-only version archive |
| Current edition | [Report v0.4](report.md) |

## v0.0

- Date and status. 2026-11-15 (Asia/Shanghai), draft and unfrozen.
- Contribution. Chen Zhuokang prepared the initial draft with the introduction, setup, results, analysis, extension proposal, conclusion, references and statements.
- Scope at that time. The draft covered the published C-001, C-002 and C-003 records and discussed a proposed access-width extension. It recorded missing source and measurement evidence.
- Recovery. Git commit `6487b890de98470d07531c5d04e057320805f5fb`, file `report/report.md`, blob `901e4b2e880b6cd7efc733a64fe9a5cde7832434`.
- SHA-256. `d476226ab0ff3d09c1a1037a57af32aad3860b7715ff2ac8a0baee4337bf4c87`.

## v0.1

- Date and status. 2026-11-22 (Asia/Shanghai), draft and unfrozen.
- Publication scope. The 2026-11-22 instruction authorizes an English update for the first release of formal results. Official contributor names retain their original spelling. Report freeze, final PDF and submission remain outside this revision.
- Change. Updates the report to the completed ARM64 Olden main experiment and the single-factor heap-redzone extension. Retains earlier experiments with the limits of their source, raw measurement and comparability records. The earlier access-width proposal remains recoverable in v0.0.
- Evidence available at revision. Frozen exp-001 and exp-002 v0.2 each produced three accepted ARM64 batches. The results cover the registered timing claims. The paper's Figure 2 reference and the earlier project results remain separate observations.
- Scope and compatibility. Existing claim, run and campaign IDs remain stable. This revision changes presentation and references. Frozen plans, original observations, evidence hashes and run verdicts retain their existing values. The update requires no reruns and affects no existing run.
- Recovery. Current report at `report/report.md` in the Git commit containing this version entry.
- SHA-256. `25b1553a9fb4ab807c30558067466c92994fd05f1ec917963b07b043c5fb5c8c`.

## v0.2

- Date and status. 2026-11-29 (Asia/Shanghai), updated English draft, unfrozen and pending final group review.
- Authority. The user confirmed Zhang Hanyang (1240036026) as contributor for the ARM64 main experiment, discrepancy analysis/diagnostics, redzone extension and presentation plan, then explicitly requested the proposed sequential GitHub publication.
- Change. Adds prespecified sensitivity and full program-omission reanalysis, supplementary mst scale and treeadd phase/runtime-control diagnostics, their inference limits, evidence/reproduction links and the confirmed contribution allocation. Adds a reproducible English PDF edition of the same Markdown source.
- Earlier and known results. Main/extension formal observations, original verdicts and the three completed supplementary analyses were known before revision. This is reporting and release preparation; no new observation or hypothesis is preregistered by this draft.
- Alternatives and scope. Retain the original six-program primary statistic and separate diagnostic samples. Do not replace original results with omissions, pool new diagnostics, infer an isolated allocator/checking/cache cause, or label the report final. Earlier x86_64 results retain their original provenance and limitations.
- Migration and compatibility. Preserve all run IDs, frozen plans/configurations and raw evidence. The earlier report is recoverable at `5475c7a:report/report.md` and in `versions/report-v0.1.md.snapshot`. Other contributors' work and Git history remain unchanged.
- Affected runs and rerun decision. None; no rerun is required for this reporting revision.
- Recovery. `versions/report-v0.2.md.snapshot` is an exact copy of `report.md`. The version entry and current source are included together in the authorized release commit.
- SHA-256. `bcfd699be129bff2eb645fa17914db49d3a8c4c79ee90a25af81327d8f536e47`.
- PDF and checks. `output/pdf/asan-replication-report-v0.2.pdf`; builder and validation are described in `README.md` and `validation/report-v0.2-validation.json`.


## v0.3

- Date/status: 2026-12-02 (UTC+08:00); prepared for v1.0 integrated delivery. The report internal version continues sequentially; no new scientific claim, freeze or run is created by this reporting revision.
- Authority: the user requested the full current v1.0 integration package and confirmed Zhang Hanyang (1240036026) for exp-003, reproduction-package maintenance and final report integration. All current report prose, source metadata and build/validation instructions use English.
- Source transfer: exact report-file allowlist read from release-role commit `36eb42b0c58726b7fdc313d8f557785f6d909ab7`; per-file hashes are in source/evidence-index-v0.3.json. The old work-role v0.0 source is preserved in versions/report-v0.0-local-recovery.md.snapshot, SHA-256 `d476226ab0ff3d09c1a1037a57af32aad3860b7715ff2ac8a0baee4337bf4c87`. It is historical recovery material, not a competing current deliverable. Existing release files and commits were not changed by this preparation.
- Revision: adds all three redzone resource contrasts and per-program time/RSS summaries, count/timer/readiness details, RSS-zero-SD interpretation, inference limits, current reproduction/selected-deck entries and confirmed responsibility. Earlier formal/diagnostic values and all other members' contributions are retained. Current-history prose transliterates the original v0.0 author's name; the exact prior archive remains recoverable at the source commit.
- Known results: all reported campaigns and the local v0.2 package acceptance were observed before revision. The report does not preregister a new hypothesis or claim an unrecorded group review, receipt or cross-machine replay.
- Alternatives rejected: pooling exp-002 and exp-003, treating RSS as VmPeak, claiming a detection benefit, deleting unfavorable/preparation evidence, or crediting the original draft to another member.
- Affected runs/rerun decision: none; raw records, scientific plans/configurations, verdicts and archive hashes remain unchanged. No experimental rerun is required.
- Recovery: versions/report-v0.3.md.snapshot, byte-exact to current report.md. SHA-256 `b1f906bcd1f8428f400ee6dec7853ac1aa33e35331dc14ac0da476c4b1a7bc28`. PDF output: output/pdf/asan-replication-report-v0.3.pdf; final QA is recorded in validation/report-v0.3-validation.json when complete. A completed PDF build is not evidence of final course submission.


## v0.4

- Date/status: 2026-12-02 (UTC+08:00); prepared for the v1.0 integrated delivery. Continues sequentially from the paused, unreleased v0.3 source checkpoint, which remains unchanged in its existing snapshot.
- Authority: the user required every file inside the published archive to be English and selected English-derived files wherever originals cannot satisfy that requirement. This changes reporting and public-evidence semantics, not experimental methods or observations.
- Change: the reproduction section now explicitly describes the v0.3 English-derived archive, new derivative hashes, source-to-derivative lineage and the separation of original seals from regenerated public inventories. It links the root-level v1.0 delivery and matching current presentation exports. The resource experiment and all contribution allocations from v0.3 remain intact.
- Known evidence: original main, exp-002, supplementary analyses, exp-003 and clean-main results were already observed. The original v0.2 package passed its own checks, but that does not certify a subsequently translated archive. The English-derived package must record its own member-hash and numeric-reanalysis validation.
- Compatibility/alternatives: do not translate bytes and then present an old seal as passing; do not call new checks independent observations. Preserve original measurement values, sample/run IDs and units, and distinguish source hashes from derivative hashes. Human review, course receipt and cross-machine replay are not invented by this report.
- Affected runs/rerun decision: none; no original raw file, scientific plan, sample or verdict is changed and no experimental rerun is required.
- Recovery: versions/report-v0.4.md.snapshot will contain the accepted source and its exact SHA-256 after content/visual validation. Source import remains bound to the reviewed release-role commit in source/import-v0.2-receipt.json. The old local v0.0 recovery is private historical material and is excluded from the English delivery.

- Accepted current source SHA-256: `470401a4f8b28668cf6ef67d6cdd8810cc5b22f1ef53acf35b2378b0c064b752`. The exact recovery snapshot is versions/report-v0.4.md.snapshot. PDF and validation acceptance are recorded separately after actual checks.

- Actual PDF acceptance: 9 pages,127,589 bytes,SHA-256 `fbcf82ed5eff5fbed6a2e1d658c87a85938f0a590cb8ffda4c66e34a7624f2ec`;323 source segments,144 formatted source-bound values,10 original local source hashes,embedded fonts,all nine rendered pages and a byte-identical rebuild passed. See validation/report-v0.4-validation.json. No course submission, human group review or cross-machine replay is inferred.

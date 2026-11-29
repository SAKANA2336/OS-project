# Project handoff

Last verified on 2026-11-29 (Asia/Shanghai).

Read the [project status](PROJECT_STATE.md), [protocol index v0.18](PROTOCOL.md), [decisions](DECISIONS.md), and [workspace rules](../AGENTS.md). Develop in the independent remote-free work repository. Use the release repository only for authorized publication, preserving actual authors and existing edits.

## Available evidence and materials

- The [formal evidence index](arm64-formal-results.md) and `python3 -B scripts/verify-arm64-formal-results.py` reproduce the original main and heap-redzone extension summaries from six public per-batch CSVs. Full original sealed runs retain their own scope and hashes.
- The [diagnostic source/evidence guide](supplementary-diagnostics.md) provides sensitivity, MST size and treeadd phase/runtime-control evidence, with an offline extraction and recomputation workflow. These data do not change the original main/extension results or criteria. Preserve failed attempts and post-hoc labels.
- The [standalone reproduction package](reproduction-package.md) supports clean-main engineering replay. Its one-host validation remains separate from original formal results. Another member's cross-machine replay is pending and needs new run IDs and a bounded allowance.
- The [presentation archive](../presentation/README.md) contains seven approved modules and both sixteen-page compilations. Its [draft delivery plan](../presentation/PLAN.md) indexes the verified course instruction and proposed timing. Rehearsal and speaker allocation are still pending.
- The [English updated-draft report](../report/report.md) and [PDF](../report/output/pdf/asan-replication-report-v0.2.pdf) include the formal and supplementary results. The [contribution register](CONTRIBUTIONS.md) distinguishes Zhang Hanyang's confirmed ARM64/diagnostic/extension/presentation work from other members' earlier contributions.

## Remaining delivery work

1. Complete team review of the updated draft report, contribution and AI-use statements; confirm the final English PDF for course submission.
2. Select and rehearse the five-minute English talk and two-minute Q&A, distribute speaking roles among all four members, and pre-test any demo/media and classroom display backup. The unabridged sixteen-page collection is not timing acceptance.
3. Obtain the actual course-registration receipt. Recover the missing original trial-level C-001/C-002 evidence if available, or retain its documented limitations. Keep RSS distinct from VmPeak.
4. If additional measurements are needed, adopt scope/budget and use new run IDs. No sampling allowance follows from this publication. Create or push the final v1.0 tag only after final-delivery verification and explicit user authorization.

The original publication lineage and the local supplementary protocol lineage are both retained in the protocol archive. Do not replace current public English records with stale local pending-state prose. Each new publication must review its exact paths and Git history.

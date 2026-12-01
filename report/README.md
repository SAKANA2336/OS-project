# Integrated English report v0.4

The current [English PDF](output/pdf/asan-replication-report-v0.4.pdf) and [editable Markdown source](report.md) integrate the original ARM64 main/exp-002 results, sensitivity analysis, MST/treeadd diagnostics, the independent 32/64/128 B time/peak-RSS experiment and the confirmed member contributions. This is the selected report edition for the [v1.0 delivery](../v1.0/README.md). It does not assert an unrecorded group review, course receipt or cross-machine replay.

## Rebuild

Use Python 3.10+, ReportLab 4.4.9 and DejaVu fonts 2.37. Set REPORT_FONT_DIR to an existing directory containing DejaVuSans.ttf, DejaVuSans-Bold.ttf, DejaVuSans-Oblique.ttf and DejaVuSansMono.ttf. The four original font files are external build dependencies; their official license and exact input hashes are recorded in [the font manifest](source/fonts-v0.4.json). The PDF embeds their required subsets.

From the repository root, run python3 report/build-report.py --font-dir "$REPORT_FONT_DIR". The builder reads the current Markdown directly and produces the nine-page A4 PDF above, with selectable text, linked references, section bookmarks and page numbers. It runs no experiment and makes no network request. Fixed PDF metadata makes rebuilding deterministic with the same source, font bytes and pinned ReportLab version. A build takes about one second after dependencies are available.

## Validate

Use pypdf 6.21.4 and run python3 report/validate-report.py. The validator checks every source heading, paragraph and table cell against extracted PDF text, 144 displayed source-bound supplementary/resource values, nine pages, numbered footers, embedded fonts, English current content and the exact source snapshot/archive hash. It prints a JSON receipt and writes no file unless --output is supplied. The accepted [validation record](validation/report-v0.4-validation.json) additionally records full-page visual review and the deterministic rebuild comparison.

The [evidence index](source/evidence-index-v0.4.json) holds original local source bindings. With a complete original-evidence directory, add --evidence-root PATH to verify all ten original byte hashes. This optional mode is not a validator for translated delivery counterparts. English-derived files have new hashes and are validated by the reproduction package's own lineage, numeric-reanalysis and member-hash checks. A regenerated public inventory is not an original run seal.

## Evidence and version boundary

The current [reproduction guide](../docs/reproduction-package.md) describes the v0.3 English-derived archive, fresh supported collection and seven offline reanalyses. Its transformed public evidence and original local sealed records have distinct scopes; reported observations and sample identities remain unchanged. The report index labels original hashes explicitly rather than claiming those original files are enclosed in the all-English archive.

The [version archive](VERSION_ARCHIVE.md) retains the sequential report history. Current source recovery is [v0.4](versions/report-v0.4.md.snapshot). The paused v0.3 preparation and old local v0.0 recovery are historical material, not competing current PDF deliverables. The original report draft remains credited to Chen Zhuokang. The current integration, updated reproduction package and exp-003 responsibility are credited to Zhang Hanyang as confirmed by the user.

This reporting revision changes no scientific method, original observation, raw archive or claim verdict, and requires no experimental rerun. Administrative receipt, independent cross-machine replay, human review, presentation rehearsal, course submission and final tag authorization retain their actual evidence-dependent status.

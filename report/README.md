# English report draft and PDF

The updated report v0.2 integrates the original ARM64 main/extension results, supplementary sensitivity and diagnostic evidence, and the user-confirmed contribution allocation. It remains an unfrozen draft pending final group review. The [English PDF](output/pdf/asan-replication-report-v0.2.pdf) contains the complete current [Markdown source](report.md), with selectable text, linked references, section bookmarks and page numbers.

## Rebuild the PDF

Use Python 3.10 or later, `reportlab==4.4.9` and the DejaVu fonts 2.37. Set `REPORT_FONT_DIR` to a directory containing `DejaVuSans.ttf`, `DejaVuSans-Bold.ttf`, `DejaVuSans-Oblique.ttf` and `DejaVuSansMono.ttf`. This path is a machine-specific input; it is not stored in project source. The four font files are external dependencies and are not redistributed as source files here. Their version, license and build-input hashes are recorded in [the font manifest](source/fonts-v0.2.json).

From the repository root:

```sh
python3 report/build-report.py --font-dir "$REPORT_FONT_DIR"
```

The builder reads `report/report.md` directly and writes `report/output/pdf/asan-replication-report-v0.2.pdf`. It does not run workloads, access the network or modify experimental records. It uses fixed PDF metadata dates to make rebuilding deterministic; the report's version table gives its actual revision date. The same source, font files and pinned ReportLab version produced byte-identical PDF bytes in two builds. The output is a 7-page A4 document. A build normally takes less than one second after dependencies are available.

## Validate content and evidence bindings

Use `pypdf==6.21.4` and run:

```sh
python3 report/validate-report.py
```

This checks every source paragraph, heading and table cell against extracted PDF text, displayed supplementary values, seven pages, embedded DejaVu fonts, the exact restoration snapshot and the report SHA-256 in the version archive. It prints a JSON receipt and writes no file by default. The [accepted validation record](validation/report-v0.2-validation.json) adds the final full-page visual review and deterministic rebuild result. The numerical source bindings are in [the report evidence index](source/evidence-index-v0.2.json).

For an original or extracted evidence directory containing all six source entries listed in that index, add `--evidence-root PATH` to verify their complete byte hashes. Supplementary results live inside the [focused diagnostic source/evidence package](../docs/supplementary-diagnostics.md); they are not assumed to exist in the release root. The formal CSVs remain independently checkable with `python3 scripts/verify-arm64-formal-results.py`.

## Revision and acceptance boundary

The [append-only archive](VERSION_ARCHIVE.md) records v0.0, v0.1 and v0.2. Exact v0.1 and v0.2 Markdown recovery copies are under `versions/`. This document update changes no frozen plan, run, observation or verdict. The old source report and independent member contributions remain recoverable in Git history. Final course submission, group review, timed presentation rehearsal, cross-machine validation and the final release tag remain separate tasks.

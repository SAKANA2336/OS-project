# OS-project v1.0 integration

This is the current English-only integration of the completed ASan replication work. It contains the final integrated English report,current presentation,complete English reproduction/source/data package,readable results,licenses,contributions and verification records. The integration label does not create a Git tag or assert completion of external course administration.

| Deliverable | Open or download |
| --- | --- |
| Integrated English reportv0.4 | [PDF](report/output/pdf/asan-replication-report-v0.4.pdf),[source](report/report.md),[rebuild/check guide](report/README.md) |
| Current18-slide presentationv0.5 | [PPTX](presentation/group6.pptx),[matching PDF](presentation/group6.pdf) |
| English reproduction packagev0.3 | [Archive](reproduction/asan-reproduction-source-v0.3.tar.gz),[SHA-256](reproduction/asan-reproduction-source-v0.3.sha256),[guide](docs/reproduction-package.md) |
| Methods and evidence scope | [Methods](docs/methods.md),[English-derived evidence](docs/reproduction-evidence.md) |
| Results | [Main](results/exp-001-v0-2-20261118t170938z/README.md),[original extension](results/exp-002-v0-2-20261118t170938z/README.md),[latest time/RSS extension](results/exp-003-v0-0-20261201t061536z/README.md) |
| Contributions | [Confirmed member work](docs/CONTRIBUTIONS.md) |
| Integrity | [Inventory](manifest.json),[SHA-256 list](SHA256SUMS.txt),[reproduction acceptance](reproduction/validation.json) |

## Verify and reproduce

From this directory,use `python3 verify-delivery.py` to check the integration files. Extract the reproduction archive into a new directory and follow its README for standard-library offline tests/seven reanalyses or independently budgeted fresh Apple Silicon VM collection. No network/VM is needed for data reanalysis. For report regeneration,use Python>=3.10,reportlab4.4.9,pypdf6.21.4 and `python3 report/build-report.py --font-dir report/source/fonts`,then `python3 report/validate-report.py`. Full font licenses are supplied. Some cross-repository links in immutable report source retain canonical GitHub repository semantics;the table above is the local integration navigation. PDF evidence links are absolute GitHub references.

## Evidence and remaining limits

English numerical records retain original bytes;translated metadata and omitted original-language narratives/encoded duplicate transport are documented in the reproduction derivation manifest. New delivery hashes verify derivatives,not original historical seals. The bundle contains250offline tests and seven successful reanalyses over9300original-byte measurement files;no new performance samples were collected. Original main2.270457+/-0.015098x,original redzone1.079945+/-0.003477x and independent clean-main2.273131+/-0.006420x remain separate. New32/64/128B time/RSS results retain270timings/54warmups. PeakRSS is not paperVmPeak,and no single mechanism or detection benefit is established.

Only the current deck is bundled. Its matching PDF is a240dpi JPEG92 full-frame render derivative with nonselectable text;native chart/tables remain in PPTX. Cross-machine human replay,actual course registration receipt and final human course-submission review remain pending. A final v1.0Git tag requires its own explicit final-delivery authorization. Git history and all member attribution remain intact.

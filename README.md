# OS-project — AddressSanitizer replication

## v1.0 complete integration

**[Download the complete v1.0 ZIP](os-project-v1.0.zip)** · **[Open the v1.0 directory](v1.0/README.md)** · [ZIP SHA-256](os-project-v1.0.sha256)

| Immediate access | File |
| --- | --- |
| Final integrated English report | [PDF](v1.0/report/output/pdf/asan-replication-report-v0.4.pdf) |
| Latest presentation only | [PPTX](v1.0/presentation/group6.pptx) · [PDF](v1.0/presentation/group6.pdf) |
| Current English reproduction package | [Downloadv0.3](v1.0/reproduction/asan-reproduction-source-v0.3.tar.gz) · [Guide](docs/reproduction-package.md) |
| All results and integrity records | [Integration index](v1.0/README.md) · [Inventory](v1.0/manifest.json) |
| Member contributions | [Contribution register](docs/CONTRIBUTIONS.md) |

The English-only bundle integrates main replication,original32/64B redzone timing,latest32/64/128B time/peak-RSS extension,sensitivity,MST/treeadd diagnostics and independent clean-main validation. Original English numerical observations are preserved;necessary metadata are English derivatives. New inventories are explicitly distinct from original historical seals. It passed250offline tests and seven raw-data reanalyses;see the[included acceptance](v1.0/reproduction/validation.json).

| Result | Mean +/- sample SD across3independent batches |
| --- | --- |
| Main ASan/baseline runtime |2.270457+/-0.015098x |
| Original64/32B runtime |1.079945+/-0.003477x |
| Latest64/32B runtime;peakRSS |1.083094+/-0.006798x;1.273750x |
| Latest128/32B runtime;peakRSS |1.247833+/-0.019410x;1.822781x |

This is modern-toolchain method/direction replication on six LLVM Olden inputs,not numerical reproduction of the paper's historical SPEC CPU2006 value. RSS differs fromVmPeak. Cross-machine human replay and course-registration receipt remain pending. See the report for full limitations and AI assistance. Earlier incremental artifacts remain historical;the table above selects current deliverables. No final Git tag is created by this content publication.

Development uses an independent remote-free OS-project-local repository;explicit publication uses the canonical release repository. [Rules](AGENTS.md) · [Status](docs/PROJECT_STATE.md) · [Protocol](docs/PROTOCOL.md) · [Decisions](docs/DECISIONS.md).

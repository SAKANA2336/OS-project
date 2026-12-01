# Fixed methods and English-derived evidence

The original main and time-only extension executed under frozen exp-001/exp-002 v0.2; the three-redzone resource extension executed under exp-003 v0.0. These identifiers and original plan hashes remain provenance. This English methods record is a delivery derivative, not a retrospective preregistration or a replacement original seal.

| Item | Fixed setting |
| --- | --- |
| Workloads | bisort700000; em3d1024/1000/125; mst1000; perimeter10; treeadd22; tsp1024000 |
| Source | LLVM Test Suite llvmorg-18.1.3, commit72a946a42cbce06afef68b2326ff6c3869d09799;222-path source lock |
| C flags | -O2 -g -fno-omit-frame-pointer -std=gnu89 |
| C++ flags | -O2 -g -fno-omit-frame-pointer |
| Main factor | Add -fsanitize=address at compile/link time versus baseline |
| ASan options | detect_leaks=0:redzone=32:max_redzone=32:quarantine_size_mb=0:thread_local_quarantine_size_kb=0:malloc_context_size=0:detect_stack_use_after_return=0:halt_on_error=1:exitcode=86 |
| Extension factor | Same binary; jointly set redzone/max_redzone to32/64B (exp-002), or32/64/128B (exp-003) |
| Sampling | Three independent new VM batches; one excluded warmup and five timed processes per workload/arm/batch; predetermined rotating/adjacent order |
| Timing | Pinned LLVM timeit real,seconds,includes process startup/init/output; excludes compile and output validation |
| RSS | exp-003 only: Linux getrusage(RUSAGE_CHILDREN).ru_maxrss,KiB,via reviewed output-only timeit patch;16/64MiB and exit-status readiness controls |
| Primary statistic | Within each batch: ratio of five-process arm means for each workload, then equal arithmetic mean of six workload ratios; across3batches report mean and sample SD |
| Sensitivities | Preplanned geometric and no-mst arithmetic summaries; remaining leave-one-program-out analyses are post hoc and share original data |

Main has180valid timings/36warmups,2.270457+/-0.015098x; original exp-002 has180/36,1.079945+/-0.003477x. Exp-003 has270/54;64/32 time1.083094+/-0.006798x,RSS1.273750x;128/32 time1.247833+/-0.019410x,RSS1.822781x. Batch RSS SD=0 at recorded precision does not establish zero uncertainty; the separate RSS-repeatability audit and raw values are retained.

MST diagnostics use N1000/1500/2000,90timings/18warmups and independent oracle/source checks. N1500 is slower than N2000 in both arms in every batch; no monotonic trend or isolated mechanism is established. Treeadd diagnostics use identical-object runtime-linked control versus baseline/full-ASan,45timings/9warmups,4194303nodes and one optimized full traversal. Increased time is concentrated in construction; the contrasts identify combined runtime-linked effects, not isolated allocator/cache/checking cost.

Original paper Figure2 reports1.73x on historical SPEC CPU2006. Workloads,hardware,ISA,virtualization and toolchain differ; this is modern-toolchain method/direction replication on six Olden inputs,not numerical SPEC reproduction. Earlier upstream six-row summaries lack original per-trial data and use RSS rather than VmPeak; their limits stay disclosed.

Original successful,failed,invalid,stopped and readiness status records remain represented. Non-English narratives/working patches and encoded transport duplicates are omitted or summarized as specified in derivation-manifest.json. Translated configurations are historical provenance only; English metadata inventories are newly generated,not original execution seals.

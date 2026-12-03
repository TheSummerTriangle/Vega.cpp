# Vega.cpp 1.0.0

First stable public source release, available at [Vega.cpp 1.0.0](https://github.com/TheSummerTriangle/Vega.cpp/releases/tag/v1.0.0), with the original annotated `v1.0.0` tag. No production cutover is included. The numerical engine is maintained FE-R2 `ea0ea58593276284586a2350e8191f36b83ac242`; release changes add packaging, documentation and a CLI identity banner.

The tagged source and release assets retain their exact prepared bytes. Prepublication wording and `published: false` fields within those frozen artifacts describe the earlier local preparation. This branch's documentation records the subsequent public release; the tag, source package, qualification evidence and upstream notices remain unchanged.

Included:

- Parallel whole-row pooling; guarded full activation-scaling fusion; optional Q6 rows and wave64 reduction. Preserve headroom, division/FP16 conversion order, positive zero and router ordering.
- Default-off, shape/device guarded attention-mask preprocessing and Q8 expert BM128 selection, with scoped qualification.
- 32 MiB Frontier Edition synchronous batched staging with overflow-safe bounds.
- One consumed host-state buffer reused for exact main/draft sizes within the cache byte budget, plus focused server component tests.
- Target build instructions, loopback configuration, measured results, portable cache-switch reproduction, notices, source provenance and recovery checkpoints.

Naming:

| Historical label | Meaning in this release |
|---|---|
| V1 | Older community/Prism-derived deployment fallback; retained privately, not the modern upstream base |
| FE-R1 / 6e4ac58ee | Frozen pooling/fusion checkpoint, available at `recovery/fe-r1` |
| FE-R2 RC1 / cd36d394f | Frozen optional attention/expert checkpoint, at `recovery/fe-r2-rc1` |
| fe-r2-32mib-reuse / ea0ea5859 | Maintained qualified engine, at `recovery/maintained-ea0ea5859` |
| Vega.cpp 1.0.0 | Public package version; replaces deployment aliases as release naming |
| llama.cpp 1.1.0-dev | Inherited upstream library version, not a second Vega.cpp release version |

Recovery tags preserve source checkpoints and original commit identifiers in provenance; their new public Git IDs differ because private author metadata/history is not imported. Keep recovery builds in separate directories. This package does not switch a running engine or deploy a fallback.

The rejected 64 MiB staging trial, losing attention Br8 screen, profiling instrumentation, fleet services, private launchers, temporary logs, backups, cached objects and hosted publishing automation are absent from the candidate. Generic upstream code and correctness fallbacks remain. Historical evidence and original development history remain in the private archive; selected numeric evidence is included without infrastructure identifiers. No new optimization or broad GPU benchmark was run for this release.

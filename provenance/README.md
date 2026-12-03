# Source provenance and recovery

The release uses a clean content import and reviewed patches, not the private project repository's Git database. Public commit metadata identifies the project contributor group. The original history, unsuccessful experiments, sealed packages, benchmarks and V1 recovery remain preserved privately. This separation avoids publishing private infrastructure history while retaining a reviewable public development sequence.

Original source identifiers:

| Checkpoint | Original commit |
|---|---|
| ggml-org upstream | 9c003a97ab34a69cc49243f9b02014038205ffae |
| FE-R1 | 6e4ac58eed7732af5a1824d287962824b5bf838a |
| FE-R2 RC1 | cd36d394fe5cc7cc789af36ab9fba7d7ef137453 |
| 32 MiB staging | 3bab21e74662aca5bb2d87a330c39133e8d1cf50 |
| Maintained reuse | ea0ea58593276284586a2350e8191f36b83ac242 |

The recovered complete maintained tree was verified as `1972f8863cc8f9f6fd12bb8c904615dc783ddb82` before packaging exclusions. `engine-files.json` records every file changed from upstream, with exact upstream and maintained Git blob identities. `patches/0001` through `0004` replay those changes on the exact upstream base. No numerical source or shader differs from that maintained tree. The only added C++ change is a CLI version banner in `common/build-info.cpp.in`, configured from VEGA_VERSION by `cmake/build-info.cmake`.

The public Git bundle includes the release branch and annotated recovery tags. Restore source into a new directory, then build separately:

```sh
git clone Vega.cpp-1.0.0.bundle Vega.cpp
cd Vega.cpp
git switch release/1.0
git worktree add ../Vega.cpp-fe-r1 recovery/fe-r1
git worktree add ../Vega.cpp-fe-r2-rc1 recovery/fe-r2-rc1
```

Recovery checkpoints predate public documentation/build helpers and retain upstream README/build procedures. They are useful source fallbacks, not newly qualified binaries or automated production rollback instructions. Existing deployment fallbacks are unchanged.

Hosted automation, deployment containers, agent workflow directories and model-derived tokenizer data were omitted before the public import; release preparation never imports the private repository. `evidence/sources.json` identifies the retained receipts by relative record name and SHA-256. Exported evidence is numeric/fixture data selected for release; it is not the full private qualification archive. Missing private logs are not represented as public artifacts or instructions to execute.

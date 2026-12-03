# Attribution and redistribution

Vega.cpp is a focused engineering delta over [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp) at `9c003a97ab34a69cc49243f9b02014038205ffae`. The original [MIT license](LICENSE), AUTHORS and in-file notices remain intact. The [pinned upstream license](https://raw.githubusercontent.com/ggml-org/llama.cpp/9c003a97ab34a69cc49243f9b02014038205ffae/LICENSE) permits redistribution subject to retaining its copyright and permission notice. New Vega.cpp release scripts/documentation are supplied under the same MIT terms. No ownership of upstream work is claimed.

Project history also draws on [PrismML-Eng/llama.cpp](https://github.com/PrismML-Eng/llama.cpp) and the original V1 community work from [dhavli/llamacpp-vega-gfx900](https://github.com/dhavli/llamacpp-vega-gfx900). Modern FE-R2 uses the pinned ggml-org base with the recorded patches; it is not a wholesale copy of V1. Existing attention math/classification, prefix reuse, host cache and ngram infrastructure are upstream mechanisms. Vega-specific work diagnoses, selects, adapts and validates them for the recorded hardware and workloads.

Source redistribution retains all bundled license files and header notices:

| Component | Terms and location |
|---|---|
| llama.cpp / ggml / gguf-py | MIT: LICENSE, gguf-py/LICENSE and source notices |
| nlohmann/json | MIT: licenses/LICENSE-jsonhpp and vendor/nlohmann |
| cpp-httplib | MIT: vendor/cpp-httplib/LICENSE |
| xxHash | BSD-2-Clause: vendor/hash/xxhash/LICENSE; preserve notice, conditions and disclaimer in source and binary documentation |
| rotate-bits | MIT: vendor/hash/rotate-bits/LICENSE.md |
| SHA-256 implementation | Public domain: vendor/hash/sha256/LICENSE |
| miniaudio | Public-domain / MIT No Attribution alternatives in vendor/miniaudio/miniaudio.h; original embedded third-party notices remain |
| sheredom/subprocess.h | Public-domain dedication and fallback terms in vendor/sheredom/subprocess.h |
| stb image libraries | MIT / public-domain alternatives and embedded notices in vendor/stb |
| Upstream UI source | Included source retains ui/**/LICENSE and vendor licenses; UI build/dependencies are disabled in the release build |

`provenance/licenses.json` inventories retained license-file hashes and component headers. Header licenses are preserved in full in the shipped source, including nested miniaudio notices. Runtime Vulkan, driver, compiler and platform libraries are not redistributed. No prebuilt engine binaries, JavaScript dependency installation or model weights are included. A future binary distributor must supply the applicable full notices for everything actually linked or bundled, including system runtime libraries if redistributed, rather than copying this source-only inventory blindly.

Upstream model-derived vocabulary/tokenizer fixtures are excluded from the archive and all public history. Downloaded models/tokenizers have separate provider licenses and attribution requirements; none is relicensed by this notice. Tokenizer tests needing those fixtures require separately obtained licensed inputs. The focused server component test does not require them. Copyright-holder names/contact details required by upstream notices are deliberately retained; private operator identities and infrastructure are excluded.

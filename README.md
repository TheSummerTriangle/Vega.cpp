# Vega.cpp 1.0.0

Vulkan inference for AMD Vega Frontier Edition (gfx900, 16 GiB HBM2), built on ggml-org/llama.cpp. The first stable public source release is [Vega.cpp 1.0.0](https://github.com/TheSummerTriangle/Vega.cpp/releases/tag/v1.0.0).

The release preserves qualified pooling, activation-scaling fusion, wave64 reduction, optional Q6 row tuning, guarded attention preprocessing and Q8 expert selection. It includes **32 MiB bounded synchronous staging on Frontier Edition** and **one reusable consumed host-state buffer counted against the server cache budget**. Other devices retain upstream staging behavior. Numerical safeguards and default-off selectors remain intact.

- [Build and run](docs/release/BUILD.md)
- [Supported hardware and limitations](docs/release/SUPPORT.md)
- [Measured performance and reproduction](docs/release/PERFORMANCE.md)
- [Release notes and version names](docs/release/RELEASE-NOTES.md)
- [Licenses and attribution](NOTICE.md)
- [Source provenance and recovery](provenance/README.md)

The maintained branch is `release/1.0`; the stable tag is `v1.0.0`. `VEGA_VERSION` identifies Vega.cpp independently of the inherited llama.cpp library version. The CLI prints both. Historical FE-R1, FE-R2 RC1 and V1 labels are explained in the release notes.

The source package includes upstream code, notices and source tests. It contains no model/tokenizer data, private fleet tooling, credentials, production installers or prebuilt binaries. Its examples bind to loopback. Obtain models separately under their own licenses. Original upstream documentation is retained as [README.upstream.md](README.upstream.md).

Code and new release material use the [MIT license](LICENSE); bundled third-party components retain their own notices and terms.

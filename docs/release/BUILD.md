# Build and run

Use Linux x86_64 on the intended inference machine. The retained qualification stack was Ubuntu 26.04.1, GCC 15.2.0, CMake 4.2.3, Ninja, Mesa RADV 26.0.8, shaderc 2026.1 and glslang 16.1.0. Other stacks are unqualified. Source portability is not a binary compatibility guarantee.

Install a C/C++ compiler, CMake >=3.19, Ninja, Vulkan development headers/loader, `glslc` and SPIRV-Headers with its CMake config using your distribution's packages. The backend requires Vulkan >=1.2 at runtime; use a current shader compiler supporting the pinned source's Vulkan 1.3 feature probes. The stack above is the qualified reference. No dependency installer, model download or system changes run automatically. Python 3 is needed for release verification and reproduction scripts, not ordinary inference.

From the extracted source root:

```sh
sha256sum -c MANIFEST.sha256
BUILD_JOBS=2 sh scripts/build-vega.sh /path/to/separate/build
/path/to/separate/build/bin/test-server-component
/path/to/separate/build/bin/llama-server --version
/path/to/separate/build/bin/llama-server --list-devices
```

All required C++ sources are included; the configuration disables UI downloads and CURL. Reuse the whole build/bin directory and its matching shared libraries. Do not mix libraries from older releases. Build outside installed engine directories. Inspect the actual device list: select the Frontier Edition's reported identifier, never assume a Vulkan index. Upstream CPU/backends remain in the tree for fallback/build compatibility; they are not Vega qualification claims.

Archive builds may report upstream Git build `0` / commit `unknown`; the first CLI line, VEGA_VERSION and provenance identify Vega.cpp 1.0.0 and its qualified engine. Builds from the public Git bundle also report the new public Git commit. The inherited library version is separately retained.

For the conservative qualified Q6 profile, replace the model and device placeholders:

```sh
. ./config/q8-512.env.example
build_dir=/path/to/separate/build
model=/path/to/model.gguf
device=VulkanX
export LD_LIBRARY_PATH="$build_dir/bin"
"$build_dir/bin/llama-server" -m "$model" -dev "$device" -ngl 999 \
  -fa on -c 32768 -ctk q8_0 -ctv q8_0 -b 2048 -ub 512 -t 4 -tb 4 \
  -np 1 --fit off --spec-type none --no-context-shift --cache-ram 0 \
  --jinja --host 127.0.0.1 --port 8080
```

`VulkanX` is a placeholder. Keep the current qualified power, clock, cooling and thermal protections. This package does not install those protections or provide a supervised GPU launcher. Stop at HBM >=85 C, hotspot >=95 C, edge >=80 C, unreadable sensors, fan failure/stall or a GPU fault. Suggested operating targets are HBM <75 C, hotspot <85 C and edge <70 C. Stop any other model load before running this example; sustained validation needs a timeout/watchdog and cleanup. Do not expose the example listener to a network without separately arranging authentication and access control.

Capacity includes input and output: require `rendered_prompt + max_new_tokens + 32 <= context`. At context 32768, a 30646-token prompt permits at most 2090 new tokens by that rule. Upstream prefix cache reuse requires faithful, current prompts and tool history. Slots and host cache are not tenant isolation.

F16/512 is a qualified optional profile with higher KV memory use. It is not the default here: sampled firmware power telemetry exceeded the programmed 145 W cap in historical tests, and does not establish physical board input. F16/1024 with `VEGA_FA_MASK=1` and `VEGA_Q8_EXPERT_BM128=1` is a separate, model-specific historical profile for the exact Mellum2.1 Instruct Q6 model in PERFORMANCE.md. Unknown models do not inherit these selectors. General binary defaults keep them off; enabling the example's environment is explicit.

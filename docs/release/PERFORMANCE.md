# Measured performance and reproduction

These are retained qualification measurements, not new release benchmarks. All were single-card Frontier Edition Vulkan runs with stock dynamic clocks, a programmed 145 W cap, existing cooling/protections and no concurrent model loads. Sensor power can exceed the programmed cap; it is not calibrated wall or physical board input. Do not apply these numbers to later operating profiles or different models. No theoretical peak FLOPS, HBM bandwidth, occupancy estimate or projected TPS is presented as measured performance.

## Bounded staging: memory improvement

Experiment 011 used original/candidate/original, Q8_0 KV, context 32768, batch 2048, microbatch 512, four inference/batch threads, FA on, full offload, one slot, no speculation. The model was Mellum2-12B-A2.5B-Instruct-Q6_K.gguf. The retained model file's release-preparation SHA-256 is `b4455dc17c26dbc888f485000e8eb8874450f0e71c12551094d1a73111160493`. This identifies the retained file; it is not a newly repeated model qualification. Each arm ran 16 identical payloads, including a 30646-token retrieval, 8K interlude, exact restore and sustained decode. All outputs/token arrays matched across arms.

| Measurement | Original A | 32 MiB candidate B | Original C |
|---|---:|---:|---:|
| Peak process GTT, MiB | 247.30 | 34.38 | 247.30 |
| Peak process VRAM, MiB | 10695.56 | 10695.56 | 10695.56 |
| Generation tokens/s, mean +/- sample SD, 3 x1024 | 79.66 +/-0.70 | 80.40 +/-0.22 | 80.62 +/-0.20 |

The decode results do not establish a speedup. GTT is sampled process-owned residency, not the configured cache budget or total system RAM. Raw numeric extraction: [staging-performance.json](../../evidence/staging-performance.json). The 64 MiB trial did not establish a useful gain; 32 MiB was retained. The first stopped TIME_WAIT harness attempt and correction remain in private history, not silently counted as a pass.

## Warm consumed-buffer reuse

One matched instrumented F16/512 baseline and one candidate run alternated four long and four short requests, producing four long-state saves and three short-state saves per run. The state format and 483790712-byte long state remained unchanged. Eight before/after request texts and token vectors matched. Source change: `3bab21e74` to `ea0ea5859`.

| Save | Baseline mean ms | Reuse mean ms | Observations per arm |
|---|---:|---:|---:|
| Warm long | 413.357 | 149.949 | 3 |
| Warm short | 137.607 | 51.820 | 2 |

The warm long save reduction is 63.72%; warm short is 62.34%. Cold long saves stayed about 400 ms. One instrumented pair and a small warm sample do not establish general inference TPS or end-to-end speedup. First-touch export faults dropped from 118112 to zero for warm long saves. Allocation itself was below 0.1 ms. [save-comparison.json](../../evidence/save-comparison.json) retains individual samples and component times; [reuse-correctness.json](../../evidence/reuse-correctness.json) retains request comparisons. Temporary profiling instrumentation is absent from maintained source.

For this workload use the model/hash above, F16 KV, microbatch 512 and the BUILD.md environment with both optional attention/expert selectors off. Add `--cache-ram 2048 --cache-idle-slots --verbose` to the isolated server command. The 2 GiB host-cache ceiling is a reproduction setting, not the default recommendation. Retain at least 3 GiB host reserve beyond planned allocations and 1536 MiB VRAM reserve. Use labelled sensors, a supervised timeout/watchdog, safe cleanup and an exclusive card. Do not run this against a production session.

Exact synthetic rendered requests are in [cache-requests.json](../../evidence/cache-requests.json), including chat framing, generation settings and output limits. With the intended model they yielded 30646 long prompt tokens and 8561 short prompt tokens initially; restored requests evaluated five. Reproduce the eight requests only when a separately supervised isolated server is ready:

```sh
python3 scripts/reproduce-cache-switch.py --describe
timeout 300 python3 scripts/reproduce-cache-switch.py \
  --url http://127.0.0.1:8080 --output /path/to/new-results
```

The script checks complete streamed token counts, expected 42 and exact restored long token identity. It records request latency separately from save latency. For uninstrumented save/restore measurements retain the server's `prompt cache save took` and `prompt cache restore took` trace lines. Recompute warm means after excluding the cold save in each direction. The historical instrumented component timings can be recalculated from the included numeric samples, but a trace-only rerun is not a fresh instrumented copy/fence measurement. Use separate baseline/release builds with identical requests and settings; never sum these savings with another experiment's percentages.

## Inherited FE-R2 runtime comparison

Earlier frozen RC1 compared the exact Mellum2.1-12B-A2.5B-Instruct-Q6_K.gguf, SHA-256 `6bbaf390b6891acaa36a94accfb0dc5881e4560cdd3a0cdc4ab1de07ffd636ee`, 10879833184 bytes. Fixed 128-token outputs, identical 8192/32768-token populated inputs, batch 2048, four threads, FA on, one slot, cache-ram 0, no speculation:

| Engine and profile | 8192+128 wall seconds | 32768+128 wall seconds |
|---|---:|---:|
| FE-R1 Q8/512 | 12.355 +/-0.024 (n=4) | 62.770 +/-0.053 (n=4) |
| FE-R2 F16/1024, attention + expert enabled | 10.151 +/-0.028 (n=2) | 46.782 +/-0.029 (n=2) |

This is a complete runtime comparison, including KV precision and microbatch differences, not an isolated source optimization claim. At 32K its wall reduction is 25.47%. Separate source-only matched F16/1024 checks supported the narrow expert selector by about 1.3%, not that whole gain. Historical aggregates, individual wall observations and deduplicated exact synthetic token inputs/expected outputs are in [rc1-request-controls.json](../../evidence/rc1-request-controls.json), [fixed128-observations.json](../../evidence/fixed128-observations.json) and [fixed128-inputs.json](../../evidence/fixed128-inputs.json). Private fleet logs are excluded.

Use context 33024 for both arms to reserve room for 32768 input +128 output. FE-R1 uses Q8/512; FE-R2 uses F16/1024 with the two optional selectors enabled, and the exact Mellum2.1 model above. Keep every other BUILD.md setting fixed, cache-ram 0, no context shifting. Run two fresh requests at each size on each isolated build, bracket the candidate with FE-R1 before/after, and retain actual binary/library/model hashes, driver/toolchain, power/cooling and timing logs. The four FE-R1 observations in the table pool two opening and two closing controls. The script does not launch or configure a server:

```sh
timeout 300 python3 scripts/reproduce-fixed128.py --url http://127.0.0.1:8080 \
  --populated 8192 --output /path/to/new-8k-results
timeout 300 python3 scripts/reproduce-fixed128.py --url http://127.0.0.1:8080 \
  --populated 32768 --output /path/to/new-32k-results
```

The script refuses a token/count mismatch; different rebuilt outputs require investigation before a performance comparison. Raw request wall time includes transport/streaming overhead, so retain native server timings separately and do not promise identical milliseconds across runs. These reproduction scripts were checked offline during preparation; they were not used to repeat GPU qualification.

Across inherited integrated numerical checks, 80 selected CPU-reference observations and 28 same-schedule finite upstream comparisons passed; the maintained reuse change passed 58 component tests/275 assertions including 18 new reuse/budget assertions. Later qualification retained known 12/14 scored outcomes. CPU-reference agreement verifies the tested schedules and shapes; it does not certify model-generated programs, arbitrary contexts or every upstream model.

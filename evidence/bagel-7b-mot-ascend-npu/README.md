# Evidence for `recipes/Bagel/BAGEL-7B-MoT-NPU.md` (PR #12031)

Measured on 2026-12-21 on 1x Ascend 910B3 64 GB, CANN 9.2.1, torch 2.10.0+cpu / torch_npu 2.10.0.post7,
vLLM 0.30.0 / vLLM-Ascend 0.30.0 / vLLM-Omni v0.30.0 (`opt-v030`, commit `a8576cc`), single-stage topology, BF16.
`peak_memory_mb` is `OmniRequestOutput.peak_memory_mb` = `max_memory_reserved() / 1024**2` (allocator-reserved MiB), not total device HBM usage.
Each command uses the exact recipe flags (prompt, size, steps, `--seed 42`, `--extra-body`).

| Recipe claim | Evidence files | Observed |
| --- | --- | --- |
| T2I 512x512 / 4 steps / SDPA / 1.22 s / 30.1 GB | `t2i_512_4_sdpa.png`, `t2i_512_4_sdpa.log` | Total generation time 1.2227 s; peak_memory_mb 30096 |
| T2I 1024x1024 / 10 steps / SDPA / 10.90 s / 32.4 GB | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_sdpa_a.log` | Total generation time 10.8980 s; peak_memory_mb 32390 |
| T2I 1024x1024 / 10 steps / FLASH_ATTN / 10.65 s / 32.4 GB | `t2i_1024_10_flash_attn.png`, `t2i_1024_10_flash_attn.log` | Total generation time 10.6462 s; peak_memory_mb 32390 |
| T2I 1024x1024 / 50 steps / SDPA / 54.88 s / 32.4 GB | `t2i_1024_50_sdpa.png`, `t2i_1024_50_sdpa.log` | Total generation time 54.8801 s; peak_memory_mb 32390 |
| I2I 512x512 / 10 steps / SDPA / 7.13 s | `i2i_512_10_sdpa.png`, `i2i_512_10_sdpa.log` | Total generation time 7.1302 s; peak memory not captured in this run; conditioning image `t2i_1024_50_sdpa.png` sha256 `24210eb34f4eb5f064f1a7f39f830af30ed4452ac8e1509120f9f0e4958130a0` |
| Same `--seed 42` is reproducible | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_sdpa_b.png`, `verification.txt` | sha256 identical (`c74318a5...`) |
| TORCH_SDPA vs FLASH_ATTN agree | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_flash_attn.png`, `verification.txt` | Byte-identical (MAE 0.0000/255, corr 1.000000) |

`verify_evidence.py` reproduces the hashes and image comparison from the PNGs in this directory.

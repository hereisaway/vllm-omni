# Evidence for `recipes/Bagel/BAGEL-7B-MoT-NPU.md` (PR #12031)

Measured on 2026-12-21 on 1x Ascend 910B3 64 GB, CANN 9.2.1, torch 2.10.0+cpu / torch_npu 2.10.0.post7,
vLLM 0.30.0 / vLLM-Ascend 0.30.0 / vLLM-Omni v0.30.0 (`opt-v030`), single-stage topology, BF16.
Each command uses the exact recipe flags (prompt, size, steps, `--seed 42`, `--extra-body`).

| Recipe claim | Evidence files | Observed |
| --- | --- | --- |
| T2I 512x512 / 4 steps / SDPA / 1.22 s / 30.1 GB | `t2i_512_4_sdpa.png`, `t2i_512_4_sdpa.log` | Total generation time 1.2227 s; peak_memory_mb 30096 |
| T2I 1024x1024 / 10 steps / SDPA / 10.90 s / 32.4 GB | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_sdpa_a.log` | Total generation time 10.8980 s; peak_memory_mb 32390 |
| T2I 1024x1024 / 10 steps / FLASH_ATTN / 10.65 s / 32.4 GB | `t2i_1024_10_flash_attn.png`, `t2i_1024_10_flash_attn.log` | Total generation time 10.6462 s; peak_memory_mb 32390 |
| T2I 1024x1024 / 50 steps / SDPA / 54.88 s / 32.4 GB | `t2i_1024_50_sdpa.png`, `t2i_1024_50_sdpa.log` | Total generation time 54.8801 s; peak_memory_mb 32390 |
| I2I 512x512 / 10 steps / SDPA / 7.13 s | `i2i_512_10_sdpa.png`, `i2i_512_10_sdpa.log` | Total generation time 7.1302 s; peak HBM not captured in this run |
| Same `--seed 42` is reproducible | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_sdpa_b.png`, `verification.txt` | sha256 identical (`c74318a5...`) |
| TORCH_SDPA vs FLASH_ATTN agree | `t2i_1024_10_sdpa_a.png`, `t2i_1024_10_flash_attn.png`, `verification.txt` | Byte-identical (MAE 0.0000/255, corr 1.000000) |

`verify_evidence.py` reproduces the hashes and image comparison from the PNGs in this directory.

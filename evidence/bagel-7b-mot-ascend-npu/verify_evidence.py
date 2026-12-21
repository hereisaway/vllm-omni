from PIL import Image
import hashlib, numpy as np
from pathlib import Path
root = Path(__file__).resolve().parent

def sha(p):
    return hashlib.sha256((root / p).read_bytes()).hexdigest()

def compare(a, b):
    x = np.asarray(Image.open(root / a).convert("RGB")).astype(np.float32)
    y = np.asarray(Image.open(root / b).convert("RGB")).astype(np.float32)
    assert x.shape == y.shape, (a, b, x.shape, y.shape)
    mae = float(np.abs(x - y).mean())
    cx = x.ravel() - x.mean(); cy = y.ravel() - y.mean()
    corr = float((cx * cy).sum() / (np.sqrt((cx * cx).sum()) * np.sqrt((cy * cy).sum()) + 1e-12))
    return mae, corr

for p in ["t2i_512_4_sdpa.png", "t2i_1024_10_sdpa_a.png", "t2i_1024_10_sdpa_b.png", "t2i_1024_10_flash_attn.png", "t2i_1024_50_sdpa.png", "i2i_512_10_sdpa.png"]:
    print(f"sha256 {p}: {sha(p)}")
print("determinism sdpa_a == sdpa_b:", sha("t2i_1024_10_sdpa_a.png") == sha("t2i_1024_10_sdpa_b.png"))
mae, corr = compare("t2i_1024_10_sdpa_a.png", "t2i_1024_10_flash_attn.png")
print(f"SDPA vs FLASH_ATTN (1024x1024, 10 steps, seed 42): MAE={mae:.4f}/255 corr={corr:.6f}")

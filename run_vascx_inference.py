"""
VascX inference runner — runs on the server (chaksu2 conda env).
Outputs: av_overlay.png  (RGBA, 512x512, arteries=red, veins=blue)
         vessels_mask.png (grayscale, 512x512)

Usage (on server):
  conda run -n chaksu2 python run_vascx_inference.py \
      --input hitl_fundus.png --outdir /tmp/vascx_out
"""

import argparse
import sys
import os
import numpy as np
from pathlib import Path
from PIL import Image

# ── args ─────────────────────────────────────────────────────────────────────
parser = argparse.ArgumentParser()
parser.add_argument("--input",  required=True, help="Path to input fundus PNG (512x512 RGB)")
parser.add_argument("--outdir", required=True, help="Directory for output files")
args = parser.parse_args()

input_path = Path(args.input)
outdir = Path(args.outdir)
outdir.mkdir(parents=True, exist_ok=True)

# ── add chaksu-backend to sys.path ───────────────────────────────────────────
BACKEND = Path("/home/chaksuai/chaksu-2.0")
sys.path.insert(0, str(BACKEND))
os.chdir(str(BACKEND))          # important — relative imports in app/ use cwd

# ── load image ───────────────────────────────────────────────────────────────
img = np.array(Image.open(str(input_path)).convert("RGB"))
print(f"[vascx] Input shape: {img.shape}")

# ── run VascX ────────────────────────────────────────────────────────────────
from app.inference.models.vascx import VascXModel

model = VascXModel()
model.load(weights_path="", device="cuda:1")   # server assigns cuda:1 to VascX
print("[vascx] Model loaded, running inference...")

result = model.predict(img)
masks = result.get("masks", {})

print(f"[vascx] Masks computed: {list(masks.keys())}")
if "od_center" in result:
    print(f"[vascx] OD center: {result['od_center']}")
if "fovea_center" in result:
    print(f"[vascx] Fovea: {result['fovea_center']}")

# ── save raw masks ────────────────────────────────────────────────────────────
if "vessels" in masks:
    Image.fromarray(masks["vessels"] * 255).save(str(outdir / "vessels_mask.png"))
    print("[vascx] Saved vessels_mask.png")

if "av" in masks:
    Image.fromarray(masks["av"]).save(str(outdir / "av_raw.png"))
    print("[vascx] Saved av_raw.png")

# ── build RGBA AV overlay ─────────────────────────────────────────────────────
# AV mask values:  0=background  1=artery  2=vein  3=uncertain/crossing
if "av" in masks:
    av = masks["av"]                      # (H, W) uint8
    h, w = av.shape
    rgba = np.zeros((h, w, 4), dtype=np.uint8)

    # Arteries → vivid red  #EF4444  with alpha 200
    art = av == 1
    rgba[art] = [239, 68, 68, 200]

    # Veins → vivid blue  #3B82F6  with alpha 200
    vein = av == 2
    rgba[vein] = [59, 130, 246, 200]

    # Uncertain/crossings → yellow  #FBBF24  with alpha 160
    unc = av == 3
    rgba[unc] = [251, 191, 36, 160]

    Image.fromarray(rgba, "RGBA").save(str(outdir / "av_overlay.png"))
    print(f"[vascx] Saved av_overlay.png  arteries={art.sum():,}px  veins={vein.sum():,}px  uncertain={unc.sum():,}px")
else:
    print("[vascx] WARNING: no AV mask produced — saving blank overlay")
    blank = np.zeros((img.shape[0], img.shape[1], 4), dtype=np.uint8)
    Image.fromarray(blank, "RGBA").save(str(outdir / "av_overlay.png"))

# ── save landmarks JSON ───────────────────────────────────────────────────────
import json
landmarks = {
    k: result[k] for k in ("od_center", "od_radius", "fovea_center") if k in result
}
with open(str(outdir / "landmarks.json"), "w") as f:
    json.dump(landmarks, f, indent=2)
print(f"[vascx] Landmarks saved: {landmarks}")
print("[vascx] Done.")

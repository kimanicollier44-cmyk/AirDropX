#!/usr/bin/env python3
"""AirDropX cover: deterministic 2736x912 PNG.

Split-globe theme: NATIONAL (left, amber) | INTERNATIONAL (right,
green), gold coin rain, verdict chips, layer band naming every
merged system. Regenerate any time: python3 make_cover.py
"""
import hashlib

from PIL import Image, ImageDraw, ImageFont

W, H = 2736, 912
img = Image.new("RGB", (W, H), (6, 10, 22))
d = ImageDraw.Draw(img, "RGBA")
for x in range(0, W, 8):
    t = x / W
    d.line([(x, 0), (x, H)], fill=(6 + int(16 * t), 10 + int(30 * t), 22 + int(46 * t)))
for i in range(90):  # deterministic coin rain
    h = hashlib.sha256(f"coin-{i}".encode()).digest()
    cx, cy, r = h[0] * 10 % W, h[1] * 3 % H, 6 + h[2] % 14
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 196, 64, 110), width=3)
    d.text((cx - r // 2, cy - r // 2), "$", fill=(255, 196, 64, 140))
d.line([(W // 2, 50), (W // 2, H - 50)], fill=(120, 200, 255), width=5)
try:
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 150)
    mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 58)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 42)
except Exception:
    big = mid = small = ImageFont.load_default()
d.text((90, 70), "AIRDROPX", font=big, fill=(255, 255, 255))
d.text((90, 245), "Airdrop Tracker - Earner - Contest Entry Bot", font=mid, fill=(120, 200, 255))
d.text((90, 400), "NATIONAL", font=mid, fill=(255, 190, 90))
d.text((W // 2 + 70, 400), "INTERNATIONAL", font=mid, fill=(140, 255, 190))
d.text((90, 510), "24 programmes - all wallets merged - qualifications checked - entries sealed", font=small, fill=(225, 233, 246))
d.text((90, 585), "SIx core - Gemini Pro DECIDER - Muse advisor - sandbox-api - HoneypotX - Google Flow", font=small, fill=(225, 233, 246))
for i, (label, col) in enumerate([("QUALIFIED", (46, 160, 90)), ("PROCEED", (38, 120, 200)), ("HOLD ON SCAMS", (190, 60, 60))]):
    x = 90 + i * 560
    d.rounded_rectangle([x, 700, x + 500, 790], radius=26, fill=col)
    d.text((x + 34, 722), label, font=small, fill=(255, 255, 255))
d.text((90, 822), "No seed phrases. No fake submissions. sha256 hash-chained ledger.", font=small, fill=(170, 185, 205))
img.save("assets/cover.png")
print("assets/cover.png", img.size)

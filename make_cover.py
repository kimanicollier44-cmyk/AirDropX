#!/usr/bin/env python3
"""Deterministic cover: 2736x912, dark globe-split theme."""
from PIL import Image, ImageDraw, ImageFont

W, H = 2736, 912
img = Image.new("RGB", (W, H), (8, 12, 24))
d = ImageDraw.Draw(img)
for x in range(0, W, 8):
    t = x / W
    d.line([(x, 0), (x, H)], fill=(8 + int(20 * t), 12 + int(26 * t), 24 + int(40 * t)))
d.line([(W // 2, 60), (W // 2, H - 60)], fill=(120, 200, 255), width=4)
try:
    big = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 118)
    mid = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 54)
    small = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 40)
except Exception:
    big = mid = small = ImageFont.load_default()
d.text((90, 90), "AIRDROPX", font=big, fill=(255, 255, 255))
d.text((90, 240), "EARNER + CONTEST ENTRY BOT", font=big, fill=(120, 200, 255))
d.text((90, 420), "NATIONAL", font=mid, fill=(255, 190, 90))
d.text((W // 2 + 70, 420), "INTERNATIONAL", font=mid, fill=(140, 255, 190))
d.text((90, 540), "24 programmes tracked  -  all wallets merged  -  qualifications checked", font=small, fill=(220, 230, 245))
d.text((90, 610), "SIx core  -  Gemini Pro Extended Thinking DECIDER  -  sandbox-api  -  HoneypotX  -  Google Flow", font=small, fill=(220, 230, 245))
d.text((90, 760), "Packets sealed in a sha256 hash-chained ledger. No seed phrases. No fake submissions.", font=small, fill=(170, 185, 205))
img.save("assets/cover.png")
print("assets/cover.png", img.size)

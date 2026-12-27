"""Kurulum ekranındaki logoları aynı boyutta Tüy başlığıyla değiştirir."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

root, logo_path = Path(sys.argv[1]), sys.argv[2]
logo = Image.open(logo_path).convert("RGBA")
for path in root.rglob("*.png"):
    w, h = Image.open(path).size
    banner = Image.new("RGBA", (w, h), (23, 28, 38, 255))
    side = max(1, int(h * 0.85))
    banner.alpha_composite(logo.resize((side, side), Image.LANCZOS), (10, (h - side) // 2))
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", max(10, int(h * 0.4)))
    ImageDraw.Draw(banner).text((side + 24, h // 2), "Tüy Linux Kurulumu", font=font, fill="white", anchor="lm")
    banner.convert("RGB").save(path)
    print("Logo değişti:", path.relative_to(root), f"{w}x{h}")

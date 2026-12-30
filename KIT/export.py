"""python export.py poster.png caption.txt OUTPUT_FOLDER  -> the files the uploader needs"""
import os, sys, shutil
from PIL import Image, ImageFilter, ImageEnhance
src, cap, out = sys.argv[1:4]
p = Image.open(src).convert("RGB")
assert p.size == (1080, 1440), f"poster must be 1080x1440, got {p.size}"
text = open(cap, encoding="utf-8").read().strip()
assert 0 < len(text) <= 1000 and "@" not in text and "t.me" not in text, "check the caption"
os.makedirs(out, exist_ok=True)
def on(size):
    s = max(size[0] / 1080, size[1] / 1440) * 1.15
    b = p.resize((round(1080 * s), round(1440 * s))); x, y = (b.width - size[0]) // 2, (b.height - size[1]) // 2
    b = ImageEnhance.Brightness(b.crop((x, y, x + size[0], y + size[1])).filter(ImageFilter.GaussianBlur(60))).enhance(.55)
    b.paste(p, ((size[0] - 1080) // 2, (size[1] - 1440) // 2)); return b
p.save(f"{out}/poster.jpg", quality=93, subsampling=0)
on((1152, 1440)).save(f"{out}/poster45.jpg", quality=93, subsampling=0)
on((1080, 1920)).save(f"{out}/story.jpg", quality=92, subsampling=0)
open(f"{out}/caption.txt", "w", encoding="utf-8").write(text)
open(f"{out}/done.txt", "w").write("ready")
print("exported", out)

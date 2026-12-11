"""Embed images/arnold.png, images/pote.png and images/disguise_<role>.png into Arnold_Schnerr_Sheet.html.
Roles: merchant guard noble priest dock servant (a role without a picture uses the built-in drawing).
Missing files keep whatever is embedded now.
Run: python embed_images.py"""
import base64, glob, io, os, re
from PIL import Image

d = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(d, "Arnold_Schnerr_Sheet.html")
h = open(f, encoding="utf-8").read()
m = re.search(r"const IMG\s*=\s*\{.*?\};", h, re.S)  # tolerant of prettier formatting
assert m, "const IMG block not found"
img = dict(re.findall(r"(\w+):\s*['\"](data:image/[a-z]+;base64,[^'\"]+)['\"]", m.group(0)))

files = {"arnold": "arnold.png", "pote": "pote.png"}
for p in glob.glob(os.path.join(d, "images", "disguise_*.png")):
    files["dz_" + os.path.basename(p)[9:-4]] = os.path.basename(p)
for k, fn in files.items():
    p = os.path.join(d, "images", fn)
    if not os.path.exists(p):
        continue
    im = Image.open(p).convert("RGB")
    im.thumbnail((928, 1152))
    b = io.BytesIO()
    im.save(b, "WEBP", quality=80)
    img[k] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
    print("embedded", k, im.size, len(b.getvalue()) // 1024, "KB")

new = "const IMG={" + ",".join(f"{k}:'{v}'" for k, v in img.items()) + "};"
h = h[: m.start()] + new + h[m.end():]
open(f, "w", encoding="utf-8").write(h)

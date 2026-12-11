"""Inject cool-pack.html into Arnold_Schnerr_Sheet.html (idempotent). Run: python build_cool.py"""
import os, re
d = os.path.dirname(os.path.abspath(__file__))
f = os.path.join(d, "Arnold_Schnerr_Sheet.html")
html = open(f, encoding="utf-8").read()
pack = open(os.path.join(d, "cool-pack.html"), encoding="utf-8").read()
html = re.sub(r"<!-- COOL PACK v1.*?</script>\s*", "", html, flags=re.S)
assert html.count("</body>") == 1
html = html.replace("</body>", pack + "\n</body>")
open(f, "w", encoding="utf-8").write(html)
print("ok", len(html))

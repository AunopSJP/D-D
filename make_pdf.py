from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor, white
from reportlab.platypus import Paragraph, Table, TableStyle
from reportlab.lib.styles import ParagraphStyle

pdfmetrics.registerFont(TTFont("T", "C:/Windows/Fonts/tahoma.ttf"))
pdfmetrics.registerFont(TTFont("TB", "C:/Windows/Fonts/tahomabd.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("T",normal="T",bold="TB",italic="T",boldItalic="TB")
W, H = A4
GREEN = HexColor("#2f5d3a"); GOLD = HexColor("#c9962b"); BROWN = HexColor("#5a3d22")
BLUE = HexColor("#3b7ea1"); ORANGE = HexColor("#d9772b"); PAPER = HexColor("#f6efdc")

c = canvas.Canvas("C:/aunopsjp/dev/D&D/Arnold_Schnerr_Character_Sheet.pdf", pagesize=A4)
c.setTitle("Arnold Schnerr - Half-Elf Lore Bard (D&D 5e 2014)")

def st(size=9.5, bold=False, color=BROWN, lead=None):
    return ParagraphStyle("x", fontName="TB" if bold else "T", fontSize=size,
                          leading=lead or size * 1.45, textColor=color)

def para(text, x, y_top, w, style):
    p = Paragraph(text, style)
    _, h = p.wrap(w, 1000)
    p.drawOn(c, x, y_top - h)
    return y_top - h

def bg():
    c.setFillColor(PAPER); c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(GREEN); c.rect(0, H - 62, W, 62, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(0, H - 66, W, 4, fill=1, stroke=0)

def header(t, sub):
    c.setFillColor(white); c.setFont("TB", 22); c.drawString(30, H - 36, t)
    c.setFillColor(HexColor("#f0d48a")); c.setFont("T", 10); c.drawString(30, H - 54, sub)

def box(x, y, w, h, title=None):
    c.setFillColor(white); c.setStrokeColor(GOLD); c.setLineWidth(1.2)
    c.roundRect(x, y, w, h, 6, fill=1, stroke=1)
    if title:
        c.setFillColor(GREEN); c.roundRect(x, y + h - 17, w, 17, 6, fill=1, stroke=0)
        c.rect(x, y + h - 17, w, 8, fill=1, stroke=0)
        c.setFillColor(white); c.setFont("TB", 9); c.drawString(x + 8, y + h - 12.5, title)

# ---------- portrait (drawn from code) ----------
def portrait(x, y, s=1.0):
    c.saveState(); c.translate(x, y); c.scale(s, s)
    # sky
    c.setFillColor(HexColor("#8fc4de")); c.roundRect(0, 0, 200, 240, 8, fill=1, stroke=0)
    c.setFillColor(HexColor("#f4c26b")); c.circle(160, 205, 20, fill=1, stroke=0)
    c.setFillColor(HexColor("#ffffff"));
    for cx, cy in [(40, 205), (60, 212), (80, 205)]: c.circle(cx, cy, 11, fill=1, stroke=0)
    c.setFillColor(HexColor("#6e9b58")); c.rect(0, 0, 200, 40, fill=1, stroke=0)
    # cloak
    c.setFillColor(GREEN)
    p = c.beginPath(); p.moveTo(45, 40); p.lineTo(70, 130); p.lineTo(130, 130); p.lineTo(155, 40); p.close()
    c.drawPath(p, fill=1, stroke=0)
    # tunic (gold/brown)
    c.setFillColor(HexColor("#b9792f")); c.roundRect(68, 42, 64, 92, 14, fill=1, stroke=0)
    c.setFillColor(GOLD); c.rect(68, 80, 64, 7, fill=1, stroke=0)
    # neck/head
    c.setFillColor(HexColor("#e2b48f")); c.rect(92, 128, 16, 14, fill=1, stroke=0)
    c.circle(100, 160, 26, fill=1, stroke=0)
    # ear (subtle pointed)
    p = c.beginPath(); p.moveTo(74, 160); p.lineTo(64, 172); p.lineTo(76, 168); p.close(); c.drawPath(p, fill=1, stroke=0)
    # hair
    c.setFillColor(HexColor("#6b4524"))
    p = c.beginPath(); p.moveTo(73, 165); p.curveTo(70, 200, 130, 205, 127, 165); p.curveTo(118, 182, 82, 182, 73, 165); p.close()
    c.drawPath(p, fill=1, stroke=0)
    # short beard
    p = c.beginPath(); p.moveTo(78, 150); p.curveTo(82, 125, 118, 125, 122, 150); p.curveTo(112, 142, 88, 142, 78, 150); p.close()
    c.drawPath(p, fill=1, stroke=0)
    # eyes + smirk
    c.setFillColor(HexColor("#2f6b3a")); c.circle(90, 162, 3, fill=1, stroke=0); c.circle(110, 162, 3, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#7a3b2b")); c.setLineWidth(1.5); c.arc(92, 146, 108, 154, 200, 140)
    # lute
    c.setFillColor(HexColor("#a5642a")); c.ellipse(112, 52, 160, 100, fill=1, stroke=0)
    c.setFillColor(HexColor("#3a2412")); c.circle(136, 76, 7, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#3a2412")); c.setLineWidth(5); c.line(150, 92, 184, 128)
    # dog (companion)
    c.setFillColor(HexColor("#a67b4b")); c.ellipse(8, 14, 46, 40, fill=1, stroke=0)
    c.circle(14, 40, 9, fill=1, stroke=0)
    c.setFillColor(HexColor("#6b4524")); c.ellipse(8, 40, 14, 52, fill=1, stroke=0)
    c.setFillColor(HexColor("#222")); c.circle(12, 42, 1.5, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#a67b4b")); c.setLineWidth(3); c.line(14, 20, 14, 8); c.line(40, 20, 40, 8)
    c.restoreState()


def dog(x, y, s=1.0):
    c.saveState(); c.translate(x, y); c.scale(s, s)
    c.setFillColor(HexColor("#9ad0a0")); c.roundRect(0, 0, 110, 130, 8, fill=1, stroke=0)
    c.setFillColor(HexColor("#6e9b58")); c.rect(0, 0, 110, 28, fill=1, stroke=0)
    m = HexColor("#c8903c"); l = HexColor("#ecc98a")
    c.setFillColor(m); c.ellipse(22, 14, 88, 58, fill=1, stroke=0)
    c.setFillColor(l); c.ellipse(34, 18, 76, 52, fill=1, stroke=0)
    c.setFillColor(m); c.roundRect(32, 6, 9, 20, 4, fill=1, stroke=0); c.roundRect(68, 6, 9, 20, 4, fill=1, stroke=0)
    c.ellipse(78, 38, 104, 70, fill=1, stroke=0)
    c.ellipse(24, 62, 38, 100, fill=1, stroke=0); c.ellipse(72, 62, 86, 100, fill=1, stroke=0)
    c.circle(55, 76, 25, fill=1, stroke=0)
    c.setFillColor(l); c.ellipse(41, 62, 69, 82, fill=1, stroke=0)
    c.setFillColor(HexColor("#2b1b10")); c.circle(46, 82, 3, fill=1, stroke=0); c.circle(64, 82, 3, fill=1, stroke=0); c.ellipse(50, 70, 60, 77, fill=1, stroke=0)
    c.setFillColor(HexColor("#e85d75")); c.ellipse(52, 56, 58, 66, fill=1, stroke=0)
    c.setStrokeColor(HexColor("#2f8f5f")); c.setLineWidth(4); c.arc(34, 52, 76, 68, 200, 140)
    c.restoreState()

import os
def img_or(fn, x, y, w, h, fallback):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "images", fn)
    if os.path.exists(f):
        c.saveState(); p = c.beginPath(); p.roundRect(x, y, w, h, 8); c.clipPath(p, stroke=0, fill=0)
        from reportlab.lib.utils import ImageReader
        import io
        from PIL import Image
        im = Image.open(f).convert("RGB"); im.thumbnail((int(w * 3.4), int(h * 3.4))); buf = io.BytesIO(); im.save(buf, "JPEG", quality=85); buf.seek(0)
        iw, ih = im.size; k = max(w/iw, h/ih)
        c.drawImage(ImageReader(buf), x+(w-iw*k)/2, y+(h-ih*k)/2, iw*k, ih*k); c.restoreState()
    else:
        fallback()
import json, glob, re, sys
from xml.sax.saxutils import escape as xe
DIR = os.path.dirname(os.path.abspath(__file__))
AB = {"STR": 8, "DEX": 15, "CON": 14, "INT": 10, "WIS": 12, "CHA": 17}

def find_save():
    """1) path given on the command line  2) next to this script  3) newest Export in Downloads"""
    if len(sys.argv) > 1:
        return sys.argv[1]
    here = os.path.join(DIR, "arnold-schnerr-save.json")
    if os.path.exists(here):
        return here
    dl = glob.glob(os.path.join(os.path.expanduser("~"), "Downloads", "arnold-schnerr-save*.json"))
    return max(dl, key=os.path.getmtime) if dl else None

SAVE = find_save(); SV = {}; CUSTOM = False
if SAVE:
    try:
        SV = json.load(open(SAVE, encoding="utf-8")); AB.update(SV["abil"]); CUSTOM = True
        print("using save:", SAVE)
    except Exception as ex:
        print("save file ignored:", ex); SV = {}
else:
    print("no save file: using the example stats (Export from the web sheet to use yours)")
M = {k: (v - 10) // 2 for k, v in AB.items()}
sg = lambda n: ("+" if n >= 0 else "-") + str(abs(n))
LV = int(SV.get("lv", 1))
PB = 2 + (LV - 1) // 4
PROF = SV.get("prof") or {"Persuasion": 1, "Deception": 1, "Insight": 1, "Stealth": 1, "Perception": 1, "Animal Handling": 1, "Survival": 1}
KNOWN = SV.get("known") or ["vm", "mi", "hw", "sl", "ds", "dw"]

# tables read from the web sheet so both stay in step
_html = open(os.path.join(DIR, "Arnold_Schnerr_Sheet.html"), encoding="utf-8").read()
SPN = {}
for line in re.search(r"const SP =\s*`(.*?)`", _html, re.S).group(1).split("\n"):
    a = line.split("|"); SPN[a[0]] = (a[1], int(a[2]))
_dz = _html[_html.index("const DZ = {"):]
DZ = re.findall(r'(\w+): \{\s*n:\s*"(.*?)",\s*look:\s*"(.*?)",\s*use:\s*"(.*?)",\s*play:\s*"(.*?)",\s*risk:\s*"(.*?)",?\s*\}', _dz[:8000], re.S)
SKA = {"Acrobatics": ("DEX", "ทรงตัว"), "Animal Handling": ("WIS", "คุมสัตว์"), "Arcana": ("INT", "ความรู้เวท"), "Athletics": ("STR", "ปีน/ว่าย"),
       "Deception": ("CHA", "หลอกลวง"), "History": ("INT", "ประวัติศาสตร์"), "Insight": ("WIS", "อ่านใจ"), "Intimidation": ("CHA", "ข่มขู่"),
       "Investigation": ("INT", "สืบสวน"), "Medicine": ("WIS", "แพทย์"), "Nature": ("INT", "ธรรมชาติ"), "Perception": ("WIS", "สังเกต"),
       "Performance": ("CHA", "แสดง"), "Persuasion": ("CHA", "โน้มน้าว"), "Religion": ("INT", "ศาสนา"), "Sleight of Hand": ("DEX", "มือไว"),
       "Stealth": ("DEX", "ซ่อน"), "Survival": ("WIS", "เอาชีวิตรอด")}
def skill(k):
    p = PROF.get(k, 0); b = M[SKA[k][0]]
    return b + (PB * p if p else (PB // 2 if LV >= 2 else 0))
SLOTS = {1: [2], 2: [3], 3: [4, 2], 4: [4, 3], 5: [4, 3, 2], 6: [4, 3, 3], 7: [4, 3, 3, 1], 8: [4, 3, 3, 2], 9: [4, 3, 3, 3, 1], 10: [4, 3, 3, 3, 2],
         11: [4, 3, 3, 3, 2, 1], 12: [4, 3, 3, 3, 2, 1], 13: [4, 3, 3, 3, 2, 1, 1], 14: [4, 3, 3, 3, 2, 1, 1], 15: [4, 3, 3, 3, 2, 1, 1, 1],
         16: [4, 3, 3, 3, 2, 1, 1, 1], 17: [4, 3, 3, 3, 2, 1, 1, 1, 1], 18: [4, 3, 3, 3, 3, 1, 1, 1, 1], 19: [4, 3, 3, 3, 3, 2, 1, 1, 1], 20: [4, 3, 3, 3, 3, 2, 2, 1, 1]}
def hp_max():
    if SV.get("hpOver") not in (None, ""):
        return int(SV["hpOver"])
    r = SV.get("hpRolls") or {}
    return 8 + M["CON"] + sum(max(1, int(r.get(str(l), 5)) + M["CON"]) for l in range(2, LV + 1))
ARM = {"none": ("ไม่ใส่เกราะ", 10), "padded": ("Padded", 11), "leather": ("Leather", 11), "studded": ("Studded Leather", 12)}
ARMOR = ARM.get(SV.get("armor", "leather"), ARM["leather"])
BI = 12 if LV >= 15 else 10 if LV >= 10 else 8 if LV >= 5 else 6
def plan_asi(cur, wants):
    """wants: list of (ability, points); points beyond 20 spill to the next ability in wants. returns text"""
    out = []; left = 0
    for i, (k, n) in enumerate(wants):
        n += left; left = 0; a = cur[k]; b = min(20, a + n); left = n - (b - a); cur[k] = b
        if n or b != a: out.append((k, a, b))
    return " ".join(f"{k} {a}→{b}" if b != a else f"{k} {a} (ครบ 20 แล้ว)" for k, a, b in out)
_c = dict(AB)
ALT4 = plan_asi(dict(_c), [("CHA", 1), ("DEX", 1)])
A8 = plan_asi(_c, [("CHA", 2), ("DEX", 0)])
A12 = plan_asi(_c, [("CHA", 1), ("DEX", 1)])
A16 = plan_asi(_c, [("CON", 2), ("DEX", 2)])
A19 = plan_asi(_c, [("DEX", 2), ("CON", 2)])
# =============== PAGE 1: SHEET ===============
bg(); header("ARNOLD SCHNERR  (อาร์โนลด์ ชเนอร์)", f"Half-Elf  ·  Lore Bard เลเวล {LV}  ·  Folk Hero  ·  Chaotic Good  ·  D&D 5e (2014)")

box(30, H - 340, 200, 262, "ภาพตัวละคร")
img_or("arnold.png", 32, H - 338, 192, 230, lambda: portrait(32, H - 338, 0.96))

# stats
box(240, H - 200, 325, 122, "ค่าสถานะ (" + ("จากไฟล์เซฟของชีทเว็บ" if CUSTOM else "ตัวอย่าง Standard Array + โบนัสเผ่า") + ")")
stats = [(k, str(AB[k]), sg(M[k])) for k in ["STR", "DEX", "CON", "INT", "WIS", "CHA"]]
for i, (n, v, m) in enumerate(stats):
    x = 250 + i * 52
    c.setStrokeColor(GOLD); c.setFillColor(HexColor("#fbf6e6")); c.roundRect(x, H - 188, 46, 70, 6, fill=1, stroke=1)
    c.setFillColor(GREEN); c.setFont("TB", 9); c.drawCentredString(x + 23, H - 132 + 0, n)
    c.setFillColor(BROWN); c.setFont("TB", 17); c.drawCentredString(x + 23, H - 154, m)
    c.setFont("T", 9); c.drawCentredString(x + 23, H - 177, v)
c.setFont("T", 7.5); c.setFillColor(BROWN)
c.drawString(250, H - 198 + 4, "ทอยเอง: เรียง CHA>DEX>CON>WIS>INT>STR แล้วบวก Half-Elf (+2 CHA, +1 DEX, +1 CON)")

# combat
box(240, H - 340, 325, 130, "การต่อสู้")
combat = [("AC", str(ARMOR[1] + M["DEX"] + int(SV.get("acMisc") or 0)), f"{ARMOR[0]} {ARMOR[1]} + DEX"), ("HP", str(hp_max()), ("d8 + CON " + sg(M["CON"])) if LV == 1 else f"{LV} เลเวล · CON {sg(M['CON'])}"),
          ("Init", sg(M["DEX"] + (PB // 2 if LV >= 2 else 0)), "DEX" + (" + Jack" if LV >= 2 else "")), ("Speed", "30 ft", ""), ("Prof.", sg(PB), ""), ("Passive Perc.", str(10 + skill("Perception")), "")]
for i, (n, v, s) in enumerate(combat):
    x = 250 + (i % 3) * 104; y = H - 262 - (i // 3) * 48
    c.setFillColor(HexColor("#fbf6e6")); c.setStrokeColor(GOLD); c.roundRect(x, y, 98, 40, 6, fill=1, stroke=1)
    c.setFillColor(GREEN); c.setFont("TB", 8); c.drawString(x + 6, y + 29, n)
    c.setFillColor(BROWN); c.setFont("TB", 15); c.drawString(x + 6, y + 9, v)
    c.setFont("T", 6.5); c.drawRightString(x + 93, y + 5, s)
para(f"<b>อาวุธ:</b> Rapier {sg(M['DEX']+PB)} (1d8{sg(M['DEX'])} piercing, finesse) · Dagger {sg(M['DEX']+PB)} (1d4{sg(M['DEX'])}, ขว้างได้ 20/60)", 250, H - 316 , 305, st(8, lead=11))

# saves & skills
box(30, H - 560, 200, 210, "Saving Throws และทักษะ")
rows = [("● เซฟ DEX", sg(M["DEX"]+PB)), ("● เซฟ CHA", sg(M["CHA"]+PB))] + [
        (("●● " if p == 2 else "● ") + k + (f" ({SKA[k][1]})" if len(k) < 12 else ""), sg(skill(k))) for k, p in PROF.items() if p and k in SKA]
step = min(14.5, 150 / len(rows))
y = H - 375
c.setFont("T", 8.5)
for n, v in rows:
    c.setFillColor(BROWN); c.drawString(40, y, n); c.setFont("TB", 8.5); c.drawRightString(220, y, v); c.setFont("T", 8.5); y -= step
c.setFont("T", 7.2); c.setFillColor(HexColor("#7a5a35"))
c.drawString(40, y - 2, "● = ชำนาญ  ·  ●● = Expertise (โบนัส x2)")
c.drawString(40, y - 12, f"ทักษะอื่น: Jack of All Trades +{PB // 2}" if LV >= 2 else "เลเวล 2 จะได้ Jack of All Trades (+1 ให้ทักษะอื่นทั้งหมด)")

# spells
box(240, H - 560, 325, 210, f"คาถา (Spellcasting: CHA · DC {8+PB+M['CHA']} · โจมตี {sg(PB+M['CHA'])})")
sp = ("<b>Cantrips:</b> Vicious Mockery (ด่าเจ็บ), Minor Illusion (ภาพ/เสียงลวง)<br/>"
      "<b>Slots:</b> เลเวล 1 × 2 ช่อง   ·   <b>Ritual Casting:</b> ใช้ได้<br/>"
      "<b>คาถาที่รู้ 4 อัน:</b><br/>"
      "• <b>Healing Word</b> ฮีลระยะไกลด้วย Bonus Action<br/>"
      "• <b>Sleep</b> ทีมรอดจากฝูงศัตรูเลเวลต่ำ<br/>"
      "• <b>Disguise Self</b> แฝงตัว เนียน และ outplay แปลกๆ<br/>"
      "• <b>Dissonant Whispers</b> ศัตรูใช้ Reaction วิ่งหนี (เปิด Opportunity Attack ได้)<br/>"
      f"<b>Bardic Inspiration:</b> d6 · ใช้ได้ {max(1,M['CHA'])} ครั้ง (ตาม CHA) · ฟื้นเมื่อพักยาว<br/>"
      "<b>Instrument:</b> ลูท (Lute) เป็น spellcasting focus")
if CUSTOM:
    by = {}
    for i in KNOWN:
        if i in SPN: by.setdefault(SPN[i][1], []).append(SPN[i][0])
    sp = (f"<b>Slots:</b> " + " · ".join(f"เลเวล {i+1} × {n}" for i, n in enumerate(SLOTS[LV])) + "   ·   <b>Ritual Casting:</b> ใช้ได้<br/>"
          + "".join(f"<b>{'Cantrips' if l == 0 else 'เลเวล ' + str(l)}:</b> {', '.join(by[l])}<br/>" for l in sorted(by))
          + f"<b>Bardic Inspiration:</b> d{BI} · ใช้ได้ {max(1, M['CHA'])} ครั้ง · ฟื้นเมื่อ{'พักสั้นหรือ' if LV >= 5 else ''}พักยาว<br/>"
          + "<b>Instrument:</b> ลูท (Lute) เป็น spellcasting focus")
para(sp, 250, H - 372, 305, st(8.7 if len(KNOWN) < 12 else 7.8, lead=12.6 if len(KNOWN) < 12 else 11))

# features / equipment
box(30, H - 800, 535, 232, "คุณสมบัติ ภาษา และอุปกรณ์")
feat = ("<b>Half-Elf:</b> Darkvision 60 ft · Fey Ancestry (ได้เปรียบต้านถูกสะกด และหลับด้วยเวทไม่ได้) · Skill Versatility (เลือกทักษะเพิ่ม 2 อย่าง: Stealth, Perception)<br/>"
        "<b>Folk Hero:</b> Rustic Hospitality (ชาวบ้านทั่วไปยอมให้พักและซ่อนตัวให้) · ชำนาญ Animal Handling และ Survival · เครื่องมือ: Brewer's Supplies · พาหนะบก<br/>"
        "<b>ภาษา:</b> Common, Elvish, Dwarvish<br/>"
        "<b>เครื่องดนตรีที่ชำนาญ (3):</b> Lute, Flute, Drum")
y = para(feat, 40, H - 596, 515, st(8.7, lead=12.6))
eq = ("<b>อุปกรณ์เริ่มต้น:</b> Rapier · Dagger · Leather Armor · Lute · Entertainer's Pack (เป้, ผ้าปูนอน, ชุดแสดง 2 ชุด, เทียน 5 อัน, เสบียง 5 วัน, ถุงน้ำ, Disguise Kit) · จาก Folk Hero: Brewer's Supplies, พลั่ว, หม้อเหล็ก, ชุดธรรมดา, ทอง 10 gp<br/>"
      "<b>ของสำคัญ (DM อนุมัติแล้ว):</b> <b>กล้องส่องทางทองเหลืองของปู่</b> เป็นของสืบทอด ไม่มีเวท ขายไม่ได้ (ราคาปกติใน PHB 1,000 gp · DM อนุมัติแล้ว) ไม่เพิ่มพลังต่อสู้")
y = para(eq, 40, y - 8, 515, st(8.7, lead=12.6))
para("<b>สัตว์คู่ใจ: โปเต้ (Pote)</b> หมาพันธุ์ <b>Labrador Retriever สีน้ำตาลทอง</b> เป็น <b>หมาเลี้ยงธรรมดา</b> ไม่ทำดาเมจ ไม่ลงสนามรบ (Bard ไม่มีสัตว์คู่ใจตามกฎ) มีทักษะพิเศษนอกการต่อสู้ (DM อนุมัติแล้ว) ดูรายละเอียดหน้า 4<br/>"
     "<b>ทำไมถึงเป็นตัวที่ \"ปรับตัวได้ทุกสถานการณ์\":</b> Bard เป็นอาชีพเดียวที่ได้ทักษะเยอะ คาถาครอบคลุมทั้งฮีล ควบคุมฝูง สร้างภาพลวง และ Lore College ให้ทักษะเพิ่ม ตัดคำพูดศัตรู (Cutting Words) และ Magical Secrets ขโมยคาถาจากอาชีพอื่นมาใช้", 40, y - 8, 515, st(8.7, lead=12.6))
c.showPage()

# =============== PAGE 2: STORY ===============
bg(); header("ตัวตนและปูมหลัง", "Arnold Schnerr · เรื่องสั้นกระชับแต่ลึก")
box(30, H - 270, 535, 190, "ปูมหลัง")
story = ("อาร์โนลด์เกิดและโตในเมืองใหญ่ชานเมืองต่างจังหวัด ครอบครัวชนชั้นกลางที่อบอุ่นและอยู่กันครบ <b>พ่อ</b> เป็นช่างต้มเบียร์รุ่นสามเชื้อสายเยอรมัน "
         "ส่วน <b>แม่</b> เป็นเอลฟ์ผู้ย้ายมาสอนดนตรี ผมสีน้ำตาลเข้มปกปิดปลายหูของเขาไว้ ชาวบ้านจึงมองเขาเป็นแค่ \"หนุ่มหุ่นหมีหน้าตาดีที่ปากจัดแต่ใจดี\" <br/><br/>"
         "<b>เหตุการณ์ที่เปลี่ยนเขา:</b> ตอนอายุ 16 เกิดไฟไหม้โกดังท้ายตลาด อาร์โนลด์ตัดสินใจเร็วเกินไปและเลือกพาคนในแถวใกล้ตัวออกก่อน "
         "ทำให้คนที่อยู่ลึกกว่าต้องเจ็บหนัก ทุกคนรอดชีวิต แต่ชาวเมืองจดจำเขาเป็นเด็กหนุ่มที่ดึงคนออกจากไฟ (ที่มาของ Rustic Hospitality) ส่วนเขาเองไม่เคยยกโทษให้ตัวเอง จึงเริ่มเรียนวิธีอ่านคน อ่านสถานการณ์ และเตรียมแผนสำรองเสมอ ทั้งหมดนี้กลายเป็นรากของความ \"ปรับตัวได้ทุกอย่าง\" ของเขา<br/><br/>"
         "<b>โปเต้</b> สุนัขตัวโปรดที่เดินตามเขามาตั้งแต่ลูกหมา เป็นผู้เดียวที่รู้ว่าเขาเงยหน้ามองฟ้าทำไม<br/><br/>"
         "<b>ความลับ:</b> ตั้งแต่คืนนั้น เขาได้ยินทำนองเพลงสั้นๆ จากท้องฟ้าเป็นครั้งคราว เป็นเพลงที่เขาไม่เคยเรียนมาจากใคร ไม่ได้อันตราย แต่เขาไม่กล้าบอกใคร และนั่นคือเหตุผลที่เขาชอบเงยหน้ามองฟ้า (ใช้ผูกเนื้อเรื่องกับ DM ได้ตามต้องการ)")
para(story, 40, H - 102, 515, st(9, lead=13.2))

box(30, H - 470, 262, 190, "บุคลิก")
pers = ("<b>การพูด:</b> ขวานผ่าซาก ห้วน แต่สุภาพเสมอ<br/><b>นิสัย:</b> ชอบอยู่คนเดียว มองท้องฟ้า ซึมเป็นช่วงๆ แต่ก็เปิดตัวสนุกได้เมื่อเข้ากลุ่ม<br/>"
        "<b>จุดแข็ง:</b> ปรับตัวได้กับทุกสถานการณ์ ช่วยคนอ่อนแอเสมอ<br/><b>จุดอ่อน:</b> ทนคำพูดแรงๆ ไม่ค่อยได้ คิดวน ย้ำคิดย้ำทำ วิตกกังวล<br/>"
        "<b>วิธีผ่อนคลาย:</b> ฟังเพลง ดูหนัง หากิจกรรมทำไม่ให้ฟุ้งซ่าน<br/><b>ความเชื่อ:</b> กฎแห่งกรรม และ Destiny<br/><b>ข้อเสนอแลกพลัง:</b> ชั่งน้ำหนักก่อน ถ้าคุ้มก็รับ")
para(pers, 40, H - 302, 245, st(8.8, lead=12.8))

box(303, H - 470, 262, 190, "เป้าหมายและความผูกพัน")
goal = ("<b>อุดมคติ:</b> ไม่ควรมีใครอ่อนแอแล้วถูกรังแก<br/><b>ความผูกพัน:</b> ครอบครัวและโปเต้ (ยอมแลกทุกอย่างเพื่อปกป้อง)<br/>"
        "<b>ความกลัว:</b> สูญเสียครอบครัวหรือคนใกล้ตัว<br/><b>เป้าหมายตอนนี้:</b> หาความสุขที่อยู่ตรงหน้า<br/>"
        "<b>เป้าหมายเริ่มต้นแนะนำ:</b> ไขที่มาของเพลงจากท้องฟ้า (ตอนคิดออกค่อยปรับได้)<br/>"
        "<b>ความฝันสูงสุด:</b> ชีวิตอมตะและแบ่งพลังนั้นให้คนในสายเลือดเดียวกันได้ไม่เกิน 10 คน (ให้เป็นเป้าหมายระยะยาวในแคมเปญ ไม่ใช่สิ่งที่ทำได้ทันที)<br/>"
        "<b>อยากให้จดจำในฐานะ:</b> วีรบุรุษ")
para(goal, 313, H - 302, 245, st(8.8, lead=12.8))

box(30, H - 640, 535, 150, "สีธีมและไอเดียเล่นจริง")
theme = ("<b>สี:</b> เขียว · ทองเหลือง · น้ำตาล · ฟ้า · ส้ม (เสื้อคลุมเขียว เสื้อทองเหลือง ดนตรีลูทสีน้ำตาล)<br/><br/>"
         "<b>ท่า Outplay แปลกๆ ที่แนะนำ:</b> (1) Disguise Self แล้วเดินผ่านด่านเฉยๆ (2) Minor Illusion สร้างกำแพงลวงให้ศัตรูหลงทาง "
         "(3) Dissonant Whispers ดันศัตรูตัวแรงออกจากทีม (4) Sleep ตอนศัตรูกระจุกตัว (5) Healing Word ฮีลแล้วยังไม่ต้องเสีย Action หลัก<br/><br/>"
         "<b>DM อนุมัติแล้ว (8 ธ.ค. 2026):</b> โปเต้และทักษะพิเศษ · กล้องส่องทาง · Feat · ค่าสถานะแบบทอย · <b>ยังคุยต่อได้:</b> เป้าหมายอมตะ (ให้ DM ตั้งเป็นเควสยาว)")
para(theme, 40, H - 520, 515, st(8.8, lead=12.8))

c.showPage()


# =============== PAGE 3: EXTRA DIMENSIONS ===============
bg(); header("มิติเพิ่มเติมของอาร์โนลด์", "ชื่อเล่น ดนตรี วิถีชีวิต ครอบครัว NPC และ Feat เลเวล 4")
box(30, H - 440, 535, 360, "รายละเอียดเพิ่มเติม")
ex = ("<b>ชื่อเล่น:</b> <b>\"อานนท์\"</b> เพื่อนและชาวบ้านเรียกเขาแบบนี้ เพราะ \"อาร์โนลด์\" ออกเสียงยาก<br/><br/>"
      "<b>ดนตรี:</b> เล่นลูทแนว <b>ร็อกและป๊อป</b> เรียบเรียงเพลงสมัยนิยมให้เป็นสไตล์ลูท ชอบริฟฟ์หนักๆ สลับกับทำนองร้องตามง่ายๆ<br/><br/>"
      "<b>กิจวัตรประจำวัน:</b> เล่นกับโปเต้ทุกเช้าและเย็น (ปาของให้คาบกลับ สอนท่าใหม่ ซ้อมเพลงให้มันฟัง) เป็นเวลาที่ทำให้เขาหยุดคิดวนได้<br/><br/>"
      "<b>วิถีชีวิต:</b> ไม่ดื่มแอลกอฮอล์หรือของมึนเมาทุกชนิด ไม่สูบบุหรี่ แม้พ่อเป็นช่างต้มเบียร์ เขาช่วยงานในโรงต้ม (เตรียมมอลต์ ล้างถัง) แต่ไม่ดื่ม พ่อเคารพการตัดสินใจนี้ ไม่มีของโปรดหรือของเกลียดเป็นพิเศษ<br/><br/>"
      "<b>ครอบครัว:</b> อบอุ่นมาก กินข้าวพร้อมหน้ากันทุกวัน แม่เคยได้ยินเขาฮัมทำนองจากฟ้าโดยไม่รู้ตัว หยุดชะงักเหมือนจำได้ แต่เก็บไว้ในใจ รอให้เขาพร้อมเล่าเอง (DM ผูกกับเพลงกล่อมเด็กเอลฟ์เก่าได้)<br/><br/>"
      "<b>ความเชื่อ:</b> เชื่อจริงจังในกฎแห่งการกระทำ ส่วนเทพเจ้าและ Destiny สงสัยเป็นบางเรื่อง<br/><br/>"
      "<b>ตัวกระตุ้น:</b> กลิ่นควันและเสียงระฆังเตือนไฟ ทำให้เขาแข็งไปครู่หนึ่ง โปเต้จะเข้ามาพิงขาทันที<br/><br/>"
      "<b>ประโยคประจำตัว:</b> \"ปล่อยไปตามจังหวะของชีวิต\" · \"ชีวิตมันเหมือนเพลง ฟังจังหวะก่อน แล้วค่อยเล่น\"<br/><br/>"
      "<b>NPC: ลุงชัย</b> อายุราว 50 ช่างซ่อมเครื่องดนตรี ร้านเล็กๆ ท้ายตลาด คือคนที่อยู่ลึกในโกดังคืนนั้น มีแผลเป็นที่ขา เดินกะเผลก ไม่เคยโทษอาร์โนลด์และซ่อมลูทให้ฟรีเสมอ แต่อาร์โนลด์หลบตาเวลาเห็นแผลเป็น (DM ใช้เป็นเสียงให้อภัยหรือแหล่งข้อมูลได้)")
para(ex, 40, H - 102, 515, st(9, lead=13.2))
box(30, H - 650, 535, 190, "Feat เลเวล 4: Lucky (DM อนุญาตให้ใช้ Feat แล้ว)")
lk = ("<b>ได้อะไร:</b> 3 แต้มโชคต่อพักยาว (ฟื้นเมื่อพักยาว)<br/>"
      "<b>ของเรา:</b> ตอนทอยโจมตี เช็ค หรือเซฟ ใช้ 1 แต้มทอย d20 เพิ่ม หลังเห็นผลก่อน DM บอกผล แล้วเลือกใช้ลูกใดก็ได้<br/>"
      "<b>ตอนโดนโจมตี:</b> ใช้ 1 แต้มทอย d20 แล้วเลือกใช้ลูกของศัตรูหรือของเรา<br/>"
      "<b>หมายเหตุ:</b> ถ้าหลายฝ่ายใช้แต้มโชคกับทอยเดียวกัน แต้มหักล้างกัน<br/>"
      "<b>ทำไมถึงเหมาะ:</b> ตรงกับธีม \"ปรับตัวได้ทุกสถานการณ์\" ไม่ต้องพึ่ง slot เวท เหมาะกับเซฟสำคัญ เช่น CON รักษาสมาธิ<br/>"
      "<b>ถ้า DM ไม่อนุญาต Feat:</b> ใช้ ASI แทน +1 CHA และ +1 DEX (" + ALT4 + ")")
para(lk, 40, H - 484, 515, st(9, lead=13.2))
c.showPage()

# =============== PAGE 4: POTE ===============
bg(); header("โปเต้ (POTE) — หมาเลี้ยงคู่ใจ", "Labrador Retriever สีน้ำตาลทอง · ไม่ทำดาเมจ · ทักษะพิเศษ DM อนุมัติแล้ว")
box(30, H - 330, 220, 260, "ภาพ")
img_or("pote.png", 40, H - 322, 198, 234, lambda: dog(40, H - 322, 1.8))
box(262, H - 330, 303, 260, "ทักษะพิเศษ (DM อนุมัติแล้ว)")
petx = ("<b>กติกา:</b> หมาเลี้ยงธรรมดา ไม่โจมตี ไม่ใช้ Action ในการต่อสู้ ไม่นับเป็นผู้เข้าร่วมรบ ถ้ามีอันตราย DM ตัดสินตามเรื่อง<br/><br/>"
        "<b>• ดมกลิ่นตามรอย:</b> อาร์โนลด์ทอย Survival ตามรอย/กลิ่นได้เปรียบ<br/>"
        "<b>• เฝ้ายาม:</b> ทอย Perception เรื่องเสียงหรือกลิ่นได้เปรียบ (ถ้าโปเต้ตื่นอยู่)<br/>"
        "<b>• สายตาลูกหมา:</b> Persuasion กับชาวบ้านทั่วไปที่ไม่เป็นศัตรูได้เปรียบ<br/>"
        "<b>• ปลอบใจ:</b> ไม่มีผลกลไก เล่นบทบาทตอนอาร์โนลด์ซึมหรือกังวล DM อาจให้ Inspiration ถ้าเล่นได้ดี<br/><br/>"
        "DM อนุมัติแล้ว ใช้ได้เมื่อสถานการณ์เข้าเงื่อนไข")
para(petx, 272, H - 98, 285, st(8.8, lead=12.8))
box(30, H - 660, 535, 320, "ปูมหลังของโปเต้")
pb = ("<b>ที่มา:</b> เช้าวันหลังไฟไหม้โกดังท้ายตลาด อาร์โนลด์ไปยืนมองซากหลังโกดังโดยไม่รู้ว่าทำไม และพบลูกหมาแล็บสีน้ำตาลทองตัวหนึ่งนั่งเงยหน้าจ้องฟ้า หางส่ายเข้าจังหวะกับทำนองเพลงเดียวกับที่เขาได้ยินเมื่อคืน เขาไม่เคยเจอสัตว์หรือคนอื่นที่ตอบสนองต่อเพลงนั้นเลยนอกจากมัน<br/><br/>"
      "<b>ที่มาของชื่อ:</b> ลูกหมาเปื้อนขี้เถ้าทั่วตัว กลมป้อมเหมือนมันฝรั่งย่าง คุณปู่ของอาร์โนลด์ผู้เป็นช่างต้มเบียร์เชื้อสายเยอรมันเรียกมันว่า <i>Kartoffel</i> (มันฝรั่ง) ทุกคนในบ้านเรียกตามจนเพี้ยนเป็น <b>\"โปเต้\"</b><br/><br/>"
      "<b>นิสัย:</b> ฉลาด ขี้เล่น เจ้าเล่ห์ ไม่เคยกลัวใคร แม้แต่เจ้าของเอง แต่เคารพอาร์โนลด์ในฐานะจ่าฝูง ชอบคนใจดีและเข้าหาทันที ส่วนคนไม่ดีมันจะจ้องเฉยๆ ไม่ถอย ชอบขโมยถุงเท้าแล้วแกล้งทำเป็นไม่รู้ ชอบนอนใต้ลูทตอนเขาเล่นเพลง<br/><br/>"
      "<b>ท่าประจำตัว:</b> ยืนสองขาได้ (ดูตลาดเหนือโต๊ะ หรือแอบเอาขนมบนเคาน์เตอร์) และเอียงหัวทุกครั้งที่ได้ฟังเพลง<br/><br/>"
      "<b>หน้าที่ที่ไม่มีใครสอน:</b> ทุกครั้งที่อาร์โนลด์ซึม คิดวน หรือกำลังวิตกกังวล โปเต้จะเดินมานั่งพิงขาและวางคางบนเท้าเขาเงียบๆ จนเขาผ่อนลมหายใจได้ เป็นเหตุผลที่เขาไม่เคยอยู่คนเดียวแบบสุดโต่ง<br/><br/>"
      "<b>ความลับเล็กๆ:</b> ก่อนทำนองจากฟ้าดังราว 3 วินาที โปเต้จะลุกขึ้นยืนสองขา เอียงหัวมองฟ้า (ท่าที่ไม่ทำตอนอื่น) อาร์โนลด์จึงรู้ว่าทำนองกำลังมา แต่ไม่รู้ว่ามันรู้ได้อย่างไร<br/><br/>"
      "<b>ขอบเขตที่เล่นได้:</b> โปเต้เป็นหมาเลี้ยงธรรมดา ไม่โจมตีและไม่มีสถิติต่อสู้ ไม่มีพลังเหนือธรรมชาติ ทักษะพิเศษ DM อนุมัติแล้ว และ DM อนุญาตให้ใช้โปเต้เป็นเบาะแสว่าทำนองจากฟ้าเกี่ยวข้องกับอะไร (เช่น หมาแก่ช้ากว่าปกติ) โยงกับความฝันอมตะของอาร์โนลด์ ส่วนเฉลย DM เป็นคนเล่า")
para(pb, 40, H - 372, 515, st(9, lead=13.2))
c.showPage()

# =============== PAGE 5: DISGUISE PERSONAS ===============
bg(); header("ปลอมตัว 6 แบบ (Disguise Self)", f"ภาพลวงตาเท่านั้น · ค่าสถานะเท่าเดิมทุกอย่าง · DC จับผิด {8 + PB + M['CHA']}")
box(30, H - 150, 535, 72, "กติกา (PHB 2014 หน้า 233)")
para("ร่ายได้ด้วย Action ใช้ slot เลเวล 1 อยู่ได้ 1 ชั่วโมง เปลี่ยนเสื้อผ้า อาวุธ หน้าตา สูงต่ำได้ไม่เกิน 1 ฟุต ผอมหรืออ้วนได้ "
     "<b>เปลี่ยนรูปร่างไม่ได้ และเสียงยังเป็นเสียงเดิม</b> ถ้ามีคนสงสัย เขาใช้ Action ทอย Investigation แข่งกับ DC ของเรา "
     "ถ้ามีคนแตะตัวจะรู้สึกได้ว่าไม่ตรงกับที่เห็น", 40, H - 100, 515, st(8.5, lead=12))
cw, ch = 262, 206
for i, (k, n, look, use, play, risk) in enumerate(DZ):
    x = 30 + (i % 2) * (cw + 11); y = H - 162 - ch - (i // 2) * (ch + 8)
    box(x, y, cw, ch, n)
    c.setFillColor(HexColor("#efe6cc")); c.roundRect(x + 6, y + ch - 133, 86, 108, 6, fill=1, stroke=0)
    img_or(f"disguise_{k}.png", x + 6, y + ch - 133, 86, 108, lambda: None)
    para(f"<b>หน้าตา:</b> {xe(look)}", x + 98, y + ch - 24, cw - 106, st(7.4, lead=10))
    yy = para(f"<b>ใช้เมื่อ:</b> {xe(use)}<br/><b>เล่นยังไง:</b> {xe(play)}<br/><b>ระวัง:</b> {xe(risk)}",
              x + 8, y + ch - 140, cw - 16, st(7.4, lead=10))
c.showPage()

# =============== PAGE 6: LEVEL PLAN ===============
bg(); header("แผนอัปเลเวล 1-20 และวิธีสร้างค่าสถานะ", "ในกฎ D&D 5e 2014 เลเวลสูงสุดคือ 20")
box(30, H - 160, 535, 98, "ทำไมไม่มีเลเวล 100")
para("กฎปี 2014 จำกัดเลเวลที่ 20 เท่านั้น เกินกว่านั้น DM อาจมอบ <b>Epic Boon</b> (จาก DMG) ซึ่งเป็นรางวัลพิเศษแทนเลเวล "
     "ดังนั้นแผนนี้จึงเป็นแผน 1-20 พร้อมจุดที่เหมาะจะขอ Epic Boon เช่น <b>Boon of Immortality</b> (DMG หน้า 232: หยุดแก่ ตายเพราะอายุไม่ได้ ใช้กับตัวเองเท่านั้น) ส่วนการแบ่งพลังอมตะให้คนในสายเลือด 10 คนตามความฝันของอาร์โนลด์เป็น homebrew ให้ DM ตัดสิน", 40, H - 82, 515, st(9, lead=13))

rows = [["เลเวล", "ได้อะไร", "การเลือกแนะนำ"],
 ["1", "Bardic Inspiration d6, Spellcasting", "ตามที่เลือกไว้ด้านบน"],
 ["2", "Jack of All Trades, Song of Rest d6", "เรียน Faerie Fire"],
 ["3", "Bard College: Lore, Cutting Words, Expertise", "Expertise: Persuasion + Insight · ทักษะโบนัส: Investigation, Arcana, Sleight of Hand"],
 ["4", "ASI หรือ Feat · Cantrip เพิ่ม 1", "Feat: Lucky (แทน ASI ไม่เพิ่มค่าสถานะ) · ถ้า DM ไม่ให้ใช้ Feat: +1 CHA และ +1 DEX (" + ALT4 + ")"],
 ["5", "Bardic Inspiration d8, Font of Inspiration", "ได้ Hypnotic Pattern (คุมฝูง) และพักสั้นก็ฟื้น Inspiration"],
 ["6", "Countercharm, Additional Magical Secrets", "Magical Secrets: Counterspell + Revivify"],
 ["7-8", "คาถาเลเวล 4, ASI (เลเวล 8)", "Greater Invisibility, Polymorph · ASI (8): +2 CHA (" + A8 + ")"],
 ["9-10", "Song of Rest d8, Expertise, Magical Secrets (10), d10", "Expertise: Stealth + Perception · Magical Secrets: Fireball + Haste"],
 ["11-14", "คาถาเลเวล 6-7, ASI (12), Peerless Skill (14)", "Mass Suggestion, Eyebite, Teleport, Forcecage (เป็นเวท Bard ปกติ) · ASI (12): +1 CHA และ +1 DEX (" + A12 + ")"],
 ["15-19", "Inspiration d12, คาถาเลเวล 8-9, ASI (16, 19)", "Power Word Stun, Foresight, Wish ผ่าน Magical Secrets (18) · ASI (16): +2 CON และ +2 DEX (" + A16 + ") · ASI (19): " + A19 + " หรือ Feat War Caster"],
 ["20", "Superior Inspiration", "ขอ Epic Boon จาก DM เช่น Boon of Immortality (หยุดแก่ของตัวเอง)"]]
t = Table([[Paragraph(str(x), st(8.2, bold=(i == 0), color=white if i == 0 else BROWN, lead=11)) for x in r] for i, r in enumerate(rows)],
          colWidths=[40, 200, 295])
t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), GREEN), ("GRID", (0, 0), (-1, -1), 0.5, GOLD),
                       ("ROWBACKGROUNDS", (0, 1), (-1, -1), [white, HexColor("#fbf6e6")]), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                       ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
w, h = t.wrap(535, 800); t.drawOn(c, 30, H - 172 - h)

yy = H - 172 - h - 18
box(30, yy - 205, 535, 205, "วิธีสร้างค่าสถานะ (อธิบายแบบง่าย)")
para("<b>ค่าสถานะ 6 ตัว</b> คือ STR แรง · DEX คล่องแคล่ว · CON ทน · INT ฉลาด · WIS รู้ใจ · CHA เสน่ห์ ตัวละครของเรา Bard ใช้ <b>CHA</b> เป็นหลัก<br/><br/>"
     "<b>วิธีที่ 1: ทอยเต๋า</b> ทอยเต๋า 6 หน้า 4 ลูก ทิ้งลูกที่น้อยที่สุด เหลือ 3 ลูกรวมกัน ทำซ้ำ 6 ครั้ง ได้ 6 ตัวเลข นำไปเรียงตามลำดับที่ผมแนะนำในหน้า 1 แล้วบวกโบนัสเผ่า ทำได้ไว ผลสุ่ม (DM อนุญาตแล้ว)<br/><br/>"
     "<b>วิธีที่ 2: Standard Array</b> ใช้ชุดเลข 15, 14, 13, 12, 10, 8 วางลงตามต้องการ ปลอดภัยที่สุด ไม่ต้องสุ่ม (นี่คือตัวเลขในหน้า 1)<br/><br/>"
     "<b>วิธีที่ 3: Point Buy</b> มี 27 แต้ม ใช้ซื้อค่าสถานะตั้งแต่ 8 ถึง 15 (8=0, 9=1, 10=2, 11=3, 12=4, 13=5, 14=7, 15=9 แต้ม) ปรับแต่งได้เอง เหมาะกับคนที่อยากวางแผน<br/><br/>"
     "<b>Feat และ Multiclass:</b> Feat คือความสามารถพิเศษที่แลกกับ ASI ทุกครั้งที่ได้รับ ส่วน Multiclass คือแบ่งเลเวลไปเรียนอาชีพอื่น ตัวนี้ <b>ไม่ต้อง Multiclass</b> เพราะ Bard ปรับตัวได้เกินพออยู่แล้ว ใช้ Feat แทนจะง่ายกว่า",
     40, yy - 24, 515, st(8.5, lead=12.3))
c.showPage()

# =============== PAGE 6+: TEAM ===============
from party_content import TITLE as T_TITLE, SECTIONS as T_SECTIONS
def team_page(first):
    bg(); header("เล่นเป็นทีม" + ("" if first else " (ต่อ)"), "สรุปจากชีทของเพื่อน · [เสนอ] = ต้องให้เพื่อนเจ้าของตัวละครโอเค")
    return H - 84
y = team_page(True)
for title, items in T_SECTIONS:
    paras = [Paragraph("• " + x, st(8.6, lead=12.4)) for x in items]
    hs = [p.wrap(515, 1000)[1] + 3 for p in paras]
    need = 24 + sum(hs) + 8
    if y - need < 30:
        c.showPage(); y = team_page(False)
    box(30, y - need, 535, need, title)
    yy = y - 22
    for p, hh in zip(paras, hs):
        p.drawOn(c, 40, yy - hh + 3); yy -= hh
    y -= need + 10
c.showPage()
c.save()
print("ok")

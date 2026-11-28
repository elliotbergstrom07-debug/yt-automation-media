"""Miniatyrer ls-2026-11-27 'The Last Subway Train' (mall ls26_thumbs.py, Ferris-stilen / MINIATYR_REGLER 0):
A: ljus kakelhall, de döda fast överst på den diagonala rulltrappan, hjälten stor höger vid röda STOP-knappen, '1:12 AM'.
B: split DAY 1 (trappan ner, döda åker) | DAY 100 (samma trappa uppåt, dagsljus).  C: tunnelmynningen, '100 DAYS DOWN'.
Körs: cd ytauto && python3 ls27_thumbs.py ut/ls-2026-11-27"""
import sys
sys.path.insert(0, '.')
import skia
import engine as E, charstyle, atmos
import importlib
for n in ('mine', 'bakery', 'pier', 'ls21', 'prison', 'hotel', 'subway'):
    m = importlib.import_module(n); getattr(m, 'enable', lambda: None)()
charstyle.enable(); atmos.enable()
import subway as S
from engine import W, H, poly
from charstyle import draw_face, fill, ink
from mine import _silhouette, _glow

ANTON = skia.Typeface.MakeFromFile("fonts/Anton-Regular.ttf")
PETROL, VEST = 0xFF1F6F78, 0xFFFFD21F


def text(c, s, x, y, size, col=0xFFFFFFFF, stroke=0xFF111111, sw=22, align="left", tf=ANTON):
    f = skia.Font(tf, size); w = f.measureText(s)
    if align == "right": x -= w
    if align == "center": x -= w / 2
    blob = skia.TextBlob.MakeFromString(s, f)
    c.drawTextBlob(blob, x + 8, y + 10, skia.Paint(AntiAlias=True, Color=0x88000000))
    c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=sw, Color=stroke, StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(blob, x, y, skia.Paint(AntiAlias=True, Color=col))


def bust(c, cx, r, expr="shock", look=-1, cy=H * 0.44):
    torso = poly([(cx - r * 1.15, H + 30), (cx - r * 0.85, cy + r * 1.05), (cx + r * 0.85, cy + r * 1.05), (cx + r * 1.15, H + 30)], close=True)
    fill(c, torso, PETROL); ink(c, torso, 14)
    vest = poly([(cx - r * 0.85, H + 30), (cx - r * 0.6, cy + r * 1.1), (cx - r * 0.25, cy + r * 1.1), (cx - r * 0.3, H + 30)], close=True)
    fill(c, vest, VEST); ink(c, vest, 8)
    vest2 = poly([(cx + r * 0.85, H + 30), (cx + r * 0.6, cy + r * 1.1), (cx + r * 0.25, cy + r * 1.1), (cx + r * 0.3, H + 30)], close=True)
    fill(c, vest2, VEST); ink(c, vest2, 8)
    draw_face(c, cx, cy, r, "hero", expr, look, 0.0)


def hall(c, v):
    v = dict(v, location="escalator_hall", type="scene", shot="wide")
    E.BG["escalator_hall"](c, 2.0, v)


def bright(c, a=0x22FFF8E8):
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=a))


def stuck(c, n=7, s=330, f0=0.0, f1=0.32, seed=70):
    (x0, y0), (x1, y1) = S.ESC_TOP, S.ESC_BOT
    for i in range(n):
        f = f0 + (f1 - f0) * i / max(1, n - 1)
        _silhouette(c, x0 + (x1 - x0) * f, y0 + (y1 - y0) * f - 20, s, 0.0, seed + i, look=1, arms="up" if i % 2 else "forward", rim=0xFF9FC4FF)


def A(out):
    s = skia.Surface(W, H); c = s.getCanvas()
    hall(c, {"escalator": "stopped", "station_lights": "on", "estop": "glow"})
    stuck(c, 7, 380, 0.22, 0.62)
    bust(c, W * 0.8, H * 0.24, "shock", -1)
    # stor röd STOP-knapp i handen
    bx, by = W * 0.6, H * 0.66
    plate = skia.Rect.MakeXYWH(bx - 120, by - 120, 240, 220); fill(c, plate, 0xFFF2C230, 18); ink(c, plate, 10, rx=18)
    _glow(c, bx, by, 260, 0x99FF3A2A)
    c.drawCircle(bx, by, 80, skia.Paint(AntiAlias=True, Color=0xFFD8342A)); c.drawCircle(bx, by, 80, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=10, Color=0xFF111111))
    text(c, "STOP", bx, by - 90, 60, sw=8, align="center")
    E.line(c, W * 0.72, H * 0.78, bx + 40, by + 20, 34, 0xFF111111); E.line(c, W * 0.72, H * 0.78, bx + 40, by + 20, 22, 0xFFFFFFFF)
    bright(c)
    text(c, "1:12 AM", 40, 250, 230, col=0xFFFFE43C)
    s.makeImageSnapshot().save(out, skia.kPNG)


def B(out):
    s = skia.Surface(W, H); c = s.getCanvas()
    L = skia.Surface(W, H); lc = L.getCanvas()
    hall(lc, {"escalator": "down_running", "station_lights": "on", "night": True})
    stuck(lc, 5, 300, 0.1, 0.6, 90)
    E.stickman(lc, W * 0.62, H * 0.92, 560, vest=VEST, hat=None, outfit=PETROL, expr="shock", face=-1, arms="up")
    R = skia.Surface(W, H); rc = R.getCanvas()
    hall(rc, {"escalator": "up_running", "station_lights": "on", "day": True, "crowd": "people_riding"})
    E.stickman(rc, W * 0.62, H * 0.92, 560, vest=VEST, hat=None, outfit=PETROL, face=-1, arms="up")
    c.drawImageRect(L.makeImageSnapshot(), skia.Rect.MakeXYWH(W * 0.25, 0, W * 0.5, H), skia.Rect.MakeXYWH(0, 0, W / 2, H))
    c.drawImageRect(R.makeImageSnapshot(), skia.Rect.MakeXYWH(W * 0.25, 0, W * 0.5, H), skia.Rect.MakeXYWH(W / 2, 0, W / 2, H))
    c.drawRect(skia.Rect.MakeXYWH(W / 2 - 14, 0, 28, H), skia.Paint(Color=0xFF111111))
    c.drawRect(skia.Rect.MakeXYWH(W / 2 - 6, 0, 12, H), skia.Paint(Color=0xFFFFFFFF))
    bright(c)
    text(c, "DAY 1", W * 0.25, 210, 170, align="center")
    text(c, "DAY 100", W * 0.75, 210, 170, col=0xFFFFE43C, align="center")
    s.makeImageSnapshot().save(out, skia.kPNG)


def C(out):
    s = skia.Surface(W, H); c = s.getCanvas()
    E.BG["portal"](c, 2.0, {"location": "portal", "dusk": True, "ramp": True})
    for i, x in enumerate((0.78, 0.86, 0.94)):
        _silhouette(c, W * x, H * 0.7 - (x - 0.72) * H * 0.6, 300, 0.0, 77 + i, look=-1, arms="forward")
    bust(c, W * 0.18, H * 0.26, "shock", 1)
    bright(c)
    text(c, "100 DAYS DOWN", W - 60, 250, 200, col=0xFFFFE43C, align="right")
    s.makeImageSnapshot().save(out, skia.kPNG)


if __name__ == "__main__":
    o = sys.argv[1]
    for k, f in (("A", A), ("B", B), ("C", C)):
        f(o + f".thumb{k}.png"); print(o + f".thumb{k}.png")

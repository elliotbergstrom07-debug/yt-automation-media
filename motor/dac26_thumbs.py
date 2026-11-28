"""Miniatyrer A/B/C för dac-2026-11-26 -> ut/dac26.A/B/C.png (1280x720). DAC-mallen: 'LEVEL N' vit Anton + gul undertitel,
hjälten stor i höger tredjedel, ljus miljö."""
import sys, os
sys.path.insert(0, '/home/claude/ytauto'); os.environ['CHAN'] = 'dac'
import engine as E, qmday as D, chanstyle as CS, produce, dacli2, dac20, dac25, dac26, skia
dac20.enable(); dac25.enable(); dac26.enable()
from qm_thumb import P, rrect, INK, BANGERS
from dacli2 import _clock
W, H = E.W, E.H
ANTON = skia.Typeface.MakeFromFile('/home/claude/ytauto/fonts/Anton-Regular.ttf')


def txt(c, s, x, y, size, col):
    f = skia.Font(ANTON, size); b = skia.TextBlob.MakeFromString(s, f)
    c.drawTextBlob(b, x + 8, y + 10, skia.Paint(AntiAlias=True, Color=0x88000000))
    c.drawTextBlob(b, x, y, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=size * 0.09, Color=0xFF111111, StrokeJoin=skia.Paint.kRound_Join))
    c.drawTextBlob(b, x, y, skia.Paint(AntiAlias=True, Color=col))


def save(s, name):
    out = skia.Surface(1280, 720)
    out.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect.MakeWH(1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear))
    out.makeImageSnapshot().save('/home/claude/ytauto/ut/' + name, skia.kPNG)


def base(loc, zoom=1.12, cx=0.55):
    s = skia.Surface(W, H); c = s.getCanvas()
    c.save(); c.translate(W * cx, H * 0.6); c.scale(zoom, zoom); c.translate(-W * cx, -H * 0.6)
    c.drawImage(D.bg_image(loc), 0, 0); c.restore()
    return s, c


def big_hero(c, x, expr, holding=None, arms="hold"):
    CS.hero(c, x, H * 1.06, H * 1.0, expr, arms, -1, 1.5, holding=holding)


os.makedirs('/home/claude/ytauto/ut', exist_ok=True)
# A: LEVEL 1 / 48 HOURS – rondellen, hyrbil mot taxi (röd kameralampa), polis med höjd hand, hjälten chockad med gult kontrakt
s, c = base("roundabout", 1.0, 0.5)
dac26.rental_car(c, W * 0.2, H * 0.95, True, 560)
dac26.taxi(c, W * 0.5, H * 0.95, 0.0, True, False, 560)
CS.adult(c, W * 0.37, H * 1.0, H * 0.72, {"outfit": "navy", "name": "POLICÍA", "cap": True, "expr": "angry"}, 0)
c.drawLine(W * 0.37 + H * 0.11, H * 0.47, W * 0.37 + H * 0.2, H * 0.3, P(INK, 22))      # höjd hand
c.drawCircle(W * 0.37 + H * 0.2, H * 0.29, 26, P(0xFFFFFFFF)); c.drawCircle(W * 0.37 + H * 0.2, H * 0.29, 26, P(INK, 7))
big_hero(c, W * 0.8, "shock", "contract")
txt(c, "LEVEL 1", 50, 230, 210, 0xFFFFFFFF); txt(c, "48 HOURS", 60, 370, 120, 0xFFFFD22E)
save(s, "dac26.A.png")

# B: LEVEL 4 / 4 MIN FAST – väggklockan stor, hjälten på bänken
s, c = base("holding_room", 1.0, 0.5)
_clock(c, W * 0.36, H * 0.56, 300, 2, 7)
big_hero(c, W * 0.8, "worried", None, "down")
txt(c, "LEVEL 4", 50, 230, 210, 0xFFFFFFFF); txt(c, "4 MIN FAST", 60, 370, 120, 0xFFFFD22E)
save(s, "dac26.B.png")

# C: WHO HIT WHO? – dashcam på telefonen
s, c = base("fiscalia_office", 1.0, 0.5)
px, py, pw, ph = W * 0.12, H * 0.42, W * 0.5, H * 0.5
rrect(c, px, py, pw, ph, 40, 0xFF2A2D33, 10)
c.save(); c.clipRect(skia.Rect.MakeXYWH(px + 30, py + 30, pw - 60, ph - 60))
c.drawImage(D.bg_image("roundabout"), px + 30 - W * 0.25, py + 30 - H * 0.35)
dac26.rental_car(c, px + pw * 0.62, py + ph * 0.95, True, 520)
c.restore()
f = skia.Font(BANGERS, 54); c.drawString("2:02:14 PM", px + 60, py + 90, f, P(0xFFFFFFFF))
c.drawCircle(px + pw - 70, py + 72, 18, P(0xFFFF3030))
big_hero(c, W * 0.82, "shock", None, "down")
txt(c, "WHO HIT WHO?", 50, 230, 170, 0xFFFFFFFF)
save(s, "dac26.C.png")
print("klart")

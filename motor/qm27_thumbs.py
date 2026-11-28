"""QM 28 nov – '$1,700 to $4.9M: Your Life at Every Level of Net Worth' (mall qm26_thumbs.py, gammal stil).
A: köksbord, fem burkar i växande storlek, maskoten stor höger, grön $215,900 mot röd $1.24M (median mot medel).
B: ett burktorn, maskoten liten vid foten, LEVEL 5 / $2,539,200.  C: maskoten + '77 YEARS / OF PAY'."""
import os, skia
import engine as E
from engine import W, H
import qmday as D
import qm20 as Z
from qm_thumb import P, INK, BANGERS

NAME = "qm-2026-11-27"
RED, GREEN, NAVY = 0xFFD0312D, 0xFF1E8A3C, 0xFF16223A


def bgimg(c, loc):
    c.drawImage(D.bg_image(loc), 0, 0)
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H), P(0x33FFFFFF))


def word(c, s, x, y, size, col, rot=-3):
    f = skia.Font(BANGERS, size); tw = f.measureText(s)
    c.save(); c.translate(x - tw / 2, y); c.rotate(rot)
    c.drawString(s, 10, 12, f, P(0x44000000, size * 0.12))
    c.drawString(s, 0, 0, f, P(0xFFFFFFFF, size * 0.22))
    c.drawString(s, 0, 0, f, P(INK, size * 0.11))
    c.drawString(s, 0, 0, f, P(col))
    c.restore()


def jar_s(c, x, gy, k):
    c.save(); c.translate(x, gy); c.scale(k, k); Z.jar(c, 0, 0); c.restore()


def thumb_A(c):
    bgimg(c, "kitchen_table")
    gy = H * 0.9
    for i, (x, k) in enumerate(((0.06, 0.32), (0.16, 0.5), (0.29, 0.72), (0.45, 1.0), (0.63, 1.38))):
        jar_s(c, W * x, gy, k)
    D.mascot(c, W * 0.86, H * 1.02, H * 0.95, "shock", "point", -1, 0.6)
    word(c, "$215,900", W * 0.27, H * 0.2, 200, GREEN)
    word(c, "$1.24M?!", W * 0.58, H * 0.42, 210, RED)


def thumb_B(c):
    bgimg(c, "kitchen_table")
    gy = H * 0.98
    jar_s(c, W * 0.42, gy, 2.4)
    D.mascot(c, W * 0.8, gy, H * 0.55, "shock", "point", -1, 0.6)
    word(c, "LEVEL 5", W * 0.78, H * 0.22, 170, NAVY)
    word(c, "$2,539,200", W * 0.72, H * 0.46, 150, RED)


def thumb_C(c):
    bgimg(c, "office")
    gy = H * 0.97
    for k in range(9):
        Z.jar  # noqa
        r = skia.Rect.MakeXYWH(W * 0.08, gy - 70 - k * 70, W * 0.3, 60)
        c.drawRect(r, P(0xFFE9F5E9)); c.drawRect(r, P(INK, 5))
    D.mascot(c, W * 0.5, gy, H * 0.7, "shock", "point", -1, 0.6)
    word(c, "77 YEARS", W * 0.76, H * 0.32, 200, RED)
    word(c, "OF PAY", W * 0.76, H * 0.58, 160, NAVY)


def make():
    os.makedirs("ut", exist_ok=True); out = []
    for k, fn in (("A", thumb_A), ("B", thumb_B), ("C", thumb_C)):
        s = skia.Surface(W, H); c = s.getCanvas(); c.clear(0xFFFFFFFF); fn(c)
        p = f"ut/{NAME}.thumb{k}.png"; s.makeImageSnapshot().resize(1280, 720).save(p, skia.kPNG); out.append(p)
    return out


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    Z.enable()
    print(make())

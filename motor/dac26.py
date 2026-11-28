"""Day After Court 26 nov – "Your Life at Every Level of a Rental Car Crash in Mexico" (Cancún, Quintana Roo).

Laddas av run_new.py (CHAN=dac, enable()). Registrerar allt här, ändrar inga delade filer.
Platser: roundabout (ljus rondell, palmer, fontän, turkos himmel), rental_counter (flygplatsens hyrdisk),
  police_truck_back (polisens pickup bakifrån, metallbänk), fiscalia_outside (låg betongbyggnad, skylt),
  fiscalia_hall (korridor med bänkar), holding_room (väntrum, bänk, väggklocka), visit_room (besöksrum),
  fiscalia_office (skrivbord, pärmar), sister_kitchen (ljust kök i USA), airplane (kabin, fönster).
Rekvisita: rental_car (vit, dent), taxi (vit/grön, dashcam + blink), police_truck (pickup, ljusbalk),
  contract (gult kontrakt title/tag), key_tag, wall_clock (time), clipboard, notepad (text), sign (text), frame (text).
Bifigurer: white/green/navy/purple + cap. Ljud: crash (mjuk), siren, paper. Inga logotyper, inget våld.
"""
import math, random
import numpy as np
import skia
import engine as E
from engine import W, H
import qmday as D
import qm_thumb as Q
import chanstyle as CS
import dacli2 as L
from qm_thumb import P, path, shape, rrect, INK, BANGERS
from dacli2 import _txt, _sign, _floor, _clock

RED = 0xFFD62A2A
YEL = 0xFFF2C230
TAXI_G = 0xFF1E9E6A


def _lin(c, x0, y0, x1, y1, cols, rect=None):
    sh = skia.GradientShader.MakeLinear([(x0, y0), (x1, y1)], cols)
    c.drawRect(rect or skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh, AntiAlias=True))


def _glow(c, x, y, r, col):
    sh = skia.GradientShader.MakeRadial((x, y), r, [col, col & 0x00FFFFFF])
    c.drawCircle(x, y, r, skia.Paint(Shader=sh, AntiAlias=True))


def _palm(c, x, base, h, lean=0.06):
    top = (x + h * lean, base - h)
    c.drawPath(path([(x - 14, base), (x + 14, base), (top[0] + 7, top[1]), (top[0] - 7, top[1])]), P(0xFF9C7A52))
    c.drawPath(path([(x - 14, base), (top[0] - 7, top[1]), (top[0] + 7, top[1]), (x + 14, base)]), P(INK, 4))
    for a in range(7):
        ang = math.pi + a * math.pi / 6
        ex, ey = top[0] + math.cos(ang) * h * 0.42, top[1] + math.sin(ang) * h * 0.2 + h * 0.12
        mx, my = top[0] + math.cos(ang) * h * 0.22, top[1] - h * 0.06
        p = skia.Path(); p.moveTo(*top); p.quadTo(mx, my - 30, ex, ey); p.quadTo(mx, my + 20, *top)
        c.drawPath(p, P(0xFF3E9A4A)); c.drawPath(p, P(INK, 3))
    c.drawCircle(top[0], top[1] + 10, 14, P(0xFF7A5A32))


def _sky(c, y1=0.62):
    _lin(c, 0, 0, 0, H * y1, [0xFF3FC6D8, 0xFFBFEFF2])
    c.drawCircle(W * 0.88, H * 0.12, 70, P(0xFFFFF4C2)); _glow(c, W * 0.88, H * 0.12, 220, 0x66FFF4C2)
    for (cx, cy, s) in ((0.18, 0.12, 1.0), (0.52, 0.08, 0.8), (0.7, 0.2, 0.6)):
        for dx, dy, r in ((0, 0, 50), (55, 10, 40), (-55, 12, 38), (25, -25, 42)):
            c.drawCircle(W * cx + dx * s * 1.6, H * cy + dy * s, r * s * 1.4, P(0xFFFFFFFF))


# ================================================================== platser
def bg_roundabout(c):
    _sky(c, 0.6)
    # låga vita/korallfärgade hus och hotell vid horisonten
    rnd = random.Random(26)
    cols = (0xFFF6EFE2, 0xFFF2C9A8, 0xFFE9F1F2, 0xFFF4DCA0)
    for k in range(9):
        x = k * W / 8 - 60; h = rnd.uniform(0.1, 0.24) * H
        c.drawRect(skia.Rect.MakeXYWH(x, H * 0.5 - h, W / 8 - 30, h), P(cols[k % 4]))
        c.drawRect(skia.Rect.MakeXYWH(x, H * 0.5 - h, W / 8 - 30, h), P(0x33000000, 3))
        for j in range(int(h // 55)):
            c.drawRect(skia.Rect.MakeXYWH(x + 30, H * 0.5 - h + 18 + j * 55, 50, 26), P(0xFF8FD3E8))
    for k in range(7):
        _palm(c, W * (0.04 + k * 0.155), H * 0.52, H * rnd.uniform(0.22, 0.3), rnd.uniform(-0.08, 0.08))
    c.drawRect(skia.Rect.MakeXYWH(0, H * 0.5, W, H * 0.03), P(0xFF7DBA5A))        # gräsremsa
    _lin(c, 0, H * 0.53, 0, H, [0xFF9097A0, 0xFF7C838C], skia.Rect.MakeXYWH(0, H * 0.53, W, H * 0.47))
    c.drawLine(0, H * 0.53, W, H * 0.53, P(INK, 5))
    # rondellens mittö (ellips i perspektiv) med fontän och palm
    cx, cy = W * 0.5, H * 0.6
    c.drawOval(skia.Rect.MakeXYWH(cx - 520, cy - 70, 1040, 150), P(0xFFF2F2EE))
    c.drawOval(skia.Rect.MakeXYWH(cx - 500, cy - 62, 1000, 134), P(0xFF7CC26A))
    c.drawOval(skia.Rect.MakeXYWH(cx - 520, cy - 70, 1040, 150), P(INK, 5))
    c.drawOval(skia.Rect.MakeXYWH(cx - 170, cy - 40, 340, 70), P(0xFFE6E1D6)); c.drawOval(skia.Rect.MakeXYWH(cx - 170, cy - 40, 340, 70), P(INK, 4))
    c.drawOval(skia.Rect.MakeXYWH(cx - 140, cy - 32, 280, 50), P(0xFF4FC3E0))
    for k in range(5):
        a = -0.5 + k * 0.25
        p = skia.Path(); p.moveTo(cx, cy - 20); p.quadTo(cx + a * 200, cy - 200, cx + a * 330, cy - 10)
        c.drawPath(p, P(0xCCFFFFFF, 7))
    rrect(c, cx - 14, cy - 150, 28, 130, 8, 0xFFE6E1D6, 4)
    for side in (-1, 1):
        _palm(c, cx + side * 360, cy + 10, H * 0.2, side * 0.05)
    # vägmarkeringar
    for k in range(0, W, 240):
        c.drawRect(skia.Rect.MakeXYWH(k, H * 0.93, 130, 12), P(0xFFF7F7F2))
    c.drawRect(skia.Rect.MakeXYWH(0, H * 0.74, W, 8), P(0xFFF2D24A))


def bg_rental_counter(c):
    c.drawRect(skia.Rect.MakeWH(W, H), P(0xFFF4F1EA))
    c.drawRect(skia.Rect.MakeXYWH(0, 0, W, H * 0.08), P(0xFFE2DED4))
    for k in range(5):
        rrect(c, W * (0.06 + k * 0.2), H * 0.025, 240, 24, 6, 0xFFFFFFF4, 3)
    # stora fönster mot flygplatsen
    _lin(c, 0, H * 0.12, 0, H * 0.46, [0xFF5FD0E0, 0xFFD8F4F6], skia.Rect.MakeXYWH(0, H * 0.12, W, H * 0.34))
    for k in range(6):
        c.drawLine(k * W / 5, H * 0.12, k * W / 5, H * 0.46, P(0xFF9AA3AD, 10))
    _palm(c, W * 0.15, H * 0.46, H * 0.18); _palm(c, W * 0.82, H * 0.46, H * 0.2)
    shape(c, [(W * 0.4, H * 0.36), (W * 0.62, H * 0.33), (W * 0.66, H * 0.35), (W * 0.42, H * 0.38)], 0xFFFFFFFF, 3)  # flygplan långt bort
    _sign(c, W * 0.3, H * 0.15, W * 0.4, H * 0.08, "CAR RENTAL", 0xFF2F7D4A)
    # disk
    rrect(c, W * 0.2, H * 0.5, W * 0.6, H * 0.2, 8, 0xFFE07A4A, 5)
    c.drawRect(skia.Rect.MakeXYWH(W * 0.2, H * 0.5, W * 0.6, 22), P(0xFFF4F1EA))
    for k in range(3):
        _sign(c, W * (0.25 + k * 0.19), H * 0.56, W * 0.12, H * 0.05, ("ARRIVALS", "RETURNS", "INSURANCE")[k], 0xFF1F2A44, size=34)
    _floor(c, H * 0.7, 0xFFDCD6C8)


def bg_police_truck_back(c):
    _sky(c, 0.55)
    for k in range(5):
        _palm(c, W * (0.08 + k * 0.22), H * 0.55, H * 0.24)
    _lin(c, 0, H * 0.55, 0, H, [0xFF9097A0, 0xFF7C838C], skia.Rect.MakeXYWH(0, H * 0.55, W, H * 0.45))
    c.drawLine(0, H * 0.55, W, H * 0.55, P(INK, 5))
    # pickupens flak bakifrån i stort format
    bx, by, bw = W * 0.22, H * 0.86, W * 0.56
    rrect(c, bx, by - 360, bw, 360, 14, 0xFF22345A, 6)                          # flakkant
    c.drawRect(skia.Rect.MakeXYWH(bx + 30, by - 330, bw - 60, 230), P(0xFF3A4660))
    rrect(c, bx + 60, by - 270, bw - 120, 46, 8, 0xFFB0B5BC, 4)                   # metallbänk
    for k in range(4):
        c.drawLine(bx + 100 + k * (bw - 200) / 3, by - 224, bx + 100 + k * (bw - 200) / 3, by - 120, P(0xFF8A949E, 10))
    rrect(c, bx + 40, by - 580, bw - 80, 230, 16, 0xFF2A2D33, 6)                  # hytt
    c.drawRect(skia.Rect.MakeXYWH(bx + 90, by - 550, bw - 180, 150), P(0xFFA9DBF2))
    rrect(c, bx + bw / 2 - 130, by - 620, 130, 36, 8, RED, 4); rrect(c, bx + bw / 2, by - 620, 130, 36, 8, 0xFF2F5FA8, 4)
    _glow(c, bx + bw / 2 - 65, by - 602, 160, 0x55FF4040); _glow(c, bx + bw / 2 + 65, by - 602, 160, 0x554060FF)
    for wx in (bx + 70, bx + bw - 70):
        c.drawRect(skia.Rect.MakeXYWH(wx - 60, by - 90, 120, 90), P(0xFF26262C))
    c.drawRect(skia.Rect.MakeXYWH(bx + 20, by - 110, 60, 40), P(RED)); c.drawRect(skia.Rect.MakeXYWH(bx + bw - 80, by - 110, 60, 40), P(RED))


def bg_fiscalia_outside(c):
    _sky(c, 0.6)
    for k in range(4):
        _palm(c, W * (0.05 + k * 0.3), H * 0.62, H * 0.3)
    c.drawRect(skia.Rect.MakeXYWH(W * 0.12, H * 0.28, W * 0.76, H * 0.34), P(0xFFD9D4C8))
    c.drawRect(skia.Rect.MakeXYWH(W * 0.12, H * 0.28, W * 0.76, H * 0.34), P(INK, 5))
    c.drawRect(skia.Rect.MakeXYWH(W * 0.12, H * 0.28, W * 0.76, 30), P(0xFFB9B2A4))
    for k in range(6):
        c.drawRect(skia.Rect.MakeXYWH(W * (0.16 + k * 0.12), H * 0.4, W * 0.07, H * 0.1), P(0xFF8FB8D8))
        c.drawRect(skia.Rect.MakeXYWH(W * (0.16 + k * 0.12), H * 0.4, W * 0.07, H * 0.1), P(INK, 3))
    rrect(c, W * 0.45, H * 0.44, W * 0.1, H * 0.18, 4, 0xFF6E737C, 5)
    _sign(c, W * 0.3, H * 0.31, W * 0.4, H * 0.07, "FISCALÍA GENERAL", 0xFF1F2A44)
    _lin(c, 0, H * 0.62, 0, H, [0xFFCFC9BC, 0xFFB9B2A4], skia.Rect.MakeXYWH(0, H * 0.62, W, H * 0.38))
    c.drawLine(0, H * 0.62, W, H * 0.62, P(INK, 5))


def _concrete_room(c, wall=0xFFE4E0D6, floor=0xFFB9B5AC):
    c.drawRect(skia.Rect.MakeWH(W, H), P(wall))
    for y in range(int(H * 0.1), int(H * 0.64), 70):
        c.drawLine(0, y, W, y, P(0x10000000, 3))
    for k in range(3):
        rrect(c, W * (0.15 + k * 0.3), H * 0.02, 260, 26, 6, 0xFFFFFFF4, 3)
        _glow(c, W * (0.15 + k * 0.3) + 130, H * 0.06, 260, 0x30FFF6D8)
    _floor(c, H * 0.64, floor)


def bg_fiscalia_hall(c):
    _concrete_room(c, 0xFFE9E5DA)
    for k in range(4):
        rrect(c, W * (0.05 + k * 0.25), H * 0.2, W * 0.12, H * 0.44, 4, 0xFF8D7458, 5)
        c.drawCircle(W * (0.05 + k * 0.25) + W * 0.1, H * 0.44, 9, P(0xFFE9C46A))
    _sign(c, W * 0.35, H * 0.1, W * 0.3, H * 0.06, "MINISTERIO PÚBLICO", 0xFF1F2A44, size=40)
    rrect(c, W * 0.6, H * 0.52, W * 0.32, 26, 6, 0xFFB0B5BC, 4)               # bänk
    for lx in (W * 0.63, W * 0.89):
        c.drawLine(lx, H * 0.53, lx, H * 0.64, P(INK, 7))


def bg_holding_room(c):
    _concrete_room(c, 0xFFE6E2D6)
    Q.window(c, W * 0.07, H * 0.12, W * 0.14, H * 0.16)
    for k in range(8):
        c.drawLine(W * 0.07 + k * W * 0.02, H * 0.12, W * 0.07 + k * W * 0.02, H * 0.28, P(0xFF6E737C, 6))
    rrect(c, W * 0.12, H * 0.5, W * 0.76, 30, 6, 0xFFB0B5BC, 5)
    for lx in (W * 0.16, W * 0.5, W * 0.84):
        c.drawLine(lx, H * 0.51, lx, H * 0.64, P(INK, 8))
    rrect(c, W * 0.8, H * 0.43, 34, 70, 10, 0xAA8FD3E8, 3)                      # vattenflaska


def bg_visit_room(c):
    _concrete_room(c, 0xFFE9EEF0)
    rrect(c, W * 0.25, H * 0.46, W * 0.5, 30, 6, 0xFFC9B79A, 5)
    for lx in (W * 0.28, W * 0.72):
        c.drawLine(lx, H * 0.47, lx, H * 0.64, P(INK, 8))
    rrect(c, W * 0.4, H * 0.12, W * 0.2, H * 0.22, 6, 0xFF8FB8D8, 5)
    _sign(c, W * 0.06, H * 0.12, W * 0.2, H * 0.06, "VISITAS", 0xFF2F7D4A, size=40)


def bg_fiscalia_office(c):
    _concrete_room(c, 0xFFEDE7D8, 0xFFB7AE9C)
    for k in range(3):                                                          # hyllor med pärmar
        x0 = W * (0.04 + k * 0.08)
        rrect(c, x0, H * 0.16, W * 0.07, H * 0.48, 4, 0xFF8D7458, 4)
        for j in range(4):
            for b in range(4):
                col = (0xFF2F5FA8, 0xFFD62A2A, 0xFFE9B23A, 0xFF2BA39A)[(j + b + k) % 4]
                c.drawRect(skia.Rect.MakeXYWH(x0 + 10 + b * 30, H * 0.18 + j * H * 0.11, 24, H * 0.09), P(col))
    Q.window(c, W * 0.7, H * 0.12, W * 0.2, H * 0.22)
    _palm(c, W * 0.8, H * 0.34, H * 0.12)
    c.drawRect(skia.Rect.MakeXYWH(W * 0.3, H * 0.08, W * 0.12, H * 0.08), P(0xFFF4F1EA))
    c.drawRect(skia.Rect.MakeXYWH(W * 0.3, H * 0.08, W * 0.12, H * 0.08), P(INK, 4))
    rrect(c, W * 0.34, H * 0.5, W * 0.48, 30, 6, 0xFF8B5A2B, 5)                 # skrivbord
    rrect(c, W * 0.36, H * 0.53, W * 0.44, H * 0.11, 4, 0xFF9C6A3B, 4)


def bg_sister_kitchen(c):
    c.drawRect(skia.Rect.MakeWH(W, H), P(0xFFF4ECDF))
    Q.window(c, W * 0.06, H * 0.1, W * 0.2, H * 0.3)
    for k in range(4):
        rrect(c, W * (0.32 + k * 0.16), H * 0.06, W * 0.14, H * 0.2, 6, 0xFF6FA8C8, 5)
    rrect(c, W * 0.3, H * 0.46, W * 0.7, H * 0.18, 4, 0xFFF4F1EA, 5)
    c.drawRect(skia.Rect.MakeXYWH(W * 0.3, H * 0.46, W * 0.7, 18), P(0xFF8D949C))
    for k in range(4):
        rrect(c, W * (0.33 + k * 0.17), H * 0.5, W * 0.13, H * 0.12, 4, 0xFF8FC0DA, 4)
    c.drawCircle(W * 0.44, H * 0.4, 30, P(0xFF5FA84A))
    rrect(c, W * 0.55, H * 0.37, 110, 90, 12, 0xFFF2F2EE, 4)                   # kaffebryggare
    _floor(c, H * 0.64, 0xFFC79E6E)


def bg_airplane(c):
    c.drawRect(skia.Rect.MakeWH(W, H), P(0xFFEFEDE8))
    for k in range(4):                                                         # fönster med himmel
        x = W * (0.1 + k * 0.22)
        rrect(c, x, H * 0.16, W * 0.1, H * 0.2, 60, 0xFFD8D4CC, 5)
        c.save(); clip = skia.Path(); clip.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 14, H * 0.16 + 14, W * 0.1 - 28, H * 0.2 - 28), 46, 46)); c.clipPath(clip, doAntiAlias=True)
        _lin(c, 0, H * 0.16, 0, H * 0.36, [0xFF3FC6D8, 0xFFFFFFFF], skia.Rect.MakeXYWH(x, H * 0.16, W * 0.1, H * 0.2))
        c.drawCircle(x + 60, H * 0.3, 40, P(0xFFFFFFFF)); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(0, H * 0.04, W, H * 0.06), P(0xFFDCD8CF))
    for k in range(3):                                                         # sätesrygg
        rrect(c, W * (0.08 + k * 0.32), H * 0.4, W * 0.22, H * 0.3, 30, 0xFF2F5FA8, 5)
        rrect(c, W * (0.1 + k * 0.32), H * 0.36, W * 0.18, H * 0.08, 20, 0xFFE9E5DA, 4)
    _floor(c, H * 0.7, 0xFF8D949C)


D.BGS.update({"roundabout": bg_roundabout, "rental_counter": bg_rental_counter, "police_truck_back": bg_police_truck_back,
              "fiscalia_outside": bg_fiscalia_outside, "fiscalia_hall": bg_fiscalia_hall, "holding_room": bg_holding_room,
              "visit_room": bg_visit_room, "fiscalia_office": bg_fiscalia_office, "sister_kitchen": bg_sister_kitchen,
              "airplane": bg_airplane})


# ================================================================== rekvisita
def rental_car(c, x, gy, dent=False, s=520):
    D.car(c, x - s * 0.575, gy, s, 0xFFF6F6F4)
    if dent:
        fx = x + s * 0.55
        c.drawPath(path([(fx, gy - s * 0.3), (fx - 30, gy - s * 0.24), (fx - 10, gy - s * 0.18), (fx - 36, gy - s * 0.12)], close=False), P(INK, 6))
        for k in range(3):
            c.drawLine(fx + 10, gy - s * (0.32 - k * 0.06), fx + 40, gy - s * (0.34 - k * 0.07), P(INK, 4))


def taxi(c, x, gy, t, dashcam=False, blink=False, s=520, small=False):
    if small:
        s = 300
    x0 = x - s * 0.575
    D.car(c, x0, gy, s, 0xFFF6F6F4)
    c.drawRect(skia.Rect.MakeXYWH(x0 + s * 0.02, gy - s * 0.24, s * 1.11, s * 0.06), P(TAXI_G))      # grön rand
    rrect(c, x0 + s * 0.52, gy - s * 0.62, s * 0.18, s * 0.08, 6, TAXI_G, 4)                          # taklykta
    _txt(c, "TAXI", x0 + s * 0.61, gy - s * 0.555, s * 0.06, 0xFFFFFFFF)
    # intryckt bakre stötfångare (vänster ände = bak)
    c.drawPath(path([(x0 + s * 0.0, gy - s * 0.3), (x0 + s * 0.04, gy - s * 0.24), (x0 + s * 0.01, gy - s * 0.17)], close=False), P(INK, 6))
    if dashcam or blink:
        cx, cy = x0 + s * 0.8, gy - s * 0.46
        rrect(c, cx - 14, cy - 10, 28, 20, 4, 0xFF2A2D33, 3)
        on = (not blink) or (int(t * 2) % 4 == 0) or (t % 2.0 < 0.35)
        if on:
            c.drawCircle(cx + 6, cy, 7, P(0xFFFF3030)); _glow(c, cx + 6, cy, 46, 0x99FF3030)


def police_truck(c, x, gy, t, door_open=False, s=560):
    x0 = x - s * 0.6
    c.drawOval(skia.Rect.MakeXYWH(x0, gy - s * 0.05, s * 1.25, s * 0.1), P(0x33000000))
    shape(c, [(x0, gy - s * 0.1), (x0, gy - s * 0.34), (x0 + s * 0.62, gy - s * 0.34), (x0 + s * 0.68, gy - s * 0.62),
              (x0 + s * 1.02, gy - s * 0.62), (x0 + s * 1.2, gy - s * 0.36), (x0 + s * 1.22, gy - s * 0.1)], 0xFF22345A, 6)
    c.drawRect(skia.Rect.MakeXYWH(x0 + s * 0.02, gy - s * 0.3, s * 0.58, s * 0.06), P(0xFFF4F4F4))
    shape(c, [(x0 + s * 0.72, gy - s * 0.38), (x0 + s * 0.75, gy - s * 0.56), (x0 + s * 0.98, gy - s * 0.56), (x0 + s * 1.12, gy - s * 0.38)], 0xFFA9DBF2, 4)
    ph = int(t * 4) % 2
    rrect(c, x0 + s * 0.74, gy - s * 0.69, s * 0.12, s * 0.06, 5, RED, 3); rrect(c, x0 + s * 0.86, gy - s * 0.69, s * 0.12, s * 0.06, 5, 0xFF2F5FA8, 3)
    _glow(c, x0 + s * (0.8 if ph else 0.92), gy - s * 0.66, s * 0.3, 0x77FF4040 if ph else 0x774060FF)
    if door_open:
        shape(c, [(x0 + s * 1.0, gy - s * 0.36), (x0 + s * 1.34, gy - s * 0.42), (x0 + s * 1.34, gy - s * 0.12), (x0 + s * 1.0, gy - s * 0.1)], 0xFF22345A, 5)
    for wx in (x0 + s * 0.22, x0 + s * 1.0):
        c.drawCircle(wx, gy - s * 0.1, s * 0.12, P(0xFF26262C)); c.drawCircle(wx, gy - s * 0.1, s * 0.055, P(0xFFC9CDD2))


def contract(c, x, gy, title="RENTAL AGREEMENT", tag=None):
    c.save(); c.rotate(-5, x, gy - 320)
    rrect(c, x - 170, gy - 560, 340, 440, 6, 0xFFF7E27A, 6)
    f = skia.Font(BANGERS, 46)
    while f.measureText(title) > 300 and f.getSize() > 14:
        f.setSize(f.getSize() - 1)
    c.drawString(title, x - f.measureText(title) / 2, gy - 490, f, P(INK))
    for j in range(8):
        c.drawLine(x - 130, gy - 440 + j * 34, x + 130 - (j % 3) * 40, gy - 440 + j * 34, P(0x55000000, 5))
    c.drawLine(x - 120, gy - 160, x + 40, gy - 160, P(INK, 4))
    c.restore()
    if tag:
        D.tag(c, x + 80, gy - 600, tag)


def key_tag(c, x, gy, text="#27"):
    cx, cy = x, gy - 330
    c.drawCircle(cx, cy - 90, 34, P(INK, 7))
    for k, off in enumerate((-30, 10)):
        shape(c, [(cx + off, cy - 60), (cx + off + 24, cy - 60), (cx + off + 20, cy + 60), (cx + off + 4, cy + 60)], 0xFFC9CDD2, 4)
    rrect(c, cx - 80, cy - 40, 160, 200, 20, 0xFFF2C230, 5)
    _txt(c, text, cx, cy + 90, 80)


def wall_clock(c, x, gy, time="2:31"):
    try:
        hh, mm = [int(v) for v in time.split(":")]
    except Exception:
        hh, mm = 2, 31
    _clock(c, x, gy - 560, 110, hh, mm // 5 if mm > 12 else mm)


def clipboard(c, x, gy):
    rrect(c, x - 150, gy - 560, 300, 400, 10, 0xFF9C6A3B, 6)
    rrect(c, x - 125, gy - 530, 250, 350, 4, 0xFFFFFFFF, 4)
    rrect(c, x - 60, gy - 580, 120, 50, 8, 0xFFB0B5BC, 4)
    for j in range(7):
        c.drawLine(x - 100, gy - 480 + j * 40, x + 100 - (j % 2) * 50, gy - 480 + j * 40, P(0x55000000, 5))


def notepad(c, x, gy, text=""):
    rrect(c, x - 150, gy - 540, 300, 380, 6, 0xFFFFF7C8, 6)
    for j in range(9):
        c.drawLine(x - 130, gy - 470 + j * 36, x + 130, gy - 470 + j * 36, P(0x332F5FA8, 3))
    c.drawRect(skia.Rect.MakeXYWH(x - 150, gy - 540, 300, 30), P(RED))
    f = skia.Font(BANGERS, 70)
    while f.measureText(text) > 260 and f.getSize() > 14:
        f.setSize(f.getSize() - 1)
    c.drawString(text, x - f.measureText(text) / 2, gy - 360, f, P(RED))


def sign(c, x, gy, text=""):
    f = skia.Font(BANGERS, 60); tw = max(300, f.measureText(text) + 60)
    c.drawLine(x - tw * 0.35, gy - 320, x - tw * 0.35, gy, P(0xFF6E737C, 12))
    c.drawLine(x + tw * 0.35, gy - 320, x + tw * 0.35, gy, P(0xFF6E737C, 12))
    rrect(c, x - tw / 2, gy - 470, tw, 150, 10, 0xFF1F2A44, 6)
    c.drawString(text, x - f.measureText(text) / 2, gy - 375, f, P(0xFFFFFFFF))


def frame(c, x, gy, text=""):
    rrect(c, x - 200, gy - 600, 400, 300, 8, 0xFF8B5A2B, 10)
    c.drawRect(skia.Rect.MakeXYWH(x - 175, gy - 575, 350, 250), P(0xFFFFFFFF))
    f = skia.Font(BANGERS, 110)
    while f.measureText(text) > 320 and f.getSize() > 14:
        f.setSize(f.getSize() - 1)
    c.drawString(text, x - f.measureText(text) / 2, gy - 410, f, P(0xFF1E8A3C))


_prop0 = None


def prop2(c, t, pr, gy):
    k = pr.get("type"); x = W * pr.get("x", 0.6)
    if k == "rental_car":
        rental_car(c, x, gy, pr.get("dent"))
    elif k == "taxi":
        taxi(c, x, gy, t, pr.get("dashcam"), pr.get("blink"), small=pr.get("small"))
    elif k == "police_truck":
        police_truck(c, x, gy, t, pr.get("door_open"))
    elif k == "contract":
        contract(c, x, gy, pr.get("title", "RENTAL AGREEMENT"), pr.get("tag"))
    elif k == "key_tag":
        key_tag(c, x, gy, pr.get("text", "#27"))
    elif k == "wall_clock":
        wall_clock(c, x, gy, pr.get("time", "2:31"))
    elif k == "clipboard":
        clipboard(c, x, gy)
    elif k == "notepad":
        notepad(c, x, gy, pr.get("text", ""))
    elif k == "sign":
        sign(c, x, gy, pr.get("text", ""))
    elif k == "frame":
        frame(c, x, gy, pr.get("text", ""))
    else:
        _prop0(c, t, pr, gy)


_held0 = None


def held(c, x, y, s, what, t):
    if what == "contract":
        rrect(c, x - s * 0.1, y - s * 0.14, s * 0.2, s * 0.26, 4, 0xFFF7E27A, s * 0.01)
        for j in range(5):
            c.drawLine(x - s * 0.07, y - s * 0.09 + j * s * 0.04, x + s * 0.07, y - s * 0.09 + j * s * 0.04, P(0x55000000, s * 0.008))
    else:
        _held0(c, x, y, s, what, t)


# ------------------------------------------------------------------ ljud: crash (mjuk), siren, paper
def _sfx_wrap(orig):
    def sfx(kind, sr=24000):
        rng = np.random.default_rng(26)
        if kind == "crash":
            n = int(0.6 * sr); t = np.arange(n) / sr
            th = orig("thud", sr); x = rng.standard_normal(n) * np.exp(-t / 0.12) * 0.35
            x[: len(th)] += th[:n]
            return (x * 0.8).astype(np.float32)
        if kind == "siren":
            n = int(1.6 * sr); t = np.arange(n) / sr
            f = 700 + 250 * np.sin(2 * np.pi * 1.2 * t)
            ph = 2 * np.pi * np.cumsum(f) / sr
            return (np.sin(ph) * 0.18 * np.minimum(1, t / 0.2) * np.minimum(1, (1.6 - t) / 0.3)).astype(np.float32)
        if kind == "paper":
            n = int(0.35 * sr); t = np.arange(n) / sr
            x = rng.standard_normal(n); x = x - np.convolve(x, np.ones(8) / 8, "same")
            return (x * np.sin(np.pi * t / 0.35) * 0.35).astype(np.float32)
        return orig(kind, sr)
    return sfx


_enabled = False


def enable():
    global _enabled, _prop0, _held0
    if _enabled:
        return
    _enabled = True
    _prop0, _held0 = CS.prop2, CS.held
    CS.prop2 = prop2
    CS.held = held
    CS.SHIRTS.update({"white": 0xFFF6F6F4, "green": 0xFF2F9A5A, "navy": 0xFF22345A, "purple": 0xFF7A4FB0, "teal": 0xFF2BA39A})
    import tempo
    if not getattr(tempo.sfx, "_dac26", False):
        tempo.sfx = _sfx_wrap(tempo.sfx); tempo.sfx._dac26 = True

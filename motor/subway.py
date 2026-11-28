"""Last Shift – tunnelbanan (manus ls-2026-11-27, 'The Last Subway Train: Trapped Underground For 100 Days').
Platser: escalator_hall, platform, mezzanine, train_cab, tunnel, breaker_room, pump_room, crew_room,
emergency_exit, portal, street, subway_map.
Zombieregel: de kan inte gå nedför trappor – bara åka eller falla. I escalator_hall ritas de döda PÅ den
diagonala rulltrappan: riding=true glider med stegen, annars står de fast vid översta steget.
Ljus miljö: kallt vitt kakel + grönt band, natt = blått, aldrig svart. Laddas av run_ls.py EFTER hotel."""
import math, random, json
import skia
import engine as E
from engine import W, H, fill, ink, box, line, poly
from mine import _p, _grad, _glow, _silhouette, _sign
import prison as P

INK = E.INK
GROUND = P.GROUND
TILE = 0xFFEEF1EE
TILE_N = 0xFF5E6E86
GREEN = 0xFF2E8B57
RED = 0xFFD8342A
YEL = 0xFFF2C230

# rulltrappans diagonal (escalator_hall): övre vänstra hörnet -> golvet till höger om mitten
ESC_TOP = (W * 0.05, H * 0.22)
ESC_BOT = (W * 0.60, GROUND)


def _n(v):
    return bool(v.get("night")) and not v.get("day") is True


def _dim(v):
    return v.get("station_lights") in ("off", "battery") or v.get("tunnel_lights") == "off"


def _tiles(c, v, y0=0, y1=None, band=True):
    y1 = GROUND if y1 is None else y1
    base = TILE_N if _n(v) else TILE
    if _dim(v):
        base = 0xFF4A5874
    fill(c, skia.Rect.MakeXYWH(0, y0, W, y1 - y0), base)
    lc = 0x22000000
    for k in range(0, int(W), 64):
        line(c, k, y0, k, y1, 2, lc)
    for k in range(int(y0), int(y1), 40):
        line(c, 0, k, W, k, 2, lc)
    if band:
        fill(c, skia.Rect.MakeXYWH(0, y0 + (y1 - y0) * 0.42, W, 34), GREEN)
        line(c, 0, y0 + (y1 - y0) * 0.42, W, y0 + (y1 - y0) * 0.42, 3)


def _floor(c, v, col=0xFFB9BDC2, col_n=0xFF6C7686):
    fill(c, skia.Rect.MakeXYWH(0, GROUND, W, H - GROUND), col_n if _n(v) else col)
    for k in range(0, int(W), 120):
        line(c, k, GROUND, k - 60, H, 2, 0x18000000)
    line(c, 0, GROUND, W, GROUND, 5)


def _tubes(c, v, y=H * 0.07, n=5):
    st = v.get("station_lights", "on")
    on = st == "on" and not v.get("tunnel_lights") == "off"
    for k in range(n):
        x = W * (0.1 + 0.8 * k / max(1, n - 1)) - 110
        r = skia.Rect.MakeXYWH(x, y, 220, 22)
        fill(c, r, 0xFFFDFDF2 if on else (0xFFBFB98A if st == "battery" else 0xFF7C8494)); ink(c, r, 3)
        if on:
            _glow(c, x + 110, y + 30, 260, 0x44FFFFF0)
        elif st == "battery" and k % 2 == 0:
            _glow(c, x + 110, y + 30, 150, 0x33FFF0A0)


def _emergency(c, v):
    if v.get("emergency_lights") or v.get("station_lights") in ("off", "battery"):
        for x in (W * 0.06, W * 0.9):
            box(c, x, H * 0.16, 100, 30, 0xFFEFEFEF, 3, 6)
            for k in (x + 20, x + 80):
                c.drawCircle(k, H * 0.16 + 15, 12, _p(0xFFFFF39A)); _glow(c, k, H * 0.16 + 40, 120, 0x44FFF39A)


def _flash(c, v, x0=W * 0.74, y0=H * 0.6, x1=W * 0.3, y1=H * 0.62, w=300):
    if v.get("flashlight") or v.get("headlamp"):
        p = poly([(x0, y0), (x1, y1 - w / 2), (x1, y1 + w / 2)], close=True)
        fill(c, p, 0x44FFF6C8)
        _glow(c, x1, y1, w * 0.8, 0x33FFF6C8)


def _people(c, t, n, x0, x1, gy, s, seed=5):
    rnd = random.Random(seed)
    cols = [0xFFE07B39, 0xFF5C8DBF, 0xFF8C6BB1, 0xFFE8E8E8, 0xFF3FA07A, 0xFFD9A441]
    for i in range(n):
        x = W * (x0 + (x1 - x0) * (i + 0.5) / n) + rnd.uniform(-20, 20)
        E.stickman(c, x, gy - (i % 2) * 14, s * rnd.uniform(0.85, 1.0), vest=None, hat=None,
                   outfit=cols[i % len(cols)], face=-1 if i % 2 else 1, arms="down")


def _clock(c, v, x=W * 0.5, y=H * 0.2):
    if v.get("clock"):
        r = skia.Rect.MakeXYWH(x - 130, y, 260, 90); fill(c, r, 0xFF151A22, 10); ink(c, r, 4, rx=10)
        E.draw_text(c, str(v["clock"]), x, y + 70, E.font(E.FONT_BLACK, 64), color=0xFFFF5A3C)


def _inset(c, v):
    b = v.get("board_inset")
    if b:
        _sign(c, W * 0.74, H * 0.03, str(b), size=34, maxw=W * 0.44)


def _train_side(c, x, y_top, y_bot, v, t=0.0, w=None):
    """Silverfärgad vagn från sidan, x = vänster kant."""
    w = w or W * 1.2
    r = skia.Rect.MakeXYWH(x, y_top, w, y_bot - y_top)
    fill(c, r, 0xFFC9CED6 if not _n(v) else 0xFF8D96A6, 18); ink(c, r, 6, rx=18)
    fill(c, skia.Rect.MakeXYWH(x, y_top + (y_bot - y_top) * 0.72, w, 18), 0xFF2F6FB8)
    lit = not _dim(v) or v.get("cab_lights")
    doors = v.get("doors", "closed")
    dw = 130
    for k in range(int(w // 360) + 1):
        dx = x + 120 + k * 360
        # fönster
        win = skia.Rect.MakeXYWH(dx + dw + 30, y_top + 40, 150, (y_bot - y_top) * 0.36)
        fill(c, win, 0xFFFFF4C8 if lit else 0xFF3A4458, 8); ink(c, win, 4, rx=8)
        # dörrar
        gap = 0 if doors in ("closed", None) else (dw * 0.9 if doors == "open" else dw * (0.3 + 0.25 * math.sin(t * 2) ** 2))
        dr = skia.Rect.MakeXYWH(dx, y_top + 26, dw, y_bot - y_top - 40)
        if gap > 0:
            fill(c, skia.Rect.MakeXYWH(dx + dw / 2 - gap / 2, y_top + 26, gap, y_bot - y_top - 40), 0xFFFFF0B8 if lit else 0xFF2A3242)
        for s_ in (-1, 1):
            half = skia.Rect.MakeXYWH(dx + (0 if s_ < 0 else dw / 2 + gap / 2) - (gap / 2 if s_ < 0 else 0), y_top + 26,
                                      dw / 2, y_bot - y_top - 40)
            fill(c, half, 0xFFB7BEC8); ink(c, half, 3)
            wr = skia.Rect.MakeXYWH(half.left() + 14, y_top + 50, dw / 2 - 28, (y_bot - y_top) * 0.3)
            fill(c, wr, 0xFFFFF4C8 if lit else 0xFF3A4458, 6)


def _track_pit(c, v, t, y0, y1):
    fill(c, skia.Rect.MakeXYWH(0, y0, W, y1 - y0), 0xFF3C4250)
    for k in range(0, int(W), 70):
        box(c, k, y1 - 40, 46, 20, 0xFF6B5440, 2, 3)
    line(c, 0, y1 - 44, W, y1 - 44, 8, 0xFF9AA2AE)
    line(c, 0, y1 - 24, W, y1 - 24, 8, 0xFF9AA2AE)
    if v.get("third_rail") or v.get("track_glow"):
        line(c, 0, y1 - 62, W, y1 - 62, 10, 0xFFE8D25A)
        if v.get("track_glow"):
            for k in range(6):
                _glow(c, W * (0.1 + k * 0.16), y1 - 62, 120, 0x55FFE05A)
            _sign(c, W * 0.2, y0 + 6, "625 VOLTS", size=30, bg=0xFFFFE04A)
    wl = v.get("track_water")
    if wl:
        hh = (y1 - y0) * min(1.0, float(wl))
        fill(c, skia.Rect.MakeXYWH(0, y1 - hh, W, hh), 0x995A9AD0)
        for k in range(8):
            line(c, W * k / 8 + math.sin(t + k) * 20, y1 - hh + 6, W * k / 8 + 80, y1 - hh + 6, 3, 0x88FFFFFF)
    if v.get("phone_on_track"):
        r = skia.Rect.MakeXYWH(W * 0.42, y1 - 40, 60, 26); fill(c, r, 0xFF111111, 5)
        fill(c, skia.Rect.MakeXYWH(W * 0.42 + 6, y1 - 36, 48, 18), 0xFF9FD4FF, 3)
        _glow(c, W * 0.42 + 30, y1 - 28, 90, 0x669FD4FF)


def _arch(c, cx, top, bot, w, col=0xFF141A24):
    p = skia.Path()
    p.moveTo(cx - w / 2, bot); p.lineTo(cx - w / 2, top + w / 2)
    p.arcTo(skia.Rect.MakeXYWH(cx - w / 2, top, w, w), 180, 180, False)
    p.lineTo(cx + w / 2, bot); p.close()
    fill(c, p, col); ink(c, p, 6)
    return p


# ------------------------------------------------------------------ platserna

def _escalator(c, t, v, top=ESC_TOP, bot=ESC_BOT, width=190, people_riding=False):
    (x0, y0), (x1, y1) = top, bot
    dx, dy = x1 - x0, y1 - y0
    L = math.hypot(dx, dy)
    nx, ny = -dy / L, dx / L   # normal (uppåt-höger)
    st = v.get("escalator", "stopped")
    # bärande sida (truss)
    side = poly([(x0, y0 + 40), (x1, y1 + 10), (x1, y1 + 60), (x0 - 30, y0 + 150)], close=True)
    fill(c, side, 0xFF8E96A3 if not _n(v) else 0xFF5A6273); ink(c, side, 5)
    # stegbanan
    band = poly([(x0, y0), (x1, y1), (x1 + nx * -width * 0.0, y1 - width * 0.35), (x0, y0 - width * 0.35)], close=True)
    fill(c, band, 0xFF4A505A)
    off = 0.0
    if st == "down_running":
        off = (t * 0.6) % 1.0
    elif st == "up_running":
        off = (-t * 0.6) % 1.0
    n = 22
    for k in range(n + 1):
        f = (k + off) / n
        if f > 1:
            continue
        sx, sy = x0 + dx * f, y0 + dy * f
        line(c, sx, sy, sx, sy - width * 0.35, 3, 0xFFB8BEC8)
    # balustrader i glas med handledare
    for o, col in ((0, 0x55BFE3FF), (-width * 0.35, 0x55BFE3FF)):
        g = poly([(x0, y0 + o), (x1, y1 + o), (x1, y1 + o - 120), (x0, y0 + o - 120)], close=True)
        fill(c, g, col)
        line(c, x0, y0 + o - 120, x1, y1 + o - 120, 12, 0xFF22262E)
        line(c, x0, y0 + o, x1, y1 + o, 5)
    # övre plan (landning) och kammen
    fill(c, skia.Rect.MakeXYWH(0, y0 - 10, x0 + 30, 26), 0xFF9AA1AC); ink(c, skia.Rect.MakeXYWH(0, y0 - 10, x0 + 30, 26), 4)
    # rörelsepilar
    if st in ("down_running", "up_running"):
        a = 1 if st == "down_running" else -1
        fm = 0.5 + 0.1 * math.sin(t * 3)
        mx, my = x0 + dx * fm, y0 + dy * fm - width * 0.5
        p = poly([(mx, my), (mx - a * 50, my - a * 40 - 10), (mx - a * 20, my - a * 50 + 20)], close=True)
        fill(c, p, YEL); ink(c, p, 3)
    if people_riding:
        for k in range(5):
            f = 0.25 + k * 0.13 - ((t * 0.04) % 0.13 if st == "up_running" else 0)
            sx, sy = x0 + dx * f, y0 + dy * f - width * 0.12
            E.stickman(c, sx, sy, 150, vest=None, hat=None, outfit=[0xFFE07B39, 0xFF5C8DBF, 0xFF8C6BB1, 0xFF3FA07A, 0xFFD9A441][k],
                       face=-1, arms="down")


def _estop(c, v, x=W * 0.70, y=H * 0.5, s=1.0):
    st = v.get("estop")
    post = skia.Rect.MakeXYWH(x - 40 * s, y, 80 * s, GROUND - y); fill(c, post, 0xFFB8BEC8); ink(c, post, 4)
    plate = skia.Rect.MakeXYWH(x - 70 * s, y - 70 * s, 140 * s, 120 * s); fill(c, plate, 0xFFF2C230, 10); ink(c, plate, 5, rx=10)
    E.draw_text(c, "STOP", x, y - 40 * s, E.font(E.FONT_BLACK, int(30 * s)), color=INK)
    r = 38 * s * (0.85 if st == "pressed" else 1.0)
    if st in ("glow", "pressed"):
        _glow(c, x, y + 10 * s, 160 * s, 0x88FF3A2A)
    c.drawCircle(x, y + 10 * s, r, _p(RED)); c.drawCircle(x, y + 10 * s, r, _p(INK, 5))
    if v.get("key_switch"):
        box(c, x + 80 * s, y, 50 * s, 60 * s, 0xFF2E3440, 3, 6)
        c.drawCircle(x + 105 * s, y + 30 * s, 10 * s, _p(YEL))


def bg_escalator_hall(c, t, v):
    _tiles(c, v)
    _tubes(c, v)
    _emergency(c, v)
    if v.get("day"):
        _glow(c, W * 0.06, H * 0.05, 420, 0x66FFF3D0)
    _escalator(c, t, v, people_riding=v.get("crowd") == "people_riding")
    if v.get("stuck_top"):
        P._dead(c, t, 5, ESC_TOP[1] + 4, 170, 0.0, 0.07, look=1, seed=11)
    if v.get("vending") == "tipped":
        c.save(); c.translate(W * 0.46, GROUND - 60); c.rotate(-80)
        box(c, -80, -150, 160, 300, 0xFFD8342A, 5, 8); fill(c, skia.Rect.MakeXYWH(-60, -120, 120, 160), 0xFF9FD4FF)
        c.restore()
    if v.get("crowd_platform") == "people":
        rail = skia.Rect.MakeXYWH(W * 0.86, GROUND - 120, W * 0.14, 12); fill(c, rail, 0xFF6A7280)
        _people(c, t, 3, 0.88, 0.99, GROUND, 170, seed=7)
    _estop(c, v)
    _flash(c, v, W * 0.8, H * 0.58, W * 0.2, H * 0.35)
    _floor(c, v)
    _exit_sign = P._exit
    _exit_sign(c, W * 0.84, H * 0.26)


def bg_platform(c, t, v):
    _tiles(c, v, 0, H * 0.5)
    _tubes(c, v, n=6)
    _emergency(c, v)
    _clock(c, v, W * 0.5, H * 0.18)
    pit0, pit1 = H * 0.5, H * 0.66
    _track_pit(c, v, t, pit0, pit1)
    if v.get("tunnel_mouth"):
        _arch(c, W * 0.88, H * 0.12, pit1, W * 0.22)
        for k in range(int(v.get("headlamps") or 0)):
            hx = W * 0.82 + (k % 3) * 50; hy = H * 0.38 + (k // 3) * 40
            c.drawCircle(hx, hy, 10, _p(0xFFFFF6C8)); _glow(c, hx, hy, 60, 0x88FFF6C8)
    if v.get("train_parked"):
        _train_side(c, -W * 0.1, H * 0.2, pit1 - 6, v, t, w=W * 0.9)
    # perrongen
    fill(c, skia.Rect.MakeXYWH(0, pit1, W, GROUND - pit1), 0xFF8A919C if not _n(v) else 0xFF5E6676)
    fill(c, skia.Rect.MakeXYWH(0, pit1, W, 22), YEL)
    for k in range(0, int(W), 30):
        c.drawCircle(k + 15, pit1 + 11, 4, _p(0xFFB88A10))
    line(c, 0, pit1, W, pit1, 4)
    if v.get("crowd") == "people":
        _people(c, t, 7, 0.04, 0.6, GROUND - 10, 190, seed=3)
    _inset(c, v)
    _flash(c, v, W * 0.78, H * 0.6, W * 0.35, H * 0.6)
    _floor(c, v)


def bg_mezzanine(c, t, v):
    _tiles(c, v)
    _tubes(c, v, n=4)
    _emergency(c, v)
    # rulltrappan ner (liten, till vänster)
    _escalator(c, t, v, top=(W * 0.02, H * 0.36), bot=(W * 0.3, GROUND - 40), width=140)
    # spärrar
    if v.get("fare_gates", True):
        for k in range(5):
            gx = W * (0.38 + k * 0.1)
            r = skia.Rect.MakeXYWH(gx, GROUND - 150, 40, 150); fill(c, r, 0xFF9AA1AC, 6); ink(c, r, 4, rx=6)
            fill(c, skia.Rect.MakeXYWH(gx + 8, GROUND - 140, 24, 16), 0xFF6CE08A, 3)
            line(c, gx + 40, GROUND - 90, gx + 90, GROUND - 90, 8, 0xFF5A606C)
    booth = skia.Rect.MakeXYWH(W * 0.86, H * 0.36, W * 0.12, GROUND - H * 0.36); fill(c, booth, 0xFF6B7A8C); ink(c, booth, 5)
    fill(c, skia.Rect.MakeXYWH(W * 0.87, H * 0.4, W * 0.1, H * 0.14), 0xFFBFE3FF)
    if v.get("bucket_line"):
        for k in range(7):
            bx = W * (0.36 + k * 0.08)
            p = poly([(bx - 22, GROUND - 60), (bx + 22, GROUND - 60), (bx + 16, GROUND - 10), (bx - 16, GROUND - 10)], close=True)
            fill(c, p, 0xFF5C8DBF if k % 2 else 0xFFF2F2F2); ink(c, p, 3)
    if v.get("crowd") == "people":
        _people(c, t, 5, 0.36, 0.84, GROUND - 5, 180, seed=9)
    if v.get("music_notes"):
        for k in range(5):
            nx = W * (0.4 + k * 0.08) + math.sin(t * 1.5 + k) * 10; ny = H * 0.28 - (t * 20 + k * 30) % 90
            c.drawCircle(nx, ny, 12, _p(INK)); line(c, nx + 11, ny, nx + 11, ny - 45, 4)
    _floor(c, v)


def bg_train_cab(c, t, v):
    fill(c, skia.Rect.MakeWH(W, H), 0xFF2E3644)
    # vindruta
    win = skia.Rect.MakeXYWH(W * 0.12, H * 0.08, W * 0.76, H * 0.5)
    fill(c, win, 0xFF0E131C, 20)
    if v.get("tunnel_view", True):
        cx, cy = W * 0.5, H * 0.33
        for k in range(14):
            ph = (k / 14 + t * 0.35) % 1.0
            r = 30 + ph ** 2 * 420
            c.drawCircle(cx - r * 0.9, cy - r * 0.25, 4 + ph * 10, _p(0xFFFFE6A0))
            c.drawCircle(cx + r * 0.9, cy - r * 0.25, 4 + ph * 10, _p(0xFFFFE6A0))
        line(c, cx - 30, cy + 20, W * 0.2, H * 0.58, 6, 0xFF8A929E); line(c, cx + 30, cy + 20, W * 0.8, H * 0.58, 6, 0xFF8A929E)
        _glow(c, cx, cy + 60, 380, 0x44FFF6C8)
    ink(c, win, 10, 0xFF6B7380, rx=20)
    # instrumentbräda
    dash = skia.Rect.MakeXYWH(0, H * 0.58, W, H * 0.42); fill(c, dash, 0xFF464E5C); ink(c, dash, 6)
    for k in range(6):
        gx = W * (0.15 + k * 0.12)
        c.drawCircle(gx, H * 0.68, 34, _p(0xFF1A1F28)); c.drawCircle(gx, H * 0.68, 34, _p(0xFFB8BEC8, 4))
        a = -2.4 + (k * 0.7 + t * 0.2) % 2.0
        line(c, gx, H * 0.68, gx + math.cos(a) * 26, H * 0.68 + math.sin(a) * 26, 4, 0xFFFF6A4A)
        if v.get("cab_lights"):
            c.drawCircle(gx, H * 0.76, 9, _p([0xFF6CE08A, YEL, RED][k % 3]))
    lever = skia.Rect.MakeXYWH(W * 0.86, H * 0.6, 40, 140); fill(c, lever, 0xFF22262E, 8)
    c.drawCircle(W * 0.86 + 20, H * 0.6, 34, _p(RED))


def bg_tunnel(c, t, v):
    fill(c, skia.Rect.MakeWH(W, H), 0xFF3A4252 if not v.get("tunnel_lights") == "off" else 0xFF2A3140)
    cx, cy = W * 0.5, H * (0.36 if v.get("slope") else 0.44)
    # perspektivringar
    for k in range(9, 0, -1):
        f = k / 9
        w_, h_ = W * 1.3 * f, H * 1.4 * f
        r = skia.Rect.MakeXYWH(cx - w_ / 2, cy - h_ * 0.55, w_, h_)
        col = 0xFF4E5868 if k % 2 else 0xFF465060
        c.drawOval(r, _p(col)); c.drawOval(r, _p(0x55000000, 3))
    end = skia.Rect.MakeXYWH(cx - 70, cy - 70, 140, 120)
    if v.get("daylight_end"):
        c.drawOval(end, _p(0xFFFFF6D8)); _glow(c, cx, cy, 300, 0x88FFF2C8)
    else:
        c.drawOval(end, _p(0xFF10141C))
    # spår mot flyktpunkten
    for o in (-1, 1):
        line(c, cx + o * 20, cy + 40, cx + o * W * 0.32, H, 8, 0xFF9AA2AE)
    line(c, cx + 40, cy + 40, cx + W * 0.5, H * 0.96, 8, 0xFFE8D25A)
    for k in range(10):
        f = (k / 10 + (t * 0.05)) % 1.0
        y = cy + 40 + (H - cy - 40) * f ** 1.5
        hw = 20 + (W * 0.34) * f ** 1.5
        line(c, cx - hw, y, cx + hw, y, 3 + 8 * f, 0xFF6B5440)
    # lampor längs väggen
    if v.get("tunnel_lights") != "off":
        for k in range(6):
            f = (k + 1) / 7
            for o in (-1, 1):
                lx = cx + o * W * 0.55 * f; ly = cy - H * 0.3 * f
                c.drawCircle(lx, ly, 4 + 8 * f, _p(0xFFFFE6A0 if v.get("tunnel_lights") != "dim" or k % 2 else 0xFF8A8060))
                if v.get("tunnel_lights") != "dim":
                    _glow(c, lx, ly, 60 + 100 * f, 0x33FFE6A0)
    if v.get("exit_sign"):
        P._exit(c, W * 0.12, H * 0.3)
    if v.get("exit_door"):
        d = skia.Rect.MakeXYWH(W * 0.04, H * 0.38, 150, 260); fill(c, d, 0xFF2E8B57, 6); ink(c, d, 5, rx=6)
        line(c, W * 0.04 + 120, H * 0.5, W * 0.04 + 135, H * 0.5, 8, YEL)
    if v.get("train_parked"):
        _train_side(c, W * 0.66, H * 0.3, H * 0.8, v, t, w=W * 0.5)
    if v.get("train_front"):
        fr = skia.Rect.MakeXYWH(cx - 150, cy - 60, 300, 230); fill(c, fr, 0xFFC9CED6, 20); ink(c, fr, 6, rx=20)
        fill(c, skia.Rect.MakeXYWH(cx - 110, cy - 30, 220, 80), 0xFF2A3242, 8)
        for o in (-1, 1):
            c.drawCircle(cx + o * 90, cy + 120, 20, _p(0xFFFFF6C8)); _glow(c, cx + o * 90, cy + 120, 160, 0x88FFF6C8)
    if v.get("chains"):
        for k in range(8):
            line(c, W * 0.3 + k * 60, H * 0.72, W * 0.3 + k * 60 + 40, H * 0.74, 10, 0xFFB8BEC8)
    _flash(c, v, W * 0.72, H * 0.58, cx, cy + 40, 340)


def bg_breaker_room(c, t, v):
    fill(c, skia.Rect.MakeWH(W, H), 0xFF5E6878 if _n(v) else 0xFFD8DDE2)
    _tubes(c, v, n=3)
    pan = skia.Rect.MakeXYWH(W * 0.3, H * 0.14, W * 0.42, H * 0.56); fill(c, pan, 0xFF9AA1AC, 8); ink(c, pan, 6, rx=8)
    for r_ in range(6):
        for k in range(8):
            bx = W * 0.32 + k * (W * 0.38 / 8); by = H * 0.18 + r_ * H * 0.08
            box(c, bx, by, 40, 54, 0xFF2E3440, 3, 4)
            up = (r_ * 8 + k) % 5 != 0
            fill(c, skia.Rect.MakeXYWH(bx + 10, by + (6 if up else 28), 20, 20), YEL if up else RED, 3)
    _sign(c, W * 0.51, H * 0.04, "TRACTION POWER", size=36)
    _floor(c, v, 0xFF9AA1AC, 0xFF5A6273)


def bg_pump_room(c, t, v):
    fill(c, skia.Rect.MakeWH(W, H), 0xFF56627A if _n(v) else 0xFFCED6DE)
    for k in range(3):
        px = W * (0.16 + k * 0.22)
        body = skia.Rect.MakeXYWH(px, H * 0.38, 170, 220); fill(c, body, 0xFF3F7FB8, 14); ink(c, body, 5, rx=14)
        line(c, px + 85, H * 0.38, px + 85, H * 0.1, 22, 0xFF8A929E)
        c.drawCircle(px + 85, H * 0.48, 34, _p(0xFF22262E))
        if v.get("pumps") == "off":
            c.drawCircle(px + 140, H * 0.42, 10, _p(RED))
        else:
            c.drawCircle(px + 140, H * 0.42, 10, _p(0xFF6CE08A))
    wl = float(v.get("water_level") or 0)
    if wl:
        hh = (H - GROUND + H * 0.3) * wl
        fill(c, skia.Rect.MakeXYWH(0, H - hh, W, hh), 0xAA4F8FCB)
    n = int(v.get("buckets") or 0)
    for k in range(n):
        bx = W * 0.72 + (k % 4) * 60; by = GROUND - 10 - (k // 4) * 64
        p = poly([(bx - 24, by - 56), (bx + 24, by - 56), (bx + 18, by), (bx - 18, by)], close=True)
        fill(c, p, 0xFFF2F2F2 if k % 2 else 0xFF5C8DBF); ink(c, p, 3)
    _floor(c, v, 0xFF8E96A3, 0xFF4F5868)
    _flash(c, v, W * 0.85, H * 0.5, W * 0.3, H * 0.5)


def bg_crew_room(c, t, v):
    fill(c, skia.Rect.MakeWH(W, H), 0xFF5B6680 if _n(v) else 0xFFE6E2D6)
    for r_ in range(4):
        sy = H * 0.18 + r_ * H * 0.15
        fill(c, skia.Rect.MakeXYWH(W * 0.08, sy + 90, W * 0.5, 14), 0xFF7A6A52)
        if v.get("shelves") == "water_cases":
            for k in range(7):
                bx = W * 0.1 + k * W * 0.068
                r = skia.Rect.MakeXYWH(bx, sy + 20, W * 0.06, 70); fill(c, r, 0xCC9FD4FF, 6); ink(c, r, 3, rx=6)
                for j in range(3):
                    c.drawCircle(bx + 18 + j * 30, sy + 28, 8, _p(0xFF2F6FB8))
    tab = skia.Rect.MakeXYWH(W * 0.64, GROUND - 120, W * 0.3, 24); fill(c, tab, 0xFF9A7A52); ink(c, tab, 4)
    box(c, W * 0.7, GROUND - 100, 18, 100, 0xFF6B5A3A, 3, 2); box(c, W * 0.9, GROUND - 100, 18, 100, 0xFF6B5A3A, 3, 2)
    box(c, W * 0.66, H * 0.16, W * 0.26, H * 0.26, 0xFFF4F1E6, 4, 6)
    E.draw_text(c, "CREW ONLY", W * 0.79, H * 0.3, E.font(E.FONT_BOLD, 40), color=INK)
    _floor(c, v, 0xFFA8A090, 0xFF5A5E6A)
    _flash(c, v, W * 0.85, H * 0.55, W * 0.3, H * 0.45)


def bg_emergency_exit(c, t, v):
    _tiles(c, v, band=False)
    # smal trappa uppåt från höger nere till vänster uppe
    x0, y0, x1, y1 = W * 0.72, GROUND, W * 0.16, H * 0.2
    n = 14
    for k in range(n):
        f0, f1 = k / n, (k + 1) / n
        sx0 = x0 + (x1 - x0) * f0; sy0 = y0 + (y1 - y0) * f0
        sx1 = x0 + (x1 - x0) * f1; sy1 = y0 + (y1 - y0) * f1
        p = poly([(sx0, sy0), (sx0, sy1), (sx1, sy1), (sx1, H)], close=True)
        fill(c, p, 0xFF9AA1AC if k % 2 else 0xFF8A919C); ink(c, p, 3)
        fill(c, skia.Rect.MakeXYWH(sx1, sy1 - 6, sx0 - sx1, 8), YEL)
    line(c, x0 + 40, y0 - 120, x1 + 40, y1 - 120, 10, 0xFF22262E)
    if v.get("stuck_top"):
        P._dead(c, t, 4, y1 + 4, 190, 0.02, 0.16, look=1, seed=21)
    P._exit(c, W * 0.06, H * 0.06)
    _sign(c, W * 0.6, H * 0.06, "EMERGENCY EXIT · STREET", size=34)
    _floor(c, v)


def bg_portal(c, t, v):
    P._sky(c, v)
    # bergsslänt med betongportal
    hill = poly([(0, H * 0.32), (W * 0.35, H * 0.22), (W * 0.7, H * 0.3), (W, H * 0.26), (W, GROUND), (0, GROUND)], close=True)
    fill(c, hill, 0xFF6E7F5A); ink(c, hill, 5)
    face = skia.Rect.MakeXYWH(W * 0.3, H * 0.28, W * 0.4, GROUND - H * 0.28); fill(c, face, 0xFFB4B2AA); ink(c, face, 6)
    _arch(c, W * 0.5, H * 0.34, GROUND, W * 0.26, 0xFF141A24)
    for o in (-1, 1):
        line(c, W * 0.5 + o * 40, GROUND, W * 0.5 + o * 200, H, 8, 0xFF9AA2AE)
    if v.get("ramp"):
        ramp = poly([(W * 0.72, GROUND - 6), (W, H * 0.48), (W, H * 0.56), (W * 0.72, GROUND + 10)], close=True)
        fill(c, ramp, 0xFF8A8478); ink(c, ramp, 5)
        line(c, W * 0.72, GROUND - 60, W, H * 0.4, 6, 0xFF5A606C)
        _sign(c, W * 0.88, H * 0.36, "RAMP", size=34)
    # strålkastare inne i tunneln
    c.drawCircle(W * 0.46, H * 0.62, 12, _p(0xFFFFF6C8)); c.drawCircle(W * 0.54, H * 0.62, 12, _p(0xFFFFF6C8))
    _glow(c, W * 0.5, H * 0.62, 180, 0x66FFF6C8)
    fill(c, skia.Rect.MakeXYWH(0, GROUND, W, H - GROUND), 0xFF7A7466); line(c, 0, GROUND, W, GROUND, 5)


def bg_street(c, t, v):
    P._sky(c, v)
    for k in range(6):
        bx = W * (k / 6); bh = H * (0.32 + 0.14 * ((k * 7) % 3))
        r = skia.Rect.MakeXYWH(bx, GROUND - bh, W / 6 - 10, bh); fill(c, r, [0xFF9A8A7A, 0xFF7E8C9A, 0xFFA89A80][k % 3]); ink(c, r, 4)
        for j in range(3):
            for i in range(2):
                w_ = skia.Rect.MakeXYWH(bx + 30 + i * 110, GROUND - bh + 40 + j * 90, 60, 50)
                fill(c, w_, 0xFFFFE6A0 if (k + j + i) % 3 == 0 and not v.get("empty_street") else 0xFF44506A)
    fill(c, skia.Rect.MakeXYWH(0, GROUND, W, H - GROUND), 0xFF6A6E76); line(c, 0, GROUND, W, GROUND, 5)
    for k in range(6):
        line(c, W * k / 6 + 40, H * 0.9, W * k / 6 + 160, H * 0.9, 8, 0xFFF2F2F2)
    if v.get("station_entrance", True):
        rail = skia.Rect.MakeXYWH(W * 0.56, GROUND - 120, W * 0.3, 14); fill(c, rail, 0xFF2E8B57)
        for k in range(5):
            line(c, W * 0.56 + k * W * 0.075, GROUND - 120, W * 0.56 + k * W * 0.075, GROUND, 8, 0xFF2E8B57)
        for x in (W * 0.56, W * 0.86):
            line(c, x, GROUND - 120, x, GROUND - 260, 8, 0xFF2E8B57)
            c.drawCircle(x, GROUND - 280, 26, _p(0xFF6CE08A)); _glow(c, x, GROUND - 280, 110, 0x556CE08A)
        _sign(c, W * 0.71, GROUND - 230, "SUBWAY", size=40, bg=0xFF1F2A36, fg=0xFFFFFFFF)
        stairs = poly([(W * 0.58, GROUND), (W * 0.84, GROUND), (W * 0.8, H), (W * 0.62, H)], close=True)
        fill(c, stairs, 0xFF2A303A)


def _plan(title):
    def bg(c, t, v):
        P.bg_prison_map(c, t, v)
        fill(c, skia.Rect.MakeXYWH(W * 0.2, H * 0.02, W * 0.6, H * 0.08), 0xFFEAF0F6)
        E.draw_text(c, title, W / 2, H * 0.08, E.font(E.FONT_BLACK, 52), color=0xFF1F4FA0)
    return bg


PLACES = {"escalator_hall": bg_escalator_hall, "subway_platform": bg_platform, "mezzanine": bg_mezzanine,
          "train_cab": bg_train_cab, "tunnel": bg_tunnel, "breaker_room": bg_breaker_room, "pump_room": bg_pump_room,
          "crew_room": bg_crew_room, "emergency_exit": bg_emergency_exit, "portal": bg_portal, "subway_street": bg_street,
          "subway_map": _plan("STATION PLAN")}
OUTDOOR = {"portal", "subway_street", "subway_map"}
MAPS = {"subway_map"}

# ------------------------------------------------------------------ föremål


def _i_mop(c, hx, hy, s, lw):
    line(c, hx, hy - s * 0.25, hx, hy + s * 0.15, lw * 0.5, 0xFF8A6A3A)
    box(c, hx - s * 0.05, hy + s * 0.15, s * 0.1, s * 0.05, 0xFFE8E8E8, lw * 0.3, 3)


def _i_cello(c, hx, hy, s, lw):
    r = skia.Rect.MakeXYWH(hx - s * 0.05, hy - s * 0.12, s * 0.1, s * 0.2)
    c.drawOval(r, _p(0xFF8A4A22)); c.drawOval(r, _p(INK, lw * 0.3))
    line(c, hx, hy - s * 0.12, hx, hy - s * 0.3, lw * 0.4, 0xFF3A2A1A)


def _i_cable(c, hx, hy, s, lw):
    p = skia.Path(); p.moveTo(hx, hy); p.cubicTo(hx + s * 0.1, hy - s * 0.1, hx + s * 0.15, hy + s * 0.1, hx + s * 0.25, hy)
    c.drawPath(p, _p(0xFF222222, lw * 0.5))


def _i_bottle(c, hx, hy, s, lw):
    box(c, hx - s * 0.02, hy - s * 0.08, s * 0.04, s * 0.1, 0xCC9FD4FF, lw * 0.3, 4)


def _i_can(c, hx, hy, s, lw):
    box(c, hx - s * 0.025, hy - s * 0.05, s * 0.05, s * 0.065, 0xFFB8BEC8, lw * 0.3, 3)


def _i_whistle(c, hx, hy, s, lw):
    box(c, hx - s * 0.02, hy - s * 0.015, s * 0.05, s * 0.03, 0xFFF2C230, lw * 0.3, 5)


def _i_toolbox(c, hx, hy, s, lw):
    box(c, hx - s * 0.06, hy - s * 0.03, s * 0.12, s * 0.06, RED, lw * 0.3, 3)


def _i_chain(c, hx, hy, s, lw):
    for k in range(4):
        c.drawOval(skia.Rect.MakeXYWH(hx + k * s * 0.03, hy - s * 0.01, s * 0.035, s * 0.02), _p(0xFFB8BEC8, lw * 0.25))


ITEMS = {"mop": _i_mop, "cello": _i_cello, "cable": _i_cable, "bottle": _i_bottle, "can": _i_can,
         "whistle": _i_whistle, "toolbox": _i_toolbox, "chain": _i_chain}

# ------------------------------------------------------------------ de döda på rulltrappan

_LOC = {"v": None}


def _dead_escalator(c, t, px, prop):
    try:
        import charstyle
        k = charstyle.SCALE
    except Exception:
        k = 1.0
    (x0, y0), (x1, y1) = ESC_TOP, ESC_BOT
    for i, z in enumerate(prop.get("z", [])):
        s = z.get("size", 250) * k * 0.8
        f0 = max(0.0, min(0.9, (W * z.get("x", 0.3) - x0) / (x1 - x0)))
        if z.get("riding"):
            f = (f0 * 0.6 + t * 0.035) % 0.92   # glider nedåt med stegen
            sway = 0.0
        else:
            f = min(0.12, f0 * 0.25) + 0.01 * (i % 3)   # fast vid översta steget
            sway = math.sin(t * 2 + i) * 6
        gx = x0 + (x1 - x0) * f + sway
        gy = y0 + (y1 - y0) * f - 30
        _silhouette(c, gx, gy, s, t, 80 + i, look=1, arms="up" if z.get("lunge") else "forward", rim=0xFF9FC4FF)


_ORIG_DEAD = None


def _dead_any(c, t, px, prop):
    if _LOC["v"] == "escalator_hall":
        return _dead_escalator(c, t, px, prop)
    return _ORIG_DEAD(c, t, px, prop)


def _wrap_loc(orig):
    def scene(c, t, d, v):
        _LOC["v"] = v.get("location")
        try:
            return orig(c, t, d, v)
        finally:
            _LOC["v"] = None
    scene._prison = True
    return scene


def enable():
    global _ORIG_DEAD
    E.BG.update(PLACES)
    P.PLACES.update(PLACES)
    for k, f in ITEMS.items():
        E.EXTRA_ITEMS.setdefault(k, f)
    _ORIG_DEAD = E.EXTRA_PROPS.get("prison_dead", P._dead_prop)
    E.EXTRA_PROPS["prison_dead"] = _dead_any
    try:
        import atmos
        for k in PLACES:
            if k in MAPS:
                atmos.MOOD[k] = dict(light=(0.5, 0.2), lc=0xFFFFFFFF, dark=0.05, mood=None, fg=None)
            elif k in OUTDOOR:
                atmos.MOOD[k] = dict(light=(0.6, 0.15), lc=0xFFFFF4D6, dark=0.15, mood=None, fg=None)
                atmos.OUTDOOR.add(k)
            else:
                atmos.MOOD[k] = dict(light=(0.5, 0.1), lc=0xFFF2F6FF, dark=0.16, mood=None, fg=None)
                atmos.OUTDOOR.discard(k)
        _oc = atmos.clutter

        def _clutter(c, t, v, m):
            if v.get("location") in PLACES:
                return
            return _oc(c, t, v, m)
        atmos.clutter = _clutter
        old = atmos._bg_key

        def _bg_key(v):
            return old(v) + json.dumps({k: v.get(k) for k in (
                "escalator", "station_lights", "estop", "stuck_top", "crowd_platform", "crowd", "vending", "key_switch",
                "flashlight", "headlamp", "train_parked", "doors", "track_glow", "third_rail", "phone_on_track",
                "emergency_lights", "clock", "headlamps", "track_water", "board_inset", "tunnel_mouth", "fare_gates",
                "bucket_line", "music_notes", "cab_lights", "tunnel_view", "tunnel_lights", "exit_sign", "exit_door",
                "slope", "daylight_end", "train_front", "chains", "breaker_panel", "pumps", "water_level", "buckets",
                "shelves", "stairs_up", "ramp", "empty_street", "station_entrance", "marks", "route", "dusk", "day",
                "night")}, default=str)
        atmos._bg_key = _bg_key
    except Exception as e:
        print("subway atmos:", e)


def enable_late():
    E.SM["scene"] = _wrap_loc(E.SM["scene"])

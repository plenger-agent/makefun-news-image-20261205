#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Saturday 5 December 2026: 36 stories, 6 continents, one front page.
Deterministic: no clock, no network, no randomness. Rendered at 2x and
downscaled, so repeated runs write byte-identical files.
Run:  python3 gen.py            -> writes entry.png beside this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

S = 2                      # supersample factor
W, H = 1024 * S, 1024 * S
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 242, 228)
CARD = (255, 253, 246)
NAVY = (22, 35, 63)
RED = (166, 30, 30)
GOLD = (185, 138, 31)
INK = (28, 32, 40)
GREY = (96, 96, 92)
RULE = (180, 168, 140)
SKY = (146, 178, 205)
SEA = (38, 84, 124)
LIGHTSEA = (196, 216, 232)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(size * S))


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, x, y, lines, fnt, fill, leading=None, align="left",
               max_w=None):
    """Draw wrapped lines; returns y after the last line."""
    lh = leading or int(fnt.size * 1.18)
    for ln in lines:
        w = draw.textlength(ln, font=fnt)
        if align == "left":
            xx = x
        elif align == "center":
            xx = x + (max_w - w) / 2
        else:
            xx = x + max_w - w
        draw.text((xx, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def hline(draw, x0, x1, y, fill=RULE, w=2):
    draw.line([(x0, y), (x1, y)], fill=fill, width=int(w * S))


def card(draw, x, y, w, h, fill=CARD, outline=(200, 188, 158)):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=6 * S,
                           fill=fill, outline=outline, width=int(S))


def kicker(draw, x, y, label, num=None):
    """Red kicker with optional numbered disc."""
    if num is not None:
        r = 11 * S
        cx, cy = x + r, y + r
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
        t = str(num)
        f = font(SANS_B, 13)
        tw = draw.textlength(t, font=f)
        draw.text((cx - tw / 2, cy - 10 * S), t, font=f, fill=(255, 255, 255))
        x += 26 * S
    f = font(SANS_B, 11)
    draw.text((x, y + 2 * S), label, font=f, fill=RED)
    return x


def disc(draw, cx, cy, r, fill, text=None, tfill=(255, 255, 255), tsize=10):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill,
                 outline=(255, 255, 255), width=int(S))
    if text is not None:
        f = font(SANS_B, tsize)
        tw = draw.textlength(text, font=f)
        draw.text((cx - tw / 2, cy - tsize * S * 0.72), text, font=f, fill=tfill)


# ---------------------------------------------------------------- scenes
def scene_forthood(d, x, y, w, h):
    """Firing squad at dawn: flag, wall, rifles."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 226, 208))
    d.rectangle([x, y, x + w, y + int(h * 0.62)], fill=(214, 196, 168))
    d.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=(120, 110, 96))
    # flag
    fx, fy, fw, fh = x + int(w * 0.08), y + int(h * 0.10), int(w * 0.42), int(h * 0.34)
    for i in range(7):
        col = RED if i % 2 == 0 else (255, 255, 255)
        d.rectangle([fx, fy + i * fh // 7, fx + fw, fy + (i + 1) * fh // 7], fill=col)
    d.rectangle([fx, fy, fx + fw // 2, fy + fh * 4 // 7], fill=NAVY)
    d.line([(fx + fw, fy + fh // 2), (fx + fw + int(w * 0.10), fy + fh // 2)],
           fill=(60, 50, 40), width=int(2 * S))
    # rifles: three vertical barrels with a small sight
    for i in range(3):
        rx = x + int(w * (0.62 + i * 0.13))
        d.line([(rx, y + int(h * 0.18)), (rx, y + int(h * 0.78))],
               fill=(40, 40, 44), width=int(3 * S))
        d.line([(rx, y + int(h * 0.18)), (rx + int(w * 0.025), y + int(h * 0.22))],
               fill=(40, 40, 44), width=int(2 * S))
    # sun disc
    disc(d, x + int(w * 0.88), y + int(h * 0.16), int(h * 0.09), GOLD)


def scene_reko(d, x, y, w, h):
    """Desert mine: pit, haul truck, dust."""
    d.rectangle([x, y, x + w, y + h], fill=(238, 214, 170))
    d.rectangle([x, y, x + w, y + int(h * 0.45)], fill=(243, 226, 196))
    d.ellipse([x + int(w * 0.72), y + int(h * 0.06), x + int(w * 0.92),
               y + int(h * 0.30)], fill=GOLD)
    # terraced pit
    for i, col in enumerate([(196, 150, 96), (176, 128, 78), (150, 104, 62)]):
        d.polygon([(x, y + int(h * (0.45 + i * 0.18))),
                   (x + w, y + int(h * (0.45 + i * 0.18))),
                   (x + w, y + int(h * (0.62 + i * 0.18))),
                   (x, y + int(h * (0.62 + i * 0.18)))], fill=col)
    # haul truck
    tx, ty = x + int(w * 0.10), y + int(h * 0.62)
    d.rectangle([tx, ty, tx + int(w * 0.34), ty + int(h * 0.16)], fill=(90, 60, 30))
    d.rectangle([tx + int(w * 0.34), ty + int(h * 0.05), tx + int(w * 0.46),
                 ty + int(h * 0.16)], fill=(60, 40, 22))
    d.ellipse([tx + int(w * 0.04), ty + int(h * 0.14), tx + int(w * 0.14),
               ty + int(h * 0.26)], fill=(30, 30, 30))
    d.ellipse([tx + int(w * 0.32), ty + int(h * 0.14), tx + int(w * 0.42),
               ty + int(h * 0.26)], fill=(30, 30, 30))
    # dust puffs (small, high, out of the way)
    for cx, cy, r in [(0.66, 0.22, 0.03), (0.76, 0.18, 0.025)]:
        disc(d, x + int(w * cx), y + int(h * cy), int(w * r), (222, 196, 150))


def scene_tunnel(d, x, y, w, h):
    """Tunnel mouth, smoke and a bus silhouette."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    d.pieslice([x + int(w * 0.10), y + int(h * 0.08), x + int(w * 0.90),
                y + int(h * 1.30)], 180, 360, fill=(24, 24, 28))
    # flames low in the tunnel mouth
    for cx, cy, r, col in [(0.42, 0.74, 0.07, (230, 120, 30)),
                           (0.55, 0.70, 0.055, (240, 170, 40)),
                           (0.32, 0.76, 0.045, (220, 90, 20))]:
        disc(d, x + int(w * cx), y + int(h * cy), int(w * r), col)
    # thin smoke wisps at the top corners
    for cx, cy, r in [(0.16, 0.16, 0.04), (0.84, 0.14, 0.045)]:
        disc(d, x + int(w * cx), y + int(h * cy), int(w * r), (150, 150, 155))
    # bus silhouette
    bx, by = x + int(w * 0.12), y + int(h * 0.78)
    d.rectangle([bx, by, bx + int(w * 0.55), by + int(h * 0.14)], fill=(10, 10, 12))
    for i in range(4):
        d.rectangle([bx + int(w * (0.05 + i * 0.12)), by + int(h * 0.03),
                     bx + int(w * (0.13 + i * 0.12)), by + int(h * 0.08)],
                    fill=(240, 200, 60))


def scene_gambia(d, x, y, w, h):
    """Marble drums and a ballot marble."""
    d.rectangle([x, y, x + w, y + h], fill=(222, 232, 214))
    d.rectangle([x, y, x + w, y + int(h * 0.55)], fill=(188, 210, 176))
    cols = [RED, (30, 110, 60), GOLD]
    for i, col in enumerate(cols):
        dx = x + int(w * (0.10 + i * 0.30))
        d.rounded_rectangle([dx, y + int(h * 0.42), dx + int(w * 0.22),
                             y + int(h * 0.88)], radius=4 * S, fill=col)
        d.ellipse([dx + int(w * 0.02), y + int(h * 0.36),
                   dx + int(w * 0.20), y + int(h * 0.50)], fill=(250, 250, 245),
                  outline=col, width=int(2 * S))
    # marble dropping in
    disc(d, x + int(w * 0.55), y + int(h * 0.16), int(w * 0.04), NAVY)
    d.line([(x + int(w * 0.55), y + int(h * 0.20)), (x + int(w * 0.55),
             y + int(h * 0.34))], fill=NAVY, width=int(2 * S))


def scene_riyadh(d, x, y, w, h):
    """Night skyline, interceptor streak, tower."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 32, 54))
    for cx, cy in [(0.15, 0.18), (0.35, 0.10), (0.60, 0.16), (0.85, 0.08),
                   (0.75, 0.28), (0.45, 0.24)]:
        disc(d, x + int(w * cx), y + int(h * cy), int(S * 1.5), (255, 255, 255))
    # towers
    for tx, tw, th in [(0.06, 0.16, 0.55), (0.30, 0.14, 0.72), (0.52, 0.18, 0.48),
                       (0.76, 0.14, 0.62)]:
        d.rectangle([x + int(w * tx), y + h - int(h * th), x + int(w * (tx + tw)),
                     y + h], fill=(52, 66, 100))
        for wy in range(3):
            d.rectangle([x + int(w * (tx + 0.03)), y + h - int(h * (th - 0.10 - wy * 0.16)),
                         x + int(w * (tx + tw - 0.03)), y + h - int(h * (th - 0.16 - wy * 0.16))],
                        fill=(240, 200, 80))
    # interceptor streak
    d.line([(x + int(w * 0.10), y + int(h * 0.42)), (x + int(w * 0.62),
             y + int(h * 0.10))], fill=(255, 220, 120), width=int(3 * S))
    disc(d, x + int(w * 0.62), y + int(h * 0.10), int(S * 4), (255, 240, 160))


def scene_tanker(d, x, y, w, h):
    """Tanker at sea with fire and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=SEA)
    # hull
    d.polygon([(x + int(w * 0.06), y + int(h * 0.52)),
               (x + int(w * 0.94), y + int(h * 0.52)),
               (x + int(w * 0.84), y + int(h * 0.72)),
               (x + int(w * 0.16), y + int(h * 0.72))], fill=(120, 40, 36))
    d.rectangle([x + int(w * 0.60), y + int(h * 0.34), x + int(w * 0.74),
                 y + int(h * 0.52)], fill=(230, 230, 225))
    # fire + smoke (small, high)
    disc(d, x + int(w * 0.30), y + int(h * 0.46), int(w * 0.07), (240, 140, 30))
    disc(d, x + int(w * 0.42), y + int(h * 0.42), int(w * 0.05), (250, 200, 60))
    for cx, cy, r in [(0.28, 0.20, 0.05), (0.40, 0.14, 0.06), (0.52, 0.22, 0.045)]:
        disc(d, x + int(w * cx), y + int(h * cy), int(w * r), (90, 90, 95))
    # waves
    for wy in (0.80, 0.90):
        for wx in range(0, 10):
            d.arc([x + int(w * wx / 10), y + int(h * wy),
                   x + int(w * (wx + 1) / 10), y + int(h * (wy + 0.08))],
                  0, 180, fill=(200, 225, 240), width=int(2 * S))


def scene_f16(d, x, y, w, h):
    """Jet over the strait, parachute, drone boat."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 198, 224))
    d.rectangle([x, y + int(h * 0.68), x + w, y + h], fill=(44, 92, 130))
    # jet
    jx, jy = x + int(w * 0.20), y + int(h * 0.30)
    d.polygon([(jx, jy), (jx + int(w * 0.55), jy + int(h * 0.06)),
               (jx + int(w * 0.45), jy + int(h * 0.14)),
               (jx + int(w * 0.10), jy + int(h * 0.12))], fill=(70, 78, 88))
    d.polygon([(jx + int(w * 0.30), jy + int(h * 0.02)),
               (jx + int(w * 0.42), jy + int(h * 0.10)),
               (jx + int(w * 0.28), jy + int(h * 0.10))], fill=(70, 78, 88))
    # parachute
    px, py = x + int(w * 0.72), y + int(h * 0.22)
    d.pieslice([px - int(w * 0.12), py - int(h * 0.10), px + int(w * 0.12),
                py + int(h * 0.12)], 180, 360, fill=RED)
    d.line([(px, py), (px, py + int(h * 0.16))], fill=(40, 40, 40), width=int(2 * S))
    disc(d, px, py + int(h * 0.20), int(S * 3), (40, 40, 40))
    # drone boat
    bx, by = x + int(w * 0.12), y + int(h * 0.76)
    d.rectangle([bx, by, bx + int(w * 0.40), by + int(h * 0.08)], fill=(220, 220, 215))
    d.rectangle([bx + int(w * 0.14), by - int(h * 0.08), bx + int(w * 0.26),
                 by], fill=(60, 60, 60))


def scene_asteroid(d, x, y, w, h):
    """Probe arm over a spinning rock, starfield."""
    d.rectangle([x, y, x + w, y + h], fill=(12, 16, 30))
    for cx, cy in [(0.12, 0.15), (0.30, 0.08), (0.55, 0.14), (0.80, 0.10),
                   (0.90, 0.30), (0.20, 0.32), (0.68, 0.26)]:
        disc(d, x + int(w * cx), y + int(h * cy), int(S * 1.5), (255, 255, 255))
    # asteroid
    ax, ay = x + int(w * 0.55), y + int(h * 0.62)
    d.ellipse([ax - int(w * 0.26), ay - int(h * 0.20), ax + int(w * 0.26),
               ay + int(h * 0.20)], fill=(150, 130, 110))
    d.ellipse([ax - int(w * 0.12), ay - int(h * 0.10), ax + int(w * 0.02),
               ay + int(h * 0.06)], fill=(120, 102, 86))
    d.ellipse([ax + int(w * 0.06), ay + int(h * 0.02), ax + int(w * 0.16),
               ay + int(h * 0.12)], fill=(120, 102, 86))
    # probe + arm
    d.rectangle([x + int(w * 0.08), y + int(h * 0.10), x + int(w * 0.30),
                 y + int(h * 0.24)], fill=(200, 200, 195))
    d.rectangle([x + int(w * 0.16), y + int(h * 0.06), x + int(w * 0.22),
                 y + int(h * 0.10)], fill=(180, 160, 60))
    d.line([(x + int(w * 0.30), y + int(h * 0.17)),
            (ax - int(w * 0.20), ay - int(h * 0.14))], fill=(200, 200, 195),
           width=int(3 * S))
    disc(d, ax - int(w * 0.20), ay - int(h * 0.14), int(S * 4), GOLD)


def scene_doha(d, x, y, w, h):
    """Podium, skyline, microphone."""
    d.rectangle([x, y, x + w, y + h], fill=(226, 220, 204))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(196, 186, 164))
    # skyline
    for tx, tw, th in [(0.05, 0.14, 0.30), (0.24, 0.12, 0.45), (0.42, 0.16, 0.34),
                       (0.64, 0.12, 0.42), (0.82, 0.13, 0.28)]:
        d.rectangle([x + int(w * tx), y + int(h * (0.55 - th)),
                     x + int(w * (tx + tw)), y + int(h * 0.55)], fill=(90, 100, 120))
    # podium + speaker
    px = x + int(w * 0.38)
    d.rectangle([px, y + int(h * 0.62), px + int(w * 0.24), y + int(h * 0.92)],
                fill=NAVY)
    disc(d, px + int(w * 0.12), y + int(h * 0.50), int(w * 0.09), (214, 180, 150))
    d.polygon([(px + int(w * 0.02), y + int(h * 0.62)),
               (px + int(w * 0.22), y + int(h * 0.62)),
               (px + int(w * 0.16), y + int(h * 0.92)),
               (px + int(w * 0.08), y + int(h * 0.92))], fill=(60, 60, 70))
    d.line([(px + int(w * 0.24), y + int(h * 0.62)),
            (px + int(w * 0.30), y + int(h * 0.52))], fill=(40, 40, 40),
           width=int(2 * S))
    disc(d, px + int(w * 0.30), y + int(h * 0.50), int(S * 3), (40, 40, 40))


def scene_kyiv(d, x, y, w, h):
    """Dam and power lines under a dark sky."""
    d.rectangle([x, y, x + w, y + h], fill=(40, 48, 66))
    d.ellipse([x + int(w * 0.70), y + int(h * 0.08), x + int(w * 0.88),
               y + int(h * 0.30)], fill=(220, 210, 180))
    # dam
    d.polygon([(x, y + int(h * 0.62)), (x + w, y + int(h * 0.62)),
               (x + w, y + h), (x, y + h)], fill=(110, 116, 128))
    d.rectangle([x, y + int(h * 0.62), x + w, y + int(h * 0.68)], fill=(80, 86, 98))
    # water jets
    for wx in (0.20, 0.45, 0.70):
        d.line([(x + int(w * wx), y + int(h * 0.68)),
                (x + int(w * wx), y + int(h * 0.92))], fill=(160, 200, 230),
               width=int(3 * S))
    # pylon
    px = x + int(w * 0.14)
    d.line([(px, y + int(h * 0.20)), (px, y + int(h * 0.62))], fill=(30, 30, 34),
           width=int(3 * S))
    d.line([(px - int(w * 0.10), y + int(h * 0.26)),
            (px + int(w * 0.10), y + int(h * 0.26))], fill=(30, 30, 34),
           width=int(2 * S))
    d.line([(px - int(w * 0.07), y + int(h * 0.36)),
            (px + int(w * 0.07), y + int(h * 0.36))], fill=(30, 30, 34),
           width=int(2 * S))
    # missile streak
    d.line([(x + int(w * 0.30), y + int(h * 0.12)), (x + int(w * 0.55),
             y + int(h * 0.30))], fill=(255, 190, 80), width=int(2 * S))


def scene_papua(d, x, y, w, h):
    """Mountain town clean-up: houses, brooms, debris."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 224, 196))
    d.polygon([(x, y + int(h * 0.55)), (x + int(w * 0.35), y + int(h * 0.18)),
               (x + int(w * 0.65), y + int(h * 0.55))], fill=(120, 150, 110))
    d.polygon([(x + int(w * 0.45), y + int(h * 0.55)),
               (x + int(w * 0.75), y + int(h * 0.28)),
               (x + w, y + int(h * 0.55))], fill=(100, 130, 95))
    d.rectangle([x, y + int(h * 0.55), x + w, y + h], fill=(170, 150, 110))
    # houses
    for hx, col in [(0.08, (200, 90, 70)), (0.38, (90, 120, 160)), (0.66, (210, 170, 90))]:
        d.rectangle([x + int(w * hx), y + int(h * 0.62), x + int(w * (hx + 0.20)),
                     y + int(h * 0.84)], fill=col)
        d.polygon([(x + int(w * hx), y + int(h * 0.62)),
                   (x + int(w * (hx + 0.10)), y + int(h * 0.52)),
                   (x + int(w * (hx + 0.20)), y + int(h * 0.62))], fill=(90, 50, 40))
    # broom
    bx = x + int(w * 0.86)
    d.line([(bx, y + int(h * 0.60)), (bx + int(w * 0.06), y + int(h * 0.86))],
           fill=(120, 90, 50), width=int(3 * S))
    d.polygon([(bx + int(w * 0.02), y + int(h * 0.82)),
               (bx + int(w * 0.10), y + int(h * 0.82)),
               (bx + int(w * 0.06), y + int(h * 0.94))], fill=(220, 180, 60))


def scene_waltz(d, x, y, w, h):
    """White House briefing room podium."""
    d.rectangle([x, y, x + w, y + h], fill=(232, 228, 216))
    d.rectangle([x, y + int(h * 0.60), x + w, y + h], fill=(200, 192, 172))
    # flags behind
    for i, col in enumerate([(200, 60, 60), NAVY]):
        fx = x + int(w * (0.14 + i * 0.16))
        d.rectangle([fx, y + int(h * 0.10), fx + int(w * 0.10), y + int(h * 0.46)],
                    fill=col)
    # podium
    px = x + int(w * 0.52)
    d.polygon([(px, y + int(h * 0.55)), (px + int(w * 0.34), y + int(h * 0.55)),
               (px + int(w * 0.28), y + h), (px + int(w * 0.06), y + h)],
              fill=(70, 70, 78))
    d.rectangle([px, y + int(h * 0.55), px + int(w * 0.34), y + int(h * 0.62)],
                fill=(40, 40, 46))
    # seal
    disc(d, px + int(w * 0.17), y + int(h * 0.72), int(w * 0.07), GOLD)
    # microphones
    for mx in (0.58, 0.66):
        d.line([(x + int(w * mx), y + int(h * 0.55)),
                (x + int(w * mx), y + int(h * 0.44))], fill=(30, 30, 30),
               width=int(2 * S))
        disc(d, x + int(w * mx), y + int(h * 0.42), int(S * 3), (30, 30, 30))
    # speaker head
    disc(d, px + int(w * 0.17), y + int(h * 0.38), int(w * 0.09), (214, 180, 150))


# ---------------------------------------------------------------- card types
def hero(d, x, y, w, h, num, place, source, scene, headline, dek):
    card(d, x, y, w, h)
    scene(d, x + 5 * S, y + 5 * S, w - 10 * S, int(h * 0.43))
    ty = y + int(h * 0.43) + 8 * S
    kicker(d, x + 10 * S, ty, place, num)
    f = font(SANS, 10)
    sw = d.textlength(source, font=f)
    d.text((x + w - 10 * S - sw, ty + 2 * S), source, font=f, fill=GREY)
    ty += 24 * S
    hf = font(SERIF_B, 16)
    lines = wrap(d, headline, hf, w - 20 * S)
    ty = text_block(d, x + 10 * S, ty, lines[:2], hf, NAVY)
    ty += 2 * S
    df = font(SANS, 9.5)
    lines = wrap(d, dek, df, w - 20 * S)
    text_block(d, x + 10 * S, ty, lines[:3], df, INK)


def mid(d, x, y, w, h, num, place, source, scene, headline, dek):
    card(d, x, y, w, h)
    scene(d, x + 5 * S, y + 5 * S, w - 10 * S, int(h * 0.36))
    ty = y + int(h * 0.36) + 8 * S
    kicker(d, x + 10 * S, ty, place, num)
    f = font(SANS, 9)
    sw = d.textlength(source, font=f)
    d.text((x + w - 10 * S - sw, ty + 2 * S), source, font=f, fill=GREY)
    ty += 22 * S
    hf = font(SERIF_B, 15)
    lines = wrap(d, headline, hf, w - 20 * S)
    ty = text_block(d, x + 10 * S, ty, lines[:2], hf, NAVY)
    ty += 2 * S
    df = font(SANS, 10)
    lines = wrap(d, dek, df, w - 20 * S)
    text_block(d, x + 10 * S, ty, lines[:3], df, INK)


def small(d, x, y, w, h, num, place, scene, headline, dek):
    card(d, x, y, w, h)
    sw = int(w * 0.30)
    scene(d, x + 5 * S, y + 5 * S, sw, h - 10 * S)
    tx = x + sw + 12 * S
    tw = w - sw - 22 * S
    kicker(d, tx, y + 8 * S, place, num)
    ty = y + 32 * S
    hf = font(SERIF_B, 14)
    lines = wrap(d, headline, hf, tw)
    ty = text_block(d, tx, ty, lines[:2], hf, NAVY)
    ty += 2 * S
    df = font(SANS, 10)
    lines = wrap(d, dek, df, tw)
    text_block(d, tx, ty, lines[:2], df, INK)


def world_map(d, x, y, w, h, pins):
    """Schematic world map band with numbered pins for the 12 card stories."""
    d.rectangle([x, y, x + w, y + h], fill=LIGHTSEA)
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=int(S))
    # rough continent blobs (equirectangular-ish, schematic)
    land = (150, 168, 130)
    polys = {
        "N AMERICA": [(0.03, 0.18), (0.24, 0.10), (0.27, 0.38), (0.20, 0.55),
                      (0.12, 0.52), (0.05, 0.38)],
        "S AMERICA": [(0.26, 0.58), (0.33, 0.55), (0.36, 0.72), (0.31, 0.92),
                      (0.27, 0.78)],
        "EUROPE": [(0.46, 0.16), (0.54, 0.12), (0.56, 0.28), (0.48, 0.30)],
        "AFRICA": [(0.45, 0.38), (0.55, 0.36), (0.58, 0.55), (0.54, 0.78),
                   (0.48, 0.66), (0.44, 0.50)],
        "ASIA": [(0.56, 0.10), (0.88, 0.08), (0.92, 0.30), (0.84, 0.48),
                 (0.72, 0.52), (0.62, 0.38), (0.57, 0.24)],
        "OCEANIA": [(0.86, 0.66), (0.94, 0.64), (0.95, 0.76), (0.88, 0.78)],
    }
    for name, pts in polys.items():
        d.polygon([(x + int(px * w), y + int(py * h)) for px, py in pts],
                  fill=land, outline=(110, 128, 96))
    f = font(SANS_B, 8)
    for name, (lx, ly) in {"N AMERICA": (0.06, 0.30), "S AMERICA": (0.26, 0.72),
                            "EUROPE": (0.455, 0.20), "AFRICA": (0.465, 0.52),
                            "ASIA": (0.66, 0.22), "OCEANIA": (0.845, 0.56)}.items():
        d.text((x + int(lx * w), y + int(ly * h)), name, font=f, fill=(70, 84, 66))
    for num, (px, py) in pins:
        cx, cy = x + int(px * w), y + int(py * h)
        disc(d, cx, cy, 8 * S, RED, str(num), tsize=9)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26 * S
    CW = W - 2 * M

    # ---- top bar
    f = font(SANS_B, 12)
    d.text((M, 10 * S), "THE WORLD IN ONE DAY", font=f, fill=NAVY)
    r = "36 STORIES  ·  6 CONTINENTS  ·  SATURDAY 5 DECEMBER 2026"
    tw = d.textlength(r, font=f)
    d.text((W - M - tw, 10 * S), r, font=f, fill=GREY)
    hline(d, M, W - M, 28 * S, NAVY, 3)

    # ---- masthead: the date, huge and unmissable
    t = "SATURDAY 5 DECEMBER 2026"
    f = font(SERIF_B, 38)
    tw = d.textlength(t, font=f)
    d.text(((W - tw) / 2, 32 * S), t, font=f, fill=NAVY)
    f = font(SERIF_I, 13)
    deck = ("Fort Hood execution  ·  8 hostages killed at Reko Diq  ·  "
            "26 die in Fujian tunnel fire  ·  Gambia votes with marbles")
    lines = wrap(d, deck, f, CW)
    text_block(d, M, 76 * S, lines, f, RED, align="center", max_w=CW)
    hline(d, M, W - M, 94 * S, NAVY, 3)
    hline(d, M, W - M, 99 * S, RULE, 1)

    # ---- stat strip: six convergent figures
    stats = [("26", "dead in Fujian tunnel fire"),
             ("8", "hostages killed at Reko Diq"),
             ("600,000+", "Russian troops killed, MI6 says"),
             ("1,146,474", "registered voters in Gambia"),
             ("13", "Ukrainian regions hit"),
             ("30 m", "Tianwen-2 hover above rock")]
    y0, y1 = 100 * S, 138 * S
    cell = CW // 6
    for i, (num, lab) in enumerate(stats):
        x = M + i * cell
        if i:
            d.line([(x, y0 + 4 * S), (x, y1 - 4 * S)], fill=RULE, width=int(S))
        nf = font(SERIF_B, 20)
        nw = d.textlength(num, font=nf)
        d.text((x + (cell - nw) / 2, y0 + 1 * S), num, font=nf, fill=RED)
        lf = font(SANS, 9)
        lines = wrap(d, lab, lf, cell - 10 * S)
        text_block(d, x + 5 * S, y0 + 26 * S, lines[:1], lf, INK,
                   align="center", max_w=cell - 10 * S)
    hline(d, M, W - M, 142 * S, NAVY, 2)

    # ---- region tally bar (sums to 36) + one legend line
    tally = [("N AMERICA", 7, NAVY), ("S AMERICA", 1, (90, 110, 140)),
             ("EUROPE", 15, RED), ("AFRICA", 3, GOLD),
             ("ASIA", 8, (40, 110, 70)), ("OCEANIA", 2, (120, 90, 140))]
    y = 146 * S
    bx, bw = M, CW
    cx = bx
    for name, n, col in tally:
        seg = int(bw * n / 36)
        d.rectangle([cx, y, cx + seg - 1 * S, y + 8 * S], fill=col)
        cx += seg
    f = font(SANS_B, 9)
    legend = "N AMERICA 7  ·  S AMERICA 1  ·  EUROPE 15  ·  AFRICA 3  ·  ASIA 8  ·  OCEANIA 2  —  36 STORIES"
    lw = d.textlength(legend, font=f)
    d.text(((W - lw) / 2, y + 11 * S), legend, font=f, fill=INK)
    hline(d, M, W - M, 171 * S, RULE, 1)

    # ---- heroes (3 across)
    y = 175 * S
    hw = 314 * S
    gap = 15 * S
    hero(d, M, y, hw, 176 * S, 1, "FORT HOOD · USA", "CNN · AP · USA TODAY",
         scene_forthood, "HASAN EXECUTED BY FIRING SQUAD",
         "Hasan, 56, was shot by a 14-soldier squad, dead at 1:17 p.m. — "
         "17 years after killing 13 at Fort Hood. First U.S. military "
         "firing-squad execution since WWII.")
    hero(d, M + hw + gap, y, hw, 176 * S, 2, "REKO DIQ · PAKISTAN",
         "CNN · AP · REUTERS", scene_reko, "8 HOSTAGES KILLED AT REKO DIQ MINE",
         "Gunmen seized ~30 workers at Barrick's mine in Balochistan; "
         "8 hostages — 1 Australian, 2 South Africans, 5 Pakistanis — "
         "were killed. All 7 attackers shot dead.")
    hero(d, M + 2 * (hw + gap), y, hw, 176 * S, 3, "FUJIAN · CHINA",
         "XINHUA · CCTV · AP", scene_tunnel, "26 DIE IN TUNNEL FIRE",
         "A semi-trailer's tyres caught fire in the 2.4 km Jikeng Tunnel "
         "near Fuding at midnight; smoke trapped 58 vehicles. 22 found "
         "dead, 4 more died in hospital.")
    y += 176 * S + 6 * S

    # ---- mid row (3 across)
    mid(d, M, y, hw, 158 * S, 4, "GAMBIA · ELECTION", "REUTERS · AP",
        scene_gambia, "GAMBIA VOTES — WITH MARBLES",
        "1,146,474 registered voters drop marbles into drums to pick a "
        "president. Barrow, 61, seeks a third term; Darboe and Bensouda "
        "lead 6 challengers.")
    mid(d, M + hw + gap, y, hw, 158 * S, 5, "RIYADH · SAUDI ARABIA",
        "REUTERS", scene_riyadh, "RIYADH HIT AGAIN; SAUDI VOWS RESPONSE",
        "Saudi defences intercepted a Houthi missile aimed at Riyadh early "
        "Saturday; a drone was also downed. A missile hit Farasan Port "
        "pier — no injuries.")
    mid(d, M + 2 * (hw + gap), y, hw, 158 * S, 6, "STRAIT OF HORMUZ · [CLAIM]",
        "AP · REUTERS", scene_tanker, "IRAN CLAIMS 5 TANKERS ON FIRE",
        "The Revolutionary Guards said 5 tankers exploded and caught fire "
        "east of the strait. No ships named; AP could not verify.")
    y += 158 * S + 6 * S

    # ---- small rows (2 + 2, wider cards so the text reads)
    sw2 = (CW - gap) // 2
    small(d, M, y, sw2, 94 * S, 7, "HORMUZ · U.S. JET", scene_f16,
          "F-16 DOWN; CAUSE DISPUTED",
          "A U.S. F-16 went down near the strait Friday; the pilot was "
          "rescued by a drone boat. Iran says friendly fire.")
    small(d, M + sw2 + gap, y, sw2, 94 * S, 8, "SPACE · CHINA", scene_asteroid,
          "CHINA SAMPLES TINY ASTEROID",
          "Tianwen-2 grabbed samples from Kamo'oalewa (2016 HO3) at 03:59 "
          "UTC, hovering 30 m up. Smallest body ever sampled.")
    y += 94 * S + 6 * S
    small(d, M, y, sw2, 94 * S, 9, "DOHA · MI6", scene_doha,
          "MI6: 600,000+ RUSSIANS KILLED",
          "MI6 chief Blaise Metreweli put Russian dead above 600,000 and "
          "casualties above 1.6m — 50,000 a month.")
    small(d, M + sw2 + gap, y, sw2, 94 * S, 10, "UKRAINE · WAR", scene_kyiv,
          "13 REGIONS HIT; GRID TARGETED",
          "Russia fired 25 cruise missiles and 123 drones overnight; 4 "
          "killed. The Kaniv hydro plant was hit.")
    y += 94 * S + 6 * S

    # ---- world map
    hline(d, M, W - M, y, NAVY, 2)
    f = font(SANS_B, 12)
    d.text((M, y + 5 * S), "WHERE IT HAPPENED", font=f, fill=NAVY)
    my = y + 22 * S
    pins = [(1, (0.155, 0.42)), (2, (0.665, 0.42)), (3, (0.815, 0.42)),
            (4, (0.475, 0.55)), (5, (0.575, 0.34)), (6, (0.635, 0.18)),
            (7, (0.650, 0.52)), (8, (0.93, 0.16)), (9, (0.580, 0.58)),
            (10, (0.525, 0.20))]
    world_map(d, M, my, CW, 42 * S, pins)
    f = font(SANS, 8.5)
    d.text((M, my + 42 * S + 3 * S),
           "Numbered pins mark the 10 stories above. 8 is Tianwen-2, in deep space. [CLAIM] = single-source, unverified.",
           font=f, fill=GREY)
    y = my + 42 * S + 15 * S

    # ---- briefs: 26 one-liners, two columns
    hline(d, M, W - M, y, NAVY, 2)
    f = font(SANS_B, 12)
    d.text((M, y + 5 * S), "MORE FROM THE DAY — 26 BRIEFS", font=f, fill=NAVY)
    briefs = [
        ("FUJAIRAH", "Indian tanker Desh Viraat hit by projectile; 33 crew safe."),
        ("HORMUZ", "Guards claim they seized a U.S. drone boat. [CLAIM]"),
        ("ZAPORIZHZHIA", "Russian strikes kill 6, incl. a FAB-3000 bomb hit."),
        ("KYIV", "City has 700 MW of the 1,600 MW it needs; power 4–5 hrs a day."),
        ("KYIV", "Ukrenergo orders round-the-clock power cuts for 6 Dec."),
        ("BRUSSELS", "EU pays €1.8bn instalment for Ukraine air defence."),
        ("BRUSSELS", "U.S. approves Belgium sending 8 F-16s to Ukraine."),
        ("PARIS", "France and UK rally allies against Russia's shadow fleet."),
        ("PARIS", "France to cut visitor visas for Russians from 2027."),
        ("TALLINN", "Estonia shuts a border crossing with Russia."),
        ("WASHINGTON", "U.S. leaves Ukraine off the G20 summit guest list."),
        ("HAVANA", "Plane drops leaflets over Havana calling for elections."),
        ("BRUSSELS", "Belgium's De Wever calls coalition budget talks for Monday."),
        ("WEF", "Board offers its chair to ECB chief Christine Lagarde."),
        ("WORLD", "Nuclear-weapons-ban treaty ends first review conference."),
        ("SAN FRANCISCO", "Cognition raises $3bn+ at a $78bn valuation."),
        ("LUSAKA", "Generic HIV drug lenacapavir reaches Zambia at ~$40 a year."),
        ("SAN ANTONIO", "Man shot by ICE officer outside a shopping centre."),
        ("WASHINGTON", "Trump reportedly renews push for a $1.5tn defence budget."),
        ("WASHINGTON", "Trump names UN envoy Waltz press secretary from 1 Jan."),
        ("ZAGREB", "Hundreds of dachshunds join a Christmas parade."),
        ("BELGRADE", "Vučić's party to boycott Serbia's presidential vote."),
        ("BUENOS AIRES", "OECD cuts Argentina's 2026 growth forecast to 0.8%."),
        ("AUCKLAND", "Australia beat NZ 85–65 in FIBA U15 women's Oceania final."),
        ("BANJUL", "ECOWAS and Commonwealth observers watch the Gambia vote."),
        ("WAMENA", "Clean-up begins as 1,900 police reinforcements deploy."),
    ]
    bf = font(SANS_B, 10)
    tf = font(SANS, 10)
    by = y + 22 * S
    colw = CW // 2
    for i, (k, t) in enumerate(briefs):
        cx = M + (i // 13) * colw
        cy = by + (i % 13) * 11 * S
        d.text((cx, cy), "• " + k + " — ", font=bf, fill=RED)
        kw = d.textlength("• " + k + " — ", font=bf)
        # shrink text if it would overflow the column
        tf2 = tf
        while d.textlength(t, font=tf2) > colw - kw - 6 * S and tf2.size > 14:
            tf2 = ImageFont.truetype(SANS, tf2.size - 1)
        d.text((cx + kw, cy), t, font=tf2, fill=INK)
    y = by + 13 * 11 * S + 5 * S

    # ---- date check box + footer
    d.rounded_rectangle([M, y, W - M, y + 38 * S], radius=4 * S,
                        outline=RED, width=int(2 * S))
    f = font(SANS_B, 10)
    d.text((M + 8 * S, y + 3 * S), "DATE CHECK", font=f, fill=RED)
    f = font(SANS, 9)
    dc = ("LEFT OUT — NOT SATURDAY: Sarov blast (Thu, reported Fri, 5 dead) · "
          "Bolton sentenced (Fri) · U.S. jobs report (Fri: −6,000) · Nvidia "
          "10-Q delay (Fri) · Tunisia boat sank Fri (23 dead) · Papua toll of "
          "64 announced Fri.")
    lines = wrap(d, dc, f, CW - 16 * S)
    text_block(d, M + 8 * S, y + 15 * S, lines[:2], f, INK)
    y += 38 * S + 5 * S
    f = font(SANS, 9)
    foot = ("Every story above happened or was first reported on Saturday 5 December 2026.  "
            "Sources: Reuters · AP · BBC · Al Jazeera · CNBC · Xinhua · SpaceNews.")
    lines = wrap(d, foot, f, CW)
    text_block(d, M, y, lines[:1], f, GREY, align="center", max_w=CW)
    print("final y (unscaled):", y / S)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()

"""Round 2 torn-paper character rig and scene props for Water Station Vox.
Built strictly on tools/paper-kit/paper.py (Skia + numpy + Pillow) with real
grain, halftone dots, white cut sticker edges, soft shadows, and IK anatomical
arms/elbows/wrists/5-finger hands adapted from videos/water-station/ref/hands/vec.py.

Run: ~/.venvs/paper-kit/bin/python videos/water-station/vox/paper_rig.py
Outputs:
  videos/water-station/vox/assets/paper/*.png
  videos/water-station/vox/assets/paper/parts/*.png
  videos/water-station/vox/previews-v2/character-sheet.jpg
  /tmp/hand-zoom-check.jpg
"""
import os, sys, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'paper-kit'))
sys.path.insert(0, os.path.join(REPO, 'tools', 'motion-kit'))

import skia
import paper as pk
from paper import (
    W, H, C, P, S, RC, rr, clamp, h1, text, tw, fit,
    once, bake, put, jag, poly, tornrect, paper as torn_paper,
    dots, bg, newsprint, rays, _gp, _path, _fill, _clipdots,
    WHO, NAVY, WHITE, PAPER, YEL, RED, INK, MINT, LIN,
)

OUT = os.path.join(HERE, 'assets', 'paper')
PARTS = os.path.join(OUT, 'parts')
PREV2 = os.path.join(HERE, 'previews-v2')
os.makedirs(PARTS, exist_ok=True)
os.makedirs(PREV2, exist_ok=True)

GALLON_PATH = os.path.join(HERE, 'assets', 'products', 'gallon-cutout.png')
TUBE_ICE_PATH = os.path.join(HERE, 'assets', 'products', 'tube-ice.png')

# ── Colour helpers ───────────────────────────────────────────────────────────
def mix_hex(a, b, t):
    A = [int(a[i:i+2], 16) for i in (1, 3, 5)]
    B = [int(b[i:i+2], 16) for i in (1, 3, 5)]
    return '#%02X%02X%02X' % tuple(round(x + (y - x) * clamp(t)) for x, y in zip(A, B))

def dk(col, t=0.22): return mix_hex(col, '#1A0F1F', t)
def lt(col, t=0.24): return mix_hex(col, '#FFFFFF', t)

def stroke_round(col, w, a=1.0):
    p = S(col, w, a)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p

def circ(x, y, rx, ry=None):
    p = skia.Path()
    r2 = rx if ry is None else ry
    p.addOval(RC(x - rx, y - r2, 2 * rx, 2 * r2))
    return p

def cap_seg(c, x0, y0, x1, y1, w, col, a=1.0):
    c.drawLine(x0, y0, x1, y1, stroke_round(col, w, a))

def save_skia(img, path):
    img.save(path, skia.kPNG)

def render_sprite(w, h, draw_fn, border=9, g=0.45, pad=60, ss=1.5, sh=0.38, blur=12):
    return bake(w, h, draw_fn, ss=ss, g=g, border=border, blur=blur, pad=pad, sh=sh)

def sprite_to_png(sp, path):
    save_skia(sp.im, path)

# ── IK + tapered smooth anatomical limb (adapted from ref/hands/vec.py) ──────
def ik(a, target, l1, l2, bend=1):
    dx, dy = target[0] - a[0], target[1] - a[1]
    d = max(16.0, min(math.hypot(dx, dy), l1 + l2 - 2.0))
    an = math.atan2(dy, dx)
    cosA = max(-1.0, min(1.0, (l1 * l1 + d * d - l2 * l2) / (2.0 * l1 * d)))
    A = math.acos(cosA)
    elbow = (a[0] + l1 * math.cos(an + bend * A), a[1] + l1 * math.sin(an + bend * A))
    wrist = (a[0] + d * math.cos(an), a[1] + d * math.sin(an))
    return elbow, wrist

def limb_path(a, b, e, ws):
    """Tapered smooth limb through shoulder a, elbow b, wrist e with widths ws=(w0,w1,w2)."""
    def bz(p, q, r, t):
        return ((1-t)**2*p[0] + 2*(1-t)*t*q[0] + t*t*r[0],
                (1-t)**2*p[1] + 2*(1-t)*t*q[1] + t*t*r[1])
    k = 0.24
    m1 = (a[0] + (b[0] - a[0]) * (1 - k), a[1] + (b[1] - a[1]) * (1 - k))
    m2 = (b[0] + (e[0] - b[0]) * k, b[1] + (e[1] - b[1]) * k)
    pts = [a, ((a[0]+m1[0])/2, (a[1]+m1[1])/2), m1] + [bz(m1, b, m2, t/6) for t in range(1, 6)] + [m2, ((m2[0]+e[0])/2, (m2[1]+e[1])/2), e]
    n = len(pts)
    L, R = [], []
    for i, (x, y) in enumerate(pts):
        q = pts[min(i+1, n-1)]
        o = pts[max(i-1, 0)]
        dx, dy = q[0] - o[0], q[1] - o[1]
        d = math.hypot(dx, dy) or 1.0
        t = i / (n - 1)
        w = (ws[0] + (ws[1] - ws[0]) * min(1, t * 2) if t < 0.5
             else ws[1] + (ws[2] - ws[1]) * (t - 0.5) * 2) / 2.0
        L.append((x - dy/d * w, y + dx/d * w))
        R.append((x + dy/d * w, y - dx/d * w))
    p = poly(L + R[::-1])
    p = skia.Op(p, circ(a[0], a[1], ws[0] / 2.0), skia.PathOp.kUnion_PathOp)
    p = skia.Op(p, circ(e[0], e[1], ws[2] / 2.0), skia.PathOp.kUnion_PathOp)
    return p

# ── High-detail anatomical 5-finger hands (palm + thumb + 4 distinct fingers) ─
def draw_hand(c, wrist, ang_deg, kind, sk, side=1, scale=1.0):
    """Draw a real 5-finger hand anchored at wrist, extending along local +x.
    side = +1 (thumb on -y), -1 (thumb on +y). Zero balls, zero mittens!
    Kinds: open, wave, point, grip, grip_front, grip_back, pen, rest, flat_table, offer
    """
    d = dk(sk, 0.28)
    s_edge = dk(sk, 0.16)
    hi = lt(sk, 0.16)
    c.save()
    c.translate(wrist[0], wrist[1])
    c.rotate(ang_deg)
    c.scale(scale, scale * side)

    def draw_palm(w_len=40, h_half=24):
        p = _path(
            f'M-10 -15 C2 -18 14 {-h_half-2} 24 {-h_half} '
            f'C{w_len} {-h_half} {w_len+7} {-h_half+8} {w_len+7} 0 '
            f'C{w_len+7} {h_half-8} {w_len} {h_half} 24 {h_half} '
            f'C12 {h_half} 2 17 -10 15 Z'
        )
        c.drawPath(p, P(sk))
        # Subtle shadow on lower edge of palm
        c.save()
        c.clipPath(p, True)
        c.drawRect(RC(-14, h_half * 0.28, w_len + 28, h_half), P(dk(sk, 0.18), 0.55))
        c.restore()
        c.drawPath(p, stroke_round(d, 2.2, 0.6))
        return p

    def finger(x0, y0, ang, length, width, nail=False):
        a = math.radians(ang)
        x1 = x0 + math.cos(a) * length
        y1 = y0 + math.sin(a) * length
        # Slight darker outline for clear finger separation
        cap_seg(c, x0, y0, x1, y1, width + 3.2, d, 0.55)
        cap_seg(c, x0, y0, x1, y1, width, sk)
        # Subtle knuckle crease
        mx = x0 + math.cos(a) * length * 0.48
        my = y0 + math.sin(a) * length * 0.48
        nx, ny = -math.sin(a) * width * 0.30, math.cos(a) * width * 0.30
        cap_seg(c, mx - nx, my - ny, mx + nx, my + ny, 1.8, d, 0.45)
        if nail:
            tx = x0 + math.cos(a) * (length - width * 0.26)
            ty = y0 + math.sin(a) * (length - width * 0.26)
            c.drawCircle(tx, ty, width * 0.26, P(hi, 0.65))

    def thumb_2seg(x0, y0, ang1, l1, ang2, l2, w=15.0):
        a1 = math.radians(ang1)
        x1, y1 = x0 + math.cos(a1) * l1, y0 + math.sin(a1) * l1
        a2 = math.radians(ang2)
        x2, y2 = x1 + math.cos(a2) * l2, y1 + math.sin(a2) * l2
        p = skia.Path()
        p.moveTo(x0, y0); p.lineTo(x1, y1); p.lineTo(x2, y2)
        c.drawPath(p, stroke_round(d, w + 3.2, 0.55))
        c.drawPath(p, stroke_round(sk, w))
        # Nail dot
        c.drawCircle(x2 - math.cos(a2)*3, y2 - math.sin(a2)*3, w * 0.23, P(hi, 0.6))

    if kind in ('open', 'wave'):
        # 4 distinct clearly separated fingers of natural lengths
        fan = (-24, -7, 8, 24) if kind == 'wave' else (-18, -5, 7, 20)
        lens = (36, 44, 41, 32)
        ys = (-17, -6, 6, 17)
        ws = (12.5, 13.0, 12.2, 10.6)
        for y, an, ln, wd in zip(ys, fan, lens, ws):
            finger(34, y, an, ln, wd, nail=True)
        draw_palm(34, 24)
        # Opposable thumb clearly angled out
        thumb_2seg(8, -14, -56, 22, -40, 22, 14.5)
        # Palm life line crease
        c.drawPath(_path('M12 -10 Q25 -1 22 14'), stroke_round(d, 2.4, 0.55))

    elif kind == 'point':
        # 3 curled fingers (middle, ring, pinky) + extended index finger
        draw_palm(32, 23)
        # Extended index finger (2 crisp segments)
        finger(32, -14, -4, 48, 12.6, nail=True)
        # 3 curled fingers folded across front of palm
        for y, ln, wd in ((-1, 18, 12.0), (10, 16, 11.4), (19, 13, 10.2)):
            c.drawRRect(rr(22, y - wd/2, ln, wd, wd/2), P(sk))
            c.drawRRect(rr(22, y - wd/2, ln, wd, wd/2), stroke_round(d, 2.0, 0.6))
        # Thumb bent across side of curled middle finger
        thumb_2seg(8, -12, -26, 20, 18, 18, 13.5)

    elif kind == 'grip_front':
        # 4 distinct curled fingers drawn OVER the front edge of a prop (phone/handlebar/pen)
        for i, (y, wd) in enumerate(((-20, 13.0), (-7, 13.5), (6, 13.0), (18, 11.6))):
            ln = (34, 38, 36, 30)[i]
            c.drawRRect(rr(-4, y - wd/2, ln, wd, wd/2), P(dk(sk, 0.24), 0.5))
            c.drawRRect(rr(-4, y - wd/2 + 0.5, ln - 1, wd - 1, wd/2), P(sk))
            c.drawRRect(rr(-4, y - wd/2 + 0.5, ln - 1, wd - 1, wd/2), stroke_round(d, 2.0, 0.65))
            # Finger nail highlight on rounded tip
            c.drawCircle(ln - 10, y, wd * 0.24, P(hi, 0.55))

    elif kind == 'grip_back':
        draw_palm(34, 24)
        thumb_2seg(10, -16, -42, 20, -14, 20, 14.0)

    elif kind == 'grip':
        # Full standalone grip hand (wrist + palm + 4 curled fingers + thumb wrapping)
        draw_palm(30, 25)
        for i, (y, wd) in enumerate(((-18, 13.0), (-6, 13.4), (6, 12.8), (18, 11.4))):
            ln = (30, 33, 31, 26)[i]
            c.drawRRect(rr(14, y - wd/2, ln, wd, wd/2), P(sk))
            c.drawRRect(rr(14, y - wd/2, ln, wd, wd/2), stroke_round(d, 2.1, 0.65))
            c.drawCircle(14 + ln - 7, y, wd * 0.22, P(hi, 0.5))
        # Thumb wrapping strongly across top knuckles
        thumb_2seg(4, -14, -52, 20, 10, 24, 14.5)

    elif kind == 'pen':
        # Natural tripod pen pinch: ring/pinky curled under, index & middle + thumb gripping shaft
        draw_palm(32, 23)
        # Curled ring & pinky underneath
        for y, wd in ((9, 11.5), (18, 10.5)):
            c.drawRRect(rr(22, y - wd/2, 22, wd, wd/2), P(dk(sk, 0.08)))
            c.drawRRect(rr(22, y - wd/2, 22, wd, wd/2), stroke_round(d, 2.0, 0.6))
        # Middle finger slightly extended supporting pen
        finger(30, 1, 14, 30, 11.8)
        # Blue ballpoint pen shaft running diagonally through pinch
        c.save()
        c.translate(38, -6)
        c.rotate(-62)
        c.drawRRect(rr(-44, -6.5, 96, 13, 4), P('#0047FF'))
        c.drawRRect(rr(-44, -6.5, 96, 13, 4), stroke_round('#062473', 2.4))
        c.drawPath(poly([(-44, -6.5), (-68, 0), (-44, 6.5)]), P('#FDE68A'))
        c.drawPath(poly([(-60, -2.5), (-68, 0), (-60, 2.5)]), P('#0F172A'))
        c.drawRect(RC(28, -6.5, 16, 13), P('#CBD5E1'))
        c.restore()
        # Index finger & opposable thumb closing OVER the pen shaft
        finger(28, -11, -4, 31, 12.2, nail=True)
        thumb_2seg(8, -13, -38, 22, 6, 22, 13.8)

    elif kind == 'flat_table':
        # Hand resting naturally flat on a table surface (slightly side-angled, 4 distinct fingers + thumb)
        for y, an, ln, wd in ((-12, -10, 34, 11.8), (-3, -3, 38, 12.2), (6, 4, 35, 11.6), (14, 12, 28, 10.4)):
            finger(32, y, an, ln, wd, nail=True)
        draw_palm(34, 21)
        thumb_2seg(10, -13, -38, 20, -16, 18, 13.5)

    elif kind == 'rest':
        # Gently relaxed open-curved hand for crossed arms / resting
        for y, an, ln, wd in ((-14, -10, 30, 11.8), (-5, -2, 34, 12.2), (5, 5, 31, 11.6), (14, 13, 25, 10.4)):
            finger(30, y, an, ln, wd)
        draw_palm(32, 22)
        thumb_2seg(8, -12, -46, 18, -22, 18, 13.2)

    c.restore()

# ── Enhanced paper-kit heads (EXACT paper.py face, grain, dots, scarf/cap!) ──
EXT_MOOD = {
    'happy': dict(m='smile', brow=0.30, tb=0, look=(0, 0), op=1),
    'proud': dict(m='smile', brow=0.45, tb=-5, look=(0, -0.05), op=0.88),
    'shock': dict(m='o', brow=1.15, tb=-4, look=(0, 0.1), op=1.08, k=0.72),
    'shock_happy': dict(m='smile', brow=1.05, tb=-6, look=(0, 0.1), op=1.05, k=0.68),
    'stressed': dict(m='sad', brow=0.55, tb=18, look=(0, 0.05), op=1.0, sweat=True),
    'focused': dict(m='flat', brow=0.25, tb=6, look=(-0.55, 0.2), op=0.95),
    'shy': dict(m='flat', brow=0.2, tb=12, look=(-0.7, 0.5), op=0.95),
}

def draw_person_head(c, who, cx, cy, scale=0.58, mood='happy', look=None, tilt=0, flip=False):
    """Draw paper.py's EXACT textured head/hair/scarf/cap/earrings/moustache at cx, cy."""
    o = pk.person(who)
    q = dict(EXT_MOOD[mood])
    lk = look if look is not None else q['look']
    k = q.get('k', 0)
    op = q.get('op', 1)
    brow = q.get('brow', 0)
    tb = q.get('tb', 0)
    c.save()
    c.translate(cx, cy)
    c.scale(-scale if flip else scale, scale)
    c.rotate(tilt)
    c.translate(-300, -300)
    # Use raw sprite images (without extra double border inside assembled character)
    def blit(sp):
        c.save()
        c.translate(300 - sp.w/2 - sp.pad, 320 - sp.h/2 - sp.pad)
        c.scale(1/sp.ss, 1/sp.ss)
        c.drawImage(sp.im, 0, 0, LIN)
        c.restore()
    if o.back:
        blit(o.back)
    blit(o.neck)
    blit(o.head)
    blit(o.top)
    lx = lk[0] * 7
    for sx in (-1, 1):
        pk._eye(c, 300 + sx * 70 + lx, 276, op, lk)
        c.save()
        c.translate(300 + sx * 72 + lx, 218 - brow * 20)
        c.rotate(sx * tb)
        c.drawPath(_path('M-38 6 Q0 -14 38 4'), S(o.hair, 16))
        c.restore()
    c.save()
    c.translate(lx * 1.6, 0)
    c.drawImageRect(o.nose.im, RC(-10, -10, 620, 660), LIN)
    c.restore()
    if o.tache:
        blit(o.tache)
    pk._mouth(c, 300 + lx, 414 if o.tache else 398, q['m'], k)
    if q.get('sweat'):
        sp = _path('M444 162 C422 198 424 226 444 226 C464 226 466 198 444 162 Z')
        c.drawPath(sp, P('#4FC3F7'))
        c.drawPath(sp, stroke_round('#0277BD', 5))
        c.drawCircle(438, 206, 6, P(WHITE, 0.85))
    c.restore()

# ── Anatomical hips-up torso with halftone shading ───────────────────────────
def draw_torso(c, who, cx=380, top_y=340, bot_y=760):
    sk, skd, _ = WHO[who]
    shirt = {'ate': '#12A594', 'kuya': WHITE, 'girl': '#FF9DB5'}[who]
    sh_hw = 118 if who == 'kuya' else 102
    waist_hw = 88 if who == 'kuya' else 78
    hip_hw = 104 if who == 'kuya' else 92
    # Torso silhouette
    T = _path(
        f'M{cx-32} {top_y-16} '
        f'C{cx-68} {top_y-8} {cx-sh_hw} {top_y+8} {cx-sh_hw} {top_y+50} '
        f'C{cx-sh_hw+6} {top_y+145} {cx-waist_hw} {top_y+240} {cx-waist_hw} {top_y+295} '
        f'C{cx-waist_hw} {top_y+345} {cx-hip_hw} {bot_y-40} {cx-hip_hw} {bot_y} '
        f'L{cx+hip_hw} {bot_y} '
        f'C{cx+hip_hw} {bot_y-40} {cx+waist_hw} {top_y+345} {cx+waist_hw} {top_y+295} '
        f'C{cx+waist_hw} {top_y+240} {cx+sh_hw-6} {top_y+145} {cx+sh_hw} {top_y+50} '
        f'C{cx+sh_hw} {top_y+8} {cx+68} {top_y-8} {cx+32} {top_y-16} '
        f'Q{cx} {top_y+14} {cx-32} {top_y-16} Z'
    )
    c.drawPath(T, P(shirt))
    c.save()
    c.clipPath(T, True)
    if who == 'kuya':
        for i in range(9):
            c.drawRect(RC(cx - 140, top_y + 28 + i * 48, 280, 18), P('#0047FF'))
    # Halftone right-side shadow
    dots(c, (cx + 12, top_y, sh_hw + 10, bot_y - top_y), INK, 0.24, 13, 0, 5.5, 42, lambda u, v: clamp(u * 1.4 - 0.15))
    # Left shirt crease
    c.drawPath(_path(f'M{cx-sh_hw+28} {top_y+110} Q{cx-sh_hw+42} {top_y+210} {cx-waist_hw+14} {top_y+290}'), stroke_round(dk(shirt, 0.28), 3.5, 0.45))
    c.restore()
    c.drawPath(T, stroke_round(dk(shirt, 0.34), 3.5, 0.65))

    # Crisp collar
    if who != 'kuya':
        c.drawPath(_path(f'M{cx-36} {top_y-12} Q{cx} {top_y+30} {cx+36} {top_y-12}'), stroke_round(dk(shirt, 0.30), 8))
    else:
        c.drawPath(_path(f'M{cx-40} {top_y-12} Q{cx} {top_y+26} {cx+40} {top_y-12}'), stroke_round('#0034BD', 9))

    # Ate Joy white apron + pocket + blue water drop badge
    if who == 'ate':
        A = _path(
            f'M{cx-54} {top_y+42} L{cx+54} {top_y+42} '
            f'L{cx+68} {top_y+155} L{cx+hip_hw+6} {top_y+215} '
            f'L{cx+hip_hw+8} {bot_y} L{cx-hip_hw-8} {bot_y} '
            f'L{cx-hip_hw-6} {top_y+215} L{cx-68} {top_y+155} Z'
        )
        c.drawPath(A, P(WHITE))
        c.save()
        c.clipPath(A, True)
        dots(c, (cx + 16, top_y + 42, hip_hw, bot_y - top_y), '#94A3B8', 0.32, 13, 0, 5, 42, lambda u, v: clamp(u * 1.4 - 0.1))
        c.restore()
        c.drawPath(A, stroke_round('#94A3B8', 3.5, 0.7))
        # Straps up to shoulders
        c.drawLine(cx - 50, top_y + 46, cx - 44, top_y - 4, stroke_round(WHITE, 16))
        c.drawLine(cx + 50, top_y + 46, cx + 44, top_y - 4, stroke_round(WHITE, 16))
        # Apron pocket
        c.drawRRect(rr(cx - 42, top_y + 228, 84, 62, 10), P('#F1F5F9'))
        c.drawRRect(rr(cx - 42, top_y + 228, 84, 62, 10), stroke_round('#94A3B8', 3.0))
        # Tiny AquaLinis water drop logo on bib
        dp = _path(f'M{cx} {top_y+96} C{cx-22} {top_y+128} {cx-20} {top_y+152} {cx} {top_y+152} C{cx+20} {top_y+152} {cx+22} {top_y+128} {cx} {top_y+96} Z')
        c.drawPath(dp, P('#0C72C4'))
        c.drawCircle(cx - 5, top_y + 132, 4, P('#7DD3FC', 0.9))

# ── Draw one complete anatomical arm (sleeve + upper arm + elbow + forearm + wrist + hand) ──
def draw_arm(c, shoulder, target, who, l1=136, l2=122, bend=1, hand_kind='open', hand_ang=None, side=1, hand_scale=1.0, draw_hand_fn=True, elbow_hint=None):
    sk, skd, _ = WHO[who]
    shirt = {'ate': '#12A594', 'kuya': WHITE, 'girl': '#FF9DB5'}[who]
    d_sk = dk(sk, 0.25)

    if elbow_hint is not None:
        elbow = elbow_hint
        wrist = target
    else:
        elbow, wrist = ik(shoulder, target, l1, l2, bend)

    arm_p = limb_path(shoulder, elbow, wrist, (46, 40, 28))
    c.drawPath(arm_p, P(sk))
    # Two-tone halftone shade along underside of arm
    c.save()
    c.clipPath(arm_p, True)
    sh_p = skia.Path(arm_p)
    sh_p.offset(-6, -8)
    c.drawPath(skia.Op(arm_p, sh_p, skia.PathOp.kDifference_PathOp), P(skd, 0.72))
    dots(c, (min(shoulder[0], elbow[0], wrist[0]) - 30, min(shoulder[1], elbow[1], wrist[1]) - 30, 320, 320), skd, 0.36, 11, 0, 4.2, 42)
    c.restore()
    c.drawPath(arm_p, stroke_round(d_sk, 2.8, 0.65))

    # Subtle elbow crease
    ang_up = math.atan2(elbow[1] - shoulder[1], elbow[0] - shoulder[0])
    ang_lo = math.atan2(wrist[1] - elbow[1], wrist[0] - elbow[0])
    mid_ang = (ang_up + ang_lo) / 2.0 + math.pi / 2.0
    c.drawLine(
        elbow[0] - math.cos(mid_ang) * 9, elbow[1] - math.sin(mid_ang) * 9,
        elbow[0] + math.cos(mid_ang) * 9, elbow[1] + math.sin(mid_ang) * 9,
        stroke_round(d_sk, 2.5, 0.55),
    )

    # Short sleeve angled cleanly down the upper arm with cuff rim
    vx, vy = elbow[0] - shoulder[0], elbow[1] - shoulder[1]
    L_ = math.hypot(vx, vy) or 1.0
    ux, uy = vx / L_, vy / L_
    sl_len = min(72.0, L_ * 0.60)
    sl_end = (shoulder[0] + ux * sl_len, shoulder[1] + uy * sl_len)
    sl_p = limb_path(shoulder, ((shoulder[0]+sl_end[0])/2, (shoulder[1]+sl_end[1])/2), sl_end, (62, 66, 68))
    c.drawPath(sl_p, P(shirt))
    c.save()
    c.clipPath(sl_p, True)
    if who == 'kuya':
        for k in range(-2, 4):
            c.drawRect(RC(shoulder[0]-80, shoulder[1] + k*24, 160, 10), P('#0047FF'))
    dots(c, (shoulder[0] - 80, shoulder[1] - 80, 160, 160), INK, 0.16, 11, 0, 4, 42)
    c.restore()
    c.drawPath(sl_p, stroke_round(dk(shirt, 0.34), 3.0, 0.68))
    # Sleeve cuff band
    nx, ny = -uy * 31, ux * 31
    cap_seg(c, sl_end[0] - nx, sl_end[1] - ny, sl_end[0] + nx, sl_end[1] + ny, 8.5, dk(shirt, 0.25) if who != 'kuya' else '#0047FF')

    f_ang = math.degrees(ang_lo) if hand_ang is None else hand_ang
    if draw_hand_fn and hand_kind:
        draw_hand(c, wrist, f_ang, hand_kind, sk, side=side, scale=hand_scale)
    return elbow, wrist, f_ang

# ── Props held inside hands (sandwich-gripped between palm and fingers!) ─────
def draw_ringing_phone(c, cx, cy, rot=0):
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    # Vibrate sound arcs
    for side_x in (-1, 1):
        for r in (54, 70):
            p = skia.Path()
            p.addArc(RC(-r, -r, 2*r, 2*r), -34 if side_x > 0 else 146, 68)
            c.drawPath(p, stroke_round('#FFD60A', 6.5))
    # Classic dark shop phone
    c.drawRRect(rr(-38, -68, 76, 136, 16), P('#1E293B'))
    c.drawRRect(rr(-38, -68, 76, 136, 16), stroke_round(WHITE, 3.0))
    c.drawRRect(rr(-30, -54, 60, 108, 10), P('#38BDF8'))
    c.drawRRect(rr(-26, -34, 52, 46, 8), P(WHITE))
    text(c, 'RING!', 0, -4, 'AC', 22, RED, 'c')
    c.drawCircle(0, 32, 11, P('#16A34A'))
    c.restore()

def draw_held_phone(c, cx, cy, w=146, h=250, rot=0, accent='#0C72C4', label='ORDER'):
    c.save()
    c.translate(cx, cy)
    c.rotate(rot)
    c.drawRRect(rr(-w/2 - 3, -h/2 - 3, w + 6, h + 6, 24), P('#1E293B'))
    c.drawRRect(rr(-w/2 - 3, -h/2 - 3, w + 6, h + 6, 24), stroke_round('#94A3B8', 3.0))
    c.drawRRect(rr(-w/2 + 6, -h/2 + 8, w - 12, h - 16, 18), P('#F0F8FF'))
    c.drawRRect(rr(-22, -h/2 + 12, 44, 10, 5), P('#0F172A'))
    c.drawRRect(rr(-w/2 + 16, -h/2 + 34, w - 32, h * 0.44, 12), P(accent))
    text(c, label, 0, -10, 'AC', 28, WHITE, 'c')
    for i in range(3):
        c.drawRRect(rr(-w/2 + 18, 28 + i * 24, w - 36, 13, 6), P('#CBD5E1'))
    c.restore()

# ── Assembled Character Poses ────────────────────────────────────────────────
def make_ate_01_writing():
    def d(c):
        draw_torso(c, 'ate', 380, 345, 770)
        # Left arm: natural V-bend down to elbow (178,468) then up to wrist gripping ringing phone
        sh_l = (278, 392)
        draw_arm(c, sh_l, (176, 396), 'ate', elbow_hint=(182, 478), hand_kind='grip_back', hand_ang=-76, side=-1, hand_scale=1.02)
        draw_ringing_phone(c, 166, 342, rot=-14)
        draw_hand(c, (132, 352), -6, 'grip_front', WHO['ate'][0], side=1, scale=0.88)

        # Right arm: natural bend down-out to elbow (586,478) then forward pinching blue pen
        sh_r = (482, 392)
        draw_arm(c, sh_r, (518, 558), 'ate', elbow_hint=(590, 488), hand_kind='pen', hand_ang=152, side=-1, hand_scale=1.06)

        # Stressed head looking right at us!
        draw_person_head(c, 'ate', 380, 206, 0.56, mood='stressed', look=(0, 0.02), tilt=-3)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_ate_02_shocked():
    def d(c):
        draw_torso(c, 'ate', 380, 345, 770)
        # Elbows cleanly DOWN & OUT below shoulders, forearms angled UP with open 5-finger hands!
        draw_arm(c, (278, 392), (148, 318), 'ate', elbow_hint=(172, 484), hand_kind='open', hand_ang=-108, side=-1, hand_scale=1.06)
        draw_arm(c, (482, 392), (612, 318), 'ate', elbow_hint=(588, 484), hand_kind='open', hand_ang=-72, side=1, hand_scale=1.06)
        draw_person_head(c, 'ate', 380, 206, 0.56, mood='shock_happy', tilt=2)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_ate_03_tapping():
    def d(c):
        draw_torso(c, 'ate', 380, 345, 770)
        # Left arm cradles phone; palm behind -> phone -> 4 fingers wrap left bezel
        draw_arm(c, (278, 392), (288, 540), 'ate', elbow_hint=(208, 496), hand_kind='grip_back', hand_ang=-20, side=1, hand_scale=1.02)
        draw_held_phone(c, 376, 512, 146, 250, rot=-5, accent='#0C72C4', label='POS')
        draw_hand(c, (296, 520), 6, 'grip_front', WHO['ate'][0], side=1, scale=0.88)
        # Right arm taps lower half of screen so "POS" label stays 100% readable!
        draw_arm(c, (482, 392), (446, 566), 'ate', elbow_hint=(562, 492), hand_kind='point', hand_ang=-158, side=-1, hand_scale=1.02)
        draw_person_head(c, 'ate', 380, 206, 0.56, mood='focused', look=(-0.05, 0.65), tilt=-2)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_ate_04_proud_crossed():
    def d(c):
        draw_torso(c, 'ate', 380, 345, 770)
        # Right forearm tucked UNDER crossing left; fingers resting at left bicep
        draw_arm(c, (482, 392), (298, 516), 'ate', l1=122, l2=118, bend=-1, hand_kind='rest', hand_ang=-178, side=-1, hand_scale=0.96, elbow_hint=(526, 496))
        # Left forearm crossing OVER right; fingers gripping right upper arm clearly!
        draw_arm(c, (278, 392), (470, 492), 'ate', l1=122, l2=118, bend=1, hand_kind='rest', hand_ang=-16, side=1, hand_scale=0.98, elbow_hint=(234, 496))
        draw_person_head(c, 'ate', 380, 206, 0.56, mood='proud', tilt=2)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_ate_05_holding_out():
    def d(c):
        draw_torso(c, 'ate', 380, 345, 770)
        # Arms reach forward holding a big phone straight out toward us
        draw_arm(c, (278, 392), (252, 520), 'ate', l1=124, l2=116, bend=1, hand_kind='grip_back', hand_ang=-15, side=1, hand_scale=1.02)
        draw_arm(c, (482, 392), (508, 520), 'ate', l1=124, l2=116, bend=-1, hand_kind='grip_back', hand_ang=195, side=-1, hand_scale=1.02)
        draw_held_phone(c, 380, 498, 224, 310, rot=0, accent='#0047FF', label='SMART APP')
        # Crisp 4 wrapped fingers gripping BOTH left and right edges of phone!
        draw_hand(c, (262, 502), 0, 'grip_front', WHO['ate'][0], side=1, scale=0.98)
        draw_hand(c, (498, 502), 180, 'grip_front', WHO['ate'][0], side=-1, scale=0.98)
        draw_person_head(c, 'ate', 380, 206, 0.56, mood='happy', tilt=1)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_girl_01_reaching():
    def d(c):
        draw_torso(c, 'girl', 380, 345, 770)
        # Left arm: natural bend DOWN to elbow (196, 502) then reaching out left to tap phone!
        draw_arm(c, (278, 392), (96, 444), 'girl', elbow_hint=(196, 502), hand_kind='point', hand_ang=-174, side=-1, hand_scale=1.10)
        # Right hand resting naturally flat on the kitchen tabletop
        draw_arm(c, (482, 392), (558, 608), 'girl', elbow_hint=(582, 488), hand_kind='flat_table', hand_ang=152, side=-1, hand_scale=1.05)
        draw_person_head(c, 'girl', 380, 206, 0.56, mood='focused', look=(-0.6, 0.15), tilt=-4)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

def make_girl_02_waving():
    def d(c):
        draw_torso(c, 'girl', 380, 345, 770)
        # Left arm: elbow cleanly DOWN & OUT (176, 468), forearm waving UP with open 5-finger hand!
        draw_arm(c, (278, 392), (132, 294), 'girl', elbow_hint=(176, 468), hand_kind='wave', hand_ang=-112, side=-1, hand_scale=1.06)
        # Right arm cradling phone with wrapped 4-finger grip
        draw_arm(c, (482, 392), (508, 520), 'girl', elbow_hint=(568, 488), hand_kind='grip_back', hand_ang=175, side=-1, hand_scale=1.0)
        draw_held_phone(c, 428, 496, 134, 224, rot=6, accent='#0C72C4', label='ON WAY')
        draw_hand(c, (498, 504), 182, 'grip_front', WHO['girl'][0], side=-1, scale=0.86)
        draw_person_head(c, 'girl', 380, 206, 0.56, mood='happy', tilt=3)
    return render_sprite(760, 820, d, border=10, g=0.46, pad=50)

# ── Halftone helper for the REAL gallon-cutout.png ───────────────────────────
def halftone_pil(pil_rgba, target_w, dark='#0A329E', light='#EAF4FF', cell=6, con=1.28):
    bbox = pil_rgba.getbbox()
    if bbox:
        pil_rgba = pil_rgba.crop(bbox)
    ss = 2
    h = int(target_w * pil_rgba.height / pil_rgba.width)
    arr = np.asarray(pil_rgba.resize((int(target_w * ss), int(h * ss)), Image.LANCZOS), 'f4') / 255.0
    g = arr[..., :3] @ np.array([0.299, 0.587, 0.114], 'f4')
    al = arr[..., 3]
    valid = g[al > 0.45]
    lo, hi = (np.percentile(valid, 4), np.percentile(valid, 96)) if len(valid) else (0.0, 1.0)
    g = np.clip((np.clip((g - lo) / (hi - lo + 1e-6), 0, 1) - 0.5) * con + 0.5, 0, 1)
    yy, xx = np.mgrid[0:g.shape[0], 0:g.shape[1]]
    th = math.radians(38)
    q = cell * ss
    u = (xx * math.cos(th) + yy * math.sin(th)) / q * 2 * math.pi
    v = (-xx * math.sin(th) + yy * math.cos(th)) / q * 2 * math.pi
    k = np.clip((g - ((np.cos(u) + np.cos(v)) / 4.0 + 0.5)) * 4.2 + 0.5, 0, 1)[..., None]
    D = np.array([int(dark[i:i+2], 16) for i in (1, 3, 5)], 'f4')
    L = np.array([int(light[i:i+2], 16) for i in (1, 3, 5)], 'f4')
    A = np.clip((al - 0.45) * 6.0 + 0.5, 0, 1)[..., None]
    # Blend 55% halftone + 45% original crisp aqua-blue tint so it still looks like the real bottle!
    orig_rgb = arr[..., :3] * 255.0
    ht_rgb = D * (1 - k) + L * k
    rgb = np.clip(ht_rgb * 0.52 + orig_rgb * 0.48, 0, 255)
    out = np.dstack([rgb * A, A * 255]).astype('u1')
    return skia.Image.fromarray(np.ascontiguousarray(out), colorType=skia.kRGBA_8888_ColorType), target_w, h

def make_gallon_sprite(target_w=460, level='full'):
    raw = Image.open(GALLON_PATH).convert('RGBA')
    if level == 'low':
        # Apply low-water tint STRICTLY inside the real bottle alpha mask (zero rectangular box artifact!)
        arr = np.asarray(raw, 'f4').copy()
        hh = arr.shape[0]
        split_y = int(hh * 0.72)
        alpha_mask = (arr[..., 3] > 20)[..., None]
        # Upper empty plastic: lighter & slightly frosted
        upper = arr[:split_y, :, :3]
        gray = upper.mean(axis=2, keepdims=True)
        tinted_up = np.clip(gray * 0.55 + upper * 0.45 + 52, 0, 255)
        arr[:split_y, :, :3] = np.where(alpha_mask[:split_y], tinted_up, arr[:split_y, :, :3])
        arr[:split_y, :, 3] = arr[:split_y, :, 3] * 0.88
        # Lower remaining water (~28%): richer saturated water blue inside bottle alpha ONLY
        low = arr[split_y:, :, :3]
        blue_tint = np.array([6.0, 128.0, 208.0], 'f4')
        tinted_low = np.clip(low * 0.65 + blue_tint * 0.35, 0, 255)
        arr[split_y:, :, :3] = np.where(alpha_mask[split_y:], tinted_low, arr[split_y:, :, :3])
        raw = Image.fromarray(arr.astype('u1'), 'RGBA')
    sk_im, w, h = halftone_pil(raw, target_w, dark='#0B3B9E', light='#E6F5FF', cell=6, con=1.22)
    def d(c):
        c.drawImageRect(sk_im, RC(0, 0, w, h), LIN)
        if level == 'low':
            wy = h * 0.72
            c.drawPath(_path(f'M{w*0.04:.1f} {wy:.1f} Q{w*0.28:.1f} {wy-12:.1f} {w*0.5:.1f} {wy:.1f} Q{w*0.72:.1f} {wy+12:.1f} {w*0.96:.1f} {wy:.1f}'), stroke_round('#0077CC', 7, 0.9))
            c.drawPath(_path(f'M{w*0.04:.1f} {wy-4:.1f} Q{w*0.28:.1f} {wy-16:.1f} {w*0.5:.1f} {wy-4:.1f} Q{w*0.72:.1f} {wy+8:.1f} {w*0.96:.1f} {wy-4:.1f}'), stroke_round('#E0F7FF', 5, 0.9))
    return render_sprite(w, h, d, border=12, g=0.32, pad=36, ss=1.5)

# ── Kuya on a REAL detailed 3/4 Filipino water-delivery motorcycle ───────────
def make_kuya_motorcycle():
    gal_raw = Image.open(GALLON_PATH).convert('RGBA')
    gal_im, gw, gh = halftone_pil(gal_raw, 175, dark='#0B3B9E', light='#E6F5FF', cell=5, con=1.2)
    def d(c):
        # 1. Rear welded steel rack + TWO halftone real water gallons strapped down!
        c.drawRRect(rr(42, 345, 290, 26, 8), P('#475569'))
        c.drawRRect(rr(42, 345, 290, 26, 8), stroke_round('#1E293B', 4))
        # Rack vertical bars
        for rx in (78, 224, 304):
            c.drawLine(rx, 358, rx + 26, 482, stroke_round('#334155', 14))
        # Left & right real halftone gallons behind/beside rider
        c.save(); c.translate(64, 152); c.rotate(-5); c.drawImageRect(gal_im, RC(0, 0, gw, gh), LIN); c.restore()
        c.save(); c.translate(168, 178); c.rotate(4); c.drawImageRect(gal_im, RC(0, 0, gw, gh), LIN); c.restore()
        # Orange ratchet strap holding gallons firmly to rack
        c.drawPath(_path('M58 296 Q178 338 326 306'), stroke_round('#F97316', 14))
        c.drawPath(_path('M58 296 Q178 338 326 306'), stroke_round('#9A3412', 4))

        # 2. Rear tire & exhaust muffler
        c.drawCircle(152, 548, 86, P('#1E293B'))
        c.drawCircle(152, 548, 86, stroke_round('#0F172A', 6))
        c.drawCircle(152, 548, 48, P('#94A3B8'))
        for i in range(6):
            a = i * math.pi / 3
            cap_seg(c, 152, 548, 152 + 46*math.cos(a), 548 + 46*math.sin(a), 7, '#334155')
        c.drawCircle(152, 548, 18, P('#1E293B'))
        # Exhaust pipe
        c.drawPath(_path('M240 536 L98 486 L74 498 L234 558 Z'), P('#64748B'))
        c.drawPath(_path('M240 536 L98 486'), stroke_round('#CBD5E1', 6))

        # 3. Sculpted underbone motorcycle frame (red/navy Filipino delivery bike)
        frame = _path(
            'M118 418 L342 406 L448 424 L478 358 L544 358 L556 462 '
            'L478 524 L278 528 L178 468 L112 454 Z'
        )
        c.drawPath(frame, P('#DC2626'))
        c.save()
        c.clipPath(frame, True)
        dots(c, (110, 350, 460, 200), '#7F1D1D', 0.35, 13, 0, 5.2, 42, lambda u, v: clamp(v * 1.4 - 0.1))
        # Crisp navy racing stripe
        c.drawPath(_path('M110 434 L560 398 L560 426 L110 462 Z'), P('#0F2A6B'))
        c.restore()
        c.drawPath(frame, stroke_round('#7F1D1D', 4))
        # Seat cushion
        seat = _path('M214 398 C250 374 378 374 416 400 L402 422 L222 422 Z')
        c.drawPath(seat, P('#1E293B'))
        c.drawPath(seat, stroke_round('#475569', 3.5))

        # 4. Kuya torso + bent jeans leg + sneaker on footpeg + anatomical arms!
        # Jeans leg bent forward on bike
        leg_p = limb_path((312, 396), (408, 434), (422, 536), (62, 52, 40))
        c.drawPath(leg_p, P('#1D4ED8'))
        c.save()
        c.clipPath(leg_p, True)
        dots(c, (290, 380, 180, 190), '#1E3A8A', 0.42, 11, 0, 4.5, 42)
        c.restore()
        c.drawPath(leg_p, stroke_round('#1E3A8A', 3.5))
        # Sneaker on footpeg
        c.drawRRect(rr(400, 526, 78, 34, 14), P(WHITE))
        c.drawRRect(rr(400, 526, 78, 34, 14), stroke_round('#1E293B', 3.5))
        c.drawRect(RC(400, 550, 78, 10), P('#0F172A'))

        # Far/left arm drawn cleanly BEHIND torso reaching to far handlebar
        draw_arm(c, (396, 252), (512, 268), 'kuya', elbow_hint=(446, 306), hand_kind='grip', hand_ang=10, side=-1, hand_scale=0.84)

        # Kuya torso leaning slightly forward dynamically
        c.save()
        c.translate(322, 212)
        c.rotate(10)
        c.translate(-380, -345)
        draw_torso(c, 'kuya', 380, 345, 588)
        c.restore()

        # Kuya exact paper-kit head (blue cap, moustache, determined happy grin!)
        draw_person_head(c, 'kuya', 348, 118, 0.44, mood='happy', look=(0.65, 0.05), tilt=6)

        # 5. Front telescopic forks, fender, headlight cowl & HUGE detailed front wheel (bottom flush at y=634!)
        c.drawCircle(542, 534, 100, P('#1E293B'))
        c.drawCircle(542, 534, 100, stroke_round('#0F172A', 9))
        # Tire tread dashes
        for i in range(16):
            a = i * math.pi / 8
            cap_seg(c, 542 + 91*math.cos(a), 534 + 91*math.sin(a), 542 + 100*math.cos(a), 534 + 100*math.sin(a), 6, '#334155')
        c.drawCircle(542, 534, 58, P('#CBD5E1'))
        c.drawCircle(542, 534, 50, P('#334155'))
        for i in range(8):
            a = i * math.pi / 4
            cap_seg(c, 542, 534, 542 + 50*math.cos(a), 534 + 50*math.sin(a), 6, '#E2E8F0')
        c.drawCircle(542, 534, 19, P('#DC2626'))
        c.drawCircle(542, 534, 32, S('#94A3B8', 5))
        # Front telescopic fork tubes
        cap_seg(c, 492, 342, 542, 534, 18, '#64748B')
        cap_seg(c, 492, 342, 542, 534, 8, '#E2E8F0')
        # Front red mudguard over tire
        c.drawPath(_path('M454 486 Q536 412 622 460 Q560 448 476 494 Z'), P('#DC2626'))
        c.drawPath(_path('M454 486 Q536 412 622 460'), stroke_round(WHITE, 4))
        # Glowing headlight housing
        c.drawRRect(rr(486, 286, 86, 58, 20), P('#0F2A6B'))
        c.drawRRect(rr(486, 286, 86, 58, 20), stroke_round(WHITE, 3.5))
        c.drawOval(RC(532, 294, 48, 42), P('#FEF08A'))
        c.drawOval(RC(542, 300, 26, 24), P(WHITE, 0.92))
        # Side mirrors
        cap_seg(c, 474, 274, 458, 212, 6, '#1E293B')
        c.drawOval(RC(436, 198, 44, 26), P('#0F172A'))
        c.drawOval(RC(442, 202, 32, 18), P('#BAE6FD'))
        # Wide handlebar tube + rubber grip
        cap_seg(c, 466, 282, 558, 268, 16, '#334155')
        cap_seg(c, 420, 298, 484, 282, 22, '#0F172A')

        # 6. Near/right arm anchored cleanly to Kuya's near shoulder, bending DOWN to elbow then UP to handlebar grip!
        draw_arm(c, (292, 250), (446, 292), 'kuya', elbow_hint=(348, 344), hand_kind='grip_back', hand_ang=14, side=1, hand_scale=0.92)
        cap_seg(c, 426, 294, 476, 282, 18, '#0F172A')
        draw_hand(c, (434, 290), 20, 'grip_front', WHO['kuya'][0], side=1, scale=0.80)
    return render_sprite(690, 680, d, border=11, g=0.40, pad=40, ss=1.5)

# ── Torn-paper Scene Worlds & Props (Scenes 1, 6, 8) ─────────────────────────
def make_s01_world():
    s = skia.Surface(W, H)
    c = s.getCanvas()
    bg(c, 0.0, 'red')
    newsprint(c, 0.0, 200, 1300, 0.10, 7, -3, YEL)
    # Real wooden station desk/counter filling lower third y=1320..1920 (never empty!)
    desk_top = poly([(-30, 1330), (1110, 1310), (1110, 1940), (-30, 1940)])
    c.drawPath(desk_top, P('#8C582B'))
    c.save()
    c.clipPath(desk_top, True)
    r = random.Random(11)
    for i in range(18):
        yy = 1340 + i * 36
        c.drawLine(-20, yy, 1100, yy + r.uniform(-8, 8), stroke_round('#6E401A', r.uniform(2, 6), 0.38))
        c.drawLine(-20, yy + 10, 1100, yy + 10 + r.uniform(-6, 6), stroke_round('#C68D53', 2, 0.25))
    dots(c, (0, 1320, W, 620), '#3B200B', 0.28, 18, 0, 6.5, 42, lambda u, v: clamp(v * 1.15 - 0.1))
    # Front lip highlight
    c.drawRect(RC(0, 1320, W, 18), P('#B87B44'))
    # Spilled water puddle spreading across the counter
    pud = _path('M90 1480 C160 1420 340 1430 430 1475 C520 1520 470 1620 310 1620 C140 1620 20 1550 90 1480 Z')
    c.drawPath(pud, P('#38BDF8', 0.52))
    c.drawPath(pud, stroke_round('#E0F7FF', 4, 0.65))
    c.restore()
    # Paper grain over whole world
    c.drawPaint(_gp(0.28))
    return s.makeImageSnapshot()

def make_s01_notebook():
    def d(c):
        w, h = 880, 650
        c.drawPath(tornrect(0, 0, w, h, 31, 9, 'trbl'), P(PAPER))
        q = tornrect(14, 14, w - 28, h - 28, 32, 7, 'trbl')
        c.drawPath(q, P('#FFFBF0'))
        c.save()
        c.clipPath(q, True)
        # Spiral left red binding edge
        c.drawRect(RC(0, 0, 44, h), P('#B91C1C'))
        for i in range(11):
            ry = 48 + i * 54
            c.drawRRect(rr(14, ry, 52, 16, 8), P('#475569'))
            c.drawCircle(60, ry + 8, 9, P('#1E293B'))
        # Red margin + blue ruled lines
        c.drawLine(112, 0, 112, h, stroke_round('#EF4444', 3.5, 0.72))
        for i in range(8):
            ly = 132 + i * 64
            c.drawLine(46, ly, w, ly, stroke_round('#60A5FA', 2.4, 0.62))
        # Header & messy handwritten orders
        text(c, 'ORDERS — MANUAL LIST', 136, 94, 'AC', 48, NAVY)
        rows = [
            ('Aling Nena', '2 gal', '₱60', '#1E3A8A', False),
            ('Mang Tonyo', '3 gal', '₱90', '#1E3A8A', False),
            ('Ate Joy', '2 gal (pending)', '₱60', '#B91C1C', True),
            ('Rico', '1 gal + ice', '₱80', '#1E3A8A', False),
            ('Bagong suki', '4 gal', '₱120', '#1E3A8A', False),
            ('Trisha', '2 gal (utang?)', '???', '#B91C1C', False),
            ('Lito', '5 gal', '₱150', '#1E3A8A', False),
        ]
        for i, (nm, qt, prc, col, strike) in enumerate(rows):
            yy = 180 + i * 64
            text(c, nm, 136, yy, 'CB', 44, col)
            text(c, qt, 446, yy, 'CB', 38, col)
            text(c, prc, w - 42, yy, 'CB', 44, col, 'r')
            if strike:
                c.drawLine(128, yy - 12, w - 34, yy - 12, stroke_round(RED, 6))
        # Messy smeared blue-water ink stain where gallon hits!
        c.drawOval(RC(160, 290, 290, 190), P('#38BDF8', 0.34))
        c.drawOval(RC(210, 330, 180, 110), P('#1D4ED8', 0.22))
        # Big red X slashed over the manual list
        c.drawLine(132, 138, 760, 560, stroke_round(RED, 22, 0.78))
        c.drawLine(760, 130, 140, 570, stroke_round(RED, 22, 0.78))
        c.restore()
    return render_sprite(880, 650, d, border=6, g=0.45, pad=36, ss=1.4)

def make_s01_gallon_splash():
    gal_raw = Image.open(GALLON_PATH).convert('RGBA')
    gal_im, gw, gh = halftone_pil(gal_raw, 360, dark='#0A329E', light='#EBF7FF', cell=6, con=1.25)
    def d(c):
        # Layered torn-paper blue water splash bursting out behind & around bottom!
        splash_b = _path('M76 550 Q-6 456 22 366 Q84 440 132 496 L444 496 Q490 426 552 352 Q584 456 492 556 Z')
        c.drawPath(splash_b, P(WHITE))
        splash_in = _path('M96 544 Q18 462 38 388 Q94 454 142 504 L432 504 Q478 440 532 374 Q560 460 478 548 Z')
        c.drawPath(splash_in, P('#38BDF8'))
        # Real halftone 5-gallon bottle tilted crashing down (cap fully inside frame!)
        c.save()
        c.translate(292, 326)
        c.rotate(-10)
        c.drawImageRect(gal_im, RC(-gw/2, -gh/2, gw, gh), LIN)
        c.restore()
        # Foreground flying paper droplets
        for dx, dy, rx in ((34, 285, 22), (534, 268, 25), (76, 212, 14), (502, 194, 15), (26, 386, 12), (552, 372, 14)):
            c.drawCircle(dx, dy, rx + 5, P(WHITE))
            c.drawCircle(dx, dy, rx, P('#38BDF8'))
    return render_sprite(580, 640, d, border=0, g=0.35, pad=40, ss=1.4)

def make_s01_fg_slip(txt='3 GAL · ₱90?', seed=71):
    def d(c):
        c.drawPath(tornrect(0, 0, 280, 128, seed, 8, 'trbl'), P(PAPER))
        c.drawPath(tornrect(10, 10, 260, 108, seed+3, 6, 'trbl'), P('#FFF5D1'))
        c.drawLine(24, 86, 256, 86, stroke_round('#60A5FA', 2.5))
        text(c, txt, 140, 74, 'CB', 46, RED, 'c')
    return render_sprite(280, 128, d, border=0, g=0.45, pad=22, ss=1.4)

def make_s06_world():
    s = skia.Surface(W, H)
    c = s.getCanvas()
    # Left half: Navy water station wall
    c.save()
    left_p = poly([(0, 0), (595, 0), (475, 1920), (0, 1920)])
    c.clipPath(left_p, True)
    bg(c, 0.0, 'navy')
    newsprint(c, 0.0, 180, 1300, 0.12, 12, -3, '#60A5FA')
    c.restore()
    # Right half: Sunlit teal house wall + doorway arch
    c.save()
    right_p = poly([(595, 0), (1080, 0), (1080, 1920), (475, 1920)])
    c.clipPath(right_p, True)
    bg(c, 0.0, 'teal')
    newsprint(c, 0.0, 180, 1300, 0.09, 14, 4, '#A7F3D0')
    # Stylized paper doorway/awning on right
    c.drawRect(RC(790, 290, 260, 1140), P('#06574E', 0.45))
    c.drawRect(RC(822, 340, 196, 360), P('#FFF7D6', 0.22))
    c.restore()
    # Real dark-asphalt street across ENTIRE bottom y=1410..1920 (never empty!)
    curb = poly([(0, 1396), (W, 1378), (W, 1424), (0, 1442)])
    c.drawPath(curb, P('#CBD5E1'))
    road = poly([(0, 1442), (W, 1424), (W, 1920), (0, 1920)])
    c.drawPath(road, P('#1E2430'))
    c.save()
    c.clipPath(road, True)
    dots(c, (0, 1420, W, 500), '#0B0F17', 0.48, 16, 0, 5.5, 42, lambda u, v: clamp(v * 1.2 + 0.1))
    # Perspective yellow lane dashes
    for i in range(3):
        yy = 1525 + i * 140
        lw = 160 + i * 65
        c.drawPath(poly([(525 - lw*0.35, yy), (555 + lw*0.35, yy), (565 + lw*0.42, yy + 32), (515 - lw*0.42, yy + 32)]), P('#FFD60A'))
    c.restore()
    # Diagonal jagged white torn paper seam straight down from top-center to street!
    pts = jag(595, 0, 485, 1440, 19, 14, 18)
    tear_p = poly([(x - 20, y) for x, y in pts] + [(x + 20, y) for x, y in reversed(pts)])
    c.drawPath(tear_p, P(PAPER))
    inner_p = poly([(x - 7, y) for x, y in pts] + [(x + 7, y) for x, y in reversed(pts)])
    c.drawPath(inner_p, P('#0B1324', 0.85))
    c.drawPaint(_gp(0.24))
    return s.makeImageSnapshot()

def make_s08_world():
    s = skia.Surface(W, H)
    c = s.getCanvas()
    # Upper warm sunlit kitchen wall + paper rays
    bg(c, 0.0, 'purple')
    rays(c, 540, 620, '#9368F0', 0.28, 18, 1300, rot=0.1)
    # Soft sunlit Filipino kitchen window paper cutout in background upper-right
    win = tornrect(650, 96, 370, 390, 55, 7, 'trbl')
    c.drawPath(win, P(PAPER))
    c.save()
    c.clipPath(tornrect(666, 112, 338, 358, 56, 5, 'trbl'), True)
    c.drawRect(RC(666, 112, 338, 358), P('#DBEAFE'))
    c.drawRect(RC(666, 112, 338, 190), P('#BAE6FD'))
    c.drawLine(835, 112, 835, 470, stroke_round(WHITE, 14))
    c.drawLine(666, 290, 1004, 290, stroke_round(WHITE, 14))
    c.restore()
    # FULL rich wooden Filipino kitchen tabletop y=1110..1920 + woven runner!
    edge = poly([(0, 1104), (W, 1088), (W, 1138), (0, 1152)])
    c.drawPath(edge, P('#D4A06A'))
    tbl = poly([(0, 1138), (W, 1122), (W, 1920), (0, 1920)])
    c.drawPath(tbl, P('#9A6130'))
    c.save()
    c.clipPath(tbl, True)
    r = random.Random(27)
    for i in range(26):
        yy = 1138 + i * 32
        c.drawLine(-10, yy, W + 10, yy + r.uniform(-6, 6), stroke_round('#6E401B', r.uniform(2, 6), 0.36))
        c.drawLine(-10, yy + 10, W + 10, yy + 10, stroke_round('#CE9356', 2.2, 0.25))
    dots(c, (0, 1120, W, 800), '#3B200B', 0.24, 18, 0, 6.2, 42, lambda u, v: clamp(v * 1.1))
    # Woven cream/teal Filipino table runner angled across bottom center
    runner = poly([(260, 1128), (850, 1118), (1040, 1920), (140, 1920)])
    c.drawPath(runner, P('#F8F2E4', 0.90))
    c.save()
    c.clipPath(runner, True)
    for k in range(30):
        xx = 180 + k * 28
        c.drawLine(xx, 1100, xx + 80, 1920, stroke_round('#0F766E', 3.5, 0.14))
    c.drawPath(poly([(284, 1128), (318, 1128), (210, 1920), (176, 1920)]), P('#0F766E', 0.65))
    c.drawPath(poly([(796, 1118), (830, 1118), (1004, 1920), (970, 1920)]), P('#0F766E', 0.65))
    c.restore()
    c.restore()
    c.drawPaint(_gp(0.24))
    return s.makeImageSnapshot()

def make_tube_ice_sticker():
    im = Image.open(TUBE_ICE_PATH).convert('RGBA')
    w = 270
    h = int(w * im.height / im.width)
    sk_im = skia.Image.fromarray(np.ascontiguousarray(np.asarray(im.resize((w*2, h*2), Image.LANCZOS))), colorType=skia.kRGBA_8888_ColorType)
    return render_sprite(w, h, lambda c: c.drawImageRect(sk_im, RC(0, 0, w, h), LIN), border=10, g=0.22, pad=28, ss=1.4)

def make_yellow_strip(w, h, seed):
    return torn_paper(w, h, YEL, seed=seed, edge=10, amp=7, sides='trbl', ss=1.4, pad=26, g=0.38)

# ── Save individual movable parts too (for future cinetic animation) ─────────
def save_parts():
    for who, moods in [('ate', ['stressed', 'shock_happy', 'focused', 'proud', 'happy']),
                       ('girl', ['focused', 'happy']),
                       ('kuya', ['happy'])]:
        for m in moods:
            sp = render_sprite(420, 420, lambda c, w=who, md=m: draw_person_head(c, w, 210, 210, 0.72, mood=md), border=8, g=0.42, pad=24, ss=1.3)
            sprite_to_png(sp, os.path.join(PARTS, f'{who}_head_{m}.png'))
        sp_t = render_sprite(320, 460, lambda c, w=who: draw_torso(c, w, 160, 28, 448), border=7, g=0.42, pad=20, ss=1.3)
        sprite_to_png(sp_t, os.path.join(PARTS, f'{who}_torso.png'))
    for hk in ('open', 'point', 'grip', 'pen', 'flat_table', 'rest'):
        sp_h = render_sprite(160, 140, lambda c, k=hk: draw_hand(c, (46, 70), 0, k, WHO['ate'][0], 1, 1.15), border=5, g=0.35, pad=16, ss=1.4)
        sprite_to_png(sp_h, os.path.join(PARTS, f'ate_hand_{hk}.png'))

# ── Character Sheet & 2.5x Hand/Elbow Zoom Check ─────────────────────────────
def build_sheets(poses):
    # 1. Character sheet (4x2 grid)
    cols, rows = 4, 2
    cw, ch, pad, lh = 520, 560, 28, 64
    sheet = Image.new('RGB', (cols * (cw + pad) + pad, rows * (ch + lh + pad) + pad + 90), (248, 245, 236))
    dr = ImageDraw.Draw(sheet)
    try:
        f_title = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 40)
        f_lbl = ImageFont.truetype('/System/Library/Fonts/Helvetica.ttc', 24)
    except Exception:
        f_title = f_lbl = ImageFont.load_default()
    dr.text((pad, 24), 'Water Station Vox V2 — Paper-Kit Characters (Real Arms, Elbows & 5-Finger Hands)', fill=(11, 22, 51), font=f_title)
    labels = [
        ('ate_01_writing', 'Ate Joy 1: Stressed & Writing'),
        ('ate_02_shocked', 'Ate Joy 2: Shocked / Excited'),
        ('ate_03_tapping', 'Ate Joy 3: Tapping Phone'),
        ('ate_04_proud_crossed', 'Ate Joy 4: Proud (Arms Crossed)'),
        ('ate_05_holding_out', 'Ate Joy 5: Holding Phone Out'),
        ('girl_01_reaching', 'Customer 1: Reaching to Tap'),
        ('girl_02_waving', 'Customer 2: Holding & Waving'),
        ('kuya_motorcycle', 'Kuya: Real Delivery Motorcycle'),
    ]
    for i, (key, title) in enumerate(labels):
        im = Image.open(os.path.join(OUT, f'{key}.png')).convert('RGBA')
        im.thumbnail((cw - 16, ch - 16), Image.LANCZOS)
        x = pad + (i % cols) * (cw + pad)
        y = 90 + pad + (i // cols) * (ch + lh + pad)
        dr.rounded_rectangle((x, y, x + cw, y + ch), radius=18, fill=(224, 236, 250), outline=(180, 198, 220), width=3)
        sheet.paste(im, (x + (cw - im.width) // 2, y + (ch - im.height) // 2), im)
        dr.text((x + 8, y + ch + 12), title, fill=(11, 22, 51), font=f_lbl)
    cs_path = os.path.join(PREV2, 'character-sheet.jpg')
    sheet.save(cs_path, 'JPEG', quality=92)
    print('CHARACTER SHEET:', cs_path, sheet.size)

    # 2. Dedicated 2.5x Hand & Elbow Zoom Sheet -> /tmp/hand-zoom-check.jpg
    crops = [
        ('ate_01_writing', 'Ate 1: Ringing phone grip', (0.04, 0.25, 0.36, 0.56)),
        ('ate_01_writing', 'Ate 1: Pen pinch hand', (0.48, 0.48, 0.88, 0.84)),
        ('ate_02_shocked', 'Ate 2: Open hand L', (0.05, 0.22, 0.42, 0.56)),
        ('ate_03_tapping', 'Ate 3: Cradle + tap finger', (0.28, 0.46, 0.72, 0.80)),
        ('ate_04_proud_crossed', 'Ate 4: Crossed arms & hands', (0.22, 0.42, 0.78, 0.76)),
        ('ate_05_holding_out', 'Ate 5: Holding phone L/R', (0.24, 0.44, 0.76, 0.76)),
        ('girl_01_reaching', 'Girl 1: Reach + table hand', (0.02, 0.38, 0.90, 0.86)),
        ('girl_02_waving', 'Girl 2: Wave + phone grip', (0.05, 0.18, 0.80, 0.76)),
        ('kuya_motorcycle', 'Kuya: Handlebar grip + wheel', (0.42, 0.28, 0.88, 0.62)),
    ]
    zcols, zrows = 3, 3
    zw, zh = 540, 380
    zsheet = Image.new('RGB', (zcols * (zw + 18) + 18, zrows * (zh + 46) + 18), (30, 34, 44))
    zdr = ImageDraw.Draw(zsheet)
    for idx, (key, label, box) in enumerate(crops):
        im = Image.open(os.path.join(OUT, f'{key}.png')).convert('RGBA')
        iw, ih = im.size
        c_im = im.crop((int(box[0]*iw), int(box[1]*ih), int(box[2]*iw), int(box[3]*ih)))
        bg_c = Image.new('RGBA', c_im.size, (235, 244, 255, 255))
        bg_c.alpha_composite(c_im)
        bg_c = bg_c.convert('RGB')
        bg_c.thumbnail((zw, zh), Image.LANCZOS)
        x = 18 + (idx % zcols) * (zw + 18)
        y = 18 + (idx // zcols) * (zh + 46)
        zsheet.paste(bg_c, (x + (zw - bg_c.width)//2, y + (zh - bg_c.height)//2))
        zdr.text((x + 6, y + zh + 8), label, fill=(255, 255, 255), font=f_lbl)
    zp = '/tmp/hand-zoom-check.jpg'
    zsheet.save(zp, 'JPEG', quality=92)
    print('ZOOM SHEET:', zp, zsheet.size)

def main():
    poses = {
        'ate_01_writing': make_ate_01_writing,
        'ate_02_shocked': make_ate_02_shocked,
        'ate_03_tapping': make_ate_03_tapping,
        'ate_04_proud_crossed': make_ate_04_proud_crossed,
        'ate_05_holding_out': make_ate_05_holding_out,
        'girl_01_reaching': make_girl_01_reaching,
        'girl_02_waving': make_girl_02_waving,
        'kuya_motorcycle': make_kuya_motorcycle,
    }
    for k, fn in poses.items():
        sp = fn()
        p = os.path.join(OUT, f'{k}.png')
        sprite_to_png(sp, p)
        print('saved', k, f'({sp.im.width()}x{sp.im.height()})')

    # Real halftone gallons + scene props
    save_skia(make_gallon_sprite(460, 'full').im, os.path.join(PARTS, 'gallon_halftone_full.png'))
    save_skia(make_gallon_sprite(460, 'low').im, os.path.join(OUT, 's08_low_gallon.png'))
    save_skia(make_s01_world(), os.path.join(OUT, 's01_world.png'))
    save_skia(make_s01_notebook().im, os.path.join(OUT, 's01_giant_notebook.png'))
    save_skia(make_s01_gallon_splash().im, os.path.join(OUT, 's01_gallon_splash.png'))
    save_skia(make_s01_fg_slip('3 GAL · ₱90?', 71).im, os.path.join(OUT, 's01_fg_slip_a.png'))
    save_skia(make_s01_fg_slip('UTANG: JOY?', 79).im, os.path.join(OUT, 's01_fg_slip_b.png'))
    save_skia(make_s06_world(), os.path.join(OUT, 's06_world.png'))
    save_skia(make_s08_world(), os.path.join(OUT, 's08_world.png'))
    save_skia(make_tube_ice_sticker().im, os.path.join(OUT, 's08_tube_ice_sticker.png'))
    save_skia(make_yellow_strip(610, 128, 12).im, os.path.join(OUT, 'yellow_strip_s01.png'))
    save_skia(make_yellow_strip(700, 128, 24).im, os.path.join(OUT, 'yellow_strip_s06.png'))
    save_skia(make_yellow_strip(640, 118, 36).im, os.path.join(OUT, 'yellow_strip_s08.png'))

    save_parts()
    build_sheets(poses)
    print('ALL PAPER RIG ASSETS DONE!')

if __name__ == '__main__':
    main()

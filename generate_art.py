"""Draw 'Loaf Achieved' — a flour-dusted kitchen robot hoisting a lopsided
sourdough. Pure PIL, supersampled 2x, deterministic (fixed seed)."""
import math, random
from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample factor
W = H = 1024 * S
rng = random.Random(35662)

def C(hexs, a=255):
    h = hexs.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4)) + (a,)

img = Image.new('RGBA', (W, H), C('#f7e3c2'))
d = ImageDraw.Draw(img, 'RGBA')

def sc(*vals):
    return tuple(v * S for v in vals)

def ell(box, **kw): d.ellipse(sc(*box), **kw)
def rrect(box, r, **kw): d.rounded_rectangle(sc(*box), radius=r * S, **kw)
def poly(pts, **kw): d.polygon([(x * S, y * S) for x, y in pts], **kw)
def line(pts, w, **kw): d.line([(x * S, y * S) for x, y in pts], width=int(w * S), **kw)
def arc(box, a0, a1, w, **kw): d.arc(sc(*box), a0, a1, width=int(w * S), **kw)

def layer():
    l = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    return l, ImageDraw.Draw(l, 'RGBA')

def paste_blur(l, blur):
    global img, d
    img.alpha_composite(l.filter(ImageFilter.GaussianBlur(blur * S)))
    d = ImageDraw.Draw(img, 'RGBA')

# ---------- background: warm kitchen ----------
# vertical warm gradient wall
for y in range(H):
    t = y / H
    top, bot = (250, 231, 199), (238, 199, 155)
    col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,)
    d.line([(0, y), (W, y)], fill=col)
# soft window glow, upper left
l, ld = layer(); ld.ellipse(sc(-260, -300, 620, 520), fill=C('#fff3d0', 150)); paste_blur(l, 60)
# window frame upper left
rrect((56, 60, 300, 330), 18, fill=C('#fdf6e0'), outline=C('#c98f5a'), width=10 * S)
line([(178, 62), (178, 328)], 8, fill=C('#c98f5a')); line([(58, 195), (298, 195)], 8, fill=C('#c98f5a'))
ell((96, 92, 156, 152), fill=C('#ffd873'))                      # sun
poly([(70, 330), (150, 240), (220, 330)], fill=C('#b7d69a', 200))
poly([(170, 330), (250, 255), (295, 330)], fill=C('#9cc47e', 200))
# bunting across the top right
pts = []
for i in range(41):
    x = 360 + i * (640 / 40); y = 66 + 46 * math.sin(i / 40 * math.pi)
    pts.append((x, y))
line(pts, 4, fill=C('#a9744a'))
flag_cols = ['#e2725b', '#f2b950', '#7fb069', '#5b8e7d', '#e2725b', '#f2b950', '#7fb069']
for i, fc in enumerate(flag_cols):
    x = 400 + i * 86; y = 66 + 46 * math.sin((x - 360) / 640 * math.pi)
    poly([(x, y), (x + 54, y + 4), (x + 27, y + 58)], fill=C(fc))
# shelf with jars, right
rrect((740, 540, 990, 562), 8, fill=C('#a9744a'))
for jx, jc, jh in [(756, '#e2725b', 74), (834, '#f2b950', 96), (914, '#7fb069', 66)]:
    rrect((jx, 540 - jh, jx + 58, 540), 12, fill=C(jc, 235), outline=C('#8a5a36'), width=4 * S)
    rrect((jx + 8, 540 - jh - 14, jx + 50, 540 - jh + 4), 6, fill=C('#8a5a36'))
    ell((jx + 12, 540 - jh + 16, jx + 30, 540 - 18), fill=C('#ffffff', 70))
# hanging pan left of shelf
line([(150, 368), (150, 408)], 6, fill=C('#8a5a36'))
ell((102, 408, 198, 504), fill=C('#5d6d7e'), outline=C('#43536a'), width=6 * S)
ell((122, 428, 178, 484), fill=C('#7d90a8'))
# counter
poly([(0, 806), (1024, 806), (1024, 1024), (0, 1024)], fill=C('#b07a4b'))
poly([(0, 806), (1024, 806), (1024, 846), (0, 846)], fill=C('#c98f5a'))
for i in range(6):
    line([(0, 866 + i * 28), (1024, 866 + i * 28)], 3, fill=C('#9c683c', 160))
for i in range(26):  # wood grain flecks
    x, y = rng.uniform(0, 1024), rng.uniform(856, 1010)
    line([(x, y), (x + rng.uniform(30, 90), y)], 2, fill=C('#9c683c', 110))

# ---------- flour spill on counter (behind robot feet) ----------
l, ld = layer()
for cx, cy, rx, ry in [(512, 920, 330, 62), (330, 946, 170, 40), (700, 940, 190, 44), (512, 884, 220, 40)]:
    ld.ellipse(sc(cx - rx, cy - ry, cx + rx, cy + ry), fill=C('#ffffff', 215))
paste_blur(l, 10)

# ---------- tipped flour bag, left ----------
l, ld = layer(); ld.ellipse(sc(96, 884, 330, 952), fill=C('#7a4a26', 110)); paste_blur(l, 12)
poly([(120, 812), (268, 776), (318, 896), (176, 936)], fill=C('#e8dcc3'), outline=C('#b8a37e'), width=5 * S)
poly([(120, 812), (268, 776), (282, 816), (142, 852)], fill=C('#d9c8a4'))
ell((150, 812, 286, 912), fill=C('#f4ecd8'))
# wheat emblem on bag
line([(216, 896), (216, 836)], 5, fill=C('#c99b4a'))
for k in range(4):
    yy = 884 - k * 14
    line([(216, yy), (192, yy - 16)], 5, fill=C('#c99b4a'))
    line([(216, yy), (240, yy - 16)], 5, fill=C('#c99b4a'))
# flour pouring out of the bag mouth
poly([(286, 828), (392, 884), (420, 928), (300, 916)], fill=C('#ffffff', 235))
for _ in range(46):
    x, y = rng.uniform(280, 470), rng.uniform(820, 950)
    r = rng.uniform(2, 7); ell((x - r, y - r, x + r, y + r), fill=C('#ffffff', 200))

# ---------- robot shadow ----------
l, ld = layer(); ld.ellipse(sc(330, 896, 700, 966), fill=C('#7a4a26', 120)); paste_blur(l, 14)

# ---------- robot legs / feet ----------
for fx in (428, 552):
    rrect((fx, 806, fx + 44, 884), 18, fill=C('#5b8e7d'), outline=C('#3f6a5c'), width=5 * S)
    ell((fx - 16, 872, fx + 72, 916), fill=C('#e2725b'), outline=C('#b5503c'), width=5 * S)
    ell((fx - 4, 880, fx + 34, 898), fill=C('#ffffff', 90))

# ---------- arms raised (behind body top, to board) ----------
# left arm up-left, right arm up-right; segmented, mitten hands under board
def arm(x0, y0, x1, y1):
    line([(x0, y0), (x1, y1)], 46, fill=C('#3f6a5c'))
    line([(x0, y0), (x1, y1)], 36, fill=C('#7fb5a3'))
    for t in (0.33, 0.66):
        cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
        ell((cx - 24, cy - 24, cx + 24, cy + 24), fill=C('#5b8e7d'), outline=C('#3f6a5c'), width=4 * S)
    ell((x1 - 30, y1 - 30, x1 + 30, y1 + 30), fill=C('#f2b950'), outline=C('#c98a2e'), width=5 * S)  # hand
arm(392, 640, 300, 408)
arm(640, 640, 726, 392)

# ---------- body ----------
rrect((376, 566, 656, 852), 96, fill=C('#7fb5a3'), outline=C('#3f6a5c'), width=7 * S)
ell((404, 592, 500, 700), fill=C('#ffffff', 70))                # sheen
# belly panel + buttons peeking beside apron
for bx, bc in [(404, '#e2725b'), (628, '#f2b950')]:
    ell((bx - 15, 640, bx + 15, 670), fill=C(bc), outline=C('#3f6a5c'), width=4 * S)
# apron (flour-dusted white)
poly([(448, 612), (584, 612), (624, 838), (408, 838)], fill=C('#fdfaf2'), outline=C('#cbbfa4'), width=5 * S)
line([(448, 612), (470, 560)], 12, fill=C('#fdfaf2'))           # straps
line([(584, 612), (562, 560)], 12, fill=C('#fdfaf2'))
rrect((472, 736, 560, 806), 14, outline=C('#cbbfa4'), width=5 * S)   # pocket
line([(408, 838), (624, 838)], 8, fill=C('#e2725b'))           # apron hem stripe
# flour splats on apron
for _ in range(70):
    x = rng.uniform(430, 602); y = rng.uniform(624, 830)
    r = rng.uniform(3, 15)
    ell((x - r, y - r * 0.7, x + r, y + r * 0.7), fill=C('#e6ddc8', 235))
for _ in range(26):  # handprint-ish smears
    x, y = rng.uniform(440, 592), rng.uniform(630, 820)
    arc((x - 16, y - 12, x + 16, y + 12), rng.uniform(0, 180), rng.uniform(200, 360), 4, fill=C('#ffffff', 200))

# ---------- head ----------
# neck
rrect((486, 528, 546, 580), 12, fill=C('#5b8e7d'), outline=C('#3f6a5c'), width=5 * S)
# ears / side dials
for ex in (348, 640):
    ell((ex, 452, ex + 44, 512), fill=C('#f2b950'), outline=C('#c98a2e'), width=5 * S)
    ell((ex + 13, 465, ex + 31, 499), fill=C('#e2725b'))
# dome head
rrect((372, 330, 660, 566), 130, fill=C('#fdf3df'), outline=C('#3f6a5c'), width=7 * S)
ell((404, 352, 520, 430), fill=C('#ffffff', 110))               # sheen
# antenna with drooping chef-hat puff of flour
line([(516, 334), (516, 292)], 10, fill=C('#5b8e7d'))
ell((492, 262, 540, 310), fill=C('#e2725b'), outline=C('#b5503c'), width=5 * S)
# flour cap splat on head top
for cx, cy, r in [(452, 348, 52), (516, 332, 62), (582, 350, 48), (516, 366, 70)]:
    ell((cx - r, cy - r * 0.55, cx + r, cy + r * 0.55), fill=C('#ffffff', 240))
for _ in range(40):
    x, y = rng.uniform(396, 640), rng.uniform(338, 540)
    r = rng.uniform(2, 9); ell((x - r, y - r, x + r, y + r), fill=C('#ffffff', 190))
# face plate
rrect((420, 392, 612, 540), 72, fill=C('#2e4a42'))
# THE glowing eye, squinting with pride: big amber eye, lid lowered, happy arc
l, ld = layer(); ld.ellipse(sc(452, 404, 580, 516), fill=C('#ffcf6b', 170)); paste_blur(l, 18)
ell((462, 412, 570, 508), fill=C('#ffd873'))
ell((486, 428, 546, 492), fill=C('#7a4a12'))                    # pupil
ell((500, 436, 526, 462), fill=C('#ffffff'))                    # sparkle
ell((528, 470, 542, 484), fill=C('#ffffff', 200))
# proud squint: heavy upper lid sweeping down + raised brow line
poly([(456, 404), (576, 404), (576, 434), (516, 450), (456, 434)], fill=C('#2e4a42'))
arc((452, 398, 580, 500), 195, 345, 9, fill=C('#ffd873'))
# little proud smile + blush
arc((478, 486, 554, 544), 25, 155, 9, fill=C('#ffd873'))
ell((432, 484, 478, 514), fill=C('#f2997a', 190))
ell((554, 484, 600, 514), fill=C('#f2997a', 190))
# flour dusting over face plate edges
for _ in range(16):
    x, y = rng.uniform(424, 608), rng.uniform(500, 536)
    r = rng.uniform(2, 8); ell((x - r, y - r, x + r, y + r), fill=C('#ffffff', 150))

# ---------- board + lopsided loaf, hoisted overhead, tilting ----------
# board (tilted: right side lower)
poly([(238, 372), (792, 330), (806, 366), (252, 410)], fill=C('#c98f5a'), outline=C('#9c683c'), width=5 * S)
poly([(252, 410), (806, 366), (806, 382), (252, 426)], fill=C('#a9744a'))
for i in range(4):
    line([(280 + i * 8, 388 - i * 2), (770, 348 - i * 2)], 3, fill=C('#9c683c', 130))
# loaf shadow on board
l, ld = layer(); ld.ellipse(sc(360, 330, 760, 392), fill=C('#7a4a26', 100)); paste_blur(l, 10)
# lopsided loaf: fat left dome sagging into a droopy right snout sliding off
loaf = [(330, 356), (322, 292), (352, 228), (420, 186), (512, 176), (596, 196),
        (664, 238), (736, 286), (782, 330), (768, 362), (700, 372), (560, 366), (420, 364)]
def smooth(pts, n=14):
    out = []
    m = len(pts)
    for i in range(m):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % m], pts[(i+2) % m]
        for j in range(n):
            t = j / n
            out.append(tuple(0.5*((2*p1[k]) + (-p0[k]+p2[k])*t +
                (2*p0[k]-5*p1[k]+4*p2[k]-p3[k])*t*t +
                (-p0[k]+3*p1[k]-3*p2[k]+p3[k])*t*t*t) for k in (0, 1)))
    return out
poly(smooth(loaf), fill=C('#d98e3f'), outline=C('#a8641f'), width=6 * S)
# crust shading: darker base, golden top light
poly([(330, 356), (420, 364), (560, 366), (700, 372), (768, 362), (756, 338),
      (640, 348), (460, 344), (344, 336)], fill=C('#b96f26', 200))
ell((372, 196, 590, 286), fill=C('#f0b45c', 190))
ell((404, 204, 530, 258), fill=C('#f7cd85', 200))
# droopy snout highlight
ell((664, 262, 772, 344), fill=C('#e8a34c', 90))
# sourdough scoring slashes (pale, opened)
for sx, sy, ln in [(420, 242, 72), (512, 228, 80), (598, 244, 64)]:
    line([(sx, sy + 26), (sx + ln, sy - 18)], 17, fill=C('#fbe8c4'))
    line([(sx, sy + 26), (sx + ln, sy - 18)], 6, fill=C('#e8c184'))
# flour dusting on crust
for _ in range(60):
    x, y = rng.uniform(350, 750), rng.uniform(196, 330)
    r = rng.uniform(2, 8); ell((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=C('#ffffff', 170))
# one crumb + flour puff falling from the sliding snout
ell((786, 392, 812, 418), fill=C('#d98e3f'), outline=C('#a8641f'), width=4 * S)
for cx, cy, r in [(806, 446, 13), (792, 472, 9)]:
    ell((cx - r, cy - r, cx + r, cy + r), fill=C('#ffffff', 200))
# steam curls rising off the loaf (little hearts of pride)
for hx, hy in [(452, 150), (560, 128), (656, 158)]:
    wpts = [(hx + 14 * math.sin(k / 9 * math.pi * 1.6), hy - k * 7) for k in range(10)]
    line(wpts, 8, fill=C('#ffffff', 200))

# ---------- floating flour dust motes ----------
for _ in range(90):
    x, y = rng.uniform(40, 990), rng.uniform(120, 900)
    r = rng.uniform(1.5, 5)
    ell((x - r, y - r, x + r, y + r), fill=C('#ffffff', rng.randint(70, 170)))

# vignette
l, ld = layer()
ld.ellipse(sc(-220, -220, 1244, 1244), outline=C('#8a5a36', 90), width=170 * S)
paste_blur(l, 80)

out = img.convert('RGB').resize((1024, 1024), Image.LANCZOS)
out.save('loaf.png', optimize=True)
print('loaf.png written')

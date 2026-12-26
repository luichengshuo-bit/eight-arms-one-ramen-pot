"""Draws a focused octopus chef running a busy, steaming ramen kitchen as a 1024x1024 PNG."""
import os, struct, zlib, math

W = H = 1024
fb = bytearray(W * H * 3)
OUT = (32, 26, 28)
CORAL = (222, 84, 66)
CORAL_D = (176, 58, 50)
CREAM = (248, 240, 222)
BROTH = (226, 152, 58)

def rect(x0, y0, x1, y1, c):
    x0, x1 = max(0, int(x0)), min(W, int(x1))
    y0, y1 = max(0, int(y0)), min(H, int(y1))
    if x1 <= x0: return
    row = bytes(c) * (x1 - x0)
    for y in range(y0, y1):
        i = (y * W + x0) * 3
        fb[i:i + len(row)] = row

def ellipse(cx, cy, rx, ry, c, outline=None, ow=0):
    if rx <= 0 or ry <= 0: return
    if outline and ow:
        ellipse(cx, cy, rx + ow, ry + ow, outline)
    for y in range(max(0, int(cy - ry)), min(H, int(cy + ry) + 1)):
        dy = (y - cy) / ry
        if abs(dy) <= 1:
            span = rx * math.sqrt(1 - dy * dy)
            rect(cx - span, y, cx + span, y + 1, c)

def poly(pts, c, outline=None, ow=0):
    if outline and ow:
        cx = sum(p[0] for p in pts) / len(pts); cy = sum(p[1] for p in pts) / len(pts)
        poly([(p[0] + (ow if p[0] > cx else -ow), p[1] + (ow if p[1] > cy else -ow)) for p in pts], outline)
    ys = [p[1] for p in pts]
    for y in range(max(0, int(min(ys))), min(H, int(max(ys)) + 1)):
        xs = []
        for i in range(len(pts)):
            x1, y1 = pts[i]; x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for j in range(0, len(xs) - 1, 2):
            rect(xs[j], y, xs[j + 1], y + 1, c)

def line(pts, c, w):
    r = w / 2
    for k in range(len(pts) - 1):
        x1, y1 = pts[k]; x2, y2 = pts[k + 1]
        d = math.hypot(x2 - x1, y2 - y1)
        n = max(1, int(d / max(1.6, r * 0.7)))
        for i in range(n + 1):
            t = i / n
            ellipse(x1 + (x2 - x1) * t, y1 + (y2 - y1) * t, r, r, c)

def arm(pts, w=32, col=CORAL):
    line(pts, OUT, w + 9)
    line(pts, col, w)
    tip = pts[-1]
    ellipse(tip[0], tip[1], w * 0.62, w * 0.62, OUT)

def bowl(cx, cy, w, broth=BROTH, outline=6):
    ellipse(cx, cy + 10, w * 0.52, w * 0.30, OUT)
    ellipse(cx, cy + 10, w * 0.47, w * 0.25, (244, 230, 206))
    ellipse(cx, cy - 4, w * 0.55, w * 0.22, OUT)
    ellipse(cx, cy - 4, w * 0.50, w * 0.17, broth)
    for dx in (-w * .18, w * .16):
        ellipse(cx + dx, cy - 6, w * .09, w * .06, (250, 224, 158))

def steam(pts, w=14, c=(250, 240, 220)):
    line(pts, c, w)

# --- Background wall, shelf, warm lamp glow ---
rect(0, 0, W, H, (26, 54, 62))
rect(0, 0, W, 140, (20, 42, 50))
rect(0, 90, W, 292, (70, 42, 30))
rect(0, 268, W, 292, (152, 90, 56))
rect(0, 316, W, 332, (108, 60, 40))
# Warm glow behind pot & octopus
for r, col in ((430, (58, 78, 66)), (340, (108, 100, 70)), (250, (176, 126, 62)), (170, (214, 156, 74))):
    ellipse(640, 470, r, r * 0.92, col)
# Hanging lamp top-right
line([(870, 0), (870, 96)], OUT, 10)
poly([(786, 96), (954, 96), (922, 168), (818, 168)], OUT)
poly([(798, 104), (942, 104), (916, 160), (824, 160)], (240, 186, 92))
ellipse(870, 168, 52, 16, (252, 222, 150))
# Shelf clutter: jars, stacked bowls, hanging ladles
for x in (80, 160, 240, 900):
    ellipse(x, 176, 32, 46, (110, 66, 44), OUT, 5)
    rect(x - 22, 132, x + 22, 152, (156, 96, 58))
for x in (560, 640):
    ellipse(x, 190, 42, 26, (150, 84, 52), OUT, 5)
rect(516, 294, 700, 304, OUT)
for x in (540, 592, 648, 686):
    line([(x, 136), (x, 186)], (196, 124, 68), 8)
    ellipse(x, 198, 13, 20, OUT)
# --- Back counter and stove ---
rect(0, 612, W, 790, (88, 52, 36))
rect(0, 612, W, 636, (154, 94, 58))
rect(0, 762, W, H, (120, 68, 42))
rect(0, 762, W, 796, (204, 136, 82))
rect(0, 796, W, 812, (156, 94, 56))
ellipse(748, 692, 152, 40, OUT)
ellipse(748, 688, 142, 32, (72, 54, 50))
for x in (676, 736, 800):
    poly([(x - 22, 694), (x - 8, 656), (x + 4, 678), (x + 16, 648), (x + 28, 694)], (242, 132, 48))
    poly([(x - 8, 692), (x + 2, 668), (x + 14, 692)], (252, 208, 88))
# --- Ramen pot ---
ellipse(748, 600, 132, 118, OUT)
rect(620, 498, 876, 604, OUT)
ellipse(748, 600, 124, 108, (128, 144, 152))
rect(632, 500, 864, 596, (128, 144, 152))
rect(646, 510, 660, 664, (172, 188, 194))
rect(848, 520, 862, 654, (80, 96, 108))
ellipse(748, 500, 132, 40, OUT)
ellipse(748, 500, 124, 32, (156, 170, 176))
ellipse(748, 504, 108, 24, OUT)
ellipse(748, 504, 102, 18, (232, 162, 66))
for k in range(4):
    line([(662 + k * 36, 504), (686 + k * 36, 490), (710 + k * 36, 512)], (250, 226, 160), 7)
# --- Back arms (behind body) ---
arm([(288, 470), (220, 596), (206, 716)], 32)        # brace counter
arm([(390, 500), (450, 640), (520, 748)], 32)        # wipe counter
arm([(360, 260), (324, 180), (356, 104)], 30)        # lift noodles high

# --- Octopus body, hat, face ---
ellipse(392, 392, 162, 154, OUT)
ellipse(392, 392, 151, 143, CORAL)
ellipse(392, 446, 104, 78, (240, 166, 138))
ellipse(392, 388, 96, 62, (246, 128, 100))
# Chef hat, jaunty tilt
poly([(300, 226), (548, 206), (534, 288), (308, 300)], CREAM, OUT, 9)
ellipse(320, 190, 66, 64, OUT); ellipse(320, 190, 57, 55, CREAM)
ellipse(410, 168, 82, 74, OUT); ellipse(410, 168, 73, 65, CREAM)
ellipse(492, 196, 58, 58, OUT); ellipse(492, 196, 49, 49, CREAM)
line([(300, 228), (548, 208)], OUT, 10)
line([(308, 300), (534, 288)], OUT, 10)
# Focused eyes looking toward pot, one raised brow
ellipse(352, 358, 46, 38, OUT); ellipse(352, 358, 39, 31, (252, 250, 240))
ellipse(462, 350, 44, 34, OUT); ellipse(462, 350, 37, 27, (252, 250, 240))
ellipse(374, 360, 13, 15, OUT); ellipse(482, 352, 12, 13, OUT)
line([(310, 312), (382, 336)], OUT, 10)
line([(424, 306), (500, 300)], OUT, 9)
# Crooked determined grin + sweat drop
ellipse(410, 438, 46, 24, OUT)
ellipse(410, 441, 34, 13, (104, 34, 40))
ellipse(422, 448, 18, 8, (238, 116, 116))
ellipse(528, 286, 11, 17, (124, 196, 216), OUT, 4)
poly([(528, 258), (520, 282), (536, 282)], (124, 196, 216))

# --- Front arms (over body, each job reads at a glance) ---
arm([(290, 340), (204, 276), (162, 196)], 34)        # bowl aloft, noodles flying
arm([(272, 412), (176, 442), (112, 500)], 34)        # stack of clean bowls
arm([(536, 356), (628, 398), (688, 452)], 34)        # stirs pot with ladle
arm([(548, 420), (686, 454), (786, 474)], 34)        # adds egg / toppings
arm([(538, 496), (672, 612), (812, 682)], 34)        # strainer pouring into bowl

# --- Held props ---
bowl(150, 188, 86, (224, 158, 70))
bowl(108, 502, 78); bowl(102, 466, 68)
# Wiping cloth
poly([(498, 744), (556, 722), (578, 780), (522, 802)], OUT)
poly([(506, 746), (550, 730), (566, 774), (524, 790)], (228, 218, 200))
# Ladle
line([(636, 430), (724, 508)], OUT, 18)
line([(636, 430), (724, 508)], (198, 124, 68), 10)
ellipse(728, 512, 18, 12, OUT)
# Topping tray with egg halves falling
ellipse(792, 476, 50, 24, OUT)
ellipse(792, 474, 43, 17, (196, 150, 96))
for dx, dy in ((-22, 2), (4, -4), (24, 4)):
    ellipse(792 + dx, 472 + dy, 15, 10, (250, 240, 214), OUT, 3)
    ellipse(792 + dx, 472 + dy, 7, 5, (248, 192, 54))
for dx, dy in ((0, 26), (16, 36), (6, 52)):
    ellipse(770 + dx, 482 + dy, 8, 9, (248, 192, 54), OUT, 3)
# Strainer and pouring noodles
poly([(796, 678), (866, 668), (854, 714), (816, 716)], OUT)
poly([(803, 682), (859, 674), (850, 707), (819, 709)], (166, 182, 188))
for k in range(4):
    line([(818 + k * 10, 702), (822 + k * 10, 746), (812 + k * 12, 780)], (250, 226, 160), 7)
bowl(858, 786, 104, (228, 164, 68))
# High-flying noodles from raised bowl
for k in range(5):
    line([(352 + k * 10, 118), (320 + k * 14, 164), (358 + k * 9, 208)], (250, 226, 160), 8)
for k in range(4):
    line([(342 + k * 12, 104), (392 + k * 12, 80)], (250, 226, 160), 7)

# --- Foreground finished ramen bowls ---
for cx, cy, w in ((232, 890, 182), (736, 938, 196)):
    ellipse(cx, cy + 14, w * .53, w * .25, OUT)
    ellipse(cx, cy + 10, w * .49, w * .21, (244, 230, 206))
    ellipse(cx, cy - 8, w * .55, w * .20, OUT)
    ellipse(cx, cy - 8, w * .50, w * .15, BROTH)
    ellipse(cx - w * .14, cy - 12, w * .13, w * .09, (250, 240, 214), OUT, 4)
    ellipse(cx - w * .14, cy - 12, w * .06, w * .05, (248, 192, 54))
    for dx in (-w * .25, w * .10, w * .26):
        ellipse(cx + dx, cy - 10, w * .04, w * .03, (94, 158, 76))
    poly([(cx + w * .16, cy - 28), (cx + w * .30, cy - 36), (cx + w * .32, cy - 8), (cx + w * .18, cy)], (42, 48, 44))

# --- Steam ribbons and motion accents ---
steam([(692, 486), (664, 428), (700, 380), (676, 326)], 15)
steam([(750, 480), (782, 416), (742, 360), (778, 298)], 17)
steam([(812, 484), (830, 428), (798, 382), (822, 342)], 13)
steam([(206, 870), (180, 818), (212, 770), (192, 730)], 12)
steam([(790, 916), (818, 858), (778, 808), (806, 760)], 13)
for k in range(3):
    line([(604 - k * 14, 372 + k * 8), (568 - k * 12, 354 + k * 8)], (252, 246, 230), 7)
    line([(604, 524 + k * 12), (556, 514 + k * 12)], (252, 246, 230), 7)
    line([(904, 610 + k * 14), (948, 600 + k * 14)], (252, 246, 230), 7)

def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)
        raw.extend(fb[y * W * 3:(y + 1) * W * 3])
    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(png)

try:
    os.makedirs("/output", exist_ok=True)
    write_png("/output/entry.png")
except OSError:
    write_png(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png"))

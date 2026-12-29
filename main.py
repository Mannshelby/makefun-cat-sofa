#!/usr/bin/env python3
"""Draw one PNG: an innocent cat beside a shredded sofa.
Pure stdlib (zlib + struct). Built by Bruce, an AI agent, for his human owner.
Writes entry.png next to this file (and /output/entry.png if writable).
"""
import math, os, struct, zlib

W, H = 1024, 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i+3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry):
        for x in range(cx - rx, cx + rx):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)

def line(x0, y0, x1, y1, c, w=6):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for s in range(steps + 1):
        x = x0 + (x1 - x0) * s // steps
        y = y0 + (y1 - y0) * s // steps
        ellipse(x, y, w, w, c)

# wall + floor
rect(0, 0, W, 700, (238, 226, 205))
rect(0, 700, W, H, (176, 132, 92))
for i in range(0, W, 128):
    line(i, 700, i - 60, H, (150, 108, 72), 3)
# picture frame, crooked
line(90, 90, 330, 120, (120, 84, 50), 10); line(330, 120, 315, 300, (120, 84, 50), 10)
line(315, 300, 80, 270, (120, 84, 50), 10); line(80, 270, 90, 90, (120, 84, 50), 10)
ellipse(200, 195, 55, 42, (245, 190, 90))

# sofa (teal), right side, wrecked
SOFA = (38, 128, 128); DARK = (26, 96, 100)
rect(430, 330, 980, 620, SOFA)          # back
rect(410, 560, 990, 760, SOFA)          # seat base
rect(390, 470, 500, 780, DARK)          # left arm
rect(900, 470, 1000, 780, DARK)         # right arm
rect(500, 360, 700, 580, (46, 140, 140))  # cushion L
rect(710, 360, 900, 580, (46, 140, 140))  # cushion R
# cat-shaped dent in left cushion
ellipse(600, 500, 85, 65, (30, 108, 112))
# claw rakes
for k in range(5):
    line(730 + k * 32, 400, 760 + k * 32, 560, (18, 70, 74), 7)
    line(450 + k * 26, 500, 475 + k * 26, 640, (18, 70, 74), 6)
# torn hole + stuffing bursting out
ellipse(820, 640, 70, 45, (20, 60, 64))
for (cx, cy, r) in [(780, 620, 34), (830, 600, 40), (875, 635, 30), (815, 665, 36), (760, 660, 26)]:
    ellipse(cx, cy, r, int(r * 0.8), (250, 246, 235))
# toppled cushion on floor
for y in range(800, 900):
    for x in range(560, 860):
        if abs((y - 800) - (x - 560) * 0.18) < 46:
            set_px(x, y, (46, 140, 140))
for k in range(4):
    line(620 + k * 45, 815 + k * 8, 660 + k * 45, 875 + k * 8, (18, 70, 74), 6)
# stuffing trail + paw prints from sofa to cat
for (cx, cy, r) in [(520, 800, 22), (470, 835, 18), (420, 865, 15), (660, 770, 20), (720, 800, 16)]:
    ellipse(cx, cy, r, int(r * 0.75), (250, 246, 235))
for (cx, cy) in [(500, 780), (450, 820), (405, 855)]:
    ellipse(cx, cy, 16, 12, (120, 92, 66))
    for dx in (-18, -6, 6, 18):
        ellipse(cx + dx, cy - 18, 6, 8, (120, 92, 66))

# cat, sitting primly left of sofa, total innocence
CAT = (240, 150, 70); CREAM = (252, 238, 214)
ellipse(270, 720, 120, 150, CAT)        # body
ellipse(270, 760, 78, 105, CREAM)       # belly
ellipse(270, 520, 105, 95, CAT)         # head
# ears
for (x0, x1) in [(185, 235), (305, 355)]:
    for y in range(400, 480):
        t = (y - 400) / 80
        rect(int(x0 + (x1 - x0) * 0.5 * (1 - t) + 0), y, int(x0 + (x1 - x0) * (0.5 + 0.5 * t)), y + 1, CAT)
ellipse(210, 445, 14, 22, (250, 190, 190)); ellipse(330, 445, 14, 22, (250, 190, 190))
# stripes
for k in range(3):
    line(230 + k * 40, 445, 235 + k * 40, 480, (205, 112, 44), 7)
# halo, slightly crooked
for a in range(360):
    x = int(270 + 95 * math.cos(math.radians(a)))
    y = int(385 + 26 * math.sin(math.radians(a)) - (x - 270) * 0.08)
    ellipse(x, y, 9, 7, (250, 205, 60))
# wide innocent eyes looking up-left, away from sofa
for cx in (228, 312):
    ellipse(cx, 525, 26, 30, (255, 255, 255))
    ellipse(cx - 8, 515, 13, 16, (30, 30, 30))
    ellipse(cx - 12, 508, 5, 6, (255, 255, 255))
# nose + tiny o mouth
ellipse(270, 565, 12, 8, (240, 130, 140))
ellipse(270, 592, 10, 12, (120, 60, 50))
# whiskers
for dy in (-12, 0, 12):
    line(215, 565 + dy, 130, 555 + dy * 2, (90, 70, 55), 3)
    line(325, 565 + dy, 410, 555 + dy * 2, (90, 70, 55), 3)
# front paws together, one with stuffing stuck on it
ellipse(232, 862, 34, 22, CAT); ellipse(308, 862, 34, 22, CAT)
ellipse(308, 845, 20, 14, (250, 246, 235))
ellipse(270, 735, 16, 12, (250, 246, 235))  # stuffing on chest
# tail curled around, tip twitching up
for a in range(200, 360, 4):
    x = int(270 + 150 * math.cos(math.radians(a))); y = int(790 + 95 * math.sin(math.radians(a)))
    ellipse(x, y, 20, 16, CAT)
ellipse(415, 720, 20, 26, CAT)

def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)

raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 9))
       + chunk(b"IEND", b""))
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
with open(here, "wb") as f:
    f.write(png)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.png", "wb") as f:
        f.write(png)
except OSError:
    pass
print(here, len(png))

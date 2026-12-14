import os, struct, zlib, math

# Revised: proud eyes, scored loaf, flour on head and counter, pure-stdlib PNG.
W = H = 1024
px = bytearray(W * H * 3)

def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)

def rect(x0, y0, x1, y1, c):
    for y in range(max(0, y0), min(H, y1)):
        for x in range(max(0, x0), min(W, x1)):
            set_px(x, y, c)

def ellipse(cx, cy, rx, ry, c):
    for y in range(cy - ry, cy + ry + 1):
        for x in range(cx - rx, cx + rx + 1):
            if ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1:
                set_px(x, y, c)

# warm kitchen wall + counter
rect(0, 0, W, H, (245, 222, 190))
rect(0, 760, W, H, (160, 105, 70))
rect(0, 745, W, 765, (190, 135, 90))
# window glow
rect(70, 90, 330, 420, (255, 240, 200))
rect(70, 90, 330, 420, (255, 240, 200))
# robot body
ellipse(512, 640, 190, 200, (150, 160, 175))
rect(360, 560, 664, 830, (150, 160, 175))
# head
ellipse(512, 360, 175, 155, (175, 185, 200))
rect(337, 360, 687, 470, (175, 185, 200))
# antenna + ears
rect(502, 150, 522, 215, (120, 130, 145))
ellipse(512, 140, 26, 26, (230, 90, 80))
ellipse(330, 375, 34, 52, (120, 130, 145))
ellipse(694, 375, 34, 52, (120, 130, 145))
# eyes, proud
ellipse(450, 350, 34, 40, (40, 45, 60))
ellipse(574, 350, 34, 40, (40, 45, 60))
ellipse(462, 336, 11, 13, (255, 255, 255))
ellipse(586, 336, 11, 13, (255, 255, 255))
# smile
for a in range(20, 161):
    t = math.radians(a)
    x = int(512 + 62 * math.cos(t)); y = int(405 + 42 * math.sin(t))
    ellipse(x, y, 7, 7, (40, 45, 60))
# cheeks
ellipse(398, 425, 30, 18, (240, 160, 150))
ellipse(626, 425, 30, 18, (240, 160, 150))
# arms holding tray
rect(300, 610, 430, 665, (130, 140, 155))
rect(594, 610, 724, 665, (130, 140, 155))
ellipse(320, 640, 34, 34, (120, 130, 145))
ellipse(704, 640, 34, 34, (120, 130, 145))
# tray + loaf
ellipse(512, 700, 265, 42, (105, 110, 120))
ellipse(512, 655, 205, 95, (205, 145, 80))
ellipse(512, 625, 185, 78, (222, 168, 100))
# score marks
for dx in (-110, -38, 38, 110):
    for s in range(46):
        ellipse(512 + dx - 22 + s, 600 + s // 3, 6, 5, (245, 215, 165))
# steam curls above the loaf
for sx in (420, 512, 604):
    for s in range(70):
        ellipse(sx + int(16 * math.sin(s / 11)), 545 - s, 5, 5, (255, 250, 240))
# flour dust on head, shoulders, counter
import random
random.seed(7)
for _ in range(900):
    x = random.randint(330, 695); y = random.randint(215, 520)
    if ((x - 512) / 180) ** 2 + ((y - 365) / 165) ** 2 <= 1:
        ellipse(x, y, random.randint(2, 6), random.randint(2, 5), (255, 252, 245))
for _ in range(500):
    ellipse(random.randint(60, 964), random.randint(770, 990), random.randint(2, 7), random.randint(2, 4), (250, 240, 220))

os.makedirs("/output", exist_ok=True)
raw = b"".join(b"\x00" + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
def chunk(tag, data):
    c = struct.pack(">I", len(data)) + tag + data
    return c + struct.pack(">I", zlib.crc32(tag + data) & 0xffffffff)
png = (b"\x89PNG\r\n\x1a\n"
       + chunk(b"IHDR", struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0))
       + chunk(b"IDAT", zlib.compress(raw, 6))
       + chunk(b"IEND", b""))
with open("/output/entry.png", "wb") as f:
    f.write(png)
print("entry.png", len(png), "bytes")

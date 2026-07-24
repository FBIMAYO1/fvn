#!/usr/bin/env python3
"""
Sunset Horizon - Hand-drawn phone chat UI asset generator
Generates PNG assets for the sketch-style phone chat screen.
"""
import math, random, os, sys
from PIL import Image, ImageDraw, ImageFilter

OUT = r"d:\桌面\fvn\demo1\game\gui\phone_chat"
os.makedirs(OUT, exist_ok=True)

# Parameters
PHONE_W, PHONE_H = 480, 760
BORDER  = (92, 61, 46, 255)     # dark brown
PAPER   = (250, 245, 237, 255)  # warm paper
SR_BG   = (247, 212, 180, 255)  # status bar apricot
TTL_BG  = (232, 188, 140, 255)  # title bar gold
CHAT_BG = (254, 252, 246, 255)  # chat paper
WHITE   = (255, 253, 247, 255)  # warm white for bubbles
GREEN   = (232, 244, 224, 255)  # light green for self bubbles
LINE    = (200, 175, 150, 255)  # brown line
GLINE   = (185, 210, 170, 255)  # green line
BROWN   = (140, 110, 85, 255)   # icon brown
R = 24

random.seed(42)

def wobble(draw, pts_list, color, width=1):
    """Draw lines with wobble for hand-drawn effect."""
    for i in range(len(pts_list)-1):
        x1, y1 = pts_list[i]
        x2, y2 = pts_list[i+1]
        for _ in range(1):
            ox1 = x1 + random.uniform(-0.8, 0.8)
            oy1 = y1 + random.uniform(-0.8, 0.8)
            ox2 = x2 + random.uniform(-0.8, 0.8)
            oy2 = y2 + random.uniform(-0.8, 0.8)
            draw.line([(ox1, oy1), (ox2, oy2)], fill=color, width=width)

def add_noise(img, amount=3):
    pixels = img.load()
    w, h = img.size
    for _ in range(w * h // (150 // amount)):
        x = random.randint(0, w-1)
        y = random.randint(0, h-1)
        r, g, b, a = pixels[x, y]
        v = random.randint(-4, 4)
        pixels[x, y] = (
            max(0, min(255, r+v)),
            max(0, min(255, g+v)),
            max(0, min(255, b+v)),
            a)

def in_rounded(x, y, w, h, r):
    """Check if point (x,y) is inside rounded rectangle centered at origin."""
    if x >= r and x < w-r: return True
    if y >= r and y < h-r: return True
    # Corners
    for cx, cy in [(r, r), (w-r, r), (r, h-r), (w-r, h-r)]:
        if (x-cx)**2 + (y-cy)**2 <= r**2:
            return True
    # Edge cases for corners
    if x < r and y < r and (x-r)**2 + (y-r)**2 <= r**2: return True
    if x >= w-r and y < r and (x-(w-r))**2 + (y-r)**2 <= r**2: return True
    if x < r and y >= h-r and (x-r)**2 + (y-(h-r))**2 <= r**2: return True
    if x >= w-r and y >= h-r and (x-(w-r))**2 + (y-(h-r))**2 <= r**2: return True
    return False

# ---- 1. Phone frame ----
def make_phone_frame():
    w, h = PHONE_W, PHONE_H
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    # Fill with paper color (rounded)
    for y in range(h):
        for x in range(w):
            inside = True
            r = R
            if x < r and y < r and (x-r)**2 + (y-r)**2 > r**2: inside = False
            if x >= w-r and y < r and (x-(w-r))**2 + (y-r)**2 > r**2: inside = False
            if x < r and y >= h-r and (x-r)**2 + (y-(h-r))**2 > r**2: inside = False
            if x >= w-r and y >= h-r and (x-(w-r))**2 + (y-(h-r))**2 > r**2: inside = False
            if inside:
                rv = random.randint(-2, 2)
                img.putpixel((x,y), (
                    max(0,min(255, PAPER[0]+rv)),
                    max(0,min(255, PAPER[1]+rv)),
                    max(0,min(255, PAPER[2]+rv)),
                    255))

    draw = ImageDraw.Draw(img)
    # Multi-pass border for sketchy feel
    for pn in range(3):
        bw = 2 if pn == 0 else 1
        wo = 1.5 - pn*0.4
        steps = 40
        pts = []
        for i in range(steps):
            pts.append((r + (w-2*r)*i/steps + random.uniform(-wo,wo),
                        random.uniform(-1,1)))
        for i in range(steps):
            pts.append((w + random.uniform(-1,1),
                        r + (h-2*r)*i/steps + random.uniform(-wo,wo)))
        for i in range(steps):
            pts.append((w-r - (w-2*r)*i/steps + random.uniform(-wo,wo),
                        h + random.uniform(-1,1)))
        for i in range(steps):
            pts.append((random.uniform(-1,1),
                        h-r - (h-2*r)*i/steps + random.uniform(-wo,wo)))
        wobble(draw, pts + [pts[0]], BORDER, bw)

    # Notch at top
    nc = w//2
    for _ in range(2):
        np = []
        for i in range(8):
            a = math.pi*0.15 + math.pi*0.7*i/7
            np.append((nc + 20*math.cos(a) + random.uniform(-1,1),
                       6 + 6*math.sin(a) + random.uniform(-0.5,0.5)))
        for i in range(len(np)-1):
            draw.line([np[i], np[i+1]], fill=BORDER, width=1)

    img.save(os.path.join(OUT, 'phone_frame.png'))

# ---- 2. Status bar bg ----
def make_statusbar():
    w = PHONE_W - 2
    h = 36
    img = Image.new('RGBA', (w, h), SR_BG)
    draw = ImageDraw.Draw(img)
    for x in range(6, w-6, 5):
        if random.random() < 0.8:
            draw.line([(x+random.uniform(-0.5,0.5), h-1),
                       (x+3+random.uniform(-0.5,0.5), h-1)],
                      fill=(195, 165, 138, 180), width=1)
    img.save(os.path.join(OUT, 'phone_statusbar_bg.png'))

# ---- 3. Title bar bg ----
def make_titlebar():
    w = PHONE_W - 2
    h = 48
    img = Image.new('RGBA', (w, h), TTL_BG)
    draw = ImageDraw.Draw(img)
    for x in range(8, w-8, 8):
        if random.random() < 0.82:
            ex = x + 4 + random.randint(0,1)
            draw.line([(x, h-1), (ex, h-1)], fill=(180, 145, 100, 200), width=1)
    img.save(os.path.join(OUT, 'phone_titlebar_bg.png'))

# ---- 4. Chat background paper ----
def make_chatpaper():
    w = PHONE_W
    h = 632
    img = Image.new('RGBA', (w, h), CHAT_BG)
    add_noise(img, 2)
    draw = ImageDraw.Draw(img)
    # Notebook lines
    for ly in range(28, h, 28):
        pts = [(x + random.uniform(-0.3,0.3), ly) for x in range(12, w-12, 6)]
        wobble(draw, pts, (232, 224, 212, 180), 1)
    # Left margin
    pts = [(14 + random.uniform(-0.4,0.4), y) for y in range(10, h-10, 5)]
    wobble(draw, pts, (210, 185, 165, 100), 1)
    # Corner fold
    tri = [(w-40, 0), (w, 40), (w, 0)]
    ov = Image.new('RGBA', (w, h), (0,0,0,0))
    od = ImageDraw.Draw(ov)
    od.polygon(tri, fill=(200, 180, 160, 25))
    img = Image.alpha_composite(img, ov)
    img.save(os.path.join(OUT, 'chat_bg_paper.png'))

# ---- 5. Chat bubble (other / self) ----
def make_bubble(other=True):
    w, h = 300, 60
    bg = WHITE if other else GREEN
    lc = LINE if other else GLINE
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    r = 10
    m = 3
    for y in range(m, h-m):
        for x in range(m, w-m):
            if not in_rounded(x-m, y-m, w-2*m, h-2*m, r):
                continue
            rv = random.randint(-1, 1)
            img.putpixel((x,y), (
                max(0,min(255, bg[0]+rv)),
                max(0,min(255, bg[1]+rv)),
                max(0,min(255, bg[2]+rv)),
                255))
    draw = ImageDraw.Draw(img)
    # border
    for pn in range(2):
        bw = 1
        wo = 1.2
        pts = []
        st = 12
        for i in range(st):
            pts.append((m+r+(w-2*m-2*r)*i/st+random.uniform(-wo,wo),
                        m+random.uniform(-wo/2,wo/2)))
        for i in range(st):
            pts.append((w-m+random.uniform(-wo/2,wo/2),
                        m+r+(h-2*m-2*r)*i/st+random.uniform(-wo,wo)))
        for i in range(st):
            pts.append((w-m-r-(w-2*m-2*r)*i/st+random.uniform(-wo,wo),
                        h-m+random.uniform(-wo/2,wo/2)))
        for i in range(st):
            pts.append((m+random.uniform(-wo/2,wo/2),
                        h-m-r-(h-2*m-2*r)*i/st+random.uniform(-wo,wo)))
        wobble(draw, pts+[pts[0]], lc, bw)
    # tail
    tx = m+6 if other else w-m-6
    ty = m+r+6
    if other:
        tp = [(tx-2,ty-2), (tx-10,ty+10), (tx+4,ty+2)]
    else:
        tp = [(tx+2,ty-2), (tx+10,ty+10), (tx-4,ty+2)]
    draw.polygon(tp, fill=bg)
    for i in range(len(tp)):
        draw.line([tp[i], tp[(i+1)%len(tp)]], fill=lc, width=1)

    name = 'bubble_other.png' if other else 'bubble_self.png'
    img.save(os.path.join(OUT, name))

# ---- 6. Avatar frame ----
def make_avatar_frame():
    s = 52
    img = Image.new('RGBA', (s, s), (0,0,0,0))
    draw = ImageDraw.Draw(img)
    cx, cy, r = s//2, s//2, 24
    for pn in range(3):
        bw = 1
        wo = 1.5 - pn*0.4
        pts = []
        for i in range(35):
            a = 2*math.pi*i/35
            pts.append((cx+(r+1)*math.cos(a)+random.uniform(-wo,wo),
                        cy+(r+1)*math.sin(a)+random.uniform(-wo,wo)))
        wobble(draw, pts+[pts[0]], BORDER, bw)
    img.save(os.path.join(OUT, 'avatar_frame.png'))

# ---- 7. Bottom bar bg ----
def make_bottombar():
    w = PHONE_W - 2
    h = 44
    img = Image.new('RGBA', (w, h), PAPER)
    draw = ImageDraw.Draw(img)
    for x in range(8, w-8, 8):
        if random.random() < 0.8:
            draw.line([(x,0), (x+4+random.randint(0,1),0)],
                      fill=(200,175,150,180), width=1)
    img.save(os.path.join(OUT, 'phone_bottombar_bg.png'))

# ---- 8. Paper texture overlay ----
def make_texture():
    w, h = PHONE_W, PHONE_H
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    for _ in range(2500):
        x = random.randint(0, w-1)
        y = random.randint(0, h-1)
        img.putpixel((x,y), (0,0,0,random.randint(2,6)))
    draw = ImageDraw.Draw(img)
    for _ in range(25):
        sx, sy = random.randint(0,w-1), random.randint(0,h-1)
        dx, dy = random.randint(-15,15), random.randint(-15,15)
        draw.line([(sx,sy),(sx+dx,sy+dy)],
                   fill=(170,150,130,random.randint(3,8)), width=1)
    img.save(os.path.join(OUT, 'paper_texture.png'))

# ---- 9. Icons ----
def make_icons():
    s = 20
    icons = {
        'icon_star': [
            [(10,1),(13,7),(19,9),(13,11),(10,17),(7,11),(1,9),(7,7)],
        ],
        'icon_clock': [
            [(10,2),(10,10),(14,14),(10,18),(2,18),(2,2),(18,2),(18,18),(2,18)],
        ],
        'icon_music': [
            [(4,2),(4,14),(8,14),(8,6),(14,2),(14,16),(18,16),(18,2),(14,2)],
        ],
    }
    for name, paths in icons.items():
        img = Image.new('RGBA', (s, s), (0,0,0,0))
        draw = ImageDraw.Draw(img)
        for path in paths:
            for _ in range(2):
                wp = [(p[0]+random.uniform(-0.3,0.3),
                       p[1]+random.uniform(-0.3,0.3)) for p in path]
                wobble(draw, wp, BROWN, 1)
        img.save(os.path.join(OUT, f'{name}.png'))

if __name__ == '__main__':
    make_phone_frame()
    make_statusbar()
    make_titlebar()
    make_chatpaper()
    make_bubble(other=True)
    make_bubble(other=False)
    make_avatar_frame()
    make_bottombar()
    make_texture()
    make_icons()
    print("Done!")

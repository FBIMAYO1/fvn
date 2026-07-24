#!/usr/bin/env python3
"""
Full GUI rebuild — hand-drawn paper style for 《落日地平线》
Generates: textbox, namebox, frame, main_menu, game_menu, notify, skip,
           buttons, bars, scrollbars, sliders, overlays, phone variants
"""
import math, random, os
from PIL import Image, ImageDraw, ImageFilter

ROOT = r"d:\桌面\fvn\demo1\game\gui"
random.seed(2026)

# ──── Colors ────
PAPER   = (250, 245, 237, 255)   # warm paper
PAPER2  = (248, 240, 228, 255)   # slightly darker paper
D_BROWN = (92, 61, 46, 255)      # dark brown lines
M_BROWN = (140, 110, 85, 255)    # medium brown
L_BROWN = (180, 155, 125, 255)   # light brown
LINE_C  = (200, 175, 150, 255)   # line color
S_BROWN = (210, 185, 165, 255)   # soft brown
GOLD    = (232, 188, 140, 255)   # title bar gold
APRICOT = (247, 212, 180, 255)   # status bar
ACCENT  = (232, 148, 92, 255)    # sunset orange accent
DARK_BG = (55, 40, 30, 255)      # dark warm overlay
H_BROWN = (110, 80, 55, 255)     # hover brown

# ──── Helpers ────
def fill_rounded(img, x0, y0, w, h, r, color, noise=2):
    """Fill rounded rect with noise."""
    for y in range(y0, y0+h):
        for x in range(x0, x0+w):
            inside = True
            lx, ly = x-x0, y-y0
            if lx < r and ly < r and (lx-r)**2 + (ly-r)**2 > r**2: inside = False
            if lx >= w-r and ly < r and (lx-(w-r))**2 + (ly-r)**2 > r**2: inside = False
            if lx < r and ly >= h-r and (lx-r)**2 + (ly-(h-r))**2 > r**2: inside = False
            if lx >= w-r and ly >= h-r and (lx-(w-r))**2 + (ly-(h-r))**2 > r**2: inside = False
            if inside:
                rv = random.randint(-noise, noise)
                img.putpixel((x,y), tuple(max(0,min(255,c+rv)) for c in color[:3]) + (color[3],))

def draw_wobble_border(draw, x, y, w, h, r, color, width=1, wobble=1.2, steps=20):
    """Draw hand-drawn rounded rect border."""
    m_pts = []
    for i in range(steps):
        m_pts.append((x+r + (w-2*r)*i/steps + random.uniform(-wobble,wobble),
                      y + random.uniform(-wobble/2,wobble/2)))
    for i in range(steps):
        m_pts.append((x+w + random.uniform(-wobble/2,wobble/2),
                      y+r + (h-2*r)*i/steps + random.uniform(-wobble,wobble)))
    for i in range(steps):
        m_pts.append((x+w-r - (w-2*r)*i/steps + random.uniform(-wobble,wobble),
                      y+h + random.uniform(-wobble/2,wobble/2)))
    for i in range(steps):
        m_pts.append((x + random.uniform(-wobble/2,wobble/2),
                      y+h-r - (h-2*r)*i/steps + random.uniform(-wobble,wobble)))

    for pn in range(2):
        for i in range(len(m_pts)):
            p1, p2 = m_pts[i], m_pts[(i+1)%len(m_pts)]
            ox1 = p1[0] + random.uniform(-0.5,0.5)
            oy1 = p1[1] + random.uniform(-0.5,0.5)
            ox2 = p2[0] + random.uniform(-0.5,0.5)
            oy2 = p2[1] + random.uniform(-0.5,0.5)
            draw.line([(ox1,oy1),(ox2,oy2)], fill=color, width=1)

# ══════════════════════════════════════
# 1. TEXTBOX — dialogue box at bottom
# ══════════════════════════════════════
def make_textbox(w=1920, h=277, r=16):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, PAPER, noise=3)
    draw = ImageDraw.Draw(img)
    # Top border only (dialogue box sits on bottom)
    for pn in range(3):
        bw = 2 if pn == 0 else 1
        wo = 1.5 - pn*0.4
        pts = [(x + random.uniform(-wo,wo), 0 + random.uniform(-1,1))
               for x in range(r, w-r, 6)]
        for i in range(len(pts)-1):
            draw.line([pts[i], pts[i+1]], fill=D_BROWN if pn==0 else M_BROWN, width=bw)
    # Subtle notebook lines
    for ly in range(30, h, 24):
        ln = [(x+random.uniform(-0.3,0.3), ly) for x in range(30, w-30, 10)]
        for i in range(len(ln)-1):
            draw.line([ln[i], ln[i+1]], fill=LINE_C[:3] + (80,), width=1)
    fp = os.path.join(ROOT, 'textbox.png')
    img.save(fp); print(f'  textbox.png {w}x{h}')

# ══════════════════════════════════════
# 2. NAMEBOX — character name tag
# ══════════════════════════════════════
def make_namebox(w=450, h=54, r=8):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, GOLD, noise=2)
    draw = ImageDraw.Draw(img)
    # Sketch border
    draw_wobble_border(draw, 0, 0, w, h, r, D_BROWN, width=1, wobble=0.8, steps=12)
    # Corner accent dot
    for cx, cy in [(8,8), (w-8,8), (8,h-8), (w-8,h-8)]:
        draw.ellipse([cx-2,cy-2,cx+2,cy+2], fill=ACCENT)
    fp = os.path.join(ROOT, 'namebox.png')
    img.save(fp); print(f'  namebox.png {w}x{h}')

# ══════════════════════════════════════
# 3. FRAME — general purpose (used for Frame 9-slice)
# ══════════════════════════════════════
def make_frame(w=900, h=375, r=16):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, PAPER2, noise=2)
    draw = ImageDraw.Draw(img)
    draw_wobble_border(draw, 0, 0, w, h, r, D_BROWN, width=2, wobble=1.5, steps=25)
    # Inner thin line
    draw_wobble_border(draw, 4, 4, w-8, h-8, r-2, L_BROWN[:3] + (150,), width=1, wobble=1.0, steps=20)
    fp = os.path.join(ROOT, 'frame.png')
    img.save(fp); print(f'  frame.png {w}x{h}')

# ══════════════════════════════════════
# 4. MAIN MENU BG
# ══════════════════════════════════════
def make_main_menu(w=1920, h=1080):
    # This is usually a photo/illustration — we create a warm gradient with texture
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    # Gradient: dark warm bottom → golden top
    for y in range(h):
        t = y / h
        r = int(55 + 80*t)
        g = int(40 + 65*t)
        b = int(30 + 50*t)
        for x in range(w):
            img.putpixel((x,y), (min(255,r), min(255,g), min(255,b), 255))
    # Add noise texture
    pixels = img.load()
    for _ in range(w*h//80):
        x, y = random.randint(0,w-1), random.randint(0,h-1)
        r,g,b,a = pixels[x,y]
        v = random.randint(-6,6)
        pixels[x,y] = (max(0,min(255,r+v)), max(0,min(255,g+v)), max(0,min(255,b+v)), a)
    # Light rays from top-left (sunset rays)
    draw = ImageDraw.Draw(img)
    for _ in range(40):
        sx, sy = random.randint(0,300), random.randint(0,50)
        ex, ey = random.randint(800,w), random.randint(600,h)
        draw.line([(sx,sy),(ex,ey)], fill=(255,220,180,random.randint(4,12)), width=random.randint(1,3))
    fp = os.path.join(ROOT, 'main_menu.png')
    img.save(fp); print(f'  main_menu.png {w}x{h}')

# ══════════════════════════════════════
# 5. GAME MENU BG
# ══════════════════════════════════════
def make_game_menu(w=1920, h=1080):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    # Darker, richer warm tone
    for y in range(h):
        t = y / h
        r = int(45 + 40*t)
        g = int(32 + 35*t)
        b = int(24 + 28*t)
        for x in range(w):
            img.putpixel((x,y), (min(255,r), min(255,g), min(255,b), 255))
    pixels = img.load()
    for _ in range(w*h//100):
        x, y = random.randint(0,w-1), random.randint(0,h-1)
        r,g,b,a = pixels[x,y]
        v = random.randint(-5,5)
        pixels[x,y] = (max(0,min(255,r+v)), max(0,min(255,g+v)), max(0,min(255,b+v)), a)
    fp = os.path.join(ROOT, 'game_menu.png')
    img.save(fp); print(f'  game_menu.png {w}x{h}')

# ══════════════════════════════════════
# 6. NOTIFY — notification bar
# ══════════════════════════════════════
def make_notify(w=1383, h=64, r=10):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, ACCENT[:3] + (230,), noise=1)
    draw = ImageDraw.Draw(img)
    draw_wobble_border(draw, 0, 0, w, h, r, D_BROWN[:3] + (180,), width=1, wobble=0.8, steps=18)
    fp = os.path.join(ROOT, 'notify.png')
    img.save(fp); print(f'  notify.png {w}x{h}')

# ══════════════════════════════════════
# 7. SKIP — skip indicator
# ══════════════════════════════════════
def make_skip(w=360, h=64, r=10):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, S_BROWN[:3] + (220,), noise=1)
    draw = ImageDraw.Draw(img)
    draw_wobble_border(draw, 0, 0, w, h, r, D_BROWN[:3] + (180,), width=1, wobble=0.6, steps=12)
    fp = os.path.join(ROOT, 'skip.png')
    img.save(fp); print(f'  skip.png {w}x{h}')

# ══════════════════════════════════════
# 8. BUTTONS
# ══════════════════════════════════════
def make_button(dir, name_w, name_h):
    os.makedirs(dir, exist_ok=True)
    sizes = {
        'idle': (name_w, name_h), 'hover': (name_w, name_h),
    }
    for variant, (bw, bh) in sizes.items():
        r = min(bw, bh) // 4
        img = Image.new('RGBA', (bw, bh), (0,0,0,0))
        fill_rounded(img, 0, 0, bw, bh, r, PAPER if variant=='idle' else GOLD, noise=2)
        draw = ImageDraw.Draw(img)
        bc = L_BROWN[:3] + (180,) if variant=='idle' else D_BROWN
        draw_wobble_border(draw, 0, 0, bw, bh, r, bc, width=1, wobble=0.8, steps=12)
        fp = os.path.join(dir, f'{variant}_background.png')
        img.save(fp)
    print(f'  {dir}/idle+hover_background.png {name_w}x{name_h}')

def make_quick_button(w=150, h=45):
    dir = os.path.join(ROOT, 'button')
    for variant, bg in [('idle', PAPER), ('hover', APRICOT)]:
        r = h//3
        img = Image.new('RGBA', (w, h), (0,0,0,0))
        fill_rounded(img, 0, 0, w, h, r, bg, noise=2)
        draw = ImageDraw.Draw(img)
        bc = L_BROWN if variant=='idle' else D_BROWN
        draw_wobble_border(draw, 0, 0, w, h, r, bc, width=1, wobble=0.6, steps=8)
        fp = os.path.join(dir, f'quick_{variant}_background.png')
        img.save(fp)
    print(f'  button/quick_idle+hover_background.png {w}x{h}')

def make_slot_button(w=414, h=309, r=12):
    dir = os.path.join(ROOT, 'button')
    for variant, bg in [('idle', PAPER2), ('hover', APRICOT)]:
        img = Image.new('RGBA', (w, h), (0,0,0,0))
        fill_rounded(img, 0, 0, w, h, r, bg, noise=3)
        draw = ImageDraw.Draw(img)
        bc = L_BROWN if variant=='idle' else D_BROWN
        draw_wobble_border(draw, 0, 0, w, h, r, bc, width=1, wobble=1.2, steps=16)
        fp = os.path.join(dir, f'slot_{variant}_background.png')
        img.save(fp)
    print(f'  button/slot_idle+hover_background.png {w}x{h}')

def make_choice_button(w=1185, h=52, r=10):
    dir = os.path.join(ROOT, 'button')
    for variant, bg in [('idle', PAPER2[:3] + (200,)), ('hover', GOLD[:3] + (220,))]:
        img = Image.new('RGBA', (w, h), (0,0,0,0))
        fill_rounded(img, 0, 0, w, h, r, bg, noise=2)
        draw = ImageDraw.Draw(img)
        bc = L_BROWN[:3] + (150,) if variant=='idle' else D_BROWN
        draw_wobble_border(draw, 0, 0, w, h, r, bc, width=1, wobble=1.0, steps=20)
        fp = os.path.join(dir, f'choice_{variant}_background.png')
        img.save(fp)
    print(f'  button/choice_idle+hover_background.png {w}x{h}')

# ══════════════════════════════════════
# 9. BAR images
# ══════════════════════════════════════
def make_bar_images():
    for prefix, dir in [('', 'bar'), ('phone/', 'phone/bar')]:
        d = os.path.join(ROOT, dir)
        os.makedirs(d, exist_ok=True)
        # left
        img = Image.new('RGBA', (525, 38), (0,0,0,0))
        fill_rounded(img, 0, 0, 525, 38, 8, S_BROWN, noise=1)
        draw = ImageDraw.Draw(img)
        draw_wobble_border(draw, 0, 0, 525, 38, 8, L_BROWN, width=1, wobble=0.5, steps=14)
        img.save(os.path.join(d, 'left.png'))
        # right (same as left for simplicity)
        img.save(os.path.join(d, 'right.png'))
        # top (rotated)
        timg = Image.new('RGBA', (38, 525), (0,0,0,0))
        fill_rounded(timg, 0, 0, 38, 525, 8, S_BROWN, noise=1)
        tdraw = ImageDraw.Draw(timg)
        draw_wobble_border(tdraw, 0, 0, 38, 525, 8, L_BROWN, width=1, wobble=0.5, steps=14)
        timg.save(os.path.join(d, 'top.png'))
        timg.save(os.path.join(d, 'bottom.png'))
    print('  bar/*.png done')

# ══════════════════════════════════════
# 10. SCROLLBAR images
# ══════════════════════════════════════
def make_scrollbar_images():
    for prefix, dir in [('', 'scrollbar'), ('phone/', 'phone/scrollbar')]:
        d = os.path.join(ROOT, dir)
        os.makedirs(d, exist_ok=True)
        for orient, bw, bh in [('horizontal', 1050, 18), ('vertical', 18, 1050)]:
            for state in ['idle', 'hover']:
                alpha = 80 if state == 'idle' else 140
                bimg = Image.new('RGBA', (bw, bh), (0,0,0,0))
                color = L_BROWN + (alpha,)
                r = min(bw, bh)//3
                fill_rounded(bimg, 0, 0, bw, bh, r, color, noise=1)
                bimg.save(os.path.join(d, f'{orient}_{state}_bar.png'))
                thumb = Image.new('RGBA', (bw, bh), (0,0,0,0))
                tcolor = M_BROWN + (min(255, alpha+60),)
                fill_rounded(thumb, 0, 0, bw, bh, r, tcolor, noise=1)
                thumb.save(os.path.join(d, f'{orient}_{state}_thumb.png'))
    print('  scrollbar/*.png done')

# ══════════════════════════════════════
# 11. SLIDER images
# ══════════════════════════════════════
def make_slider_images():
    for prefix, dir in [('', 'slider'), ('phone/', 'phone/slider')]:
        d = os.path.join(ROOT, dir)
        os.makedirs(d, exist_ok=True)
        h_size = (525, 38) if prefix == '' else (525, 54)
        v_size = (38, 525) if prefix == '' else (54, 525)
        for orient, bw, bh in [('horizontal', *h_size), ('vertical', *v_size)]:
            for state in ['idle', 'hover']:
                alpha = 80 if state == 'idle' else 150
                bimg = Image.new('RGBA', (bw, bh), (0,0,0,0))
                color = S_BROWN + (alpha,)
                r = min(bw, bh)//4
                fill_rounded(bimg, 0, 0, bw, bh, r, color, noise=1)
                bimg.save(os.path.join(d, f'{orient}_{state}_bar.png'))
                # Thumb
                tw = 15 if orient == 'horizontal' else bw
                th = 15 if orient == 'vertical' else bh
                timg = Image.new('RGBA', (tw, th), (0,0,0,0))
                fill_rounded(timg, 0, 0, tw, th, min(tw,th)//2, ACCENT[:3] + (230,), noise=1)
                tdraw = ImageDraw.Draw(timg)
                draw_wobble_border(tdraw, 0, 0, tw, th, min(tw,th)//2, D_BROWN, width=1, wobble=0.4, steps=8)
                timg.save(os.path.join(d, f'{orient}_{state}_thumb.png'))
    print('  slider/*.png done')

# ══════════════════════════════════════
# 12. OVERLAY IMAGES
# ══════════════════════════════════════
def make_overlays():
    for sub, alpha in [('confirm', 180), ('game_menu', 140), ('main_menu', 100)]:
        w, h = 1920, 1080
        img = Image.new('RGBA', (w, h), (0,0,0,0))
        # Semi-transparent warm dark overlay
        for y in range(h):
            for x in range(0, w, 4):  # sparse fill
                r = int(50 + 20*(y/h))
                g = int(36 + 15*(y/h))
                b = int(28 + 10*(y/h))
                rv = random.randint(-4,4)
                img.putpixel((x,y), (
                    max(0,min(255,r+rv)), max(0,min(255,g+rv)),
                    max(0,min(255,b+rv)), alpha))
        fp = os.path.join(ROOT, 'overlay', f'{sub}.png')
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        img.save(fp)
    print('  overlay/*.png done')

# ══════════════════════════════════════
# 13. NVL BG
# ══════════════════════════════════════
def make_nvl(w=1920, h=1080):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    # Warm dark background
    for y in range(h):
        for x in range(0, w, 3):
            r = int(70 + 30*(y/h))
            g = int(50 + 25*(y/h))
            b = int(38 + 18*(y/h))
            rv = random.randint(-3,3)
            img.putpixel((x,y), (
                max(0,min(255,r+rv)), max(0,min(255,g+rv)),
                max(0,min(255,b+rv)), 255))
    fp = os.path.join(ROOT, 'nvl.png')
    img.save(fp); print(f'  nvl.png {w}x{h}')

# ══════════════════════════════════════
# 14. PHONE VARIANTS
# ══════════════════════════════════════
def make_phone_variants():
    # phone/textbox.png
    make_textbox_variant(1920, 360, os.path.join(ROOT, 'phone', 'textbox.png'))
    # phone/nvl.png
    make_nvl_variant(1920, 1080, os.path.join(ROOT, 'phone', 'nvl.png'))
    # buttons are same dimensions, just copy with phone prefix
    for fn in ['choice_hover_background.png', 'choice_idle_background.png']:
        src = os.path.join(ROOT, 'button', fn)
        dst = os.path.join(ROOT, 'phone', 'button', fn)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            import shutil; shutil.copy(src, dst)
    # phone button backgrounds are same as main ones (they differ only in borders which is code-side)
    for fn in ['hover_background.png', 'idle_background.png']:
        src = os.path.join(ROOT, 'button', fn)
        dst = os.path.join(ROOT, 'phone', 'button', fn)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            import shutil; shutil.copy(src, dst)
    for fn in ['slot_hover_background.png', 'slot_idle_background.png']:
        src = os.path.join(ROOT, 'button', fn)
        dst = os.path.join(ROOT, 'phone', 'button', fn)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        if os.path.exists(src):
            import shutil; shutil.copy(src, dst)
    print('  phone/*.png done')

def make_textbox_variant(w, h, fp):
    r = 16
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    fill_rounded(img, 0, 0, w, h, r, PAPER, noise=3)
    draw = ImageDraw.Draw(img)
    for pn in range(3):
        bw = 2 if pn == 0 else 1
        wo = 1.5 - pn*0.4
        pts = [(x + random.uniform(-wo,wo), 0 + random.uniform(-1,1))
               for x in range(r, w-r, 8)]
        for i in range(len(pts)-1):
            draw.line([pts[i], pts[i+1]], fill=D_BROWN if pn==0 else M_BROWN, width=bw)
    img.save(fp)

def make_nvl_variant(w, h, fp):
    img = Image.new('RGBA', (w, h), (0,0,0,0))
    for y in range(h):
        for x in range(0, w, 3):
            r = int(70 + 30*(y/h))
            g = int(50 + 25*(y/h))
            b = int(38 + 18*(y/h))
            rv = random.randint(-3,3)
            img.putpixel((x,y), (
                max(0,min(255,r+rv)), max(0,min(255,g+rv)),
                max(0,min(255,b+rv)), 245))
    img.save(fp)

# ══════════════════════════════════════
# 15. Foreground icons (check/radio)
# ══════════════════════════════════════
def make_foreground_icons():
    for prefix, h in [('', 49), ('phone/', 64)]:
        d = os.path.join(ROOT, prefix, 'button')
        os.makedirs(d, exist_ok=True)
        # check foreground: a hand-drawn checkmark
        for kind, sel, color in [
            ('check', False, L_BROWN[:3] + (200,)),
            ('check', True, ACCENT),
            ('radio', False, L_BROWN[:3] + (200,)),
            ('radio', True, ACCENT),
        ]:
            sel_str = '_selected' if sel else ''
            w = 27
            img = Image.new('RGBA', (w, h), (0,0,0,0))
            draw = ImageDraw.Draw(img)
            cy = h//2
            if kind == 'check':
                # hand-drawn checkmark
                pts = [(5, cy), (12, cy+7), (23, cy-6)]
                for _ in range(2):
                    for i in range(len(pts)-1):
                        x1 = pts[i][0] + random.uniform(-0.4,0.4)
                        y1 = pts[i][1] + random.uniform(-0.4,0.4)
                        x2 = pts[i+1][0] + random.uniform(-0.4,0.4)
                        y2 = pts[i+1][1] + random.uniform(-0.4,0.4)
                        draw.line([(x1,y1),(x2,y2)], fill=color, width=2)
            else:
                # hand-drawn circle or dot
                r = 9
                icx = w // 2
                icy = cy
                for _ in range(2):
                    pts = [(icx+(r+random.uniform(-0.5,0.5))*math.cos(2*math.pi*i/24),
                            icy+(r+random.uniform(-0.5,0.5))*math.sin(2*math.pi*i/24))
                           for i in range(25)]
                    for i in range(len(pts)-1):
                        draw.line([pts[i], pts[i+1]], fill=color, width=1)
                if sel:
                    draw.ellipse([icx-4, icy-4, icx+4, icy+4], fill=color)
            fn = f'{kind}{sel_str}_foreground.png'
            img.save(os.path.join(d, fn))
    print('  button/check+radio_foreground.png done')
    import shutil
    # Copy phone variants to correct sizes
    for fn in ['hover_background.png', 'idle_background.png', 'slot_hover_background.png', 'slot_idle_background.png']:
        src = os.path.join(ROOT, 'button', fn)
        dst = os.path.join(ROOT, 'phone', 'button', fn)
        if os.path.exists(src):
            os.makedirs(os.path.dirname(dst), exist_ok=True)
            if not os.path.exists(dst):
                shutil.copy(src, dst)

# ══════════════════════════════════════
# EXECUTE
# ══════════════════════════════════════
if __name__ == '__main__':
    print("Generating GUI assets...\n")
    make_textbox()
    make_namebox()
    make_frame()
    make_main_menu()
    make_game_menu()
    make_notify()
    make_skip()
    make_button(os.path.join(ROOT, 'button'), 450, 49)
    make_quick_button()
    make_slot_button()
    make_choice_button()
    make_bar_images()
    make_scrollbar_images()
    make_slider_images()
    make_overlays()
    make_nvl()
    make_foreground_icons()
    make_phone_variants()
    print("\nDone! All GUI assets regenerated.")

#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world
news of Friday 4 December 2026.

Lead story: the fatal blast at Russia's Sarov nuclear-arms research centre.
Four ranked secondary stories: the fake Macron-Burnham transcript row,
Kim Jong Un's return from China, Jensen Huang's Senate testimony, and the
Gaza stabilisation force. A strip at the foot carries three more items.

Everything is drawn with PIL primitives and system fonts; no downloaded
assets, no network. Output is a 1024x1024 PNG.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

PAPER = (246, 241, 231)
INK = (25, 25, 25)
GREY = (107, 107, 102)
RED = (168, 38, 28)
NAVY = (32, 52, 77)
SKY_TOP = (28, 43, 69)
SKY_BOT = (58, 82, 110)
BUILDING = (18, 24, 34)
GOLD = (245, 166, 35)
ORANGE = (232, 106, 28)
FLAME = (255, 210, 63)
RULE = (180, 172, 155)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
CJK = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def explosion_scene(draw, box):
    """Flat-illustration night scene: silhouetted plant, explosion burst,
    smoke plume. No text inside the picture."""
    x0, y0, x1, y1 = box
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    # Sky gradient.
    steps = y1 - y0
    for i in range(steps):
        t = i / max(1, steps - 1)
        r = int(SKY_TOP[0] + (SKY_BOT[0] - SKY_TOP[0]) * t)
        g = int(SKY_TOP[1] + (SKY_BOT[1] - SKY_TOP[1]) * t)
        b = int(SKY_TOP[2] + (SKY_BOT[2] - SKY_TOP[2]) * t)
        draw.line([(x0, y0 + i), (x1, y0 + i)], fill=(r, g, b))
    # Stars.
    for sx, sy in [(700, 190), (760, 205), (940, 185), (975, 240),
                   (690, 260), (905, 215), (965, 300), (720, 320)]:
        draw.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(230, 225, 200))
    # Distant building silhouettes.
    for bx, bw, bh in [(660, 70, 120), (735, 55, 95), (795, 80, 140),
                       (880, 60, 105), (940, 48, 85)]:
        draw.rectangle([bx, y1 - bh, bx + bw, y1], fill=BUILDING)
    # A couple of lit windows.
    for wx, wy in [(680, y1 - 90), (760, y1 - 70), (820, y1 - 110),
                   (905, y1 - 80), (955, y1 - 60)]:
        draw.rectangle([wx, wy, wx + 7, wy + 9], fill=(240, 200, 90))
    # Smoke plume (soft grey circles, translucent).
    cx, cy = 845, 300
    for sx, sy, sr, alpha in [(815, 240, 34, 90), (860, 215, 42, 80),
                              (895, 245, 30, 90), (845, 195, 36, 70)]:
        od.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                   fill=(120, 120, 120, alpha))
    # Explosion burst: layered circles with radiating spikes.
    for r, col in [(88, ORANGE), (64, GOLD), (42, FLAME), (22, (255, 240, 180))]:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    import math
    for k in range(12):
        ang = math.pi * 2 * k / 12
        x2 = cx + int(math.cos(ang) * 108)
        y2 = cy + int(math.sin(ang) * 108)
        x3 = cx + int(math.cos(ang + 0.12) * 80)
        y3 = cy + int(math.sin(ang + 0.12) * 80)
        x4 = cx + int(math.cos(ang - 0.12) * 80)
        y4 = cy + int(math.sin(ang - 0.12) * 80)
        draw.polygon([(x2, y2), (x3, y3), (x4, y4)], fill=ORANGE)
    # Ground line and fence.
    draw.rectangle([x0, y1 - 8, x1, y1], fill=(12, 16, 24))
    draw.line([(x0, y1 - 40), (x1, y1 - 40)], fill=(90, 90, 90), width=2)
    return overlay


def icon_document(draw, x, y, s):
    draw.rectangle([x, y, x + s, y + s], outline=INK, width=2, fill=(255, 255, 255))
    for i, ly in enumerate([y + 14, y + 24, y + 34]):
        draw.line([(x + 10, ly), (x + s - 10, ly)], fill=GREY, width=2)
    draw.line([(x + 8, y + 8), (x + s - 8, y + s - 8)], fill=RED, width=4)
    draw.line([(x + s - 8, y + 8), (x + 8, y + s - 8)], fill=RED, width=4)


def icon_train(draw, x, y, s):
    draw.rectangle([x + 6, y + 4, x + s - 6, y + s - 14], fill=NAVY)
    draw.rectangle([x + 12, y + 10, x + s // 2 - 4, y + 26], fill=(180, 210, 235))
    draw.rectangle([x + s // 2 + 4, y + 10, x + s - 12, y + 26], fill=(180, 210, 235))
    draw.ellipse([x + 12, y + s - 16, x + 24, y + s - 4], fill=INK)
    draw.ellipse([x + s - 24, y + s - 16, x + s - 12, y + s - 4], fill=INK)
    draw.line([(x, y + s - 2), (x + s, y + s - 2)], fill=INK, width=2)


def icon_chip(draw, x, y, s):
    draw.rectangle([x + 10, y + 10, x + s - 10, y + s - 10], fill=INK)
    draw.rectangle([x + s // 2 - 9, y + s // 2 - 9,
                    x + s // 2 + 9, y + s // 2 + 9], fill=GOLD)
    for i in range(3):
        px = x + 16 + i * 12
        draw.line([(px, y + 2), (px, y + 10)], fill=INK, width=3)
        draw.line([(px, y + s - 10), (px, y + s - 2)], fill=INK, width=3)
        draw.line([(x + 2, y + 16 + i * 12), (x + 10, y + 16 + i * 12)],
                  fill=INK, width=3)
        draw.line([(x + s - 10, y + 16 + i * 12), (x + s - 2, y + 16 + i * 12)],
                  fill=INK, width=3)


def icon_tent(draw, x, y, s):
    draw.polygon([(x + 4, y + s - 6), (x + s // 2, y + 10), (x + s - 4, y + s - 6)],
                 fill=(200, 120, 40))
    draw.polygon([(x + s // 2 - 10, y + s - 6), (x + s // 2, y + 26),
                  (x + s // 2 + 10, y + s - 6)], fill=(60, 50, 40))
    for dx, dy in [(x + 12, y + 4), (x + s - 16, y + 8), (x + s // 2 + 14, y + 2)]:
        draw.line([(dx, dy), (dx - 3, dy + 10)], fill=NAVY, width=3)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))

    # ---- Masthead ----
    d.rectangle([MARGIN, 16, W - MARGIN, 22], fill=RED)
    title = "THE WORLD IN A DAY"
    tf = font(SERIF_B, 62)
    d.text(((W - d.textlength(title, font=tf)) / 2, 32), title, font=tf, fill=INK)
    date = "F R I D A Y  ·  4  D E C E M B E R  2 0 2 6"
    df = font(SANS_B, 27)
    d.text(((W - d.textlength(date, font=df)) / 2, 108), date, font=df, fill=RED)
    d.line([(MARGIN, 152), (W - MARGIN, 152)], fill=INK, width=3)
    d.line([(MARGIN, 158), (W - MARGIN, 158)], fill=INK, width=1)

    # ---- Lead story ----
    lx, lw = MARGIN, 604
    d.text((lx, 176), "LEAD STORY  ·  RUSSIA", font=font(SANS_B, 20), fill=RED)
    head = ["Blast kills five at", "Russia's secret", "nuclear city"]
    y = 206
    for line in head:
        d.text((lx, y), line, font=font(SANS_B, 42), fill=INK)
        y += 50
    deck = ("Explosion and fire at the Sarov arms-research centre; "
            "officials say no radiation leaked.")
    y = draw_lines(d, wrap(d, deck, font(SANS, 22), lw), lx, y + 6,
                   font(SANS, 22), INK, 30)
    gloss = "俄秘密核研究中心爆炸起火，5 人死亡；官方称无辐射泄漏"
    d.text((lx, y + 8), gloss, font=font(CJK, 21), fill=GREY)
    # Illustration on the right.
    scene = explosion_scene(d, (664, 176, W - MARGIN, 500))
    img.paste(Image.alpha_composite(img.convert("RGBA"), scene).convert("RGB"),
              (0, 0))
    d = ImageDraw.Draw(img)
    d.rectangle([664, 176, W - MARGIN, 500], outline=INK, width=2)

    # ---- Divider ----
    d.line([(MARGIN, 528), (W - MARGIN, 528)], fill=INK, width=2)

    # ---- Secondary stories, 2 x 2 ----
    cells = [
        ("UKRAINE · EUROPE", "Moscow's 'fake transcript' row deepens",
         "Russia reads out a bogus Macron–Burnham call; London and Paris "
         "call it fake as Kyiv is struck again.",
         "俄宣读伪造通话记录，英法斥为假消息", icon_document),
        ("ASIA", "Kim ends state visit to China",
         "Kim Jong Un returns home by special train after a summit "
         "with Xi Jinping in Beijing.",
         "金正恩结束对华国事访问回国", icon_train),
        ("TECH · WASHINGTON", "Nvidia chief: chips are smuggled to China",
         "Huang tells the US Senate he believes computers with "
         "Nvidia chips reach China illegally.",
         "黄仁勋：英伟达芯片被走私入华", icon_chip),
        ("MIDDLE EAST", "500 troops for Gaza within 60 days",
         "A US general outlines a force to deploy in 60 days; "
         "winter floods swamp displaced families' tents.",
         "加沙国际部队 60 天内部署 500 人", icon_tent),
    ]
    col_x = [MARGIN, 524]
    row_y = [546, 726]
    cell_w, cell_h = 464, 164
    for i, (kick, head, deck, gloss, icon) in enumerate(cells):
        cx = col_x[i % 2]
        cy = row_y[i // 2]
        d.line([(cx, cy), (cx + cell_w, cy)], fill=RULE, width=1)
        d.text((cx, cy + 10), kick, font=font(SANS_B, 16), fill=RED)
        icon(d, cx + cell_w - 52, cy + 8, 52)
        y = cy + 36
        y = draw_lines(d, wrap(d, head, font(SANS_B, 23), cell_w - 64),
                       cx, y, font(SANS_B, 23), INK, 28)
        y = draw_lines(d, wrap(d, deck, font(SANS, 18), cell_w),
                       cx, y + 2, font(SANS, 18), INK, 23)
        d.text((cx, y + 4), gloss, font=font(CJK, 17), fill=GREY)

    # ---- Also-today strip ----
    d.line([(MARGIN, 912), (W - MARGIN, 912)], fill=INK, width=2)
    d.text((MARGIN, 926), "ALSO TODAY", font=font(SANS_B, 18), fill=RED)
    strip = ("US jobs: −6,000 in November, far below forecasts  •  "
             "Nobel Peace panel chief ousted — a first in 125 years  •  "
             "France returns remains of six Indigenous people kept in "
             "a Paris 'human zoo'")
    draw_lines(d, wrap(d, strip, font(SANS, 18), W - 2 * MARGIN),
               MARGIN, 952, font(SANS, 18), INK, 24)
    d.text((MARGIN, 1000), "Sources: AP · Reuters · CNN · Al Jazeera · WSJ · "
           "SCMP — every event reported on 4 December 2026.",
           font=font(SANS, 13), fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

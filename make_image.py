#!/usr/bin/env python3
"""Draw the entry image for make.fun bounty news-image-20261205.

A newspaper front-page poster summing up the world news of Saturday
5 December 2026 in one 1024x1024 PNG. Run: python3 make_image.py
Writes entry.png next to this file. Stories, as reported that day:

  * Gulf: two tankers were struck by unidentified projectiles off the
    UAE coast on Saturday (UKMTO); Iran said a US F-16 that went down
    near Oman was hit by friendly fire; Saudi Arabia announced a
    military response to Houthi strikes on Riyadh. (Reuters via
    Haaretz, Gulf News, UKMTO)
  * Reko Diq, Pakistan: separatist militants stormed Barrick's
    copper-gold mine camp late on Friday, taking dozens hostage;
    troops ended the siege on Saturday night after eight hostages
    were killed; over 1,200 workers were evacuated. (Al Jazeera, CNN)
  * Kyiv: Russian strikes killed four people in Kyiv and nearby
    Kaniv; a missile hit the Oasis shopping centre. (Reuters, One Turn)
  * Fujian, China: a truck caught fire in the Jikeng tunnel on the
    Shenyang-Haikou expressway, killing 26 people. (Xinhua, CCTV, AP)
  * The Gambia: voters went to the polls as President Adama Barrow
    sought a third term. (Reuters)
  * Ticker: floods hit Gaza tent camps; ex-Trump aide John Bolton
    was jailed for six months; the MI6 chief warned of severe AI
    risks; Germany passed a military service law; the EU gave Ukraine
    1.8 billion euros for air defences.
"""

from PIL import Image, ImageDraw, ImageFont

SIZE = 1024
BG = (248, 244, 234)
INK = (20, 20, 20)
ACCENT = (178, 34, 34)
MUTED = (96, 96, 96)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
PLAIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def shrink_to(draw, text, path, size, limit, floor=12):
    """Lower the font size until the text fits inside `limit` pixels."""
    f = font(path, size)
    while size > floor and draw.textlength(text, font=f) > limit:
        size -= 2
        f = font(path, size)
    return f


def wrap(draw, text, fnt, limit):
    """Greedy word wrap; returns a list of lines that fit `limit`."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= limit:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def block(draw, x, y, text, fnt, color, limit, leading=1.14):
    """Draw wrapped text starting at (x, y); return y below the block."""
    for line in wrap(draw, text, fnt, limit):
        draw.text((x, y), line, font=fnt, fill=color)
        y += int(fnt.size * leading)
    return y


def fireball(draw, cx, cy, rings):
    """Concentric flame circles, outermost first."""
    for r, color in rings:
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)


def puffs(draw, blobs, color=(112, 112, 116)):
    for sx, sy, sr in blobs:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=color)


# ------------------------------------------------------------------ scenes
def scene_gulf(dr, box):
    """Two tankers on the strait, one burning, a jet overhead."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(168, 204, 216))
    dr.ellipse([x1 - 58, y0 + 10, x1 - 26, y0 + 42], fill=(255, 198, 70))
    sea = y0 + 118
    dr.rectangle([x0, sea, x1, y1], fill=(34, 98, 124))
    for wx in range(x0 + 12, x1 - 26, 52):
        dr.line([wx, y1 - 12, wx + 18, y1 - 12], fill=(126, 184, 200), width=3)
    # jet silhouette with a dotted trail, upper left
    jx, jy = x0 + 52, y0 + 34
    dr.polygon([(jx, jy), (jx + 34, jy + 7), (jx, jy + 14)], fill=(30, 32, 38))
    dr.polygon([(jx + 8, jy + 2), (jx + 16, jy - 8), (jx + 20, jy + 2)],
               fill=(30, 32, 38))
    for dx in range(0, 60, 12):
        dr.ellipse([jx - 14 - dx, jy + 4, jx - 10 - dx, jy + 8],
                   fill=(90, 100, 110))
    # distant tanker, small, grey-blue
    tx, ty, tw = x0 + 216, sea + 10, 128
    dr.rectangle([tx, ty, tx + tw, ty + 12], fill=(58, 74, 92))
    dr.rectangle([tx + tw - 18, ty - 12, tx + tw - 6, ty], fill=(70, 88, 106))
    # near tanker, bow on fire
    hx, hy = x0 + 26, sea + 42
    dr.polygon([(hx, hy), (hx + 220, hy), (hx + 204, hy + 22),
                (hx + 14, hy + 22)], fill=(36, 40, 48))
    dr.rectangle([hx + 6, hy - 7, hx + 214, hy], fill=(152, 54, 46))
    dr.rectangle([hx + 160, hy - 32, hx + 190, hy - 7], fill=(234, 234, 228))
    for i, col in enumerate([(198, 86, 62), (72, 122, 162), (92, 152, 98)]):
        dr.rectangle([hx + 26 + i * 38, hy - 24, hx + 58 + i * 38, hy - 8],
                     fill=col)
    fireball(dr, hx + 204, hy - 12,
             [(17, (255, 122, 26)), (12, (255, 178, 62)), (6, (255, 226, 122))])
    puffs(dr, [(hx + 214, hy - 36, 12), (hx + 232, hy - 48, 16)])
    # sea mine, bottom left
    mx, my, mr = x0 + 46, y1 - 24, 12
    dr.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(22, 24, 28))
    for dx, dy in [(-15, -4), (15, -4), (-11, -11), (11, -11),
                   (0, -16), (-15, 6), (15, 6), (0, 16)]:
        dr.line([mx, my, mx + dx, my + dy], fill=(22, 24, 28), width=4)
        dr.ellipse([mx + dx - 3, my + dy - 3, mx + dx + 3, my + dy + 3],
                   fill=(22, 24, 28))


def scene_mine(dr, box):
    """Desert mine camp: headframe tower, hills, tents."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(238, 220, 178))
    dr.ellipse([x1 - 46, y0 + 8, x1 - 18, y0 + 36], fill=(255, 200, 90))
    ground = y0 + 48
    dr.rectangle([x0, ground, x1, y1], fill=(176, 138, 88))
    dr.polygon([(x0, ground), (x0 + 120, y0 + 14), (x0 + 240, ground)],
               fill=(150, 108, 62))
    dr.polygon([(x0 + 190, ground), (x0 + 310, y0 + 20), (x1, ground)],
               fill=(134, 96, 56))
    # headframe: A-frame tower with a wheel on top
    bx = x0 + 300
    dr.line([bx, ground, bx + 18, y0 + 6], fill=(40, 34, 28), width=5)
    dr.line([bx + 36, ground, bx + 18, y0 + 6], fill=(40, 34, 28), width=5)
    dr.line([bx + 6, y0 + 26, bx + 30, y0 + 26], fill=(40, 34, 28), width=4)
    dr.ellipse([bx + 10, y0, bx + 26, y0 + 16], outline=(40, 34, 28),
               width=4)
    # camp tents along the ground
    for hx in (x0 + 36, x0 + 120, x0 + 196):
        dr.polygon([(hx, ground), (hx + 18, ground - 16), (hx + 36, ground)],
                   fill=(226, 214, 190))
        dr.rectangle([hx + 14, ground - 6, hx + 22, ground], fill=(90, 60, 40))
    puffs(dr, [(x0 + 250, y0 + 22, 7), (x0 + 262, y0 + 14, 5)],
          color=(200, 180, 140))


def scene_kyiv(dr, box):
    """City skyline at dusk, one block hit, smoke rising."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(52, 58, 86))
    dr.ellipse([x0 + 16, y0 + 8, x0 + 40, y0 + 32], fill=(255, 214, 120))
    base = y1 - 6
    dr.rectangle([x0, base, x1, y1], fill=(28, 26, 34))
    # blocks of the skyline, with lit windows
    blocks = [(x0 + 14, 34, 52), (x0 + 78, 46, 44), (x0 + 134, 28, 60),
              (x0 + 208, 40, 48), (x0 + 268, 30, 56), (x0 + 336, 44, 40)]
    for bx, bh, bw in blocks:
        dr.rectangle([bx, base - bh, bx + bw, base], fill=(38, 40, 58))
        for wy in range(base - bh + 6, base - 6, 12):
            for wx in range(bx + 6, bx + bw - 6, 14):
                if (wx + wy) % 3 == 0:
                    dr.rectangle([wx, wy, wx + 5, wy + 6], fill=(255, 205, 92))
    # the struck block: orange glow and smoke
    gx = x0 + 208
    fireball(dr, gx + 24, base - 52,
             [(20, (255, 122, 26)), (13, (255, 168, 50)), (7, (255, 216, 98))])
    puffs(dr, [(gx + 34, base - 60, 9), (gx + 52, base - 64, 9)],
          color=(90, 88, 100))


def scene_tunnel(dr, box):
    """Tunnel portal in rock, fire glowing inside, smoke above."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(128, 110, 92))
    dr.ellipse([x1 - 44, y0 + 8, x1 - 18, y0 + 34], fill=(255, 214, 120))
    # rock shading
    dr.polygon([(x0, y0), (x0 + 90, y0), (x0 + 60, y1), (x0, y1)],
               fill=(110, 94, 78))
    # tunnel mouth: dark arch with fire glow
    ax, ay = x0 + 150, y0 + 6
    dr.pieslice([ax, ay, ax + 150, ay + 84], 180, 360, fill=(24, 22, 26))
    dr.rectangle([ax, ay + 42, ax + 150, y1 - 12], fill=(24, 22, 26))
    fireball(dr, ax + 75, y1 - 30,
             [(20, (255, 122, 26)), (13, (255, 168, 50)), (7, (255, 216, 98))])
    puffs(dr, [(ax + 96, ay + 18, 8), (ax + 110, ay + 12, 6)],
          color=(70, 66, 62))
    # road with dashes and two small cars
    dr.rectangle([x0, y1 - 12, x1, y1], fill=(52, 52, 56))
    for dx in range(x0 + 10, x1 - 20, 44):
        dr.line([dx, y1 - 6, dx + 20, y1 - 6], fill=(240, 230, 200), width=2)
    for cx, col in [(x0 + 40, (178, 34, 34)), (x0 + 330, (36, 80, 140))]:
        dr.rectangle([cx, y1 - 26, cx + 44, y1 - 12], fill=col)
        dr.rectangle([cx + 8, y1 - 34, cx + 32, y1 - 26], fill=col)


def scene_gambia(dr, box):
    """Ballot box under the Gambian flag's stripes."""
    x0, y0, x1, y1 = box
    dr.rectangle(box, fill=(190, 215, 228))
    dr.ellipse([x0 + 16, y0 + 8, x0 + 40, y0 + 32], fill=(255, 205, 90))
    # flag stripes across the lower half
    sy = y0 + 44
    dr.rectangle([x0, sy, x1, sy + 10], fill=(206, 17, 38))
    dr.rectangle([x0, sy + 12, x1, sy + 14], fill=WHITE)
    dr.rectangle([x0, sy + 14, x1, sy + 24], fill=(12, 93, 165))
    dr.rectangle([x0, sy + 24, x1, sy + 26], fill=WHITE)
    dr.rectangle([x0, sy + 26, x1, y1], fill=(0, 122, 61))
    # ballot box, white with a dark slot, ballot slip going in
    bx, by = x0 + 196, y0 + 18
    dr.polygon([(bx + 20, by - 14), (bx + 34, by - 2), (bx + 6, by - 2)],
               fill=WHITE)
    dr.line([bx + 20, by - 14, bx + 34, by - 2], fill=INK, width=2)
    dr.rectangle([bx - 26, by, bx + 60, by + 40], fill=(245, 245, 240))
    dr.rectangle([bx - 26, by, bx + 60, by + 40], outline=INK, width=3)
    dr.rectangle([bx - 12, by + 4, bx + 46, by + 9], fill=INK)
    dr.text((bx - 8, by + 16), "VOTE", font=font(BOLD, 18), fill=ACCENT)


# ------------------------------------------------------------------ layout
def story_panel(dr, box, kicker, headline, caption, scene):
    x0, y0, x1, y1 = box
    strip = 80
    scene(dr, (x0, y0, x1, y0 + strip))
    dr.rectangle(box, outline=INK, width=3)
    tx = x0 + 14
    y = y0 + strip + 7
    dr.text((tx, y), kicker, font=font(BOLD, 19), fill=ACCENT)
    y += 25
    y = block(dr, tx, y, headline, font(BOLD, 30), INK, x1 - tx - 12, 1.05)
    y += 3
    block(dr, tx, y, caption, font(PLAIN, 20), (40, 40, 40), x1 - tx - 12, 1.12)


def main():
    img = Image.new("RGB", (SIZE, SIZE), BG)
    dr = ImageDraw.Draw(img)
    m = 34

    eyebrow = "G L O B A L   N E W S   S U M M A R Y"
    f_eb = font(BOLD, 21)
    dr.text(((SIZE - dr.textlength(eyebrow, font=f_eb)) / 2, 16), eyebrow,
            font=f_eb, fill=MUTED)
    title = "THE WORLD IN ONE DAY"
    f_t = shrink_to(dr, title, SERIF, 84, SIZE - 2 * m)
    dr.text(((SIZE - dr.textlength(title, font=f_t)) / 2, 42), title,
            font=f_t, fill=INK)
    dr.rectangle([m, 136, SIZE - m, 142], fill=INK)
    dr.rectangle([m, 150, SIZE - m, 196], fill=INK)
    f_d = font(BOLD, 34)
    date = "SATURDAY  5 DECEMBER 2026"
    dr.text(((SIZE - dr.textlength(date, font=f_d)) / 2, 158), date,
            font=f_d, fill=WHITE)

    # lead story: Gulf, scene left, text right
    ly0, ly1 = 210, 446
    dr.rectangle([m, ly0, SIZE - m, ly1], outline=INK, width=3)
    scene_gulf(dr, (m, ly0, m + 372, ly1))
    tx = m + 396
    y = ly0 + 16
    dr.text((tx, y), "STRAIT OF HORMUZ  \u2022  GULF", font=font(BOLD, 22),
            fill=ACCENT)
    y += 34
    y = block(dr, tx, y, "Tankers hit off UAE as Gulf crisis deepens",
              font(BOLD, 38), INK, SIZE - m - tx - 14, 1.08)
    y += 6
    block(dr, tx, y,
          "Two tankers were struck off the UAE coast on Saturday; Iran "
          "said a US F-16 down near Oman was hit by friendly fire.",
          font(PLAIN, 22), (40, 40, 40), SIZE - m - tx - 14, 1.16)

    # grid of four stories
    gx1 = (SIZE - m) // 2 - 8
    gx2 = (SIZE + m) // 2 + 8
    story_panel(dr, (m, 460, gx1, 692), "REKO DIQ, PAKISTAN  \u2022  SIEGE",
                "Eight hostages killed in mine siege",
                "Militants seized dozens at Barrick's mine; troops freed "
                "over 1,200 workers.", scene_mine)
    story_panel(dr, (gx2, 460, SIZE - m, 692), "KYIV  \u2022  WAR",
                "Russian strikes kill four in Kyiv",
                "A missile hit a Kyiv shopping centre; four died in Kyiv "
                "and Kaniv.", scene_kyiv)
    story_panel(dr, (m, 706, gx1, 938), "FUJIAN, CHINA  \u2022  DISASTER",
                "26 killed in Fujian tunnel fire",
                "A truck caught fire in the Jikeng tunnel, trapping 58 "
                "vehicles in smoke.", scene_tunnel)
    story_panel(dr, (gx2, 706, SIZE - m, 938), "BANJUL  \u2022  ELECTION",
                "Gambians vote as Barrow seeks third term",
                "Voters choose a president amid worries over prices, "
                "jobs and migration.", scene_gambia)

    # ticker band
    ty0 = 950
    dr.rectangle([m, ty0, SIZE - m, 1010], fill=INK)
    line1 = "GAZA: Floods hit tent camps as meningitis rises \u2022 BOLTON: Ex-Trump aide jailed for six months"
    dr.text((m + 14, ty0 + 7), line1,
            font=shrink_to(dr, line1, BOLD, 20, SIZE - 2 * m - 28),
            fill=(255, 205, 92))
    line2 = "ALSO: MI6 chief warns of severe AI risks \u2022 Germany passes military service law \u2022 EU gives Ukraine \u20ac1.8bn"
    dr.text((m + 14, ty0 + 34), line2,
            font=shrink_to(dr, line2, PLAIN, 19, SIZE - 2 * m - 28),
            fill=WHITE)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

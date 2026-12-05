"""Draw the entry image for Saturday 5 December 2026.

Deterministic: Python stdlib + Pillow only, no network, no clock, no random.
Run:  python3 main.py   (writes entry.png, 1024x1024, into
MAKEFUN_OUTPUT_DIR, default /output).
"""
import os
from PIL import Image, ImageDraw, ImageFont
from stories import MAIN, ADD, NUMBERS, TIMELINE, REGIONS
from art import draw_scene, draw_map

PAGE_W, PAGE_H = 1024, 1024
NAVY = (20, 38, 74)
CRIMSON = (192, 39, 43)
GOLD = (212, 175, 55)
PAPER = (255, 250, 238)
INK = (20, 20, 20)
MUTE = (90, 90, 90)
CARD_LINE = (205, 205, 205)
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS_R = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def typeface(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(text, font, width):
    """Greedy word wrap returning a list of lines that fit `width`."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if font.getlength(trial) <= width:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def shorten(text, font, width):
    if font.getlength(text) <= width:
        return text
    while text and font.getlength(text + "…") > width:
        text = text[:-1]
    return text.rstrip(" ·-") + "…"


LEVEL_FILL = {"OFFICIAL": (20, 110, 60), "CONFIRMED": (20, 80, 160),
              "REPORTED": (180, 120, 20), "CLAIM": (180, 40, 40)}


def level_tag(d, x, y, label):
    f = typeface(SANS_B, 9)
    tag_w = f.getlength(label) + 8
    d.rounded_rectangle((x, y, x + tag_w, y + 13), 3,
                        fill=LEVEL_FILL[label])
    d.text((x + 4, y + 2), label, font=f, fill=(255, 255, 255))
    return tag_w


def draw_masthead(d):
    d.rectangle((0, 0, PAGE_W, 64), fill=NAVY)
    d.text((16, 8), "THE WORLD TODAY", font=typeface(SERIF_B, 38),
           fill=(255, 255, 255))
    d.text((16, 46), "Saturday, 5 December 2026", font=typeface(SANS_B, 15),
           fill=GOLD)
    d.text((PAGE_W - 16, 14), "40 STORIES", font=typeface(SANS_B, 20),
           fill=(255, 255, 255), anchor="ra")
    d.text((PAGE_W - 16, 40), "FROM AROUND THE WORLD",
           font=typeface(SANS_B, 11), fill=(180, 200, 230), anchor="ra")


def draw_strip(d):
    total = len(MAIN) + len(ADD)
    fields = {s[2] for s in MAIN} | {s[2] for s in ADD}
    d.rectangle((0, 64, PAGE_W, 90), fill=CRIMSON)
    d.text((PAGE_W // 2, 77),
           "%d STORIES  •  %d REGIONS  •  %d FIELDS"
           % (total, len(REGIONS), len(fields)),
           font=typeface(SANS_B, 17), fill=(255, 255, 255), anchor="mm")


def draw_hero(d, story):
    n, region, field, level, head, summ, chip, src, art = story
    d.rectangle((8, 96, PAGE_W - 8, 230), fill=(255, 255, 255),
                outline=CARD_LINE)
    draw_scene(d, art, 16, 104, 300, 118)
    d.text((330, 104), "#1  " + region + "  •  " + field,
           font=typeface(SANS_B, 12), fill=CRIMSON)
    for i, ln in enumerate(fit_lines(head, typeface(SANS_B, 22), 660)[:2]):
        d.text((330, 122 + i * 26), ln, font=typeface(SANS_B, 22), fill=INK)
    for i, ln in enumerate(fit_lines(summ, typeface(SANS_R, 13), 660)[:2]):
        d.text((330, 176 + i * 17), ln, font=typeface(SANS_R, 13),
               fill=(50, 50, 50))
    d.text((330, 214), "Source: " + src, font=typeface(SANS_B, 11), fill=MUTE)
    d.text((560, 214), chip, font=typeface(SANS_B, 11), fill=NAVY)
    tag_w = typeface(SANS_B, 9).getlength(level) + 8
    level_tag(d, PAGE_W - 16 - tag_w, 104, level)


def draw_card(d, story, x, y, w, h):
    n, region, field, level, head, summ, chip, src, art = story
    d.rectangle((x, y, x + w, y + h), fill=(255, 255, 255),
                outline=CARD_LINE)
    draw_scene(d, art, x + 6, y + 6, 62, h - 12)
    d.text((x + 74, y + 4), "#%d  %s" % (n, region),
           font=typeface(SANS_B, 10), fill=CRIMSON)
    for i, ln in enumerate(fit_lines(head, typeface(SANS_B, 12), w - 80)[:2]):
        d.text((x + 74, y + 18 + i * 12), ln, font=typeface(SANS_B, 12),
               fill=INK)
    for i, ln in enumerate(fit_lines(summ, typeface(SANS_R, 10), w - 80)[:2]):
        d.text((x + 74, y + 44 + i * 11), ln, font=typeface(SANS_R, 10),
               fill=(60, 60, 60))
    d.text((x + 74, y + h - 12), src, font=typeface(SANS_B, 9), fill=MUTE)
    chip_f = typeface(SANS_B, 9)
    d.text((x + w - 6, y + h - 12),
           shorten(chip, chip_f, w - 170), font=chip_f, fill=NAVY,
           anchor="ra")
    tag_w = typeface(SANS_B, 9).getlength(level) + 8
    level_tag(d, x + w - 4 - tag_w, y + 4, level)


def draw_grid(d):
    for i, story in enumerate(MAIN[1:]):
        row, col = divmod(i, 3)
        draw_card(d, story, 8 + col * 338, 238 + row * 82, 332, 78)


def draw_also(d):
    d.rectangle((0, 566, PAGE_W, 588), fill=NAVY)
    d.text((12, 577), "ALSO ON SATURDAY 5 DECEMBER  —  #14–#40",
           font=typeface(SANS_B, 13), fill=(255, 255, 255), anchor="lm")
    title_f, sub_f = typeface(SANS_B, 10), typeface(SANS_R, 9)
    for col in range(3):
        x = 8 + col * 338
        for row in range(9):
            story = ADD[col * 9 + row]
            n, region, field, title, src, level, chip = story
            yy = 592 + row * 22
            d.text((x, yy), shorten("#%d %s" % (n, title), title_f, 330),
                   font=title_f, fill=INK)
            d.text((x, yy + 11),
                   shorten("%s · %s · %s" % (src, level, chip), sub_f, 330),
                   font=sub_f, fill=MUTE)


def draw_numbers(d):
    d.rectangle((0, 792, PAGE_W, 862), fill=NAVY)
    d.text((12, 800), "THE DAY IN NUMBERS", font=typeface(SANS_B, 13),
           fill=GOLD)
    for i, (value, label) in enumerate(NUMBERS):
        x = 12 + i * 145
        d.text((x, 818), value, font=typeface(SANS_B, 16),
               fill=(255, 255, 255))
        for j, ln in enumerate(fit_lines(label, typeface(SANS_R, 9), 138)[:2]):
            d.text((x, 840 + j * 11), ln, font=typeface(SANS_R, 9),
                   fill=(180, 200, 230))


def draw_timeline(d):
    d.rectangle((0, 862, PAGE_W, 902), fill=(240, 240, 235))
    d.text((12, 874), "SATURDAY IN UTC", font=typeface(SANS_B, 12),
           fill=NAVY)
    d.line([(180, 882), (PAGE_W - 12, 882)], fill=NAVY, width=2)
    count = len(TIMELINE)
    for i, (when, what) in enumerate(TIMELINE):
        xx = 190 + i * (PAGE_W - 260) // (count - 1)
        d.ellipse((xx - 4, 878, xx + 4, 886), fill=CRIMSON)
        d.text((xx, 872), when, font=typeface(SANS_B, 9), fill=NAVY,
               anchor="mb")
        d.text((xx, 888), what, font=typeface(SANS_R, 8), fill=(60, 60, 60),
               anchor="mt")


def draw_datecheck(d, x, y, w, h):
    d.rectangle((x, y, x + w, y + h), fill=(255, 235, 235), outline=CRIMSON)
    d.text((x + 8, y + 6), "DATE CHECK", font=typeface(SANS_B, 13),
           fill=CRIMSON)
    note = ("Every story here happened or was first reported on Saturday "
            "5 December 2026. Stories from other dates were excluded — "
            "see the audit list.")
    for i, ln in enumerate(fit_lines(note, typeface(SANS_R, 10), w - 16)):
        d.text((x + 8, y + 24 + i * 13), ln, font=typeface(SANS_R, 10),
               fill=INK)
    d.text((x + 8, y + 54),
           "HOW SURE:  OFFICIAL  •  CONFIRMED  •  REPORTED  •  CLAIM",
           font=typeface(SANS_B, 10), fill=NAVY)
    regions = "  ".join("%s %d" % (r, c) for r, c in REGIONS)
    for i, ln in enumerate(fit_lines(regions, typeface(SANS_B, 10), w - 16)):
        d.text((x + 8, y + 70 + i * 12), ln, font=typeface(SANS_B, 10),
               fill=(60, 60, 60))


def draw_bottom(d):
    d.rectangle((8, 902, 480, 1008), fill=(235, 242, 245),
                outline=CARD_LINE)
    d.text((16, 906), "WHERE IT HAPPENED — 13 MAIN STORIES",
           font=typeface(SANS_B, 11), fill=NAVY)
    draw_map(d, 16, 922, 456, 80)
    draw_datecheck(d, 492, 902, 524, 106)


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_strip(d)
    draw_hero(d, MAIN[0])
    draw_grid(d)
    draw_also(d)
    draw_numbers(d)
    draw_timeline(d)
    draw_bottom(d)
    footer = ("Sources: Reuters · UFC · NBC Sports · Formula 1 · SpaceX · "
              "cricket.com.au · FIA · TNT Sports · Yahoo Sports · ABC News · "
              "Sportradar · Sky Sports · Bureau of Meteorology · Golf.com · "
              "FIS · IJF · HLTV · Chess.com · NASA JPL · NCAA.com · "
              "City of Perth · White House")
    d.text((12, 1012), shorten(footer, typeface(SANS_R, 8), 1000),
           font=typeface(SANS_R, 8), fill=MUTE)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    img.save(os.path.join(out, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    build()

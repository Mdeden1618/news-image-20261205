"""Flat vector illustrations for the 13 main stories of Saturday 5 December
2026, plus a simplified world map with pins. Written from scratch for this
entry. Every scene draws into a box (x, y, w, h)."""
import math
from PIL import ImageFont

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font_at(size, box_w):
    # Shrink text in the narrow grid-card art boxes (62px wide).
    scaled = int(size * min(1.0, box_w / 120.0))
    return ImageFont.truetype(BOLD, max(6, scaled))


def rect(d, box, colour):
    d.rectangle(box, fill=colour)


def oval(d, box, colour):
    d.ellipse(box, fill=colour)


def tri(d, pts, colour):
    d.polygon(pts, fill=colour)


def seg(d, pts, colour, width=2):
    d.line(pts, fill=colour, width=width)


def hasan(d, x, y, w, h):
    # Military courthouse at Fort Hood: flag, pediment roof, columns,
    # steps and a "1961" banner. All sizes scale with the box.
    rect(d, (x, y, x + w, y + h), (24, 42, 78))
    cx = x + w // 2
    fw = min(44, max(18, w // 3))
    rect(d, (x + 6, y + 4, x + 6 + fw, y + 16), (192, 39, 43))
    for sy in range(y + 7, y + 15, 4):
        seg(d, [(x + 6, sy), (x + 6 + fw, sy)], (255, 255, 255), 1)
    roof_w = min(w - 16, 200)
    apex_y = y + int(h * 0.24)
    base_y = y + int(h * 0.36)
    tri(d, [(cx - roof_w // 2, base_y), (cx + roof_w // 2, base_y),
            (cx, apex_y)], (150, 45, 45))
    col_top = y + int(h * 0.38)
    col_bot = y + int(h * 0.72)
    col_w = max(5, int(roof_w * 0.09))
    span = int(roof_w * 0.82)
    for k in range(4):
        ccx = cx - span // 2 + k * span // 3
        rect(d, (ccx - col_w // 2, col_top, ccx + col_w // 2, col_bot),
             (235, 228, 210))
    rect(d, (x + 6, col_bot, x + w - 6, y + int(h * 0.82)),
         (235, 228, 210))
    rect(d, (x + 6, y + int(h * 0.82), x + w - 6, y + h - 6),
         (212, 175, 55))
    d.text((cx, y + int(h * 0.88)), "1961", font=font_at(10, w),
           fill=(24, 42, 78), anchor="mm")


def ufc(d, x, y, w, h):
    # Octagon cage seen from above, two gloves meeting in the middle.
    rect(d, (x, y, x + w, y + h), (30, 30, 34))
    cx, cy = x + w // 2, y + h // 2
    r = min(w, h) // 2 - 6
    pts = []
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    tri(d, pts, (70, 70, 78))
    pts2 = []
    for k in range(8):
        a = math.radians(22.5 + 45 * k)
        pts2.append((cx + (r - 5) * math.cos(a), cy + (r - 5) * math.sin(a)))
    tri(d, pts2, (200, 200, 205))
    oval(d, (cx - 20, cy - 14, cx - 2, cy + 8), (192, 39, 43))
    oval(d, (cx + 2, cy - 8, cx + 20, cy + 14), (20, 80, 160))
    seg(d, [(cx - 11, cy - 3), (cx + 11, cy + 3)], (255, 255, 255), 2)
    d.text((cx, y + h - 14), "RIYADH", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def cfb(d, x, y, w, h):
    # American football field with yard lines, ball and a trophy.
    rect(d, (x, y, x + w, y + h), (40, 110, 50))
    for ly in range(y + 10, y + h - 8, 12):
        seg(d, [(x + 4, ly), (x + w - 4, ly)], (255, 255, 255), 1)
    oval(d, (x + w // 2 - 14, y + h // 2 - 8, x + w // 2 + 14, y + h // 2 + 8),
         (150, 90, 40))
    seg(d, [(x + w // 2 - 8, y + h // 2), (x + w // 2 + 8, y + h // 2)],
        (255, 255, 255), 1)
    for ly in range(y + h // 2 - 5, y + h // 2 + 6, 3):
        seg(d, [(x + w // 2, ly - 1), (x + w // 2, ly + 1)], (255, 255, 255), 1)
    rect(d, (x + 6, y + 6, x + 24, y + 18), (212, 175, 55))
    d.text((x + 15, y + 12), "6", font=font_at(10, w), fill=(40, 110, 50),
           anchor="mm")
    d.text((x + w - 6, y + h - 8), "TITLES", font=font_at(8, w),
           fill=(255, 255, 255), anchor="rb")


def f1(d, x, y, w, h):
    # Formula car speeding past a chequered flag under floodlights.
    rect(d, (x, y, x + w, y + h), (18, 24, 48))
    for sx in range(x + 6, x + w - 6, 10):
        rect(d, (sx, y + 6, sx + 5, y + 11),
             (255, 255, 255) if (sx // 10) % 2 == 0 else (20, 20, 20))
        rect(d, (sx + 5, y + 6, sx + 10, y + 11),
             (20, 20, 20) if (sx // 10) % 2 == 0 else (255, 255, 255))
    rect(d, (x + 10, y + h // 2 - 4, x + w - 22, y + h // 2 + 10),
         (192, 39, 43))
    tri(d, [(x + w - 22, y + h // 2 - 8), (x + w - 8, y + h // 2 - 2),
            (x + w - 22, y + h // 2 + 6)], (192, 39, 43))
    oval(d, (x + 18, y + h // 2 + 8, x + 30, y + h // 2 + 20), (20, 20, 20))
    oval(d, (x + w - 34, y + h // 2 + 8, x + w - 22, y + h // 2 + 20),
         (20, 20, 20))
    oval(d, (x + 21, y + h // 2 + 11, x + 27, y + h // 2 + 17), (200, 200, 200))
    oval(d, (x + w - 31, y + h // 2 + 11, x + w - 25, y + h // 2 + 17),
         (200, 200, 200))
    d.text((x + w // 2, y + h - 14), "ROUND 23", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


def spacex(d, x, y, w, h):
    # Falcon 9 lifting off at dusk, flame and smoke below.
    rect(d, (x, y, x + w, y + h), (12, 18, 44))
    for sy in range(y + 6, y + 22, 4):
        oval(d, (x + 8 + (sy % 12), sy, x + 12 + (sy % 12), sy + 3),
             (255, 255, 255))
    cx = x + w // 2
    tri(d, [(cx, y + 10), (cx - 7, y + 28), (cx + 7, y + 28)],
        (192, 39, 43))
    rect(d, (cx - 7, y + 28, cx + 7, y + h - 34), (235, 235, 235))
    rect(d, (cx - 7, y + 34, cx + 7, y + 40), (20, 38, 74))
    tri(d, [(cx - 12, y + h - 34), (cx - 7, y + h - 44), (cx - 7, y + h - 34)],
        (200, 200, 200))
    tri(d, [(cx + 12, y + h - 34), (cx + 7, y + h - 44), (cx + 7, y + h - 34)],
        (200, 200, 200))
    tri(d, [(cx - 5, y + h - 34), (cx, y + h - 14), (cx + 5, y + h - 34)],
        (255, 170, 30))
    oval(d, (cx - 16, y + h - 16, cx - 4, y + h - 4), (220, 220, 220))
    oval(d, (cx + 4, y + h - 16, cx + 16, y + h - 4), (200, 200, 200))
    d.text((cx, y + 6), "NROL-132", font=font_at(8, w), fill=(255, 255, 255),
           anchor="mt")


def wbbl(d, x, y, w, h):
    # Cricket bat striking a red ball over a green oval.
    rect(d, (x, y, x + w, y + h), (30, 110, 60))
    oval(d, (x + 4, y + h - 30, x + w - 4, y + h - 6), (110, 190, 110))
    oval(d, (x + 14, y + h - 24, x + w - 14, y + h - 12), (80, 160, 80))
    seg(d, [(x + 14, y + 12), (x + w // 2 - 4, y + h - 26)], (220, 180, 110), 5)
    rect(d, (x + w // 2 - 12, y + h - 34, x + w // 2 + 6, y + h - 18),
         (220, 180, 110))
    oval(d, (x + w - 26, y + 12, x + w - 10, y + 28), (192, 39, 43))
    seg(d, [(x + w - 24, y + 14), (x + w - 12, y + 26)], (255, 255, 255), 1)
    rect(d, (x + 6, y + 6, x + 30, y + 18), (255, 255, 255))
    d.text((x + 18, y + 12), "9-1", font=font_at(9, w), fill=(30, 110, 60),
           anchor="mm")


def rallycross(d, x, y, w, h):
    # Rally car kicking up dirt on a Jakarta street circuit.
    rect(d, (x, y, x + w, y + h), (150, 90, 40))
    rect(d, (x, y + h - 22, x + w, y + h), (90, 70, 50))
    rect(d, (x + 8, y + h - 40, x + w - 8, y + h - 22), (30, 120, 180))
    tri(d, [(x + w // 2 - 16, y + h - 52), (x + w // 2 + 2, y + h - 52),
            (x + w // 2 - 6, y + h - 40)], (30, 120, 180))
    oval(d, (x + 16, y + h - 28, x + 28, y + h - 16), (20, 20, 20))
    oval(d, (x + w - 28, y + h - 28, x + w - 16, y + h - 16), (20, 20, 20))
    oval(d, (x + 19, y + h - 25, x + 25, y + h - 19), (200, 200, 200))
    oval(d, (x + w - 25, y + h - 25, x + w - 19, y + h - 19), (200, 200, 200))
    oval(d, (x + w - 14, y + h - 12, x + w - 4, y + h - 2), (220, 200, 160))
    d.text((x + w // 2, y + 10), "JAKARTA", font=font_at(10, w),
           fill=(255, 255, 255), anchor="mm")


def epl(d, x, y, w, h):
    # Soccer ball in front of a stadium stand, floodlit.
    rect(d, (x, y, x + w, y + h), (20, 38, 74))
    for wx in range(x + 6, x + w - 6, 14):
        rect(d, (wx, y + 6, wx + 8, y + 16), (255, 220, 120))
    rect(d, (x, y + 22, x + w, y + h), (40, 120, 60))
    seg(d, [(x, y + h - 14), (x + w, y + h - 14)], (255, 255, 255), 2)
    cx, cy = x + w // 2, y + h // 2 + 6
    oval(d, (cx - 18, cy - 18, cx + 18, cy + 18), (255, 255, 255))
    tri(d, [(cx, cy - 8), (cx + 8, cy - 2), (cx + 5, cy + 8), (cx - 5, cy + 8),
            (cx - 8, cy - 2)], (20, 20, 20))
    for a in (90, 210, 330):
        ax = cx + 15 * math.cos(math.radians(a))
        ay = cy + 15 * math.sin(math.radians(a))
        oval(d, (ax - 3, ay - 3, ax + 3, ay + 3), (20, 20, 20))
    d.text((x + w // 2, y + h - 6), "CHE v LIV", font=font_at(8, w),
           fill=(255, 255, 255), anchor="mb")


def nba(d, x, y, w, h):
    # Basketball hoop and ball over a hardwood court.
    rect(d, (x, y, x + w, y + h), (205, 130, 60))
    rect(d, (x + 6, y + 6, x + w - 6, y + 24), (20, 20, 30))
    d.text((x + w // 2, y + 15), "PHI v ATL", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")
    rect(d, (x + w - 22, y + 28, x + w - 8, y + 44), (255, 255, 255))
    oval(d, (x + w - 24, y + 44, x + w - 6, y + 52), (220, 60, 20))
    seg(d, [(x + w - 21, y + 52), (x + w - 18, y + h - 22)], (255, 255, 255), 1)
    seg(d, [(x + w - 9, y + 52), (x + w - 12, y + h - 22)], (255, 255, 255), 1)
    seg(d, [(x + w - 22, y + 58), (x + w - 8, y + 58)], (255, 255, 255), 1)
    oval(d, (x + 12, y + h - 32, x + 34, y + h - 10), (255, 140, 30))
    seg(d, [(x + 12, y + h - 21), (x + 34, y + h - 21)], (120, 40, 0), 1)
    seg(d, [(x + 23, y + h - 32), (x + 23, y + h - 10)], (120, 40, 0), 1)
    seg(d, [(x + 16, y + h - 29), (x + 30, y + h - 13)], (120, 40, 0), 1)


def virgin(d, x, y, w, h):
    # Airliner on the tarmac with a red tail and a "bans begin" sign.
    rect(d, (x, y, x + w, y + h), (170, 210, 235))
    oval(d, (x + 8, y + 8, x + 26, y + 26), (255, 220, 60))
    rect(d, (x + 10, y + h // 2 - 6, x + w - 26, y + h // 2 + 8),
         (255, 255, 255))
    tri(d, [(x + w - 26, y + h // 2 - 6), (x + w - 8, y + h // 2 + 2),
            (x + w - 26, y + h // 2 + 8)], (255, 255, 255))
    tri(d, [(x + w - 34, y + h // 2 - 20), (x + w - 18, y + h // 2 - 20),
            (x + w - 18, y + h // 2 - 4)], (192, 39, 43))
    for wx in range(x + 16, x + w - 30, 12):
        rect(d, (wx, y + h // 2 - 3, wx + 6, y + h // 2 + 3), (20, 80, 160))
    oval(d, (x + 18, y + h // 2 + 10, x + 28, y + h // 2 + 20), (20, 20, 20))
    oval(d, (x + w - 36, y + h // 2 + 10, x + w - 26, y + h // 2 + 20),
         (20, 20, 20))
    rect(d, (x, y + h - 10, x + w, y + h - 6), (90, 90, 90))
    rect(d, (x + 6, y + h - 34, x + 44, y + h - 22), (192, 39, 43))
    d.text((x + 25, y + h - 28), "BANS", font=font_at(8, w),
           fill=(255, 255, 255), anchor="mm")


def nhl(d, x, y, w, h):
    # Ice rink, goal net and a sliding puck.
    rect(d, (x, y, x + w, y + h), (190, 225, 240))
    seg(d, [(x + w // 2, y + 6), (x + w // 2, y + h - 6)], (220, 60, 60), 2)
    oval(d, (x + w // 2 - 12, y + h // 2 - 12, x + w // 2 + 12,
             y + h // 2 + 12), (220, 60, 60))
    rect(d, (x + 8, y + 8, x + 30, y + 26), (255, 255, 255))
    for gy in range(y + 10, y + 24, 4):
        seg(d, [(x + 10, gy), (x + 28, gy)], (180, 180, 180), 1)
    seg(d, [(x + 10, y + 8), (x + 10, y + 26)], (192, 39, 43), 2)
    oval(d, (x + w - 26, y + h - 26, x + w - 10, y + h - 12), (20, 20, 20))
    seg(d, [(x + w - 34, y + h - 30), (x + w - 18, y + h - 18)],
         (140, 100, 50), 3)
    d.text((x + w // 2, y + h - 11), "4 + 12 GAMES", font=font_at(8, w),
           fill=(20, 38, 74), anchor="mb")


def euro(d, x, y, w, h):
    # Four league flags over a night match: ball, goal and floodlights.
    rect(d, (x, y, x + w, y + h), (16, 28, 56))
    flags = [(192, 39, 43), (255, 215, 0), (20, 110, 60), (20, 80, 160)]
    for i, c in enumerate(flags):
        fx = x + 8 + i * (w - 16) // 4
        rect(d, (fx, y + 6, fx + (w - 16) // 4 - 4, y + 16), c)
    rect(d, (x + 8, y + h - 30, x + w - 8, y + h - 8), (255, 255, 255))
    seg(d, [(x + 12, y + h - 26), (x + 12, y + h - 12)], (20, 20, 20), 2)
    seg(d, [(x + w - 12, y + h - 26), (x + w - 12, y + h - 12)], (20, 20, 20), 2)
    seg(d, [(x + 12, y + h - 26), (x + w - 12, y + h - 26)], (20, 20, 20), 2)
    cx, cy = x + w // 2, y + h // 2
    oval(d, (cx - 14, cy - 14, cx + 14, cy + 14), (255, 255, 255))
    tri(d, [(cx, cy - 6), (cx + 6, cy - 1), (cx + 4, cy + 6), (cx - 4, cy + 6),
            (cx - 6, cy - 1)], (20, 20, 20))
    d.text((x + w // 2, y + 22), "16 GAMES", font=font_at(9, w),
           fill=(255, 255, 255), anchor="mm")


def heat(d, x, y, w, h):
    # Blazing sun and a thermometer climbing past 44 degrees.
    rect(d, (x, y, x + w, y + h), (255, 190, 110))
    cx, cy = x + w // 2, y + 24
    oval(d, (cx - 15, cy - 15, cx + 15, cy + 15), (255, 110, 20))
    for a in range(0, 360, 45):
        seg(d, [(cx + 17 * math.cos(math.radians(a)),
                 cy + 17 * math.sin(math.radians(a))),
                (cx + 25 * math.cos(math.radians(a)),
                 cy + 25 * math.sin(math.radians(a)))], (255, 110, 20), 2)
    rect(d, (x + w - 24, y + h - 46, x + w - 14, y + h - 8), (255, 255, 255))
    rect(d, (x + w - 21, y + h - 42, x + w - 17, y + h - 14), (220, 40, 40))
    oval(d, (x + w - 25, y + h - 14, x + w - 13, y + h - 2), (220, 40, 40))
    rect(d, (x + 8, y + h - 24, x + w - 30, y + h - 8), (200, 130, 50))
    d.text((x + 10, y + h - 16), "44°C", font=font_at(11, w),
           fill=(255, 255, 255), anchor="lm")


SCENES = {"hasan": hasan, "ufc": ufc, "cfb": cfb, "f1": f1, "spacex": spacex,
          "wbbl": wbbl, "rallycross": rallycross, "epl": epl, "nba": nba,
          "virgin": virgin, "nhl": nhl, "euro": euro, "heat": heat}


def draw_scene(d, key, x, y, w, h):
    SCENES[key](d, x, y, w, h)


# Simplified world continents (lon, lat), equirectangular. Coarse outlines
# drawn from scratch for this entry.
LAND = [
[(-168, 66), (-150, 71), (-130, 71), (-115, 70), (-100, 69), (-90, 69),
 (-82, 66), (-78, 62), (-70, 58), (-60, 52), (-55, 47), (-65, 44),
 (-70, 42), (-76, 35), (-81, 26), (-84, 30), (-90, 21), (-97, 16),
 (-104, 18), (-105, 23), (-112, 29), (-117, 33), (-122, 38), (-124, 48),
 (-130, 54), (-140, 60), (-152, 58), (-162, 58), (-168, 66)],
[(-78, 9), (-72, 11), (-64, 10), (-58, 6), (-52, 4), (-50, -2), (-44, -3),
 (-35, -8), (-39, -15), (-41, -23), (-48, -27), (-55, -34), (-62, -41),
 (-66, -47), (-70, -53), (-74, -44), (-73, -32), (-71, -20), (-77, -12),
 (-81, -6), (-80, 2), (-78, 9)],
[(-10, 37), (-9, 43), (-2, 48), (-1, 51), (3, 53), (8, 57), (10, 59),
 (18, 56), (21, 55), (24, 59), (28, 62), (30, 64), (25, 66), (20, 70),
 (14, 68), (10, 64), (5, 60), (-4, 58), (-8, 53), (-10, 50), (-10, 43),
 (-10, 37)],
[(-17, 15), (-16, 21), (-15, 27), (-10, 31), (-6, 35), (-1, 36), (3, 37),
 (10, 37), (11, 34), (20, 32), (30, 31), (32, 31), (35, 28), (39, 21),
 (43, 12), (48, 11), (51, 12), (48, 7), (44, 2), (41, -2), (40, -10),
 (36, -18), (33, -26), (28, -33), (20, -35), (16, -28), (13, -19),
 (12, -10), (9, -1), (9, 4), (-7, 4), (-13, 8), (-17, 12)],
[(28, 42), (30, 46), (32, 50), (35, 54), (38, 58), (36, 62), (32, 65),
 (38, 68), (45, 68), (55, 69), (65, 69), (68, 73), (75, 73), (85, 74),
 (95, 76), (105, 77), (113, 74), (120, 73), (128, 71), (135, 72),
 (142, 72), (150, 70), (158, 69), (162, 66), (160, 60), (156, 52),
 (142, 51), (141, 44), (136, 35), (130, 33), (127, 35), (122, 39),
 (120, 32), (114, 22), (109, 18), (106, 10), (103, 7), (100, 8), (98, 12),
 (94, 17), (91, 22), (88, 22), (85, 19), (80, 14), (77, 8), (76, 10),
 (74, 15), (72, 20), (68, 23), (62, 25), (57, 26), (52, 28), (48, 30),
 (44, 29), (42, 31), (38, 33), (36, 36), (33, 36), (30, 36), (28, 41),
 (28, 45), (30, 50), (28, 55), (30, 60), (28, 62)],
[(113, -22), (114, -31), (116, -35), (120, -34), (124, -33), (129, -32),
 (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37),
 (153, -31), (153, -27), (150, -22), (146, -19), (143, -15), (142, -11),
 (137, -12), (135, -15), (132, -12), (130, -13), (126, -14), (122, -17),
 (118, -20), (113, -22)],
[(166, -35), (168, -37), (171, -40), (175, -38), (178, -38), (176, -41),
 (172, -42), (168, -46), (166, -43), (166, -39), (166, -35)]]

# (story no, lon, lat, dx, dy) — offsets keep close pins apart.
PINS = [(1, -97.8, 31.1, -13, -8), (2, 46.7, 24.7, -11, 0),
        (3, -84.4, 33.7, 0, -13), (4, 54.4, 24.5, 11, 0),
        (5, -120.6, 34.7, 0, 0), (6, 151.2, -33.8, -13, -7),
        (7, 106.8, -6.1, 0, 0), (8, -0.1, 51.5, 0, 0),
        (9, -96.8, 32.8, 13, 9), (10, 151.2, -33.8, 13, 10),
        (11, -87.6, 41.9, 0, 0), (12, 2.2, 41.4, 0, 0),
        (13, 140.2, -28.1, 0, 0)]


def draw_map(d, x, y, w, h):
    def proj(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (90 - lat) / 150 * h)
    for poly in LAND:
        d.polygon([proj(lon, lat) for lon, lat in poly],
                  fill=(198, 214, 178), outline=(150, 170, 140))
    for n, lon, lat, dx, dy in PINS:
        px, py = proj(lon, lat)
        px += dx
        py += dy
        d.ellipse((px - 7, py - 7, px + 7, py + 7), fill=(192, 39, 43),
                  outline=(255, 255, 255))
        d.text((px, py), str(n), font=font_at(8, w), fill=(255, 255, 255),
               anchor="mm")

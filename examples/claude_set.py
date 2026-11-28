"""The original 30-icon set (Claude Code presence). Read the scene closest to yours first.

    python ../scripts/pixelicons.py render claude_set.py --out out
"""
from pixelicons import *

@activity("thinking", "#b794f6")
def thinking_scene(c, t, a):
    shadow(c)
    bob = 1 if wave(t) > 0.4 else 0
    mascot(c, 17, 32 - bob, blink(t), (1, -2), arms=(0, -3))
    c.disc(43, 28, 1.5, a)
    c.disc(46, 23, 2.2, a)
    c.box(21, 9, 30, 12, WHITE, a)
    for index in range(3):
        on = (t // 3) % 4 > index
        lift = 1 if on and (t // 3) % 4 == index + 1 else 0
        c.rect(27 + index * 8, 14 - lift, 3, 3, a if on else mix(WHITE, a, 0.25))

@activity("writing", "#f2c14e")
def writing_scene(c, t, a):
    shadow(c)
    bob = t % 4 // 2
    mascot(c, 17, 32 - bob, blink(t), (1, 0))
    c.box(13, 8, 38, 18, WHITE, a)
    c.poly([(24, 25), (28, 25), (25, 29)], WHITE)
    total = t * 6
    for row, length in enumerate((30, 26, 31)):
        shown = max(0, min(length, total - row * 30))
        x = 17
        for word in (7, 4, 9, 5, 6):
            width = min(word, shown - (x - 17))
            if width <= 0:
                break
            c.rect(x, 12 + row * 4, width, 2, mix(INK, a, 0.3))
            x += word + 2
    # pencil
    px = 46 + (t % 2)
    c.line((px, 44), (px + 7, 34), rgb("#ffd54a"), 3)
    c.line((px + 6, 35), (px + 8, 32), rgb("#ff8fa3"), 3)
    c.px(px - 1, 45, INK)

@activity("coding", "#4fd1c5")
def coding_scene(c, t, a):
    shadow(c, w=34)
    tap = t % 4 < 2
    mascot(c, 20, 25, blink(t), (0, 1), arms=(3 if tap else 5, 5 if tap else 3))
    # laptop seen from behind
    c.box(17, 36, 30, 15, rgb("#3a3550"))
    c.rect(18, 37, 28, 1, mix(rgb("#3a3550"), WHITE, 0.25))
    c.disc(31.5, 43, 2.5, a if t % 8 < 6 else mix(a, WHITE, 0.5))
    c.box(12, 50, 40, 4, METAL)
    for index, (name, x) in enumerate((("lt", 12), ("slash", 47), ("brace", 27), ("gt", 51), ("brace", 8))):
        step = (t + index * 3.2) % FRAMES / FRAMES
        y = 28 - step * 20
        if name == "brace" and x == 27:
            continue
        c.glyph(name, x, y, mix(a, DISC, step * 0.65))
    c.glyph("lt", 25, 12 + (1 if tap else 0), a, 1, INK)
    c.glyph("slash", 31, 12, WHITE, 1, INK)
    c.glyph("gt", 37, 12 + (0 if tap else 1), a, 1, INK)

@activity("reading", "#8ecae6")
def reading_scene(c, t, a):
    shadow(c, w=34)
    look = (int(round(wave(t, 2) * 2)), 2)
    mascot(c, 20, 22, blink(t), look, arms=(8, 8))
    cover = mix(a, INK, 0.45)
    c.poly([(12, 37), (31, 40), (31, 53), (12, 50)], cover, INK)
    c.poly([(33, 40), (52, 37), (52, 50), (33, 53)], cover, INK)
    c.poly([(14, 36), (31, 39), (31, 50), (14, 47)], WHITE)
    c.poly([(33, 39), (50, 36), (50, 47), (33, 50)], WHITE)
    for row in range(3):
        c.line((17, 40 + row * 3), (28, 42 + row * 3), GREY)
        c.line((36, 42 + row * 3), (47, 40 + row * 3), GREY)
    c.line((32, 39), (32, 53), INK)
    if t >= 8:
        s = (t - 8) / 7
        tip = 50 - s * 36
        lift = math.sin(s * math.pi) * 9
        c.poly([(32, 39), (tip, 36 - lift), (tip, 47 - lift), (32, 50)], mix(WHITE, a, 0.18), GREY)

@activity("searching", "#ffb066")
def searching_scene(c, t, a):
    shadow(c)
    angle = t / FRAMES * TAU
    gx = 34 + math.cos(angle) * 10
    gy = 31 + math.sin(angle) * 6
    mascot(c, 20, 29, blink(t), (int(round(math.cos(angle) * 2)), int(round(math.sin(angle)))))
    c.line((gx + 6, gy + 6), (gx + 13, gy + 13), INK, 5)
    c.line((gx + 6, gy + 6), (gx + 12, gy + 12), a, 3)
    # the lens magnifies whatever is behind it
    c.magnify(gx, gy, 7)
    c.ring(round(gx), round(gy), 8, INK, 3)
    c.ring(round(gx), round(gy), 8, a, 1.4)
    c.rect(gx - 4, gy - 5, 3, 1, WHITE)
    c.px(gx - 5, gy - 4, WHITE)

@activity("terminal", "#52d98a")
def terminal_scene(c, t, a):
    shadow(c)
    tap = t % 4 < 2
    mascot(c, 20, 33, blink(t), (0, -1), arms=(-2 if tap else 1, 1 if tap else -2))
    c.box(11, 8, 42, 22, rgb("#0e1512"), mix(a, INK, 0.15))
    c.rect(12, 9, 40, 3, DARK)
    for index, dot in enumerate(("#ff6b6b", "#ffd54a", "#52d98a")):
        c.rect(14 + index * 3, 10, 2, 1, rgb(dot))
    widths = [22, 14, 27, 9, 19, 25, 12, 17]
    scroll = t // 2
    for row in range(4):
        width = widths[(row + scroll) % len(widths)]
        color = a if (row + scroll) % 3 == 0 else mix(a, DISC, 0.45)
        if row == 3:
            c.glyph("gt", 14, 23, a)
            typed = (t % 8) * 3
            c.rect(19, 25, typed, 1, WHITE)
            c.rect(20 + typed, 23, 2, 4, WHITE if t % 4 < 2 else a)
        else:
            c.rect(14, 14 + row * 3, width, 1, color)

@activity("web", "#5aa9ff")
def web_scene(c, t, a):
    shadow(c)
    mascot(c, 20, 33, blink(t), (0, -1), arms=(-4, -4))
    cx, cy, r = 32, 19, 12
    c.disc(cx, cy, r + 1, INK)
    c.disc(cx, cy, r, rgb("#2f74d0"))
    land = [(0, -6, 5, 4), (3, -2, 4, 3), (10, 2, 6, 4), (12, 6, 3, 3), (19, -5, 7, 3), (22, 1, 3, 5), (28, 3, 4, 2)]
    shift = t / FRAMES * 32
    for lx, ly, lw, lh in land:
        for dy in range(lh):
            for dx in range(lw):
                x = (lx + dx + shift) % 32 - 16
                y = ly + dy
                if math.hypot(x, y) <= r - 0.5 and not ((dx in (0, lw - 1)) and (dy in (0, lh - 1))):
                    c.px(cx + x, cy + y, rgb("#52c98a"))
    for dy in (-5, 5):
        half = int(math.sqrt(r * r - dy * dy))
        for x in range(cx - half, cx + half + 1, 2):
            c.px(x, cy + dy, mix(a, WHITE, 0.4))
    c.ring(cx, cy, r - 3.5, mix(a, WHITE, 0.5), 0.7) if t % 8 == 0 else None
    c.rect(cx - 7, cy - 8, 4, 2, mix(a, WHITE, 0.7))
    angle = t / FRAMES * TAU
    sx, sy = cx + math.cos(angle) * 19, cy + math.sin(angle) * 6
    if math.sin(angle) >= -0.2 or abs(sx - cx) > r + 1:
        c.rect(sx - 1, sy - 1, 3, 3, WHITE)
        c.rect(sx - 4, sy, 2, 1, a)
        c.rect(sx + 3, sy, 2, 1, a)

@activity("agents", "#ff7ab6")
def agents_scene(c, t, a):
    colors = [a, rgb("#5aa9ff"), rgb("#52d98a"), rgb("#ffd54a")]
    angle = t / FRAMES * TAU / 4
    helpers = []
    for index in range(4):
        theta = angle + index * TAU / 4
        helpers.append((32 + math.cos(theta) * 20 - 5, 31 + math.sin(theta) * 17 - 4, colors[index], index))
    for x, y, color, index in helpers:
        if y < 28:
            mini(c, round(x), round(y), color, (t + index * 3) % 16 == 0)
    shadow(c, y=45, w=22)
    mascot(c, 20, 23 + (1 if wave(t, 2) > 0 else 0), blink(t), (int(round(wave(t) * 2)), 0))
    for x, y, color, index in helpers:
        if y >= 28:
            mini(c, round(x), round(y), color, (t + index * 3) % 16 == 0)

@activity("planning", "#bfe05a")
def planning_scene(c, t, a):
    shadow(c, w=34)
    mascot(c, 12, 30, blink(t), (2, 0), arms=(0, 2))
    c.box(35, 14, 20, 32, rgb("#8b6a45"))
    c.rect(37, 18, 16, 26, WHITE)
    c.box(41, 12, 8, 5, METAL)
    step = (t // 3) % 6
    for row in range(4):
        y = 20 + row * 6
        c.box(38, y, 5, 5, WHITE, GREY)
        c.rect(45, y + 2, 7 - row % 2 * 2, 1, GREY)
        if step > row:
            c.line((39, y + 2), (40, y + 3), mix(a, INK, 0.4), 1)
            c.line((40, y + 3), (43, y), mix(a, INK, 0.4), 1)
    c.glyph("check", 17, 14 - (1 if t % 6 < 3 else 0), a, 2 if step >= 4 else 1, INK)

@activity("compacting", "#9aa2ff")
def compacting_scene(c, t, a):
    press = [0, 1, 2, 4, 6, 7, 7, 7, 7, 6, 4, 2, 1, 0, 0, 0][t]
    shadow(c, y=50, w=30)
    mascot(c, 20, 25, "closed" if press > 4 else "open", squash=press)
    top = 13 + press * 2
    c.box(14, top - 6, 36, 6, METAL)
    c.rect(29, 5, 6, max(0, top - 11), GREY)
    c.box(14, 50, 36, 5, METAL)
    for x in (9, 51):
        y = 26 + press
        c.poly([(x, y), (x + 4, y), (x + 2, y + 4)], a)
        c.poly([(x, y + 16), (x + 4, y + 16), (x + 2, y + 12)], a)

@activity("roblox", "#ff6b6b")
def roblox_scene(c, t, a):
    shadow(c, cx=32, w=38)
    mascot(c, 13, 31, blink(t), (2, 0), arms=(0, -4 if t % 8 < 4 else 1))
    # hard hat
    c.box(16, 24, 18, 7, rgb("#ffd54a"))
    c.rect(13, 30, 24, 2, rgb("#e0aa2a"))
    c.rect(23, 23, 4, 6, rgb("#ffe48a"))
    block(c, 41, 43, a)
    if t >= 4:
        block(c, 41, 34 if t >= 7 else 22 + (t - 4) * 4, rgb("#5aa9ff"))
    else:
        block(c, 41, 6 + t * 2, rgb("#5aa9ff"))
    if t >= 9:
        block(c, 41, 25 if t >= 12 else 8 + (t - 9) * 6, rgb("#52d98a"))
    if t in (7, 8, 12, 13):
        y = 43 if t < 9 else 34
        for dx in (-3, -2, 13, 14):
            c.px(41 + dx, y - (1 if dx in (-3, 14) else 0), WHITE)

@activity("blender", "#ff9a3d")
def blender_scene(c, t, a):
    shadow(c, w=34)
    mascot(c, 11, 32, blink(t), (2, -1), arms=(0, -5))
    angle = t / FRAMES * TAU / 4
    points = []
    for x, y, z in [(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]:
        rx = x * math.cos(angle) - z * math.sin(angle)
        rz = x * math.sin(angle) + z * math.cos(angle)
        tilt = 0.5
        ry = y * math.cos(tilt) - rz * math.sin(tilt)
        points.append((43 + rx * 9, 21 + ry * 9))
    edges = [(i, i ^ bit) for i in range(8) for bit in (1, 2, 4) if i < i ^ bit]
    for i, j in edges:
        c.line(points[i], points[j], a, 1)
    for x, y in points:
        c.rect(x - 1, y - 1, 3, 3, WHITE)
    c.line((8, 55), (56, 55), mix(a, DISC, 0.5))

@activity("unity", "#d5dde6")
def unity_scene(c, t, a):
    shadow(c, w=34)
    mascot(c, 11, 32, blink(t), (2, -1), arms=(0, -5))
    ox, oy = 43, 24
    angle = t / FRAMES * TAU / 4 + 0.35
    axes = []
    for index, color in enumerate(("#ff6b6b", "#5aa9ff")):
        theta = angle + index * TAU / 4
        axes.append((ox + math.cos(theta) * 13, oy + math.sin(theta) * 6, rgb(color)))
    axes.append((ox, oy - 14, rgb("#52d98a")))
    for x, y, color in axes:
        c.line((ox, oy), (x, y), INK, 4)
        c.line((ox, oy), (x, y), color, 2)
        c.box(x - 3, y - 3, 6, 6, color)
    c.box(ox - 4, oy - 4, 9, 9, a)

@activity("computer", "#5fd4ee")
def computer_scene(c, t, a):
    shadow(c, w=34)
    mascot(c, 11, 32, blink(t), (2, -1), arms=(0, -3))
    c.box(28, 9, 28, 22, WHITE, a)
    c.rect(29, 10, 26, 4, a)
    c.rect(32, 17, 14, 2, GREY)
    click = 8 <= t < 11
    c.box(33, 22, 13, 6, mix(a, INK, 0.3) if click else a)
    path = min(1.0, t / 8) if t < 12 else max(0.0, 1 - (t - 12) / 4)
    x = 52 - path * 13
    y = 38 - path * 13
    c.poly([(x, y), (x, y + 11), (x + 3, y + 8), (x + 5, y + 12), (x + 7, y + 11), (x + 5, y + 7), (x + 8, y + 7)], WHITE, INK)
    if click:
        for dx, dy in ((-3, 0), (0, -3), (-2, -2), (3, -2)):
            c.px(x + dx * 1.3, y + dy * 1.3, rgb("#ffd54a"))

@activity("tool", "#cf9bff")
def tool_scene(c, t, a):
    shadow(c)
    mascot(c, 16, 32, blink(t), (1, -1), arms=(0, -3 if t % 4 < 2 else 1))
    turn = t / FRAMES * TAU / 6
    gear(c, 27, 18, 8, 6, turn, a)
    gear(c, 43, 27, 6, 6, -turn + 0.5, METAL)

@activity("waiting", "#ffd54a")
def waiting_scene(c, t, a):
    shadow(c)
    wag = [0, -3, -6, -3][t % 4]
    mascot(c, 18, 31, blink(t, (13,)), (0, -1), arms=(0, wag - 2))
    lift = int(round(wave(t, 2) * 2))
    c.glyph("?", 27, 9 + lift, a, 2, INK)
    if t % 8 < 4:
        for dx, dy in ((-7, 6), (15, 6), (-5, -1), (13, -1)):
            c.rect(27 + dx, 9 + dy, 2, 2, mix(a, WHITE, 0.4))

@activity("done", "#5fe095")
def done_scene(c, t, a):
    shadow(c)
    jump = [0, 1, 3, 4, 4, 3, 1, 0][t % 8]
    mascot(c, 20, 30 - jump, "happy", arms=(-jump, -jump))
    c.disc(32, 15, 8, INK)
    c.disc(32, 15, 7, a)
    c.glyph("check", 29, 12, WHITE)
    colors = [rgb("#ff7ab6"), rgb("#ffd54a"), rgb("#5aa9ff"), a]
    for index, x in enumerate((11, 17, 45, 51, 22, 42, 14, 49)):
        y = 12 + (t * 2.5 + index * 11) % 38
        c.rect(x + (1 if (t + index) % 4 < 2 else 0), y, 2, 1 + index % 2, colors[index % 4])

@activity("idle", "#8591b3")
def idle_scene(c, t, a):
    shadow(c)
    bob = 1 if wave(t) < -0.3 else 0
    look = (-2 if 3 <= t < 7 else 2 if 9 <= t < 13 else 0, 0)
    mascot(c, 20, 29 - bob, blink(t, (7, 8)), look)
    c.box(23, 13, 18, 11, DARK, mix(a, INK, 0.2))
    c.glyph("gt", 26, 16, a)
    if t % 8 < 4:
        c.rect(31, 20, 6, 1, WHITE)

@activity("sleeping", "#6a6fc4")
def sleeping_scene(c, t, a):
    shadow(c)
    breath = 1 if wave(t) > 0 else 0
    mascot(c, 18, 31, "closed", squash=breath * 2)
    c.disc(17, 17, 6, rgb("#f1e8b8"))
    c.disc(20, 15, 5, DISC)
    for index in range(2):
        step = (t + index * FRAMES / 2) % FRAMES / FRAMES
        x = 39 + step * 8
        y = 29 - step * 20
        c.glyph("z", x, y, mix(a, WHITE, 0.4 + step * 0.5), 2 if step >= 0.5 else 1)

@badge("rank_spark", "#93a4bd")
def rank_spark(c, t, _color):
    sparkle(c, 16, 16, 4 + (1 if wave(t) > 0 else 0), WHITE)

@badge("rank_tinkerer", "#c9824f")
def rank_tinkerer(c, t, color):
    gear(c, 15.5, 15.5, 6, 6, t / FRAMES * TAU / 6, mix(color, WHITE, 0.25))

@badge("rank_builder", "#c4ccd8")
def rank_builder(c, t, color):
    lift = 1 if wave(t) > 0.3 else 0
    top = [(16, 8 - lift), (23, 12 - lift), (16, 16 - lift), (9, 12 - lift)]
    c.poly(top, WHITE, INK)
    c.poly([(9, 12 - lift), (16, 16 - lift), (16, 24 - lift), (9, 20 - lift)], color, INK)
    c.poly([(16, 16 - lift), (23, 12 - lift), (23, 20 - lift), (16, 24 - lift)], mix(color, INK, 0.35), INK)

@badge("rank_architect", "#f2c14e")
def rank_architect(c, t, color):
    c.poly([(16, 7), (24, 22), (8, 22)], color, INK)
    c.poly([(16, 7), (24, 22), (16, 18)], mix(color, INK, 0.3))
    c.poly([(16, 7), (8, 22), (16, 18)], mix(color, WHITE, 0.35))
    if t % 8 < 4:
        sparkle(c, 21, 10, 2, WHITE)

@badge("rank_wizard", "#8f6bff")
def rank_wizard(c, t, color):
    c.poly([(17, 6), (22, 20), (10, 20)], mix(color, WHITE, 0.12), INK)
    c.box(7, 19, 18, 4, mix(color, WHITE, 0.4))
    c.rect(12, 17, 9, 2, rgb("#ffd54a"))
    sparkle(c, 16, 13, 1 + (1 if wave(t, 2) > 0 else 0), rgb("#ffe48a"))
    sparkle(c, 9, 11, 1 if t % 8 < 4 else 0, WHITE)
    sparkle(c, 23, 14, 0 if t % 8 < 4 else 1, WHITE)

@badge("rank_ascended", "#b48cff", ring_colors=RAINBOW, spin=2)
def rank_ascended(c, t, _color):
    # eight-point star with a pulsing core
    pulse = 1 if wave(t, 2) > 0 else 0
    sparkle(c, 16, 16, 7 + pulse, WHITE)
    for step in range(1, 5 + pulse):
        for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
            c.px(16 + dx * step, 16 + dy * step, RAINBOW[(t + step) % 12])
    c.disc(16, 16, 3, WHITE)
    c.disc(16, 16, 1.4, RAINBOW[(t * 12 // FRAMES) % 12])

def letter_badge(name, letter, color):
    @badge(name, color)
    def paint(c, t, _color):
        c.glyph(letter, 12, 12, WHITE, 1, INK)
        if t % 8 < 4:
            sparkle(c, 23, 9, 1, WHITE)

for _args in (
    ("model_fable", "F", "#c07cff"),
    ("model_opus", "O", "#e8805c"),
    ("model_sonnet", "S", "#4f9cf5"),
    ("model_haiku", "H", "#46c987"),
    ("model_other", "Q", "#8d89a3"),
):
    letter_badge(*_args)

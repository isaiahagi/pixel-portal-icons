"""Engine for "portal buddy" animated pixel icons. Requires Pillow.

    python pixelicons.py render my_icons.py [more.py ...] --out icons [--only a,b]

A scenes file does `from pixelicons import *` and registers drawings with @activity / @badge.
Output: <out>/<name>.gif, <out>/png/<name>.png (first frame), <out>/preview.png
"""
import argparse
import colorsys
import math
import runpy
import sys
from pathlib import Path

from PIL import Image, ImageDraw

FRAMES = 16
FRAME_MS = 100
SCALE = 8
TAU = math.tau
ACTIVITY_SIZE = 64
BADGE_SIZE = 32


def rgb(value):
    """'#rrggbb' to an opaque RGBA tuple (tuples pass through)."""
    if isinstance(value, tuple):
        return value
    value = value.lstrip("#")
    return tuple(int(value[i : i + 2], 16) for i in (0, 2, 4)) + (255,)


def mix(a, b, t):
    """Blend two colours. Use this instead of transparency."""
    return tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


CLEAR = (0, 0, 0, 0)
DISC = rgb("#17141f")
DISC_LOW = rgb("#1f1a2b")
STAR = rgb("#5d5678")
STAR_HOT = rgb("#d9d3f5")
BODY = rgb("#d97757")
SHADE = rgb("#aa5439")
LIGHT = rgb("#ee9c7c")
INK = rgb("#1d1110")
WHITE = rgb("#f4f1fa")
GREY = rgb("#8d89a3")
DARK = rgb("#2c2839")
METAL = rgb("#b9b5cc")
RED = rgb("#ff6b6b")
YELLOW = rgb("#ffd54a")
GREEN = rgb("#52d98a")
BLUE = rgb("#5aa9ff")
PINK = rgb("#ff7ab6")
RAINBOW = [tuple(round(v * 255) for v in colorsys.hsv_to_rgb(i / 12, 0.6, 1.0)) + (255,) for i in range(12)]

GLYPHS = {
    "z": ["###", "..#", ".#.", "#..", "###"],
    "?": [".###.", "#...#", "....#", "...#.", "..#..", ".....", "..#.."],
    "!": ["##", "##", "##", "##", "##", "..", "##"],
    "check": ["......#", ".....##", "#...##.", "##.##..", ".###...", "..#...."],
    "heart": [".##.##.", "#######", "#######", ".#####.", "..###..", "...#..."],
    "note": ["..####", "..#..#", "..#..#", "..#..#", "###.##", "###.##"],
    "lt": ["..#", ".#.", "#..", ".#.", "..#"],
    "gt": ["#..", ".#.", "..#", ".#.", "#.."],
    "brace": [".##", ".#.", "#..", ".#.", ".##"],
    "slash": ["..#", "..#", ".#.", "#..", "#.."],
    "F": ["#######", "##.....", "##.....", "#####..", "##.....", "##.....", "##....."],
    "O": [".#####.", "##...##", "##...##", "##...##", "##...##", "##...##", ".#####."],
    "S": [".######", "##.....", "##.....", ".#####.", ".....##", ".....##", "######."],
    "H": ["##...##", "##...##", "##...##", "#######", "##...##", "##...##", "##...##"],
    "Q": [".#####.", "##...##", ".....##", "...###.", "...##..", ".......", "...##.."],
}


class Canvas:
    """A small RGBA grid with crisp, un-antialiased drawing."""

    def __init__(self, size=ACTIVITY_SIZE):
        self.size = size
        self.image = Image.new("RGBA", (size, size), CLEAR)
        self.draw = ImageDraw.Draw(self.image)

    def px(self, x, y, color):
        x, y = int(round(x)), int(round(y))
        if 0 <= x < self.size and 0 <= y < self.size:
            self.image.putpixel((x, y), color)

    def rect(self, x, y, w, h, color):
        if w >= 1 and h >= 1:
            x, y = int(round(x)), int(round(y))
            self.draw.rectangle([x, y, x + int(w) - 1, y + int(h) - 1], fill=color)

    def box(self, x, y, w, h, fill, edge=INK):
        """A filled panel with a one pixel outline and clipped corners."""
        self.rect(x + 1, y, w - 2, h, edge)
        self.rect(x, y + 1, w, h - 2, edge)
        self.rect(x + 1, y + 1, w - 2, h - 2, fill)

    def line(self, a, b, color, width=1):
        self.draw.line([tuple(map(round, a)), tuple(map(round, b))], fill=color, width=width)

    def poly(self, points, color, outline=None):
        self.draw.polygon([tuple(map(round, p)) for p in points], fill=color, outline=outline)

    def disc(self, cx, cy, r, color):
        for y in range(int(cy - r) - 1, int(cy + r) + 2):
            for x in range(int(cx - r) - 1, int(cx + r) + 2):
                if math.hypot(x - cx, y - cy) <= r:
                    self.px(x, y, color)

    def ring(self, cx, cy, r, color, width=1.0):
        for y in range(int(cy - r - width) - 1, int(cy + r + width) + 2):
            for x in range(int(cx - r - width) - 1, int(cx + r + width) + 2):
                if r - width / 2 <= math.hypot(x - cx, y - cy) < r + width / 2:
                    self.px(x, y, color)

    def bitmap(self, rows, x, y, color, scale=1, shadow=None):
        """Draw art given as strings, '#' = filled. Optional one pixel drop shadow."""
        for offset, ink in ((1, shadow), (0, color)):
            if ink is None:
                continue
            for row, bits in enumerate(rows):
                for col, bit in enumerate(bits):
                    if bit == "#":
                        self.rect(x + col * scale + offset, y + row * scale + offset, scale, scale, ink)

    def glyph(self, name, x, y, color, scale=1, shadow=None):
        self.bitmap(GLYPHS[name], x, y, color, scale, shadow)

    def magnify(self, cx, cy, r, zoom=1.7, tint=0.14):
        """Enlarge whatever is already drawn under a circle (for lenses)."""
        source = self.image.copy()
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if math.hypot(dx, dy) <= r:
                    sx, sy = int(round(cx + dx / zoom)), int(round(cy + dy / zoom))
                    self.px(cx + dx, cy + dy, mix(source.getpixel((sx % self.size, sy % self.size)), WHITE, tint))


# ---------------------------------------------------------------- timing


def wave(t, cycles=1.0, shift=0.0):
    """Sine over the loop, -1..1. Use whole `cycles` so the loop closes."""
    return math.sin(TAU * (t / FRAMES * cycles + shift))


def progress(t, offset=0.0):
    """0..1 sawtooth over the loop, for things that rise, fall or travel."""
    return (t + offset) % FRAMES / FRAMES


def blink(t, at=(11,)):
    return "blink" if t in at else "open"


# ---------------------------------------------------------------- shared parts


def backdrop(c, t, accent):
    """Round portal: dark disc, twinkling stars and a rotating three-arc aura."""
    centre = (c.size - 1) / 2
    radius = c.size / 2 - 0.5
    phase = t / FRAMES * 120
    for y in range(c.size):
        for x in range(c.size):
            d = math.hypot(x - centre, y - centre)
            if d > radius:
                continue
            if d > radius - 1.2:
                color = mix(DISC, accent, 0.22)
            elif d > radius - 3.4:
                angle = (math.degrees(math.atan2(y - centre, x - centre)) - phase) % 120
                if angle < 22:
                    color = mix(accent, WHITE, 0.35)
                elif angle < 52:
                    color = accent
                elif angle < 76:
                    color = mix(DISC, accent, 0.62)
                else:
                    color = mix(DISC, accent, 0.38)
            elif d > radius - 4.6:
                color = mix(DISC, accent, 0.14)
            else:
                color = DISC_LOW if y > centre + 8 else DISC
            c.px(x, y, color)
    stars = [(14, 17), (49, 13), (10, 34), (53, 38), (21, 9), (43, 52), (17, 49), (55, 25), (36, 7)]
    for index, (x, y) in enumerate(stars):
        glow = wave(t, 1, index * 0.31)
        if glow > 0.55:
            c.px(x, y, STAR_HOT)
            if glow > 0.9:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    c.px(x + dx, y + dy, STAR)
        else:
            c.px(x, y, STAR)


def badge_back(c, t, color, ring_colors=None):
    """Badge frame: spinning ring, ink separator, tinted face."""
    centre = 15.5
    phase = t / FRAMES * 180
    for y in range(32):
        for x in range(32):
            d = math.hypot(x - centre, y - centre)
            if d > 15.8:
                continue
            if d > 12.6:
                angle = (math.degrees(math.atan2(y - centre, x - centre)) - phase) % 360
                if ring_colors:
                    pixel = ring_colors[int(angle // (360 / len(ring_colors))) % len(ring_colors)]
                else:
                    arm = angle % 180
                    pixel = mix(color, WHITE, 0.45) if arm < 40 else color if arm < 100 else mix(color, INK, 0.45)
            elif d > 11.4:
                pixel = INK
            else:
                pixel = mix(DISC, color, 0.22 if y < 16 else 0.12)
            c.px(x, y, pixel)


def shadow(c, cx=32, y=52, w=26):
    """Ground shadow under the character."""
    c.rect(cx - w // 2, y, w, 1, mix(DISC_LOW, INK, 0.7))
    c.rect(cx - w // 2 + 3, y + 1, w - 6, 1, mix(DISC_LOW, INK, 0.7))


def mascot(c, x=20, y=28, eyes="open", look=(0, 0), arms=(0, 0), squash=0, legs=0):
    """The orange pixel buddy. (x, y) is the top-left of its 24x16 body.

    eyes: open | blink | closed | happy    look: eye offset
    arms: (left, right) vertical offset, negative raises    squash: 0..8    legs: walk phase
    """
    y += squash
    height = 16 - squash
    width = 24 + squash
    x -= squash // 2
    for index, leg in enumerate((2, 7, width - 10, width - 5)):
        lift = 1 if legs and (index + legs) % 2 == 0 else 0
        c.rect(x + leg, y + height, 3, 5 - lift, SHADE)
        c.rect(x + leg, y + height, 3, 2, BODY)
    c.rect(x - 4, y + 6 + arms[0], 5, 4, BODY)
    c.rect(x - 4, y + 9 + arms[0], 5, 1, SHADE)
    c.rect(x + width - 1, y + 6 + arms[1], 5, 4, BODY)
    c.rect(x + width - 1, y + 9 + arms[1], 5, 1, SHADE)
    c.rect(x + 1, y, width - 2, height, BODY)
    c.rect(x, y + 1, width, height - 2, BODY)
    c.rect(x + 2, y + 1, width - 4, 1, LIGHT)
    c.rect(x + 1, y + height - 2, width - 2, 2, SHADE)
    lx, rx = x + 5 + look[0], x + width - 8 + look[0]
    ey = y + 4 + look[1]
    for ex in (lx, rx):
        if eyes == "open":
            c.rect(ex, ey, 3, 5, INK)
            c.px(ex, ey, mix(INK, WHITE, 0.75))
        elif eyes == "blink":
            c.rect(ex, ey + 3, 3, 1, INK)
        elif eyes == "closed":
            c.rect(ex - 1, ey + 3, 5, 1, INK)
            c.px(ex - 1, ey + 2, INK)
            c.px(ex + 3, ey + 2, INK)
        elif eyes == "happy":
            c.px(ex - 1, ey + 3, INK)
            c.rect(ex, ey + 2, 3, 1, INK)
            c.px(ex + 3, ey + 3, INK)


def mini(c, x, y, color, shut=False):
    """An 11x9 helper buddy."""
    c.rect(x + 1, y, 9, 7, INK)
    c.rect(x, y + 1, 11, 5, INK)
    c.rect(x + 1, y + 1, 9, 5, color)
    for ex in (x + 3, x + 7):
        c.rect(ex, y + (3 if shut else 2), 1, 1 if shut else 3, INK)
    for lx in (x + 2, x + 8):
        c.rect(lx, y + 7, 1, 2, color)


def sparkle(c, x, y, size, color):
    """A plus-shaped glint; size 0 is a single pixel."""
    c.rect(x - size, y, size * 2 + 1, 1, color)
    c.rect(x, y - size, 1, size * 2 + 1, color)
    if size > 2:
        c.rect(x - 1, y - 1, 3, 3, color)


def gear(c, cx, cy, r, teeth, turn, color):
    """Turn by TAU / teeth per loop and the gear loops seamlessly."""
    points = []
    for i in range(teeth * 4):
        theta = turn + i * TAU / (teeth * 4)
        radius = r + 2.4 if i % 4 < 2 else r - 0.4
        points.append((cx + math.cos(theta) * radius, cy + math.sin(theta) * radius))
    c.poly(points, color, INK)
    c.disc(cx, cy, r / 2.6, INK)
    c.disc(cx, cy, r / 2.6 - 1, DISC)


def block(c, x, y, color):
    """A studded building block, 11x9."""
    c.box(x, y, 11, 9, color)
    c.rect(x + 1, y + 1, 9, 2, mix(color, WHITE, 0.35))
    c.rect(x + 3, y - 2, 5, 2, mix(color, INK, 0.25))


# ---------------------------------------------------------------- registry

REGISTRY = {}


def _register(name, entry):
    if name in REGISTRY:
        raise ValueError(f"two icons are called {name!r}")
    REGISTRY[name] = entry


def activity(name, accent):
    """Register a 64x64 icon. The portal is drawn first, then fn(canvas, frame, accent)."""

    def wrap(fn):
        _register(name, ("activity", fn, rgb(accent), {}))
        return fn

    return wrap


def badge(name, color, ring_colors=None, spin=1):
    """Register a 32x32 badge. The frame is drawn first, then fn(canvas, frame, color)."""

    def wrap(fn):
        _register(name, ("badge", fn, rgb(color), {"ring_colors": ring_colors, "spin": spin}))
        return fn

    return wrap


def render_frames(name):
    kind, fn, color, options = REGISTRY[name]
    frames = []
    for t in range(FRAMES):
        c = Canvas(ACTIVITY_SIZE if kind == "activity" else BADGE_SIZE)
        if kind == "activity":
            backdrop(c, t, color)
        else:
            badge_back(c, t * options["spin"], color, options["ring_colors"])
        fn(c, t, color)
        frames.append(c.image)
    return frames


# ---------------------------------------------------------------- checks and output


def _pixels(image):
    getter = getattr(image, "get_flattened_data", None) or image.getdata  # Pillow < 12
    return list(getter())


def inspect_frames(frames):
    """Problems a person would notice: stray pixels, no motion, a jumpy loop."""
    notes = []
    size = frames[0].width
    centre = (size - 1) / 2
    limit = size / 2 - 0.5 if size == ACTIVITY_SIZE else 15.8
    data = [_pixels(f) for f in frames]
    outside = {
        i
        for frame in data
        for i, p in enumerate(frame)
        if p[3] and math.hypot(i % size - centre, i // size - centre) > limit
    }
    if outside:
        notes.append(f"{len(outside)} pixels drawn outside the circle")
    steps = [sum(a != b for a, b in zip(data[i], data[i + 1])) for i in range(len(data) - 1)]
    seam = sum(a != b for a, b in zip(data[-1], data[0]))
    if not any(steps) and not seam:
        notes.append("nothing moves")
    typical = sorted(steps)[len(steps) // 2]
    if seam > max(typical * 2.5, size * size * 0.08):
        notes.append(f"loop may jump: {seam} pixels change from last to first frame (typical {typical})")
    return notes


def to_palette(frames):
    """Map RGBA frames onto one shared palette; index 0 is transparent."""
    colors = {}
    for frame in frames:
        for _, color in frame.getcolors(maxcolors=100_000):
            if color[3] and color[:3] not in colors:
                colors[color[:3]] = len(colors) + 1
    if len(colors) > 255:
        raise ValueError(f"too many colours for a GIF: {len(colors)} (max 255); reuse colours or mix in fewer steps")
    palette = [0, 0, 0]
    for color in colors:
        palette.extend(color)
    result = []
    for frame in frames:
        data = bytes(0 if not p[3] else colors[p[:3]] for p in _pixels(frame))
        image = Image.frombytes("P", frame.size, data)
        image.putpalette(palette)
        result.append(image)
    return result


def save(name, frames, out):
    size = frames[0].width * SCALE
    big = [f.resize((size, size), Image.NEAREST) for f in to_palette(frames)]
    path = out / f"{name}.gif"
    big[0].save(
        path,
        save_all=True,
        append_images=big[1:],
        duration=FRAME_MS,
        loop=0,
        transparency=0,
        disposal=2,
        optimize=False,
    )
    (out / "png").mkdir(exist_ok=True)
    frames[0].resize((size, size), Image.NEAREST).save(out / "png" / f"{name}.png")
    return path


def preview(rendered, path):
    """Contact sheet: three moments of each icon, then how it looks at profile-card size."""
    cell, label, columns = 160, 18, 3
    block_w = cell * 3 + 88
    names = list(rendered)
    columns = min(columns, len(names))
    rows = math.ceil(len(names) / columns)
    sheet = Image.new("RGBA", (columns * block_w, rows * (cell + label + 8)), rgb("#2b2d31"))
    draw = ImageDraw.Draw(sheet)
    for index, name in enumerate(names):
        x = (index % columns) * block_w + 8
        y = (index // columns) * (cell + label + 8) + 4
        draw.text((x, y), name, fill=WHITE)
        frames = rendered[name]
        for slot, t in enumerate((1, 6, 11)):
            sheet.alpha_composite(frames[t].resize((cell, cell), Image.NEAREST), (x + slot * cell, y + label))
        small = 64 if frames[0].width == ACTIVITY_SIZE else 28
        shrunk = frames[1].resize((frames[0].width * SCALE,) * 2, Image.NEAREST).resize((small, small), Image.LANCZOS)
        sheet.alpha_composite(shrunk, (x + 3 * cell + 8, y + label + (cell - small) // 2))
    sheet.convert("RGB").save(path)


def render(out, only=None):
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    names = [n for n in REGISTRY if not only or n in only]
    unknown = set(only or []) - set(REGISTRY)
    if unknown:
        raise SystemExit(f"no such icon: {', '.join(sorted(unknown))}")
    if not names:
        raise SystemExit("no icons registered: decorate drawings with @activity or @badge")
    rendered, total, warned = {}, 0, 0
    for name in names:
        frames = render_frames(name)
        path = save(name, frames, out)
        total += path.stat().st_size
        rendered[name] = frames
        for note in inspect_frames(frames):
            warned += 1
            print(f"note  {name}: {note}")
    preview(rendered, out / "preview.png")
    print(f"{len(names)} GIFs, {total / 1024:.0f} KB, {warned} note(s). Look at {out / 'preview.png'}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["render"])
    parser.add_argument("scenes", nargs="+", help="python files that register icons")
    parser.add_argument("--out", default="icons")
    parser.add_argument("--only", help="comma separated icon names")
    args = parser.parse_args(argv)
    # So that `from pixelicons import *` inside a scenes file shares this registry.
    sys.modules["pixelicons"] = sys.modules[__name__]
    sys.dont_write_bytecode = True
    for scene_file in args.scenes:
        runpy.run_path(scene_file)
    render(args.out, args.only.split(",") if args.only else None)


__all__ = [n for n in dir() if not n.startswith("_") and n not in ("main", "argparse", "runpy", "sys", "Path")]

if __name__ == "__main__":
    main()

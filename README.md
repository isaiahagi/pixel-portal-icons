# Pixel Portal Icons

A [Claude Code](https://claude.com/claude-code) skill that draws animated pixel-art icons and
badges: a little orange buddy acting something out inside a spinning portal ring.

<p align="center">
  <img src="docs/coding.gif" width="128" height="128" alt="Writing code">
  <img src="docs/terminal.gif" width="128" height="128" alt="Running commands">
  <img src="docs/web.gif" width="128" height="128" alt="Browsing the web">
  <img src="docs/agents.gif" width="128" height="128" alt="Running agents">
  <img src="docs/sleeping.gif" width="128" height="128" alt="Sleeping">
</p>

<p align="center">
  <img src="docs/rank_builder.gif" width="64" height="64" alt="Builder badge">
  <img src="docs/rank_architect.gif" width="64" height="64" alt="Architect badge">
  <img src="docs/rank_wizard.gif" width="64" height="64" alt="Wizard badge">
  <img src="docs/rank_ascended.gif" width="64" height="64" alt="Ascended badge">
</p>

## Install

You need Python 3 with [Pillow](https://pypi.org/project/pillow/) (`pip install pillow`).

**macOS / Linux**

```bash
git clone https://github.com/isaiahagi/pixel-portal-icons ~/.claude/skills/pixel-portal-icons
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/isaiahagi/pixel-portal-icons "$HOME\.claude\skills\pixel-portal-icons"
```

## Use it with Claude Code

Start a new session and ask for what you want:

> Make me a pixel icon for deploying.

> Make a badge for a 30 day streak.

Or type `/pixel-portal-icons`.

## Or write an icon yourself

The renderer works without Claude. Save this as `my_icons.py`:

```python
from pixelicons import *


@activity("coffee", "#d9a066")          # file name, accent
def coffee(c, t, a):                    # canvas, frame 0-15, accent colour
    shadow(c)
    sip = 6 <= t < 11
    mascot(c, 15, 31, "happy" if sip else blink(t, (2,)), look=(2, 0), arms=(0, -4 if sip else 0))
    top = 33 if sip else 38
    c.box(42, top, 11, 11, WHITE)
    c.rect(43, top + 1, 9, 2, a)
    c.box(51, top + 3, 5, 5, WHITE)
    for index in range(3):              # steam rises and fades, one wisp after another
        rise = progress(t, index * 5)
        c.rect(44 + index * 3, top - 3 - rise * 12, 1, 3, mix(WHITE, DISC, rise))


@badge("streak", "#ff9a3d")
def streak(c, t, color):
    flick = 1 if wave(t, 4) > 0 else 0
    c.poly([(16, 6 + flick), (22, 16), (20, 23), (12, 23), (10, 16)], color, INK)
    c.poly([(16, 13 + flick), (19, 19), (17, 22), (15, 22), (13, 19)], YELLOW)
```

Then run this from the cloned folder:

```bash
python scripts/pixelicons.py render my_icons.py --out icons
```

<p>
  <img src="docs/coffee.gif" width="128" height="128" alt="The coffee icon">
  <img src="docs/streak.gif" width="96" height="96" alt="The streak badge">
</p>

You get each GIF, a PNG of its first frame, and `preview.png` showing the icons at the size
people see them. The renderer also points out pixels outside the ring and loops that jump.

## Formats

| | Activity icon | Badge |
|---|---|---|
| Drawn on | 64 × 64 | 32 × 32 |
| Saved as | 512 × 512 GIF | 256 × 256 GIF |
| Animation | 16 frames at 100 ms, looping | 16 frames at 100 ms, looping |
| Background | Transparent corners | Transparent corners |

## What's inside

| Path | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The workflow and style rules Claude follows |
| [`scripts/pixelicons.py`](scripts/pixelicons.py) | Drawing engine and renderer |
| [`references/api.md`](references/api.md) | Every function, colour and ready-made prop |
| [`examples/claude_set.py`](examples/claude_set.py) | 30 finished icons to copy from ([see them all](https://github.com/isaiahagi/claude-rpc-icons)) |

---

Unofficial fan project. Not affiliated with or endorsed by Anthropic.

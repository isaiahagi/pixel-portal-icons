# pixelicons reference

Everything below comes with `from pixelicons import *`, as does `math`.

## Registering

| Decorator | Function receives |
|---|---|
| `@activity(name, accent)` | `(canvas64, t, accent)` after the portal is drawn |
| `@badge(name, color, ring_colors=None, spin=1)` | `(canvas32, t, color)` after the frame is drawn |

`t` runs 0 to 15 (`FRAMES`). Names must be unique; they become file names. For families of
similar badges, register them from a loop (see `letter_badge` in the examples).

## Canvas

| Call | Draws |
|---|---|
| `c.px(x, y, color)` | one pixel (off-canvas is ignored) |
| `c.rect(x, y, w, h, color)` | filled rectangle; nothing if w or h is under 1 |
| `c.box(x, y, w, h, fill, edge=INK)` | outlined panel with clipped corners |
| `c.line(a, b, color, width=1)` | line between two points |
| `c.poly(points, color, outline=None)` | filled polygon |
| `c.disc(cx, cy, r, color)` | filled circle |
| `c.ring(cx, cy, r, color, width=1.0)` | circle outline |
| `c.bitmap(rows, x, y, color, scale=1, shadow=None)` | your own art as strings, `#` = filled |
| `c.glyph(name, x, y, color, scale=1, shadow=None)` | built-in bitmap |
| `c.magnify(cx, cy, r, zoom=1.7, tint=0.14)` | enlarges what is already under a circle |

Glyph names: `z ? ! check heart note lt gt brace slash F O S H Q`. For anything else, use
`c.bitmap`:

```python
BOLT = ["..##", ".##.", "####", "..##", ".##.", "##.."]
c.bitmap(BOLT, 14, 10, YELLOW, scale=2, shadow=INK)
```

## Timing and colour

| Call | Result |
|---|---|
| `wave(t, cycles=1, shift=0)` | sine from -1 to 1 |
| `progress(t, offset=0)` | 0 to 1 sawtooth, for rising or travelling things |
| `blink(t, at=(11,))` | `"blink"` on those frames, else `"open"` |
| `rgb("#rrggbb")` | colour tuple |
| `mix(a, b, amount)` | blend from a toward b |

Constants: `DISC DISC_LOW STAR STAR_HOT BODY SHADE LIGHT INK WHITE GREY DARK METAL RED
YELLOW GREEN BLUE PINK RAINBOW TAU`.

## Shared props

| Call | Notes |
|---|---|
| `shadow(c, cx=32, y=52, w=26)` | draw before the mascot |
| `mascot(c, ...)` | see SKILL.md |
| `mini(c, x, y, color, shut=False)` | 11x9 helper buddy |
| `gear(c, cx, cy, r, teeth, turn, color)` | r 6 to 8 reads well |
| `block(c, x, y, color)` | 11x9 studded block |
| `sparkle(c, x, y, size, color)` | plus-shaped glint, size 0 to 8 |

## Prop index (`examples/claude_set.py`)

| Need | Scene | Accent in use |
|---|---|---|
| Thought bubble with dots | thinking | `#b794f6` |
| Speech bubble that types, pencil | writing | `#f2c14e` |
| Laptop, floating symbols, typing arms | coding | `#4fd1c5` |
| Open book with a page flip | reading | `#8ecae6` |
| Magnifying glass | searching | `#ffb066` |
| Terminal window with scrolling lines | terminal | `#52d98a` |
| Spinning globe and satellite | web | `#5aa9ff` |
| Orbiting helpers, depth ordering | agents | `#ff7ab6` |
| Clipboard ticking boxes | planning | `#bfe05a` |
| Press squashing the mascot | compacting | `#9aa2ff` |
| Hard hat, blocks stacking | roblox | `#ff6b6b` |
| Rotating wireframe cube | blender | `#ff9a3d` |
| Rotating axis gizmo | unity | `#d5dde6` |
| Window and clicking cursor | computer | `#5fd4ee` |
| Meshing gears | tool | `#cf9bff` |
| Bouncing question mark, wave | waiting | `#ffd54a` |
| Check mark, jump, confetti | done | `#5fe095` |
| Prompt box with cursor | idle | `#8591b3` |
| Moon and rising Zs | sleeping | `#6a6fc4` |

Badges: spark, gear, isometric cube, pyramid, wizard hat, rainbow star, and letter badges.

## Renderer notes

| Note | Meaning | Usual fix |
|---|---|---|
| pixels drawn outside the circle | something pokes past the ring | move it inward |
| nothing moves | all frames are identical | animate from `t` |
| loop may jump | last and first frames differ far more than usual | use whole cycles; fine for a deliberate reset |
| too many colours (error) | over 255 in one icon | blend in fewer steps, e.g. `mix(a, DISC, round(x * 4) / 4)` |

The original set renders with a few of these notes (a deliberate typing reset, a few edge
pixels), so judge each against the preview.

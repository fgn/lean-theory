"""Drawing language for the film. Times are integer ticks at 30 Hz, including pauses.

Render with the Mojo-Manim CLI, which patches the ManimCE front end before import.
"""

import json
from pathlib import Path
import numpy as np
from manim import *

WORK = Path(__file__).resolve().parents[2] / ".work/publish"
CLOCK = json.loads((WORK / "timeline.json").read_text())
DATA = json.loads((WORK / "facts.json").read_text())
CASES = DATA["observers"]

# Night sky / parchment / copper. Color is always redundant with shape or text.
INK = "#091529"
DEEP = "#0D1C34"
SURFACE = "#112541"
EDGE = "#304969"
MUTED = "#A5BAD7"
PALE = "#DBE9FF"
PAPER = "#FCF9F1"
SKY = "#83BAFF"
IRIS = "#B6A3FF"
ORANGE = "#FF9463"
MINT = "#75E6BD"
GOLD = "#FFD074"
ROSE = "#FF897F"
PINK = "#F59FCD"
COLORS = dict(
    proof=MINT,
    cancelled=PALE,
    running=GOLD,
    crashed=ROSE,
    refuted=PINK,
    veto=ROSE,
    blocked=ROSE,
    waiting=GOLD,
    ask=SKY,
    view=IRIS,
    locked=SKY,
)
config.background_color = INK
config.max_files_cached = 500
LEFT_EDGE, RIGHT_EDGE = -6.38, 6.38


def p(x, y):
    return np.array([x, y, 0.0], dtype=float)


def place(obj, x, y, align="c"):
    obj.move_to(p(x, y))
    if align == "l":
        obj.shift(RIGHT * obj.width / 2)
    if align == "r":
        obj.shift(LEFT * obj.width / 2)
    return obj


def label(
    s,
    x=0,
    y=0,
    fs=29,
    color=PAPER,
    align="c",
    bold=False,
    mono=False,
    limit=None,
    face=None,
    italic=False,
):
    """Text with an explicit size ceiling, for layout independent of font bearings."""
    if not s:
        raise ValueError("use a geometric spacer for empty text")
    font = face or ("JetBrains Mono" if mono else "Inter")
    o = Text(
        str(s),
        font=font,
        font_size=fs,
        weight="BOLD" if bold else "NORMAL",
        slant="ITALIC" if italic else "NORMAL",
        color=color,
        disable_ligatures=False,
    )
    if limit is not None and o.width > limit:
        o.scale_to_fit_width(limit)
    return place(o, x, y, align)


def cap(s, x, y, color=MUTED, align="c", fs=18, limit=None):
    return label(s.upper(), x, y, fs, color, align, True, True, limit)


def code(s, x=0, y=0, fs=25, color=SKY, align="c", limit=None):
    return label(s, x, y, fs, color, align, False, True, limit)


def title(s, y=2.24, fs=38, color=PAPER, limit=12.4):
    return label(s, 0, y, fs, color, bold=True, limit=limit)


def note(s, y=-2.30, color=PALE, fs=26, limit=12.30):
    return label(s, 0, y, fs, color, limit=limit)


def box(x, y, w, h, fill=SURFACE, edge=EDGE, r=0.16, sw=1.7, alpha=1.0):
    return RoundedRectangle(
        width=w,
        height=h,
        corner_radius=min(r, w * 0.499, h * 0.499),
        fill_color=fill,
        fill_opacity=alpha,
        stroke_color=edge,
        stroke_width=sw,
    ).move_to(p(x, y))


def shade(col, opacity=0.135, ground=INK):
    return interpolate_color(ManimColor(ground), ManimColor(col), opacity)


def line(ax, ay, bx, by, c=EDGE, t=2):
    return Line(p(ax, ay), p(bx, by), color=c, stroke_width=t, buff=0)


def routed(ax, ay, bx, by, c=EDGE, t=3, vertical=False, curve=0.5):
    """Horizontal or vertical tangents keep paths readable at a fan-in."""
    a, b = p(ax, ay), p(bx, by)
    d = (b - a) * curve * (UP if vertical else RIGHT)
    return CubicBezier(a, a + d, b - d, b, stroke_color=c, stroke_width=t)


def pointer(ax, ay, bx, by, c=SKY, t=3, tip=0.13):
    d = p(bx - ax, by - ay)
    d = d / np.linalg.norm(d)
    l = line(ax, ay, bx - d[0] * tip * 0.4, by - d[1] * tip * 0.4, c, t)
    a = p(bx, by)
    s = p(-d[1], d[0]) * tip * 0.57
    head = Polygon(
        a, a - d * tip + s, a - d * tip - s, fill_color=c, fill_opacity=1, stroke_width=0
    )
    return VGroup(l, head)


def disc(x, y, r, c):
    return Circle(radius=r, fill_color=c, fill_opacity=1, stroke_width=0).move_to(p(x, y))


def ring(x, y, r, c=EDGE, sw=2):
    return Circle(radius=r, stroke_color=c, stroke_width=sw).move_to(p(x, y))


def orbit(x, y, scale=1.0):
    orbit = Ellipse(width=1.74, height=0.76, stroke_width=2.5, color=SKY).rotate(0.48)
    b = orbit.point_from_proportion(0.52)
    e = orbit.point_from_proportion(0.09)
    l = line(-0.41, 0.4, 0.41, -0.4, SKY, 2)
    return (
        VGroup(
            orbit, l, disc(0, 0, 0.24, ORANGE), disc(*b[:2], 0.085, SKY), disc(*e[:2], 0.08, PAPER)
        )
        .scale(scale)
        .move_to(p(x, y))
    )


def glyph(kind, x=0, y=0, size=0.55):
    """A fixed-size 1-unit glyph designed to work both alone and on a label."""
    c = COLORS[kind]
    bg = disc(0, 0, 0.5, shade(c, 0.18))

    def stroke(points, col=c):
        return VMobject(stroke_color=col, stroke_width=max(2, size * 5.7)).set_points_as_corners(
            [p(*a) for a in points]
        )

    if kind == "proof":
        g = stroke([(-0.27, 0.0), (-0.08, -0.2), (0.28, 0.2)])
    elif kind == "cancelled":
        g = stroke([(-0.23, 0), (0.23, 0)])
    elif kind == "crashed":
        g = VGroup(stroke([(-0.2, 0.2), (0.2, -0.2)]), stroke([(-0.2, -0.2), (0.2, 0.2)]))
    elif kind == "refuted":
        g = VGroup(
            Polygon(
                p(0, 0.32),
                p(-0.31, -0.23),
                p(0.31, -0.23),
                color=c,
                stroke_width=max(2, 4.7 * size),
            ),
            disc(0, -0.04, 0.055, c),
        )
    elif kind in ("waiting", "running"):
        g = VGroup(
            Arc(
                radius=0.265,
                start_angle=PI * 0.62,
                angle=1.54 * PI,
                stroke_width=max(2, size * 5),
                color=c,
            ),
            disc(0.15, 0.23, 0.068, c),
        )
    elif kind in ("blocked", "veto"):
        g = VGroup(
            ring(0, 0, 0.269, c, max(1.7, size * 4.8)), stroke([(-0.175, -0.175), (0.175, 0.175)])
        )
    elif kind == "locked":
        g = VGroup(
            Arc(radius=0.155, arc_center=p(0, 0.095), angle=PI, color=c, stroke_width=2.3),
            box(0, -0.055, 0.44, 0.33, c, c, 0.06, 0),
            disc(0, -0.04, 0.052, INK),
        )
    else:
        g = label("?" if kind == "ask" else "i", 0, 0, 42, c, bold=True)
    return VGroup(bg, g).scale(size).move_to(p(x, y))


def token(kind, x=0, y=0, w=2.55, h=0.72, text=None, fs=23):
    col = COLORS[kind]
    s = label(text or kind, 0, 0, fs, col, mono=True, limit=w - h * 0.99)
    g = glyph(kind, 0, 0, h * 0.68)
    row = VGroup(g, s).arrange(RIGHT, buff=h * 0.17)
    return VGroup(box(0, 0, w, h, shade(col, 0.084), shade(col, 0.55), 0.14, 1.8), row).move_to(
        p(x, y)
    )


def tag(s, x, y, c=SKY, w=None, h=0.60, fs=21, mono=True):
    txt = label(s, 0, 0, fs, c, mono=mono, bold=not mono, limit=w - 0.28 if w else None)
    return VGroup(
        box(0, 0, w or txt.width + 0.48, h, shade(c, 0.12), shade(c, 0.38), r=h * 0.47, sw=1.5), txt
    ).move_to(p(x, y))


def answer(value, x, y, yes="yes", no="no", w=1.45, h=0.64):
    return tag(yes if value else no, x, y, MINT if value else ROSE, w, h, 24, False)


def lamp(on, x, y):
    c = GOLD if on else MUTED
    return VGroup(
        box(0, 0, 1.64, 0.67, shade(c, 0.09), shade(c, 0.5), 0.33),
        disc(-0.43, 0, 0.215, shade(c, 0.20) if on else DEEP),
        disc(-0.43, 0, 0.125, c if on else INK),
        ring(-0.43, 0, 0.13, c, 2),
        label("on" if on else "off", 0.21, 0, 24, c, bold=True),
    ).move_to(p(x, y))


def panel_heading(text, x, y, w, c=SKY, fs=20):
    return VGroup(
        cap(text, x, y, c, fs=fs, limit=w), line(x - w / 2, y - 0.34, x + w / 2, y - 0.34)
    )


def cascade(items, step=0.16, shift=0.12 * UP):
    return LaggedStart(*(FadeIn(i, shift=shift) for i in items), lag_ratio=step)


def halo(obj, c=SKY, buff=0.10):
    return SurroundingRectangle(obj, color=c, buff=buff, corner_radius=0.15, stroke_width=2.5)


class Film(Scene):
    """Absolute voice anchors keep editorial changes local. Assertions reject overruns."""

    number = 0

    def begin(self):
        self.camera.background_color = INK
        self.part = CLOCK["chapters"][self.number - 1]
        self.beats = {b["id"][-1]: b for b in self.part["beats"]}
        self.tick = getattr(self, "tick", 0)
        self.limit = self.part["duration"]
        head = VGroup(
            orbit(-6.07, 3.43, 0.38),
            label("Theory Builder", -5.56, 3.43, 20, PAPER, "l", True),
            line(-3.13, 3.28, -3.13, 3.58, EDGE, 2),
            code(f"{self.number:02d}", -2.85, 3.43, 19, ORANGE, "l"),
            label(self.part["title"], -2.31, 3.43, 20, PALE, "l", limit=6.0),
            line(LEFT_EDGE, 3.00, RIGHT_EDGE, 3.00, EDGE, 1.4),
        )
        for i in range(8):
            c = ORANGE if i == self.number - 1 else (SKY if i < self.number else EDGE)
            head.add(box(4.09 + i * 0.309, 3.43, 0.221, 0.062, c, c, 0.027, 0))
        self.head = head
        self.go(14, FadeIn(head, shift=0.08 * DOWN))

    def go(self, frames, *anims, **opts):
        if not isinstance(frames, int) or frames <= 0:
            raise ValueError(f"Bad duration {frames}")
        # A tiny inward epsilon avoids a spurious last frame in arange().
        self.play(*anims, run_time=(frames - 1e-6) / 30, **opts)
        self.tick += frames

    def hold(self, count):
        if count <= 0:
            return
        self.wait((count + 1e-7) / 30, frozen_frame=True)
        self.tick += count

    def target(self, beat, cue=0, delta=0):
        b = self.beats[beat]
        return b["frame"] + (b["cues"][cue] if cue is not None else 0) + delta

    def at(self, beat, cue=0, delta=0):
        aim = self.target(beat, cue, delta)
        if self.tick > aim:
            raise ValueError(f"{self.number} {beat}{cue}: over by {self.tick - aim} ticks")
        self.hold(aim - self.tick)

    def until(self, beat, cue, *anims, delta=0, **opts):
        self.go(self.target(beat, cue, delta) - self.tick, *anims, **opts)

    def wipe(self, frames=13, keep=(), *anims):
        objs = [
            obj
            for obj in self.mobjects
            if obj is not self.head
            and obj not in keep
            and (obj.has_points() or len(obj.submobjects))
        ]
        if objs:
            self.go(frames, FadeOut(VGroup(*objs), shift=UP * 0.10), *anims)
        elif anims:
            self.go(frames, *anims)
        else:
            self.hold(frames)

    def next_beat(self, beat, cue=0, frames=13, delta=0, keep=()):
        self.at(beat, cue, delta - frames)
        self.wipe(frames, keep)

    def send(self, *links, n=22, color=SKY, size=0.085):
        dots = []
        for link in links:
            dot = VGroup(disc(0, 0, size * 1.9, shade(color, 0.24)), disc(0, 0, size, color))
            dot.move_to(link.get_start())
            dots.append(dot)
        self.go(n, *(MoveAlongPath(dot, link, rate_func=smooth) for dot, link in zip(dots, links)))
        self.remove(*dots)

    def finish(self):
        if self.tick > self.limit - 22:
            raise ValueError(
                f"chapter {self.number} ends too late by {self.tick + 22 - self.limit} frames"
            )
        self.hold(self.limit - 22 - self.tick)
        self.go(18, FadeOut(VGroup(*[m for m in self.mobjects if isinstance(m, VMobject)])))
        self.hold(4)
        print(f"chapter {self.number:02} · {self.tick} ticks · {self.tick / 30:.4f} s")

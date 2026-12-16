"""Eight chapters on one shared audio clock. See motion.py for the drawing primitives."""

from motion import *


class Chapter01(Film):
    number = 1

    def construct(self):
        self.camera.background_color = INK
        self.tick = 0
        cover = cover_art()
        self.go(20, FadeIn(cover[0], scale=0.78), FadeIn(cover[1]), FadeIn(cover[2]))
        self.go(23, cascade(cover[3:6], 0.20), *orbit_motion(cover[0]))
        self.go(21, Create(cover[6]), FadeIn(cover[7]), *orbit_motion(cover[0]))
        self.hold(14)
        self.go(13, FadeOut(VGroup(*cover)))
        self.begin()
        self.at("a")
        pos = [0.99, -1.15]
        left = -4.53
        head = cap("checking one claim", left, 2.25)
        raw = [
            token("ask", left, y, 3.10, 0.90, "worker " + name, 25) for name, y in zip("AB", pos)
        ]
        proof = token("proof", left, pos[0], 3.10, 0.90, fs=26)
        run = token("running", left, pos[1], 3.10, 0.90, fs=26)
        crash = token("crashed", left, pos[1], 3.10, 0.90, fs=26)
        paths = [routed(left + 1.55, y, -0.92, -0.08, c, 3.2) for y, c in zip(pos, (SKY, SKY))]
        intake = ring(0.04, -0.08, 0.94, EDGE, 2.8)
        logo = orbit(0.04, -0.08, 0.88)
        self.go(24, FadeIn(head), cascade(raw, 0.3))
        self.go(25, *(Create(t) for t in paths), Create(intake), FadeIn(logo))
        self.go(16, FadeIn(label("Supervisor", 0.04, -1.51, 25, PALE, bold=True), shift=0.12 * UP))
        self.at("a", 1)
        self.go(17, FadeOut(raw[0], shift=UP * 0.11), FadeIn(proof, shift=UP * 0.11))
        self.go(23, Create(halo(proof, MINT)), paths[0].animate.set_color(MINT))
        self.send(paths[0], color=MINT, n=31)
        self.at("a", 2, -8)
        self.go(
            16,
            FadeOut(raw[1], shift=UP * 0.11),
            FadeIn(run, shift=0.11 * UP),
            paths[1].animate.set_color(GOLD),
        )
        self.until("b", 0, Rotate(run[1][0], -TAU * 1.25), rate_func=linear, delta=-3)
        question = label("Publish?", 4.30, 1.02, 36, bold=True)
        reach = line(1.0, -0.08, 3.29, -0.08, SKY, 3)
        self.go(23, FadeIn(question, shift=LEFT * 0.19), Create(reach))
        self.send(reach, n=24)
        refuse = answer(False, 4.30, -0.08, w=2, h=0.85)
        self.at("b", 1, 14)
        self.go(16, FadeIn(refuse, scale=1.16))
        self.at("b", 2, 4)
        self.go(
            18,
            FadeOut(run, shift=DOWN * 0.17),
            FadeIn(crash, shift=DOWN * 0.17),
            paths[1].animate.set_color(ROSE),
        )
        self.send(paths[1], color=ROSE, n=24)
        self.go(23, Indicate(refuse, scale_factor=1.09, color=ROSE), reach.animate.set_color(ROSE))
        self.next_beat("c")
        # Freeze the two readings side by side in time. Keep a proof in the peer slot.
        ys = [0.67, -0.89]
        states = ["running", "crashed"]
        heads = [
            panel_heading(s, x, 1.88, w)
            for s, x, w in [
                ("one checked proof", -4.91, 2.80),
                ("worker B", -1.67, 2.60),
                ("publish?", 1.67, 2.29),
            ]
        ]
        proof2 = [token("proof", -4.91, y) for y in ys]
        states2 = [token(s, -1.67, y) for s, y in zip(states, ys)]
        pubs = [answer(CASES[s]["proof"]["allow"], 1.67, y) for s, y in zip(states, ys)]
        self.go(21, cascade(heads), cascade(proof2), cascade(states2), cascade(pubs))
        self.at("c", 1, -12)
        h4 = panel_heading("Waiting?", 4.94, 1.88, 2.61, GOLD)
        self.go(20, FadeIn(h4, shift=0.20 * LEFT))
        bridges = [routed(2.40, y, 4.11, y, EDGE, 2.7) for y in ys]
        lamps = [lamp(CASES[s]["proof"]["wait"], 4.94, y) for s, y in zip(states, ys)]
        for idx, c in enumerate((GOLD, MUTED)):
            self.at("c", idx + 2, -10)
            self.go(15, Create(bridges[idx]), Create(halo(states2[idx], c)))
            self.send(bridges[idx], n=16, color=c)
            self.go(13, FadeIn(lamps[idx], scale=0.81), bridges[idx].animate.set_color(c))
        self.at("d", 0, -6)
        both = [token(CASES[s]["proof"]["code"], -1.67, y) for s, y in zip(states, ys)]
        old = [m for m in self.mobjects if isinstance(m, SurroundingRectangle)]
        self.go(
            20,
            *(FadeOut(t) for t in old),
            *(FadeOut(t, shift=UP * 0.11) for t in states2),
            *(FadeIn(t, shift=UP * 0.11) for t in both),
        )
        self.go(17, Create(halo(VGroup(*pubs), MINT, 0.17)))
        self.at("d", 1, -2)
        self.go(
            19,
            Create(halo(VGroup(*lamps), GOLD, 0.15)),
            FadeIn(note("Same input. Two different answers.", color=GOLD), shift=0.12 * UP),
        )
        self.next_beat("d", 2)
        self.go(
            20,
            FadeIn(orbit(0, 1.63, 0.88)),
            FadeIn(title("How do we prove that", 0.34, 47), shift=0.18 * UP),
        )
        self.go(19, FadeIn(title("information is missing?", -0.52, 47, SKY), shift=0.18 * UP))
        self.go(16, FadeIn(code("$theory-builder target=lean", 0, -1.76, 26, ORANGE)))
        self.finish()


def editor(x, y, w, h, tab):
    top = y + h / 2 - 0.38
    return VGroup(
        box(x, y, w, h, DEEP, EDGE, 0.21),
        disc(x - w / 2 + 0.38, top, 0.072, ORANGE),
        cap(tab, x - w / 2 + 0.64, top, PALE, "l", 18, w - 1.10),
        line(x - w / 2, top - 0.38, x + w / 2, top - 0.38, EDGE, 1.7),
    )


class Chapter02(Film):
    number = 2

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        surface = editor(0, 0.26, 11.93, 4.2, "Codex   /   New study")
        invoke = code("$theory-builder", -5.43, 0.81, 33, MINT, "l")
        target = code("target=lean", invoke.get_right()[0] + 0.31, 0.81, 33, ORANGE, "l")
        self.go(15, FadeIn(surface, shift=UP * 0.21))
        self.go(31, ShowIncreasingSubsets(invoke), rate_func=linear)
        self.at("a", 1)
        self.go(26, ShowIncreasingSubsets(target), rate_func=linear)
        self.go(
            17, Create(line(target.get_left()[0], 0.46, target.get_right()[0], 0.46, ORANGE, 2))
        )
        self.at("a", 2)
        text = note("Start with a decision someone has to make.", -2.40, MUTED, 24)
        self.go(18, FadeIn(text))
        prompt1 = label(
            "What must the supervisor remember", -5.43, -0.29, 32, PAPER, "l", limit=10.82
        )
        prompt2 = label("to decide whether to publish?", -5.43, -1.03, 32, PAPER, "l", limit=10.82)
        self.at("a", 3, -19)
        self.go(54, ShowIncreasingSubsets(prompt1), rate_func=linear)
        self.go(42, ShowIncreasingSubsets(prompt2), rate_func=linear)
        self.next_beat("b")
        self.go(
            21,
            FadeIn(title("The publication rule")),
            FadeIn(cap("All workers", 0, 1.28, SKY, fs=21)),
        )
        guide = VGroup(line(-5.84, 1.28, -1.23, 1.28, EDGE), line(1.23, 1.28, 5.84, 1.28, EDGE))
        self.go(19, Create(guide))
        self.at("b", 1, -13)
        proof = token("proof", -2.06, 0.40, 3.39, 0.90, "checked proof", 23)
        cancel = token("cancelled", 2.06, 0.40, 3.39, 0.90, "cancelled", 23)
        self.go(25, FadeIn(proof, shift=RIGHT * 0.5))
        self.at("b", 2, -12)
        self.go(23, FadeIn(cap("or", 0, 0.40, PALE, fs=21)), FadeIn(cancel, shift=LEFT * 0.5))
        self.go(19, FadeIn(label("and", 0, -0.55, 24, MUTED)))
        self.at("b", 3, -5)
        self.go(
            22,
            FadeIn(
                tag("at least one checked proof", 0, -1.50, MINT, 6.00, 0.79, 25, False),
                shift=UP * 0.17,
            ),
        )
        self.go(
            24,
            FadeIn(note("Two cancellations alone cannot authorize a verdict.", -2.38, MUTED, 23)),
        )
        self.next_beat("c")
        self.go(18, FadeIn(title("Two independent investigations", 2.25, 36)))
        x = -4.35
        row = VGroup(
            cap("Raw reports", x, 0.68),
            *(glyph(k, x + (i - 2) * 0.71, -0.06, 0.58) for i, k in enumerate(CASES)),
        )
        clients = [
            VGroup(
                tag("Theory Questions", 2.31, 1.14, SKY, 4.12, 0.68, 24, False),
                label("Which other decisions matter?", 2.31, 0.39, 25, limit=6.9),
            ),
            VGroup(
                tag("Concrete investigation", 2.31, -0.77, GOLD, 4.83, 0.68, 24, False),
                label("Try two cancellations. Any proof?", 2.31, -1.52, 25, limit=6.9),
            ),
        ]
        roads = [
            routed(-2.51, -0.06, x2, y, c, 2.4)
            for x2, y, c in ((0.20, 1.14, SKY), (-0.14, -0.77, GOLD))
        ]
        self.go(25, FadeIn(clients[0][0], shift=RIGHT * 0.20))
        self.at("c", 1)
        self.go(20, FadeIn(clients[0][1]))
        self.at("c", 2)
        self.go(18, FadeIn(clients[1][0], shift=RIGHT * 0.2))
        self.at("c", 3, -20)
        self.go(18, FadeIn(clients[1][1]))
        self.at("c", 4, -16)
        self.go(16, cascade(row, 0.12))
        self.go(17, *(Create(path) for path in roads))
        self.send(*roads, n=23, color=PALE)
        self.next_beat("d")
        freeze = token("locked", 0, 2.09, 4.41, 0.84, "original rule", 25)
        self.go(22, FadeIn(freeze, shift=DOWN * 0.13))
        rows = [
            ("Builders", "Original rule", "Public interface", SKY),
            ("Evaluator", "Unseen tasks", "First attempt", ORANGE),
        ]
        wires = [routed(-3.2, y, -1.47, y, c, 2.6) for y, c in [(0.65, SKY), (-0.73, ORANGE)]]
        entries = []
        for j, (role, source, dest, col) in enumerate(rows):
            y = 0.65 - j * 1.38
            group = VGroup(
                label(role, -5.95, y, 28, col, "l", True),
                tag(source, 0.22, y, col, 3.39, 0.74, 23, False),
                wires[j],
            )
            entries.append(group[1])
            self.at("d", 1, (-18, 17)[j])
            self.go(24, cascade(group, step=0.16))
        recipient = VGroup(
            tag("Fresh user", 4.54, 0.02, MINT, 2.91, 0.92, 25, False),
            glyph("ask", 4.54, 1.17, 0.71),
        )
        paths = [routed(1.93, y, 3.09, 0.02, c, 2.8) for y, c in [(0.65, SKY), (-0.73, ORANGE)]]
        self.at("d", 2, -7)
        self.go(20, FadeIn(recipient), *(Create(path) for path in paths))
        self.send(paths[1], n=23, color=ORANGE)
        handoff = tag(rows[0][2], 0.22, 0.65, SKY, 3.39, 0.74, 22, False)
        self.at("d", 3, -9)
        self.go(17, FadeOut(entries[0], shift=UP * 0.08), FadeIn(handoff, shift=UP * 0.08))
        self.send(paths[0], n=24, color=SKY)
        self.go(
            18,
            FadeIn(
                note("Only the public interface and the task cross this boundary.", -2.09, PALE, 23)
            ),
        )
        self.finish()


def summary_table():
    xs = [-1.10, 1.90, 4.90]
    states = ["proof", "cancelled", "running"]
    words = [CASES[state]["none"]["code"] for state in states]
    cells = [[CASES[state][peer]["allow"] for state in states] for peer in ("none", "proof")]
    assert cells == [[True, False, False], [True, True, False]]
    columns = [token(k, x, 1.13) for k, x in zip(words, xs)]
    rows = [
        VGroup(
            label(s, -6.08, y, 25, PALE, "l", limit=3.12),
            *(answer(v, x, y) for x, v in zip(xs, row)),
        )
        for y, row, s in zip((0.1, -0.93), cells, ("Worker alone", "With a proof peer"))
    ]
    strings = ["".join(str(int(v)) for v in column) for column in zip(*cells)]
    return xs, columns, rows, strings


class Chapter03(Film):
    number = 3

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        root = tag("Publication rule", 0, 2.24, SKY, 3.57, 0.72, 24, False)
        xs = [-4.77, -1.59, 1.59, 4.77]
        paths = [routed(0, 1.88, x, 0.91, EDGE, 2.5, True) for x in xs]
        labels = [
            tag(f"Builder {i + 1}", x, 0.57, PALE if i == 0 else SKY, 2.34, 0.66, 21)
            for i, x in enumerate(xs)
        ]
        self.go(15, FadeIn(root))
        self.go(24, *(Create(w) for w in paths))
        self.go(27, cascade(labels))
        self.at("a", 1, -5)
        self.go(
            16,
            FadeIn(label("Raw statuses", xs[0], -0.39, 25, bold=True, limit=2.88)),
            paths[0].animate.set_color(PALE),
        )
        baseline = VGroup(
            *(glyph(name, xs[0] + (i - 2) * 0.526, -1.22, 0.458) for i, name in enumerate(CASES))
        )
        self.go(31, cascade(baseline, 0.23))
        self.go(16, FadeIn(cap("Control", xs[0], -2.23, PALE)))
        self.at("a", 2, -4)
        line1 = line(-2.87, -2.23, 0.20, -2.23, EDGE)
        line2 = line(2.98, -2.23, 6.11, -2.23, EDGE)
        self.go(
            23,
            *(path.animate.set_color(SKY) for path in paths[1:]),
            Create(line1),
            Create(line2),
            FadeIn(cap("Theory Birds", xs[2], -2.23, SKY)),
        )
        self.send(*paths[1:], n=31)
        self.at("a", 3, 13)
        unanswered = [glyph("ask", x, -1.22, 0.56) for x in xs[1:]]
        self.go(30, cascade(unanswered))
        keys = ["Probe", "Merge", "Receipt"]
        # Three small moving examples remain in place for comparison.
        examples = [
            (tag("0", xs[1] - 0.40, -1.22, ROSE, 0.68), tag("1", xs[1] + 0.40, -1.22, MINT, 0.68)),
            (
                glyph("proof", xs[2] - 0.82, -1.22, 0.48),
                glyph("cancelled", xs[2] - 0.24, -1.22, 0.48),
                pointer(xs[2] + 0.11, -1.22, xs[2] + 0.48, -1.22, SKY),
                glyph("proof", xs[2] + 0.86, -1.22, 0.48),
            ),
            (
                glyph("cancelled", xs[3] - 0.75, -1.22, 0.48),
                glyph("proof", xs[3] - 0.15, -1.22, 0.48),
                tag("#2", xs[3] + 0.67, -1.22, MINT, 0.79),
            ),
        ]
        for i, (name, example) in enumerate(zip(keys, examples)):
            x = xs[i + 1]
            self.at("b", i, -6)
            self.go(
                19,
                FadeIn(label(name, x, -0.39, 25, bold=True, limit=2.88), shift=UP * 0.10),
                FadeOut(unanswered[i]),
            )
            self.go(26, cascade(list(example), step=0.24))
            if i == 2:
                self.go(22, Create(halo(example[1], MINT, 0.060)))
        self.next_beat("c")
        raw = [token(k, (i - 2) * 2.54, 1.16, 2.30, 0.72, fs=21) for i, k in enumerate(CASES)]
        self.go(25, FadeIn(title("Five reports", 2.27)), cascade(raw))
        self.at("c", 1, -6)
        # One representative for each equivalence class.
        classes = ["proof", "cancelled", "blocked"]
        dest = [
            token(k, x, -1.08, 2.80, 0.84, fs=25) for k, x in zip(classes, (-5.08, -1.75, 3.06))
        ]
        self.go(23, FadeIn(cap("Three publication codes", 0, -2.24, SKY, fs=21)))
        channels = []
        for i, (k, o) in enumerate(zip(CASES, raw)):
            goal = classes.index(CASES[k]["none"]["code"])
            end = dest[goal]
            channels.append(
                routed(
                    o.get_x(),
                    o.get_bottom()[1],
                    end.get_x() + (0 if goal < 2 else 0.54 * (i - 3)),
                    end.get_top()[1],
                    COLORS[k],
                    2.65,
                    True,
                )
            )
        for i, delta in enumerate((0, 43)):
            self.at("c", 2, delta - 5)
            self.go(18, Create(channels[i]))
            self.go(16, FadeIn(dest[i], shift=DOWN * 0.13))
        self.at("c", 3, -7)
        self.go(37, LaggedStart(*(Create(t) for t in channels[2:]), lag_ratio=0.31))
        self.send(*channels[2:], color=ROSE, n=24)
        self.at("c", 4, -16)
        self.go(18, FadeIn(dest[2], shift=DOWN * 0.13))
        self.go(27, Create(halo(VGroup(*raw[2:]), ROSE, 0.125)))
        self.next_beat("d")
        xx, cols, rows, strings = summary_table()
        ask = title("Can two codes do the job?", 2.28, 37)
        self.go(23, FadeIn(ask), cascade(cols))
        lab = cap("Publish?", -6.08, 1.12, SKY, "l", 21)
        grid = VGroup(
            line(-6.07, 0.62, 6.21, 0.62),
            line(-6.07, -0.41, 6.21, -0.41),
            line(-6.07, -1.45, 6.21, -1.45),
        )
        self.at("d", 1, -11)
        self.go(20, FadeIn(lab), Create(grid))
        self.at("d", 2, -14)
        self.go(32, cascade(rows[0], step=0.25))
        first = halo(rows[0][1], MINT)
        self.go(23, Create(first))
        self.at("e", 0, -4)
        self.go(24, FadeOut(first), FadeIn(rows[1][0]), FadeIn(rows[1][1]))
        self.at("e", 1, -9)
        self.go(19, FadeIn(rows[1][2], shift=0.18 * UP))
        self.go(24, Indicate(cols[1], color=PALE, scale_factor=1.06))
        self.at("e", 2, -7)
        self.go(19, FadeIn(rows[1][3], shift=0.18 * UP))
        self.at("e", 3, -17)
        signatures = [code(s, x, -2.03, 34, c) for x, s, c in zip(xx, strings, (MINT, PALE, ROSE))]
        self.go(18, FadeIn(cap("Yes = 1    No = 0", -6.08, -2.03, MUTED, "l", 18)))
        for x, s in zip(xx, signatures):
            self.go(15, FadeIn(s, shift=DOWN * 0.21))
        self.at("e", 4, 4)
        self.go(
            20,
            FadeOut(ask, shift=0.12 * UP),
            FadeIn(title("Three distinct patterns", 2.28, 37, MINT), shift=0.12 * UP),
        )
        self.next_beat("f")
        self.go(
            23,
            FadeIn(cap("Lean  /  Publication.three", 0, 2.24, SKY, fs=21)),
            FadeIn(
                code(
                    "theorem three : release.Minimal decision := by",
                    0,
                    1.43,
                    27,
                    PAPER,
                    limit=12.02,
                )
            ),
        )
        self.at("f", 1, -12)
        sample = [token(k, -4.41, y) for k, y in zip(("running", "crashed"), (0.26, -0.96))]
        mid = token("blocked", -0.74, -0.35)
        group = [
            glyph(k, 2.11 + i * 0.69, -0.35, 0.55)
            for i, k in enumerate(["proof", "cancelled", "proof"])
        ]
        wires = [
            routed(-3.13, o.get_y(), -2.02, -0.35, COLORS[k])
            for k, o in zip(("running", "crashed"), sample)
        ]
        self.go(19, cascade(sample))
        self.go(21, *(Create(r) for r in wires), FadeIn(mid))
        self.at("f", 2, -10)
        self.go(
            21,
            FadeIn(label("+", 1.20, -0.35, 31, PALE)),
            cascade(group),
            FadeIn(code("…", 4.22, -0.35, 29, PALE)),
            FadeIn(answer(False, 5.48, -0.35)),
        )
        self.go(18, FadeIn(cap("Any finite list", 3.17, -1.06, SKY)))
        self.at("f", 3, -8)
        self.go(
            21,
            FadeIn(
                note(
                    "Two tests separate the classes. All peer lists respect them.", -2.24, MINT, 24
                )
            ),
        )
        self.finish()


def packet(x, y, color):
    sheets = [
        box(x + off, y + off, 0.78, 0.85, shade(color, 0.10), color, 0.054, 1.9)
        for off in (0.08, 0, -0.08)
    ]
    bars = [
        line(
            x - 0.30,
            y + 0.12 - 0.169 * i,
            x + 0.14 - (i == 2) * 0.17,
            y + 0.12 - 0.169 * i,
            color,
            2,
        )
        for i in range(3)
    ]
    return VGroup(*sheets, *bars)


class Chapter04(Film):
    number = 4

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        items = ["Raw", "Probe", "Merge", "Receipt"]
        packets = [
            VGroup(packet(x, 1.62, SKY), label(name, x, 0.73, 25, PALE, bold=True))
            for x, name in zip((-4.65, -1.55, 1.55, 4.65), items)
        ]
        self.go(32, cascade(packets, 0.18))
        self.go(20, cascade([glyph("locked", o.get_x() + 0.49, 1.98, 0.49) for o in packets]))
        lo = cap("Client packet", -6.21, -0.37, MINT, "l")
        self.at("a", 1, -12)
        self.go(18, FadeIn(lo), Create(line(-6.19, 0.18, 6.20, 0.18)))
        goods = [
            tag(s, x, -0.37, MINT, w, 0.70, 23, False)
            for s, x, w in [
                ("Compiled Lean", -2.06, 3.38),
                ("Theorem list", 1.58, 3.22),
                ("Task", 4.87, 2.42),
            ]
        ]
        self.go(22, FadeIn(goods[0], shift=UP * 0.20))
        self.at("a", 2, -8)
        self.go(28, cascade(goods[1:], 0.6))
        self.at("a", 3, -8)
        self.go(
            26,
            FadeIn(cap("Kept separate", -6.21, -1.76, ORANGE, "l")),
            FadeIn(tag("Author notes", -2.06, -1.76, ORANGE, 3.38, 0.7, 23, False)),
            FadeIn(tag("Proof source", 1.58, -1.76, ORANGE, 3.22, 0.7, 23, False)),
        )
        self.next_beat("b")
        self.go(17, FadeIn(tag("Theory Frogs", 0, 2.23, MINT, 3.78, 0.76, 26, False)))
        self.go(19, FadeIn(title("Try the published interface", 1.22, 34)))
        self.at("b", 1, -12)
        self.go(
            19,
            FadeIn(note("Preserve the first attempt before giving any hints.", -2.24, MUTED, 24)),
        )
        self.at("b", 2, -8)
        self.go(16, FadeIn(token("cancelled", -2.55, 0.09, 3, 0.83, fs=25), shift=RIGHT * 0.17))
        self.go(16, Create(pointer(-0.86, 0.09, 0.86, 0.09, SKY, 3.5, 0.18)))
        self.go(17, FadeIn(token("proof", 2.55, 0.09, 3, 0.83, fs=25), shift=RIGHT * 0.17))
        self.at("b", 3, -7)
        self.go(
            21,
            FadeIn(answer(False, -2.55, -1)),
            FadeIn(answer(True, 2.55, -1)),
            FadeIn(label("when?", 0, -1, 25, GOLD, bold=True)),
        )
        self.next_beat("c")
        heads = [
            panel_heading(s, x, 2.02, w, fs=18)
            for s, x, w in [
                ("Other workers", -4.35, 3.90),
                ("With cancellation", -0.95, 2.71),
                ("With proof", 2.06, 2.50),
                ("Gain?", 5.07, 2.22),
            ]
        ]
        self.go(16, cascade(heads))
        for i, (desc, peer, idx, offset) in enumerate(
            [
                ("Any blocker", "crashed", 0, 20),
                ("Proof, no blocker", "proof", 1, 5),
                ("All cancelled", "cancelled", 4, -16),
            ]
        ):
            y = 0.94 - i * 1.17
            results = [CASES[k][peer]["allow"] for k in ("cancelled", "proof")]
            new = not results[0] and results[1]
            row = [
                label(desc, -6.11, y, 25, PALE, "l", limit=3.63),
                *(answer(a, x, y) for a, x in zip(results, (-0.95, 2.06))),
                tag("yes" if new else "no", 5.07, y, MINT if new else MUTED, 1.57, 0.64, 24, False),
            ]
            self.at("c", idx, offset)
            self.go(33, cascade(row, 0.32))
            if i == 0:
                self.go(19, FadeIn(line(-6.24, 0.36, 6.16, 0.36)))
            elif i == 1:
                self.at("c", 2, -15)
                self.go(24, Create(halo(VGroup(*row[1:3]), MINT, 0.09)))
                self.go(14, FadeIn(line(-6.24, -0.81, 6.16, -0.81)))
            else:
                self.go(19, Create(halo(VGroup(*row), GOLD, 0.14)))
        self.next_beat("d")
        self.go(22, FadeIn(title("4 of 4 clients proved the rule", 2.26, 36, MINT)))
        # These are actual client theorem names, checked against the axiom audit by facts.py.
        names = ["Pine.gainIff", "Lime.gain_iff", "Ash.strict_gain", "Cedar.gain_iff"]
        row = [
            VGroup(glyph("proof", x, 1.34, 0.66), code(s, x, 0.69, 17, PALE, limit=2.92))
            for x, s in zip((-4.79, -1.60, 1.60, 4.79), names)
        ]
        self.go(32, cascade(row, 0.32))
        self.at("d", 1, -12)
        focus = halo(row[2], ORANGE, 0.13)
        self.go(17, Create(focus))
        self.go(18, FadeIn(code("Ash.block_cons", -3.30, -0.45, 25, ORANGE)))
        self.at("d", 2, -9)
        self.go(
            20,
            FadeIn(code("Candidate.block_cons", 2.77, -0.45, 25, SKY)),
            FadeIn(label("=", -0.76, -0.45, 30)),
        )
        self.at("d", 3, -7)
        self.go(
            18,
            FadeIn(
                note(
                    "The theorem already existed. Its name was missing from the guide.",
                    -1.42,
                    PALE,
                    23,
                )
            ),
        )
        self.at("d", 4, -16)
        self.go(
            21,
            FadeIn(
                tag(
                    "Compare the guide with the Lean exports.",
                    0,
                    -2.30,
                    MINT,
                    8.71,
                    0.66,
                    23,
                    False,
                ),
                shift=UP * 0.12,
            ),
        )
        self.finish()


def proof_lines():
    # Keep the checked source verbatim. Account for Pango dropping leading whitespace.
    groups = []
    for i, source in enumerate(DATA["proof"]):
        s = source.lstrip()
        n = len(source) - len(s)
        y = 1.13 - 0.565 * i
        row = code(s, -5.78 + n * 0.15, y, 18.05, PALE, "l", 11.99 - n * 0.15)
        groups.append(VGroup(code(str(i + 1), -6.12, y, 16, MUTED), row))
    return groups


class Chapter05(Film):
    number = 5

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        save = tag("First attempt saved", 0, 2.18, MINT, 4.52, 0.68, 22, False)
        self.go(18, FadeIn(save))
        self.at("a", 1, -12)
        top = title("Can we still tell if anyone is running?", 2.18, 36)
        self.go(21, FadeOut(save, shift=0.12 * UP), FadeIn(top, shift=0.12 * UP))
        left = [
            token(kind, -4.59, y, 2.97, 0.83, fs=25)
            for kind, y in zip(("running", "crashed"), (0.76, -1.03))
        ]
        paths = [routed(-3.10, m.get_y(), -1.42, -0.135, c, 3) for m, c in zip(left, (GOLD, ROSE))]
        blocked = token("blocked", 0, -0.135, 2.84, 0.85, fs=26)
        self.at("a", 2, -12)
        self.go(29, cascade(left, 0.46))
        self.go(18, *(Create(path) for path in paths))
        self.at("a", 3, -6)
        self.send(*paths, n=19, color=PALE)
        self.go(15, FadeIn(blocked, scale=0.87))
        self.at("b", 0, -5)
        arrow = pointer(1.47, -0.135, 2.74, -0.135, SKY, 3.8, 0.18)
        decoder = VGroup(
            box(3.43, -0.135, 1.30, 1.18, shade(SKY), SKY, 0.26), code("f", 3.43, -0.135, 43, PAPER)
        )
        self.go(15, Create(arrow))
        self.go(18, FadeIn(decoder, scale=0.85))
        self.at("b", 1, -9)
        self.go(
            19,
            Create(pointer(4.14, -0.135, 4.75, -0.135, SKY)),
            FadeIn(glyph("ask", 5.37, -0.135, 0.85)),
        )
        self.at("b", 2, -18)
        self.go(17, FadeIn(tag("peers = []", 0, -2.14, PALE, 2.86, 0.62, 22)))
        self.next_beat("b", 3, frames=12, delta=-7)
        self.go(18, FadeIn(title("No other workers", 2.16, 35)))
        for i, k in enumerate(("running", "crashed")):
            y = 0.81 - i * 1.52
            rec = CASES[k]["none"]
            self.go(
                22,
                cascade(
                    [
                        token(k, -4.75, y),
                        pointer(-3.32, y, -2.20, y, SKY),
                        code(f"f ({rec['code']})", -0.36, y, 29, PALE),
                        label("=", 1.88, y, 32),
                        code(str(rec["wait"]).lower(), 3.21, y, 29, GOLD if not i else PALE),
                        lamp(rec["wait"], 5.17, y),
                    ],
                    0.14,
                ),
            )
        self.at("b", 4, 1)
        self.go(
            22,
            Create(
                halo(
                    VGroup(*[code("f (blocked)", -0.36, y, 29) for y in (0.81, -0.71)]), ROSE, 0.17
                )
            ),
            FadeIn(note("One input cannot have two outputs.", -2.03, ROSE, 27)),
        )
        self.next_beat("c")
        src = editor(0, 0.52, 12.88, 4.05, "Lean   /   TheoryLab/Publication.lean")
        rows = proof_lines()
        self.go(17, FadeIn(src, shift=UP * 0.10))
        self.go(23, cascade(rows, 0.13))
        marker = box(-6.31, 1.13, 0.052, 0.39, SKY, SKY, 0.024, 0)
        self.go(14, FadeIn(marker))
        annotations = [
            note(s, -2.17, c, 25)
            for s, c in [
                ("h says that equal codes always give equal waiting answers.", SKY),
                ("Use the reports running and crashed.", PALE),
                ("rfl proves their codes match.  [] means no peers.", GOLD),
                ("The alleged equality reduces to true = false.", ROSE),
            ]
        ]
        for j, (index, message) in enumerate(zip((1, 2, 2, 3), annotations)):
            self.at("c", j + 1, -9)
            moves = [
                marker.animate.move_to(p(-6.31, rows[index].get_y())),
                FadeIn(message, shift=UP * 0.11),
            ]
            if j:
                moves.append(FadeOut(annotations[j - 1], shift=UP * 0.10))
            self.go(15, *moves)
            if j == 2:
                target = rows[2][1].get_right()[0]
                self.go(
                    17,
                    Create(
                        line(
                            target - 1.03,
                            rows[2].get_y() - 0.205,
                            target + 0.02,
                            rows[2].get_y() - 0.205,
                            GOLD,
                            3,
                        )
                    ),
                )
            if j == 3:
                self.go(19, Create(halo(rows[3][1], MINT, 0.085)))
        self.next_beat("d")
        self.go(15, FadeIn(title("Split just one code", 2.31, 35)))
        src = token("blocked", -4.57, 0.14, 2.90, 0.82, fs=25)
        strands = [
            routed(-3.12, 0.14, -1.43, y, c, 2.70) for c, y in zip((GOLD, ROSE), (0.89, -0.61))
        ]
        dest = [
            token(k, 0, y, 2.86, 0.81, fs=25) for k, y in zip(("waiting", "veto"), (0.89, -0.61))
        ]
        self.go(16, FadeIn(src))
        self.go(21, *(Create(w) for w in strands))
        self.go(16, cascade(dest))
        self.at("d", 1, -6)
        desc = [
            label(s, 2.16, y, 25, c, "l", limit=4.12)
            for s, y, c in [("running", 0.89, GOLD), ("crashed or refuted", -0.61, ROSE)]
        ]
        self.go(26, cascade(desc, 0.3))
        self.go(17, FadeIn(note("Keep proof and cancelled unchanged.", -1.96, PALE, 25)))
        self.at("d", 2, -9)
        self.go(18, Create(halo(desc[1], ROSE, 0.17)))
        self.at("d", 3, -9)
        self.go(
            18,
            FadeIn(note("To identify a refutation, separate these two as well.", -2.52, ROSE, 23)),
        )
        self.next_beat("e")
        self.go(17, FadeIn(title("Recover the original decision", 2.22, 35)))
        view = ["proof", "cancelled", "waiting", "veto"]
        old = ["proof", "cancelled", "blocked"]
        start = [token(k, x, 0.95, 2.57, 0.76) for k, x in zip(view, (-4.75, -1.60, 1.60, 4.75))]
        out = [token(k, x, -1.00, 2.57, 0.76) for k, x in zip(old, (-4.75, -1.60, 3.175))]
        roads = [
            routed(m.get_x(), 0.57, out[min(i, 2)].get_x(), -0.62, COLORS[k], 2.7, True)
            for i, (m, k) in enumerate(zip(start, view))
        ]
        self.go(16, cascade(start))
        self.go(19, *(Create(r) for r in roads))
        self.go(14, cascade(out))
        self.go(16, FadeIn(code("eraseWait (view x) = decision x", 0, -2.14, 25, SKY)))
        self.next_beat("e", 2, frames=12)
        self.go(
            16,
            FadeIn(cap("Fifth client   /   Combined interface", 0, 2.29, MINT, fs=21)),
            FadeIn(code("Birch.merge_correct", 0, 1.57, 28, PAPER)),
        )
        blocks = [
            VGroup(
                box(-4.94, y, 2.30, 0.98),
                *(glyph(k, -4.94 + (j - 1) * 0.65, y, 0.51) for j, k in enumerate(row)),
            )
            for y, row in (
                (0.46, ["proof", "cancelled", "proof"]),
                (-0.95, ["cancelled", "crashed", "running"]),
            )
        ]
        self.go(23, cascade(blocks))
        self.at("e", 3, -15)
        self.go(
            24,
            *(Create(routed(-3.78, b.get_y(), -1.89, -0.25, SKY, 2.7)) for b in blocks),
            FadeIn(token("waiting", -0.42, -0.25, 2.92, 0.81, fs=24)),
        )
        self.at("e", 4, -11)
        self.go(17, *(Create(routed(1.04, -0.25, 2.54, y, SKY, 2.7)) for y in (0.46, -0.95)))
        self.go(
            20,
            cascade(
                [
                    label("Publish?", 3.49, 0.46, 24),
                    label("Waiting?", 3.49, -0.95, 24),
                    answer(False, 5.38, 0.46),
                    lamp(True, 5.38, -0.95),
                ]
            ),
        )
        self.go(
            19, FadeIn(note("The result holds for every finite list of groups.", -2.16, MUTED, 24))
        )
        self.finish()


def dot_rows(count, centerx, centery, c):
    """A literal state-count diagram, up to 64 squares per row."""
    dx = 0.083
    height = (count - 1) // 64
    rows = []
    for i in range(height + 1):
        m = min(64, count - i * 64)
        points = VMobject(stroke_width=0, fill_color=c, fill_opacity=0.93)
        y = centery + (height / 2 - i) * dx
        for j in range(m):
            x = centerx + (j - (m - 1) / 2) * dx
            r = dx * 0.347
            points.start_new_path(p(x - r, y - r))
            points.add_points_as_corners(
                [p(x + r, y - r), p(x + r, y + r), p(x - r, y + r), p(x - r, y - r)]
            )
        rows.append(points)
    return rows


class Chapter06(Film):
    number = 6

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        supplied = tag("Supplied", 0, 2.1, PALE, 2.70, 0.69, 22, False)
        q = label("Should the supervisor display a waiting light?", 0, 1.21, 29, PAPER, limit=11.30)
        self.go(20, FadeIn(supplied), FadeIn(q, shift=UP * 0.10))
        self.go(24, FadeIn(lamp(True, -1, 0.21)), FadeIn(lamp(False, 1, 0.21)))
        self.at("a", 1, -16)
        self.wipe(15)
        self.go(18, FadeIn(title("Same facts, separate investigations", 2.27, 34)))
        agents = [
            tag(s, x, 1.05, c, 4.76, 0.81, 26, False)
            for s, x, c in [("Theory Questions", -3.40, SKY), ("Brainstorm", 3.40, ORANGE)]
        ]
        paths = [routed(x, 0.63, 0, -0.47, c, 2.6, True) for x, c in [(-3.4, SKY), (3.4, ORANGE)]]
        self.go(17, FadeIn(agents[0]))
        self.at("a", 2, -8)
        self.go(18, FadeIn(agents[1]))
        self.at("a", 3, -7)
        self.go(24, *(Create(path) for path in paths))
        self.send(*paths, n=20, color=PALE)
        self.at("a", 4, -11)
        self.go(
            20,
            FadeIn(label("What if we can’t read", 0, -0.94, 36, PAPER, bold=True), shift=0.12 * UP),
        )
        self.go(
            19,
            FadeIn(
                label("the worker records again?", 0, -1.74, 36, MINT, bold=True), shift=0.12 * UP
            ),
        )
        self.next_beat("b")
        self.go(20, FadeIn(token("proof", -4.37, 2.17, 3.55, 0.74, "fixed proof", 24)))
        names = ["Alice", "Ben", "Cora"]
        xs = [-4.34, -1.17, 2.00]
        self.at("b", 1, -9)
        people = [tag(s, x, 0.57, GOLD, 2.43, 0.88, 27, False) for x, s in zip(xs, names)]
        self.go(25, cascade(people, 0.31))
        self.go(21, FadeIn(note("Each worker must acknowledge cancellation.", -1.42, MUTED, 24)))
        self.at("b", 2, -13)
        self.go(21, FadeIn(tag("Exactly once", 2.95, 2.17, SKY, 3.74, 0.72, 24, False)))
        self.go(21, FadeIn(cap("Left", 5.04, 1.41)), Create(ring(5.04, 0.57, 0.60, SKY, 2.7)))
        count = code("3", 5.04, 0.57, 40, PAPER)
        self.go(15, FadeIn(count))
        self.at("b", 3, -18)
        for i in range(3):
            new = code(str(2 - i), 5.04, 0.57, 40, MINT if i == 2 else PAPER)
            self.go(
                17,
                FadeOut(people[i], shift=UP * 0.12),
                FadeIn(tag(names[i], xs[i], 0.57, MINT, 2.43, 0.88, 27, False), shift=UP * 0.12),
                FadeIn(glyph("proof", xs[i], -0.34, 0.54)),
                FadeOut(count, shift=DOWN * 0.17),
                FadeIn(new, shift=DOWN * 0.17),
            )
            self.hold(6)
            count = new
        self.go(22, FadeIn(tag("Publish", 5.04, -0.85, MINT, 2.07, 0.68, 24, False), scale=0.87))
        self.next_beat("c")
        # A synchronized retry in two histories. Names stay fixed even when count information fails.
        ys = [0.64, -0.89]
        xx = [-3.59, -1.22, 1.14]
        heads = [panel_heading(s, x, 1.79, 2.03, PALE, 19) for s, x in zip(names, xx)]
        root = cap("Same proof    /    Retries allowed", 0, 2.46, ORANGE, fs=20)
        self.go(17, FadeIn(root), cascade(heads))
        rows = [[tag("due", x, y, GOLD, 1.88, 0.75, 24) for x in xx] for y in ys]
        self.go(
            18,
            *(cascade(row) for row in rows),
            FadeIn(cap("I", -5.68, ys[0], MUTED, fs=24)),
            FadeIn(cap("II", -5.68, ys[1], MUTED, fs=24)),
        )

        def received(i, j):
            return tag("done", xx[j], ys[i], MINT, 1.88, 0.75, 24)

        for i in range(2):
            self.at("c", i + 1, 3)
            new = received(i, i)
            self.go(18, FadeOut(rows[i][i], shift=DOWN * 0.15), FadeIn(new, shift=DOWN * 0.15))
            rows[i][i] = new
        self.at("c", 3, -12)
        counts = [tag("2 left", 4.41, y, PALE, 2.60, 0.78, 25, False) for y in ys]
        self.go(23, FadeIn(panel_heading("Outstanding", 4.41, 1.79, 2.88)), cascade(counts))
        self.at("d", 0, -12)
        mark = halo(VGroup(rows[0][0], rows[1][0]), ORANGE, 0.135)
        msg = note("Alice sends the same message to both.", -2.23, ORANGE, 25)
        self.go(17, Create(mark), FadeIn(msg))
        self.at("d", 1, -15)
        entered = received(1, 0)
        still = tag("1 left", 4.41, ys[1], PALE, 2.60, 0.78, 25, False)
        self.go(19, Indicate(rows[0][0], scale_factor=1.09, color=MINT))
        comparison_note = note("Already counted above. A new reply below.", -2.23, ORANGE, 25)
        self.go(
            17,
            FadeOut(rows[1][0], shift=DOWN * 0.12),
            FadeIn(entered, shift=DOWN * 0.12),
            FadeOut(counts[1]),
            FadeIn(still),
            FadeOut(msg),
            FadeIn(comparison_note),
        )
        self.at("d", 2, -13)
        nxt = halo(VGroup(rows[0][2], rows[1][2]), SKY, 0.135)
        new_msg = note("Cora replies to both.", -2.23, SKY, 25)
        self.go(15, ReplacementTransform(mark, nxt), FadeOut(comparison_note), FadeIn(new_msg))
        after = [
            tag(s, 4.41, y, c, 2.60, 0.78, 24, False)
            for s, y, c in zip(("1 left", "0 left"), ys, (GOLD, MINT))
        ]
        self.go(
            17,
            *(FadeOut(row[2], shift=DOWN * 0.12) for row in rows),
            *(FadeIn(received(i, 2), shift=DOWN * 0.12) for i in (0, 1)),
            FadeOut(still),
            FadeOut(counts[0]),
            *(FadeIn(a) for a in after),
        )
        self.at("d", 3, -8)
        ben = halo(rows[0][1], GOLD, 0.11)
        self.go(
            18,
            FadeOut(nxt),
            Create(ben),
            FadeOut(new_msg),
            FadeIn(note("Only the first history still needs Ben.", -2.23, PALE, 25)),
        )
        self.at("d", 4, -13)
        assert [x[-1] for x in DATA["controls"][:2]] == [False, True]
        self.go(
            16, FadeOut(after[1]), FadeIn(tag("Publish", 4.41, ys[1], MINT, 2.60, 0.78, 24, False))
        )
        self.next_beat("e")
        self.go(22, FadeIn(title("Remember who is missing", 2.25, 36)))
        sets = [
            tag(s, x, 1.05, c, 3.82, 0.76, 22)
            for s, x, c in [("{Ben, Cora}", -3.28, GOLD), ("{Alice, Cora}", 3.28, SKY)]
        ]
        self.go(22, cascade(sets, 0.31))
        self.at("e", 1, -12)
        self.go(18, FadeIn(note("Deliver the missing messages of one set.", 0.01, PALE, 24)))
        self.go(21, FadeIn(tag("Ben and Cora reply", 0, -0.83, SKY, 4.40, 0.70, 23, False)))
        self.go(
            18,
            FadeIn(tag("Ready", -3.28, -1.93, MINT, 3.82, 0.75, 23, False)),
            FadeIn(tag("Alice still due", 3.28, -1.93, GOLD, 3.82, 0.75, 23, False)),
        )
        self.next_beat("e", 2, frames=12, delta=-13)
        self.go(
            16,
            FadeIn(title("10 outstanding workers", 2.33, 34)),
            FadeIn(line(0, 1.73, 0, -1.69, EDGE)),
        )
        self.go(
            15,
            FadeIn(cap("Exactly once", -3.24, 1.44, SKY, fs=20)),
            FadeIn(cap("Retries allowed", 3.24, 1.44, GOLD, fs=20)),
        )
        self.at("e", 3, -16)
        self.go(
            18,
            FadeIn(code("n + 1 = 11", -3.24, 0.60, 34, PAPER)),
            FadeIn(dot_rows(11, -3.24, -0.67, SKY)[0]),
        )
        self.at("e", 4, -12)
        self.go(15, FadeIn(code("2ⁿ = 1,024", 3.24, 0.60, 34, PAPER)))
        self.go(36, cascade(dot_rows(1024, 3.24, -0.67, GOLD), step=0.068, shift=0.09 * UP))
        self.go(
            17,
            FadeIn(note("Minimum memory states  ·  fixed proof, no rereading", -2.23, MUTED, 24)),
        )
        self.finish()


class Chapter07(Film):
    number = 7

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        editorbg = editor(0, 0.35, 12.43, 4.35, "Evaluation package   /   Lean 4.36.0")
        cmd = code("make verify", -5.67, 1.19, 32, MINT, "l")
        self.go(15, FadeIn(editorbg))
        self.go(27, ShowIncreasingSubsets(cmd), rate_func=linear)
        self.at("a", 1, -15)
        reports = DATA["counts"]
        self.go(
            18,
            FadeIn(
                code(
                    f"{reports['axioms']} library claims    {reports['portfolio-axioms']} portfolio claims",
                    -5.67,
                    0.43,
                    23,
                    PALE,
                    "l",
                )
            ),
        )
        self.go(
            22,
            FadeIn(
                code(
                    "progress_lost : ¬ progress.Adequate decision",
                    -5.67,
                    -0.32,
                    23,
                    SKY,
                    "l",
                    11.36,
                )
            ),
        )
        self.at("a", 2, -12)
        self.go(21, FadeIn(code("depends on axioms: [propext]", -5.67, -1.08, 23, GOLD, "l")))
        self.go(
            18, FadeIn(note("Each proof has a type and a list of dependencies.", -2.37, MUTED, 24))
        )
        self.next_beat("b")
        self.go(20, FadeIn(title("What did the proof assume?", 2.3, 36)))
        promise = tag("Exactly once", -4.17, 0.49, SKY, 3.81, 0.88, 27, False)
        conclusion = tag("A counter suffices", 3.86, 0.49, MINT, 4.72, 0.88, 26, False)
        self.go(18, FadeIn(promise, shift=0.22 * RIGHT))
        self.at("b", 1, 2)
        implication = pointer(-2.01, 0.49, 1.24, 0.49, SKY, 3.4, 0.17)
        self.go(18, Create(implication), FadeIn(cap("Lean", -0.41, 0.93, SKY)))
        self.go(16, FadeIn(conclusion))
        self.at("b", 2, -10)
        transport = tag("Actual transport", -4.17, -1.75, ORANGE, 4.18, 0.79, 24, False)
        self.go(20, FadeIn(transport))
        self.at("b", 3, -6)
        self.go(
            25,
            Create(pointer(-4.17, -1.28, -4.17, -0.07, ORANGE, 3.1, 0.16)),
            FadeIn(glyph("ask", -3.66, -0.66, 0.52)),
        )
        self.go(
            18,
            FadeIn(
                label("Where is delivery guaranteed?", -1.42, -1.75, 24, ORANGE, "l", limit=7.21)
            ),
        )
        self.finish()


def constellation(x, y, factor=1):
    """Cover plate. The five report symbols occupy one inclined orbit."""
    o = VGroup()
    for i in range(24, 0, -1):
        radius = 3.82 * (i / 24)
        o.add(disc(0, 0, radius, shade(SKY, 0.125 * (1 - i / 24) ** 1.4)))
    for i in range(29):
        r = 2.57 + (i % 7) * 0.207
        angle = TAU * (i * 13 % 29) / 29
        o.add(
            disc(
                r * np.cos(angle),
                r * np.sin(angle),
                0.013 + (i % 3) * 0.008,
                shade(PALE, 0.27 + 0.08 * (i % 4)),
            )
        )
    for r in [0.71, 1.66, 2.52, 3.37]:
        o.add(ring(0, 0, r, shade(SKY, 0.255), 1.2))
    o.add(line(-3.17, -1.34, 3.17, 1.34, EDGE, 1.4), line(-1.37, 3.25, 1.37, -3.25, EDGE, 1.4))
    tilted = Ellipse(width=6.65, height=3.50, color=SKY, stroke_width=2.6).rotate(0.74)
    cross = Ellipse(width=5.81, height=2.39, color=shade(SKY, 0.73), stroke_width=1.6).rotate(-0.47)
    o.add(tilted, cross)
    for i in range(12):
        b = tilted.point_from_proportion(i / 12)
        o.add(disc(*b[:2], 0.04, PAPER))
    o.add(disc(0, 0, 0.76, ORANGE), ring(0, 0, 0.92, ORANGE, 1.6))
    for k, i in zip(CASES, [0.04, 0.26, 0.45, 0.67, 0.82]):
        b = tilted.point_from_proportion(i)
        o.add(
            disc(*b[:2], 0.50, INK), ring(*b[:2], 0.50, COLORS[k], 2.2), glyph(k, *b[:2], size=0.82)
        )
    for i in (0.015, 0.42, 0.71):
        b = cross.point_from_proportion(i)
        o.add(disc(*b[:2], 0.075, ORANGE))
    return o.scale(factor, about_point=ORIGIN).shift(p(x, y))


class Chapter08(Film):
    number = 8

    def construct(self):
        self.begin()
        self.at("a", 0, -6)
        self.go(18, FadeIn(title("Keep the original contract", 2.22, 35)))
        docs = [
            VGroup(packet(x, 0.75, c), label(s, x, -0.16, 24, c, bold=True, limit=3.8))
            for x, s, c in [
                (-4.42, "Original theorem", SKY),
                (0, "Counterexample", ORANGE),
                (4.42, "New test", MINT),
            ]
        ]
        self.go(17, FadeIn(docs[0]))
        self.go(23, Create(pointer(-3.49, 0.75, -0.91, 0.75, SKY, 2.6, 0.15)))
        self.at("a", 1, -16)
        self.go(21, FadeIn(docs[1], shift=0.13 * UP))
        self.go(21, Create(pointer(0.91, 0.75, 3.49, 0.75, MINT, 2.6, 0.15)))
        self.at("a", 2, -12)
        prog = code(
            "$theory-builder resume=runs/example/study evolutions=1",
            0,
            -1.43,
            24,
            MINT,
            limit=12.48,
        )
        self.go(27, ShowIncreasingSubsets(prog), rate_func=linear)
        self.at("a", 3, -13)
        self.go(18, FadeIn(docs[2], shift=0.13 * UP))
        self.go(21, FadeIn(note("One more generation of independent attempts", -2.24, MUTED, 24)))
        self.next_beat("b")
        self.go(18, FadeIn(cap("Extension   /   withdrawal", 0, 2.27, ORANGE, fs=21)))
        self.at("b", 1, -14)
        people = [
            glyph(k, x, 0.95, 1.04)
            for k, x in zip(("proof", "proof", "cancelled"), (-1.56, 0, 1.56))
        ]
        self.go(22, cascade(people, 0.18))
        self.go(
            20,
            FadeOut(people[0], shift=UP * 0.58),
            people[1].animate.shift(0.78 * LEFT),
            people[2].animate.shift(0.78 * LEFT),
        )
        self.at("b", 2, -9)
        self.go(22, FadeIn(title("Could we still publish", -0.56, 41), shift=UP * 0.16))
        self.go(22, FadeIn(title("if any one worker left?", -1.42, 41, SKY), shift=UP * 0.16))
        self.next_beat("c")
        heads = [
            panel_heading(s, x, 2.11, w, fs=19)
            for s, x, w in [
                ("Current group", -3.03, 5.91),
                ("Before", 1.34, 2.34),
                ("After exit", 4.72, 2.59),
            ]
        ]
        self.go(15, cascade(heads))
        peers = ("cancelled", "proof")
        rows = [
            (
                token("proof", -4.63, y),
                token(k, -1.45, y),
                answer(CASES[k]["proof"]["allow"], 1.34, y),
            )
            for k, y in zip(peers, (0.87, -0.57))
        ]
        self.go(24, cascade(rows[0]))
        self.at("c", 1, -16)
        self.go(26, cascade(rows[1]))
        self.at("c", 2, -17)
        focus = halo(VGroup(rows[0][0], rows[1][0]), ORANGE, 0.11)
        self.go(16, Create(focus))
        crossed = [
            line(-5.76, row[0].get_y() - 0.25, -3.50, row[0].get_y() + 0.25, ORANGE, 3.8)
            for row in rows
        ]
        self.go(
            17,
            *(row[0].animate.set_opacity(0.32) for row in rows),
            *(Create(s) for s in crossed),
            FadeOut(focus),
        )
        self.at("c", 3, -14)
        self.go(
            22,
            cascade(
                [
                    answer(CASES[k]["none"]["allow"], 4.72, row[1].get_y())
                    for row, k in zip(rows, peers)
                ]
            ),
        )
        self.go(
            16,
            FadeIn(
                note(
                    "One withdrawal is safe with two or more proofs and no blockers.",
                    -2.07,
                    MINT,
                    25,
                )
            ),
        )
        self.next_beat("d")
        orrery = constellation(4.09, 0.02, 0.71)
        self.go(23, FadeIn(orrery, scale=0.82))
        text1 = label("Find two cases", -6.09, 1.59, 39, PAPER, "l", True, limit=7.21)
        text2 = label("with the same code.", -6.09, 0.84, 39, SKY, "l", True, limit=7.21)
        self.go(21, FadeIn(text1, shift=UP * 0.16))
        self.go(21, FadeIn(text2, shift=UP * 0.16))
        self.until("d", 2, *orbit_motion(orrery), delta=-9)
        self.go(24, FadeIn(code("$theory-builder target=lean", -6.09, -0.30, 24, MINT, "l", 7.20)))
        self.until("d", 3, *orbit_motion(orrery), delta=-21)
        self.go(
            23,
            FadeIn(label("Which future decision tells", -6.09, -1.33, 30, PAPER, "l", limit=7.02)),
        )
        self.go(19, FadeIn(label("them apart?", -6.09, -1.93, 30, PAPER, "l")))
        self.go(self.limit - self.tick - 31, *orbit_motion(orrery))
        self.finish()


class Cover(Scene):
    """Original video poster, kept separate from the eight timed chapters."""

    def construct(self):
        self.camera.background_color = INK
        self.add(*cover_art())
        self.wait(1)


def cover_art():
    return [
        constellation(3.55, 0.18, 0.98),
        orbit(-5.84, 2.81, 0.50),
        cap("Lean Theory    /    A worked study", -5.15, 2.81, PALE, "l", 19, 6.17),
        label("Theory", -6.17, 1.23, 74, PAPER, "l", True, limit=6.9),
        label("Builder", -6.17, 0.04, 74, PAPER, "l", True, limit=6.9),
        label("in Lean", -6.17, -1.14, 74, SKY, "l", True, limit=6.9),
        line(-6.14, -2.27, -0.86, -2.27, EDGE),
        code("$theory-builder target=lean", -6.16, -2.8, 23, MINT, "l", 6.9),
    ]


def orbit_motion(art):
    # The last three satellites occupy the cross orbit. Move each a short arc.
    cross = art[24 + 29 + 4 + 2 + 1]
    result = []
    origin = getattr(art, "arc", 0.0)
    for body, start in zip(art[-3:], (0.015, 0.42, 0.71)):
        a = origin + start
        result.append(
            UpdateFromAlphaFunc(
                body, lambda o, t, a=a: o.move_to(cross.point_from_proportion((a + 0.135 * t) % 1))
            )
        )
    art.arc = origin + 0.135
    return result

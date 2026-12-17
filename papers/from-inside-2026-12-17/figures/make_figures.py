"""Draws the pictures of this release as SVG. No library is needed: python make_figures.py"""
from pathlib import Path

HERE = Path(__file__).parent
INK, DIM, PAPER, LINE, ME, YOU, LEAF, GOLD, RED = "#1c1d21", "#62656d", "#f7f7f4", "#d3d4cd", "#b4530f", "#1f5fae", "#3f7d4e", "#a77b12", "#a52a2a"
esc = lambda s: s.replace("&", "&amp;").replace("<", "&lt;")


def text(x, y, s, size=20, colour=INK, anchor="middle", weight=400, family="sans", extra=""):
    f = "Georgia, 'Times New Roman', serif" if family == "serif" else "'Segoe UI', system-ui, Helvetica, Arial, sans-serif"
    lines = s.split("\n")
    return "".join(f'<text x="{x}" y="{y + i * size * 1.28:.0f}" font-size="{size}" fill="{colour}" text-anchor="{anchor}" font-weight="{weight}" font-family="{f}" {extra}>{esc(l)}</text>' for i, l in enumerate(lines))


def line(x1, y1, x2, y2, colour=INK, w=3, dash=""): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{colour}" stroke-width="{w}" stroke-linecap="round" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def circle(x, y, r, fill="none", stroke=INK, w=3, dash=""): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def box(x, y, w, h, fill="none", stroke=INK, sw=3, r=0, dash=""): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {f"stroke-dasharray={chr(34)}{dash}{chr(34)}" if dash else ""}/>'
def path(d, stroke=INK, w=3, fill="none"): return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'


def person(x, y, s=1.0, colour=INK, arms="down", face="plain"):
    """A stick figure whose feet stand at (x, y)."""
    r, hip, neck = 17 * s, y - 38 * s, y - 84 * s
    out = circle(x, neck - r, r, PAPER, colour, 3) + line(x, neck, x, hip, colour) + line(x, hip, x - 16 * s, y, colour) + line(x, hip, x + 16 * s, y, colour)
    a = {"down": ((-20, 30), (20, 30)), "up": ((-24, -24), (24, -24)), "point": ((-20, 30), (36, -6)), "shrug": ((-28, 2), (28, 2))}[arms]
    out += "".join(line(x, neck + 12 * s, x + dx * s, neck + (12 + dy) * s, colour) for dx, dy in a)
    ey = neck - r - 2 * s
    out += circle(x - 6 * s, ey, 1.6 * s, colour, colour, 1) + circle(x + 6 * s, ey, 1.6 * s, colour, colour, 1)
    m = {"plain": f"M{x - 6 * s} {ey + 9 * s}H{x + 6 * s}", "smile": f"M{x - 7 * s} {ey + 7 * s}Q{x} {ey + 14 * s} {x + 7 * s} {ey + 7 * s}", "sad": f"M{x - 7 * s} {ey + 12 * s}Q{x} {ey + 5 * s} {x + 7 * s} {ey + 12 * s}"}[face]
    return out + path(m, colour, 2)


def save(name, w, h, title, body): (HERE / f"{name}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}"><title>{esc(title)}</title><rect width="{w}" height="{h}" fill="{PAPER}"/>{body}</svg>\n', encoding="utf-8", newline="\n")


def forest():
    b = text(600, 52, "Nobody has ever stood outside", 36, weight=700, family="serif") + text(600, 84, "What is left when that view is taken away", 19, DIM)
    b += line(60, 700, 1140, 700, LINE, 4)
    b += path("M600 700C596 610 606 540 600 470", "#6b4a2f", 34)
    for d in ("M600 700C560 728 500 736 430 742", "M600 700C640 728 700 736 770 742", "M600 700C598 730 600 750 600 768"): b += path(d, "#6b4a2f", 12)
    b += text(600, 806, "Go out.  Come back.  Compare.", 26, weight=700, family="serif") + text(600, 836, "All that anyone inside can do", 18, DIM)
    b += text(652, 590, "The One Law", 24, weight=700, anchor="start") + text(652, 618, "Nothing is ever less than nothing,\nhowever many alike travellers go.", 17, DIM, anchor="start")
    leaves = [(166, 520, "Quantum theory", "finite rooms, exactly", 0), (166, 385, "Chance", "one rule, and no other", 0), (215, 250, "An arrow and a clock", "for a part, none for the whole", 0), (430, 160, "You, between two edges", "a moment and a life", 1),
              (770, 160, "Near, far, before, after", "read from who disturbs whom", 1), (985, 250, "Own time, and Einstein's rule", "nearly, for slow waves", 1), (1034, 385, "Bodies, and a pull from afar", "two that hold are one again", 1), (1034, 520, "Gravity", "echoes count links, to first order", 2)]
    col = (LEAF, YOU, ME)
    for x, y, a, c, k in leaves:
        sx = 600 + (-12 if x < 600 else 12); b += path(f"M{sx} {500 if abs(x - 600) > 300 else 480}C{(sx + x) / 2} {470 if y > 300 else 400} {(sx + 2 * x) / 3} {y + 30} {x} {y}", "#8a6a4c", 7)
    for x, y, a, c, k in leaves: b += f'<ellipse cx="{x}" cy="{y}" rx="148" ry="46" fill="{PAPER}" stroke="{col[k]}" stroke-width="4"/>' + text(x, y - 3, a, 19, weight=700) + text(x, y + 21, c, 15, DIM)
    for k, px, s in ((0, 120, "follows from the law"), (1, 340, "follows, once a web of meetings and one light are put in"), (2, 830, "needs one more bet about nature")): b += circle(px, 885, 8, col[k], col[k], 1) + text(px + 16, 891, s, 16, DIM, anchor="start")
    save("the_forest", 1200, 920, "A tree. Its roots: go out, come back, compare. Its trunk: the One Law. Its branches: quantum theory, chance, an arrow and a clock, you between two edges, near and far, own time, bodies, and gravity.", b)


def poster():
    b = box(40, 30, 620, 820, "#f2e6c8", "#8a6a3a", 5) + text(350, 118, "MISSING", 84, RED, weight=700, family="serif") + text(350, 158, "The Outside Observer", 30, weight=700, family="serif")
    b += box(200, 185, 300, 250, PAPER, "#8a6a3a", 4) + person(350, 415, 1.7, "#b9b3a2", "shrug") + text(350, 320, "?", 110, "#8a6a3a", weight=700, family="serif", extra='opacity="0.55"')
    rows = (("Last seen", "never"), ("Height", "irrelevant, has no size"), ("Carries", "an endless ruler, a clock for everyone,"), ("", "and a full list of the facts"), ("Distinguishing marks", "leaves no marks, touches nothing"), ("Last known address", "nowhere, with a lovely view"), ("Wanted for", "drawing every map you ever saw"))
    y = 482
    for a, c in rows: b += text(285, y, a, 18, DIM, anchor="end") + text(302, y, c, 18, anchor="start"); y += 34
    b += line(90, 722, 610, 722, "#8a6a3a", 2) + text(350, 762, "If found, do not approach.", 24, weight=700, family="serif") + text(350, 794, "You would be approaching from inside, and that would spoil it.", 17, DIM) + text(350, 828, "Reward: the whole of physics as it was taught to you", 17, ME, weight=600)
    save("missing_outside_observer", 700, 880, "A missing poster for the outside observer. Last seen: never. Carries an endless ruler, a clock for everyone and a full list of the facts. Last known address: nowhere, with a lovely view.", b)


def boxes():
    b = text(600, 50, "So where are you standing?", 34, weight=700, family="serif")
    for i, (x, y, w, h) in enumerate(((60, 80, 1080, 560), (120, 130, 860, 470), (180, 185, 640, 380), (240, 245, 420, 285))): b += box(x, y, w, h, stroke=(INK, DIM, DIM, YOU)[i], sw=3, r=6)
    b += text(258, 278, "The universe", 18, YOU, anchor="start", weight=700) + "".join(circle(285 + (i * i * 37 + i * 91) % 340, 312 + (i * i * 23 + i * 59) % 190, 3 + i % 3, YOU, YOU, 1) for i in range(19))
    b += person(738, 555, 0.95, INK, "point") + text(738, 222, "The outside of it,\nwhere I stand\nto draw it", 16, DIM)
    b += person(900, 590, 0.95, INK, "point") + text(898, 170, "The outside of that,\nwhere I stand\nto see you", 16, DIM)
    b += person(1062, 630, 0.95, ME, "shrug", "sad") + text(1060, 120, "The outside of\nthat. Is anyone\nholding the pen?", 16, DIM)
    b += text(600, 690, "Every outside is one more room, with one more person in it. It is insides all the way out.", 21, weight=600) + text(600, 722, "nobody_stands_outside. Checked by machine, which did not laugh.", 17, DIM)
    save("where_are_you_standing", 1200, 750, "Nested boxes. Someone stands outside the universe to draw it, someone else outside of that to see them, and someone outside of that. Every outside is one more room.", b)


def table():
    b = text(600, 50, "How far is the door?", 34, weight=700, family="serif") + line(600, 80, 600, 690, LINE, 3)
    b += text(300, 108, "The method from outside", 24, RED, weight=700) + text(900, 108, "The method from inside", 24, LEAF, weight=700)
    left = ("1.  Leave the universe.", "2.  Bring a ruler that never ends.", "3.  Lay it down everywhere, at once,\n     without pushing anything.", "4.  Read it with no light, since light\n     would be inside.", "5.  Come back in. Tell nobody how.")
    right = ("1.  Shout.", "2.  Wait.", "3.  Count how often you blinked.")
    y = 158
    for s in left: b += text(70, y, s, 20, anchor="start"); y += 34 + 26 * s.count("\n")
    y = 158
    for s in right: b += text(690, y, s, 20, anchor="start"); y += 34
    b += circle(300, 520, 88, PAPER, INK, 3, "8 8") + text(300, 526, "universe", 18, DIM) + person(470, 600, 1.05, RED, "up") + line(90, 640, 560, 640, RED, 6) + "".join(line(90 + i * 24, 632, 90 + i * 24, 648, RED, 2) for i in range(20)) + text(574, 646, "…", 24, RED, anchor="start")
    b += person(720, 600, 1.15, LEAF, "up", "smile") + box(1040, 450, 70, 150, "#e8dcc6", INK, 3) + circle(1096, 530, 4, INK, INK, 1) + "".join(path(f"M{770 + i * 60} {500 - i * 8}Q{795 + i * 60} 525 {770 + i * 60} {550 + i * 8}", LEAF, 3) for i in range(4))
    b += text(300, 686, "Cost: endless. Done so far: never.", 18, DIM) + text(900, 686, "Cost: one shout. Bats do it. So do ships, and so do we with the Moon.", 18, DIM)
    save("how_far_is_the_door", 1200, 720, "Two ways to measure how far the door is. From outside: leave the universe, bring an endless ruler, lay it down everywhere without pushing anything. From inside: shout, wait, count.", b)


def museum():
    b = text(600, 50, "Please do not touch the universe", 34, weight=700, family="serif")
    b += text(300, 100, "As drawn", 22, RED, weight=700) + text(900, 100, "As it is", 22, LEAF, weight=700) + line(600, 80, 600, 500, LINE, 3)
    b += box(90, 180, 220, 230, "none", "#7aa7c7", 4) + circle(200, 300, 46, "#dbe7f1", YOU, 3) + text(200, 440, "a thing, undisturbed", 17, DIM) + person(440, 412, 1.2, INK) + line(330, 330, 400, 330, DIM, 2, "5 7") + text(440, 440, "someone, unmoved", 17, DIM)
    b += circle(760, 300, 46, "#dbe7f1", YOU, 3) + person(1000, 412, 1.2, ME, "point") + path("M960 290C910 250 860 250 812 284", ME, 5) + path("M826 268L812 284L832 290", ME, 5) + path("M812 322C860 356 910 356 958 322", YOU, 5) + path("M944 340L958 322L938 316", YOU, 5) + text(885, 238, "as strongly", 17, ME, weight=600) + text(885, 386, "as this", 17, YOU, weight=600) + text(885, 440, "both are changed, by just as much", 17, DIM)
    b += text(600, 540, "To look is to touch, and to touch is to be touched, all questions counted.", 21, weight=600) + text(600, 572, "as_you_on_me_so_I_on_you, for whatever can happen between any two", 17, DIM)
    save("do_not_touch", 1200, 600, "Left, as drawn: a thing behind glass and someone looking on, neither changed. Right, as it is: each changes the other, and just as strongly.", b)


def point():
    b = text(600, 50, "“A point is that which has no part.”  Very well. Be one.", 32, weight=700, family="serif")
    for i, (r, s) in enumerate(((95, "You"), (58, "You, trying"), (30, "You, trying hard"), (12, "You, out of notes"))): x = 160 + i * 235; b += circle(x, 230, r, "#f0dcc8", ME, 4) + text(x, 370, s, 19, weight=600) + text(x, 396, ("room for a few notes", "room for more notes", "room for very many notes", "room for a great many notes")[i], 15, DIM)
    b += text(1100, 244, "·", 60, RED, weight=700) + text(1100, 370, "A point", 19, RED, weight=600) + text(1100, 396, "room for endless notes.\nOut of stock", 15, DIM)
    b += text(600, 476, "Here is as large as your shortest note is long. With finite room, it never shrinks to nothing.", 21, weight=600) + text(600, 508, "to_be_a_point_takes_endless_room", 17, DIM)
    save("be_a_point", 1200, 536, "Four circles that shrink as the room for notes grows, and a point that would need endless room. With finite room, here is never a point.", b)


def facts():
    b = box(40, 30, 720, 640, "#ffffff", DIM, 3) + text(400, 84, "FORM 1-A: THE FACTS", 28, weight=700, family="serif") + text(400, 114, "To be filled in before anyone looks, as the facts are there anyway", 17, DIM)
    for i, n in enumerate(("Ann", "Bob", "Cat")):
        y = 170 + i * 62; b += text(90, y + 26, n, 22, anchor="start", weight=700)
        for j, q in enumerate(("X", "Y")): b += text(250 + j * 220, y + 26, f"{q}?", 22, DIM, anchor="end") + box(264 + j * 220, y, 110, 40, "#f3f3ef", INK, 2) + text(319 + j * 220, y + 27, "yes / no", 16, DIM)
    b += line(90, 372, 710, 372, LINE, 2) + text(90, 404, "Checks by the office. How many of the three said yes?", 18, anchor="start", weight=600)
    for i, (s, v) in enumerate((("Ann X, Bob Y, Cat Y", "odd"), ("Ann Y, Bob X, Cat Y", "odd"), ("Ann Y, Bob Y, Cat X", "odd"), ("Ann X, Bob X, Cat X", "even"))): y = 442 + i * 34; b += text(110, y, s, 18, anchor="start") + text(430, y, v, 18, weight=700) + text(690, y, "what three quantum records answer", 15, DIM, anchor="end")
    b += f'<g transform="rotate(-13 560 300)">' + box(420, 262, 290, 76, "none", RED, 6, 8) + text(565, 313, "REJECTED", 42, RED, weight=700) + "</g>"
    b += text(400, 612, "There are 64 ways to fill it in. None passes. There is no such list.", 19, weight=600) + text(400, 642, "no_list_of_facts.   Three quantum records pass at once: a_lawful_world_does_it", 15, DIM)
    save("form_of_the_facts", 800, 700, "A form for the facts about three people who are each asked one of two questions. Four checks must hold. None of the 64 ways to fill it in passes.", b)


def you():
    b = text(600, 50, "Where you are", 34, weight=700, family="serif")
    b += circle(600, 380, 285, "#eef2f6", YOU, 4) + circle(600, 380, 74, "#f0dcc8", ME, 4) + person(600, 424, 0.8, INK, "shrug", "smile")
    b += text(600, 492, "the near edge", 18, ME, weight=700) + text(600, 515, "what I cannot tell from myself\nwhile one note lasts", 15, DIM) + text(600, 136, "the far edge", 18, YOU, weight=700) + text(600, 159, "what I shall not hear of\nwhile my life lasts", 15, DIM)
    b += path("M682 340A110 110 0 0 1 682 420", LEAF, 4) + path("M780 300A200 200 0 0 1 780 460", LEAF, 4) + text(420, 376, "all that you\never find out", 17, LEAF, anchor="middle", weight=600)
    b += text(150, 330, "Your moment is\nnever nothing.", 18, anchor="middle", weight=600) + text(150, 388, "some_note_lasts", 14, DIM) + text(1050, 330, "One edge within the other:\na loop that comes home.", 18, anchor="middle", weight=600) + text(1050, 388, "a_loop_iff_one_within_the_other", 14, DIM)
    b += text(600, 712, "In the middle of your own sky. Nobody is in the middle of them all.", 21, weight=600)
    save("where_you_are", 1200, 745, "You stand between two edges: the near edge, what you cannot tell from yourself while one note lasts, and the far edge, what you will not hear of while your life lasts.", b)


if __name__ == "__main__":
    for f in (forest, poster, boxes, table, museum, point, facts, you): f()
    print("drawn:", *sorted(p.name for p in HERE.glob("*.svg")))

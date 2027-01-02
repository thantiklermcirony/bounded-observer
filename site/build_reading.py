#!/usr/bin/env python3
"""Build the reading pages: the papers of the release of 17 December 2026 as plain HTML.

    python site/build_reading.py            write site/read/ again from the Markdown
    python site/build_reading.py --check    write nothing, and fail if site/read/ is not what would be written now

It reads papers/one-law-2026-12-17/ (Markdown, pictures, PDFs and the Lean files) and writes
    site/read/index.html               the list of all pages
    site/read/<name>/index.html        one page for each paper, with its PDF beside it
    site/read/figures/                 the pictures that the pages use
The look comes from site/style.css (colours and typefaces) and site/reading.css (these pages).

Only the standard library is used, and nothing depends on the day or the machine.

The converter knows the Markdown and the LaTeX that the papers use, and some more. What it does not know it
refuses: an unknown LaTeX command, a lone dollar sign, prose between two dollar signs, a * that is never closed, a
table row with a cell too many, a picture without words, a link to a file that is not there, or a kind of Markdown
that no paper uses, such as HTML, footnotes, struck text and boxes to tick. Then it names every such place and
writes nothing.
"""

from __future__ import annotations

import argparse
import html
import json
import posixpath
import re
import struct
import sys
import unicodedata
from dataclasses import dataclass, field
from functools import lru_cache
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import quote as percent
from urllib.parse import unquote

sys.dont_write_bytecode = True  # no __pycache__ in the folder that goes online
from formulas import with_dollars

ROOT = Path(__file__).resolve().parents[1]
FOLDER = "papers/one-law-2026-12-17"
RELEASE = ROOT / FOLDER
SITE_FOLDER = ROOT / "site"
OUT = SITE_FOLDER / "read"

SITE = "https://thantiklermcirony.github.io/bounded-observer/"
REPOSITORY = "https://github.com/thantiklermcirony/bounded-observer"
FILES = f"{REPOSITORY}/blob/main/"
FOLDERS = f"{REPOSITORY}/tree/main/"
RAW = "https://raw.githubusercontent.com/thantiklermcirony/bounded-observer/main/"
CARD = SITE + "card-one-law.png"
CARD_ALT = "The One Law: nothing is ever less than nothing, however many alike travellers go."

AUTHOR = "Daniel John Murray"
ORCID = "0009-0005-1794-5945"
ORCID_URL = f"https://orcid.org/{ORCID}"
PROFILE = "https://github.com/thantiklermcirony"
PLACE = "Independent Researcher, Melbourne, Australia"
PROGRAMME = "The Bounded Observer"
DATE = "2026-12-17"
DATE_IN_WORDS = "17 December 2026"
LICENCE = "https://creativecommons.org/licenses/by/4.0/"


# ---------------------------------------------------------------- the pages

@dataclass(frozen=True)
class Page:
    slug: str
    source: str            # Markdown file, inside the release
    name: str              # short name, for lists and for "before" and "after"
    kind: str              # the small line above the title
    description: str       # for search engines and previews
    says: str              # two sentences for the list of pages
    about: tuple           # what it is about, in the words that others use
    moving: str = ""       # the page of the site that shows the same in pictures that move
    title: str = ""        # only where the file's own title does not say what it is about
    opening: bool = False  # show `says` under the title: for pages without a summary of their own
    numbers: str = ""      # the paper that "Theorem 1" speaks of on this page, if the page has no such place itself


COMMON = ("quantum foundations", "The Bounded Observer")

PAGES = (
    Page(
        "the-whole-understanding", "THE_WHOLE_UNDERSTANDING.md", "The whole understanding", "The whole in one sitting",
        "The whole account in one sitting, for readers who are not specialists: one law from inside, what a machine "
        "has checked, what is a bet, and what failed.",
        "The whole account in one sitting, for someone who is not a specialist. It says what is proved, what is a bet "
        "and what failed.",
        ("candidate theory of everything, in form", "reconstruction of quantum theory", "observer", "arrow of time",
         "emergent gravity", "consciousness"),
        numbers="the-one-law",
    ),
    Page(
        "the-one-law", "THE_ONE_LAW.md", "The One Law", "Main paper",
        "Nothing is ever less than nothing, however many alike travellers go. What follows from that sentence for "
        "quantum records, clocks and gravity, with each proof, bet and failure marked.",
        "The main paper. It starts from one sentence about trips that come back, and it marks every step as checked by "
        "a machine, worked out on paper, or a bet.",
        ("candidate theory of everything, in form", "reconstruction of quantum theory", "positive-definite functions",
         "trace identities", "indistinguishable particles", "Born rule derivation", "Tomita-Takesaki modular theory",
         "thermal time", "Unruh effect", "half-sided modular inclusion", "Einstein equation from entropy",
         "linearised gravity", "arrow of time", "tipping points", "consciousness", "Lean 4", "Mathlib",
         "formal verification"),
        moving="one-law.html",
    ),
    Page(
        "what-a-loop-leaves", "WHAT_A_LOOP_LEAVES.md", "What a loop leaves over", "Paper",
        "Go out, come back, compare. What is left over is one number with two parts, evidence and a turn. Tried on a "
        "sundial, yeast, people, the expanding universe and music, misses included.",
        "What a round trip leaves over is one number with two parts, evidence and a turn. The paper tries it on a "
        "sundial, yeast, people, the expanding universe and music, and only two of its fourteen locked predictions "
        "about living things passed.",
        ("arrow of time", "cross-ratio", "Moebius transformation", "trace-determinant plane", "tipping points",
         "critical slowing down", "early warning signals", "saddle-node bifurcation", "Universal Hyperbolic Law",
         "Lean 4"),
        moving="what-a-loop-leaves.html",
    ),
    Page(
        "leaps", "LEAPS.md", "What next? A ledger of leaps", "Ledger",
        "Eighty-three leaps from one question into eyes, minds, machines, gravity and music: 58 landed, 6 agree with "
        "published data, 17 failed and 2 are out of reach.",
        "Eighty-three guesses that grew out of one question: what comes back from a loop? Fifty-eight landed and "
        "seventeen failed, and each failure is kept with what it taught.",
        ("observer", "relational physics", "order effects in judgement", "double descent", "tipping points",
         "finite automata", "consciousness", "emergent gravity", "Lean 4"),
    ),
    Page(
        "guide-for-reviewers", "REVIEWER_GUIDE.md", "A guide for a reviewer", "Guide",
        "One question for a reviewer: does the machine-checked statement say what the paper claims? The claim in "
        "symbols, the lines of Lean to read, and the points to press.",
        "One question for a reviewer: does the statement that the machine has checked say what the paper claims? It "
        "gives the claim in symbols, the lines to read and the points we would press.",
        ("reconstruction of quantum theory", "trace identities", "pseudocharacters", "positive-definite functions",
         "GNS construction", "indistinguishable particles", "Lean 4", "Mathlib", "machine-checked proof"),
        numbers="the-closed-kernel",
    ),
    Page(
        "the-closed-kernel", "THE_CLOSED_KERNEL.md", "The Closed Kernel", "Long companion",
        "The long companion of The One Law: nature as a web of bounded records that agree where they overlap, every "
        "rule taken apart, and a road to gravity whose bets are named.",
        "The long companion of the main paper, with every rule and every premise taken apart. It names the steps that "
        "rest on bets, above all on the road to gravity.",
        ("candidate theory of everything, in form", "reconstruction of quantum theory", "trace identities",
         "pseudocharacters", "operational quantum theory", "tensor product", "purification",
         "entanglement equilibrium", "emergent gravity", "Einstein equation from entropy", "black hole information",
         "measurement problem", "Lean 4", "formal verification"),
    ),
    Page(
        "the-proofs", "formal/README.md", "The Lean proofs", "Proofs",
        "The Lean 4 library behind the papers: what the main theorems say in plain words, what they do not say, and "
        "how to check every proof yourself.",
        "This page says in plain words what the main theorems of the Lean library claim, and what they do not claim. "
        "It also shows how to check every proof yourself.",
        ("Lean 4", "Mathlib", "formal verification", "machine-checked proof", "reconstruction of quantum theory",
         "trace identities", "Tomita-Takesaki modular theory", "linearised gravity"),
    ),
    Page(
        "patterns", "PATTERNS.md", "The same two rules in other fields", "Paper",
        "Two checks, no negative chances and bounded, run on data from many fields. On one quantum processor a single "
        "ordinary fault predicts failures that had been hidden from the fit.",
        "Two rules of the kernel serve as one small check on data from many fields, and most of what it shows was "
        "known. On one quantum processor a single ordinary fault predicts failures that had been hidden from the fit.",
        ("quantum processors", "dimension witness", "positive-definite functions", "trace identities",
         "non-Markovian noise", "Lean 4"),
    ),
    Page(
        "one-loop", "ONE_LOOP.md", "One loop", "Paper",
        "What quantum processors remember from one run to the next. On one machine the last answers write part of a "
        "published failure. A blind test on two other machines did not find it.",
        "The paper asks what quantum processors remember from one run to the next. On one machine the last answers "
        "write part of a published failure, and a blind test on two other machines did not find the same.",
        ("quantum processors", "dimension witness", "non-Markovian noise", "qubit reset", "hidden Markov model",
         "Lean 4"),
        moving="one-loop.html",
    ),
    Page(
        "programme-map", "PROGRAMME_MAP.md", "Programme map", "Map",
        "Where every paper and project of The Bounded Observer sits beside the One Law: what is supported, what stands "
        "on its own, and what has failed.",
        "The map shows where every paper and project of the programme sits beside the One Law. It says what is "
        "supported, what stands on its own and what has failed.",
        ("research programme", "Universal Hyperbolic Law", "Singularity Inversion Hypothesis"),
    ),
    Page(
        "test-yeast", "patterns/YEAST.md", "Test: yeast at the edge", "Test on yeast",
        "Eight predictions about yeast near a tipping point, written down before the published files were opened. Four "
        "failed, two passed and two could not be tested.",
        "Eight predictions about yeast near a tipping point, written down before the published files were opened. Four "
        "failed, two passed and two could not be tested.",
        ("tipping points", "critical slowing down", "early warning signals", "population collapse",
         "saddle-node bifurcation", "pre-registered prediction"),
        opening=True,
    ),
    Page(
        "test-cyanobacteria", "patterns/CYANO.md", "Test: cyanobacteria under rising light", "Test on cyanobacteria",
        "Six predictions about cyanobacteria under rising light, written down before the data were opened. None "
        "passed: two failed outright and four could not be judged.",
        "Six predictions about cyanobacteria under rising light, written down before the data were opened. None "
        "passed: two failed outright, and the other four could not be judged.",
        ("tipping points", "critical slowing down", "early warning signals", "cyanobacteria",
         "saddle-node bifurcation", "pre-registered prediction"),
        opening=True,
    ),
    Page(
        "test-processors", "patterns/PREDICTIONS.md", "Test: quantum processors", "Test on quantum processors",
        "Seven predictions about quantum processors, written down before the data were opened. Three failed, two passed "
        "and two could not be tested.",
        "Seven predictions about quantum processors, written down before the data were opened. Three failed, two passed "
        "and two could not be tested.",
        ("quantum processors", "dimension witness", "non-Markovian noise", "qubit reset", "pre-registered prediction"),
        title="Quantum processors: predictions, written before opening the data",
        opening=True,
    ),
    Page(
        "test-shadows", "patterns/SHADOWS.md", "Test: sundial, people, stars and music",
        "Test on a sundial, people, stars and music",
        "Seven small tests outside the quantum computers, on a sundial, yeast, people, the expanding universe and "
        "music. Four came out as expected, one was half right and two failed.",
        "Seven small tests outside the quantum computers, on a sundial, yeast, people, the expanding universe and "
        "music. Four came out as expected, one was half right and two failed.",
        ("arrow of time", "cross-ratio", "logistic growth", "cosmic chronometers", "music and time reversal"),
        opening=True,
    ),
)

# The list of pages: for someone new, then for someone from the field, then the tests.
GROUPS = (
    ("If you are new here", "Read in this order, and stop where you like.",
     ("the-whole-understanding", "the-one-law", "what-a-loop-leaves", "leaps")),
    ("If you know the field", "Start with the one question that we cannot answer ourselves.",
     ("guide-for-reviewers", "the-closed-kernel", "the-proofs", "patterns", "one-loop", "programme-map")),
    ("The tests, as they were written down beforehand", "Each page holds the predictions first and then what came of "
     "them. The predictions were not changed afterwards.",
     ("test-yeast", "test-cyanobacteria", "test-processors", "test-shadows")),
)

# What the papers call one another in words: "section 8 of the main paper".
CALLED = {"main paper": "the-one-law", "kernel": "the-closed-kernel"}

# The pages that move, under the names that the papers use for them.
MOVING = {
    "the_one_law.html": "one-law.html",
    "what_a_loop_leaves.html": "what-a-loop-leaves.html",
    "one_loop.html": "one-loop.html",
}

# Pictures that do not stand under CC BY 4.0, and what has to be said beside them (see NOTICE.md).
FIGURE_TERMS = {
    "law_water.png":
        'The picture of the two vessels of living water is drawn from <a href="https://doi.org/10.17026/dans-ztg-93aw">'
        'data of A. J. Veraart and others (DANS)</a>, thinned and scaled by us. It stays under '
        '<a href="https://creativecommons.org/licenses/by-nc/4.0/">CC BY-NC 4.0</a>: name the authors, and no '
        'commercial use.',
}

MARKS = (
    ("Lean", "a machine has checked the proof"),
    ("P", "proved on paper, or a standard theorem"),
    ("D", "worked out here, awaiting review"),
    ("H", "a bet, with a test and a way to lose"),
    ("F", "tested, and failed"),  # only on the pages that use it
)


class SourceError(Exception):
    """Something in a source file that the converter does not know, or a link that leads nowhere."""


def escape(text: str) -> str:
    return html.escape(text, quote=False)


def attribute(text: str) -> str:
    return html.escape(text, quote=True)


# ---------------------------------------------------------------- formulas: LaTeX to MathML

GREEK = dict(
    alpha="α", beta="β", gamma="γ", delta="δ", epsilon="ϵ", varepsilon="ε", zeta="ζ", eta="η", theta="θ",
    vartheta="ϑ", iota="ι", kappa="κ", lambda_="λ", mu="μ", nu="ν", xi="ξ", pi="π", varpi="ϖ", rho="ρ",
    varrho="ϱ", sigma="σ", varsigma="ς", tau="τ", upsilon="υ", phi="ϕ", varphi="φ", chi="χ", psi="ψ", omega="ω",
)
GREEK["lambda"] = GREEK.pop("lambda_")
CAPITALS = dict(
    Gamma="Γ", Delta="Δ", Theta="Θ", Lambda="Λ", Xi="Ξ", Pi="Π", Sigma="Σ", Upsilon="Υ", Phi="Φ", Psi="Ψ", Omega="Ω",
)
SIGNS = {
    "ell": "ℓ", "hbar": "ℏ", "imath": "ı", "jmath": "ȷ", "Re": "ℜ", "Im": "ℑ", "aleph": "ℵ", "partial": "∂",
    "infty": "∞", "nabla": "∇", "emptyset": "∅", "varnothing": "∅", "forall": "∀", "exists": "∃", "nexists": "∄",
    "neg": "¬", "lnot": "¬", "top": "⊤", "bot": "⊥", "angle": "∠", "triangle": "△", "square": "□", "Box": "□",
    "checkmark": "✓", "prime": "′", "%": "%", "#": "#", "&": "&", "_": "_", "$": "$", "S": "§",
}
RELATIONS = {
    "le": "≤", "leq": "≤", "ge": "≥", "geq": "≥", "leqslant": "⩽", "geqslant": "⩾", "ll": "≪", "gg": "≫",
    "ne": "≠", "neq": "≠", "equiv": "≡", "approx": "≈", "sim": "∼", "simeq": "≃", "cong": "≅", "propto": "∝",
    "asymp": "≍", "doteq": "≐", "triangleq": "≜", "coloneqq": "≔", "lesssim": "≲", "gtrsim": "≳", "in": "∈",
    "ni": "∋", "notin": "∉", "subset": "⊂", "subseteq": "⊆", "subsetneq": "⊊", "supset": "⊃", "supseteq": "⊇",
    "mid": "∣", "nmid": "∤", "parallel": "∥", "perp": "⟂", "vdash": "⊢", "dashv": "⊣", "models": "⊨", "prec": "≺",
    "succ": "≻", "preceq": "⪯", "succeq": "⪰", "to": "→", "rightarrow": "→", "leftarrow": "←", "gets": "←",
    "leftrightarrow": "↔", "Rightarrow": "⇒", "Leftarrow": "⇐", "Leftrightarrow": "⇔", "longrightarrow": "⟶",
    "longleftarrow": "⟵", "longleftrightarrow": "⟷", "Longrightarrow": "⟹", "Longleftarrow": "⟸",
    "Longleftrightarrow": "⟺", "implies": "⟹", "impliedby": "⟸", "iff": "⟺", "mapsto": "↦", "longmapsto": "⟼",
    "hookrightarrow": "↪", "hookleftarrow": "↩", "uparrow": "↑", "downarrow": "↓", "rightleftharpoons": "⇌",
    "therefore": "∴", "because": "∵",
}
BINARIES = {
    "pm": "±", "mp": "∓", "times": "×", "div": "÷", "cdot": "⋅", "ast": "∗", "star": "⋆", "circ": "∘",
    "bullet": "∙", "diamond": "⋄", "cap": "∩", "cup": "∪", "setminus": "∖", "wedge": "∧", "land": "∧", "vee": "∨", "lor": "∨",
    "oplus": "⊕", "ominus": "⊖", "otimes": "⊗", "odot": "⊙", "dagger": "†", "ddagger": "‡", "sqcup": "⊔",
    "sqcap": "⊓", "rtimes": "⋊", "ltimes": "⋉",
}
SUMS = {
    "sum": "∑", "prod": "∏", "coprod": "∐", "bigcup": "⋃", "bigcap": "⋂", "bigoplus": "⨁", "bigotimes": "⨂",
    "bigvee": "⋁", "bigwedge": "⋀",
}
INTEGRALS = {"int": "∫", "iint": "∬", "iiint": "∭", "oint": "∮"}
FUNCTIONS = set(
    "arccos arcsin arctan arg cos cosh cot coth csc deg det dim exp gcd hom inf ker lg lim ln log max min Pr sec sin "
    "sinh sup tan tanh".split()
)
WITH_LIMITS = {"det", "gcd", "inf", "lim", "max", "min", "Pr", "sup"}
DOTS = {"dots": "…", "ldots": "…", "dotsc": "…", "cdots": "⋯", "dotsb": "⋯", "vdots": "⋮", "ddots": "⋱"}
SPACES = {
    ",": 0.1667, "thinspace": 0.1667, ":": 0.2222, ">": 0.2222, "medspace": 0.2222, ";": 0.2778,
    "thickspace": 0.2778, "!": -0.1667, "negthinspace": -0.1667, " ": 0.28, "\n": 0.28, "enspace": 0.5, "quad": 1,
    "qquad": 2,
}
BRACKETS = {
    "{": "{", "}": "}", "lbrace": "{", "rbrace": "}", "|": "‖", "Vert": "‖", "vert": "|", "langle": "⟨",
    "rangle": "⟩", "lfloor": "⌊", "rfloor": "⌋", "lceil": "⌈", "rceil": "⌉", "lvert": "|", "rvert": "|",
    "lVert": "‖", "rVert": "‖", "lbrack": "[", "rbrack": "]",
}
OPENING = {"{", "lbrace", "langle", "lfloor", "lceil", "lvert", "lVert", "lbrack"}
CLOSING = {"}", "rbrace", "rangle", "rfloor", "rceil", "rvert", "rVert", "rbrack"}
SIZES = {"big": 1.2, "Big": 1.8, "bigg": 2.4, "Bigg": 3.0}
ACCENTS = {
    "bar": "¯", "hat": "^", "check": "ˇ", "tilde": "~", "acute": "´", "grave": "`", "breve": "˘", "vec": "→",
    "dot": "˙", "ddot": "¨", "mathring": "˚",
}
WIDE_ACCENTS = {"widehat": "^", "widetilde": "~", "overrightarrow": "→"}
ENVIRONMENTS = {
    "matrix": ("", ""), "smallmatrix": ("", ""), "pmatrix": ("(", ")"), "bmatrix": ("[", "]"), "Bmatrix": ("{", "}"),
    "vmatrix": ("|", "|"), "Vmatrix": ("‖", "‖"), "cases": ("{", ""), "aligned": ("", ""), "align": ("", ""),
    "align*": ("", ""), "split": ("", ""), "gathered": ("", ""), "array": ("", ""),
}
# Where the letters of the mathematical alphabets begin: capitals, small letters, figures, and the older places.
ALPHABETS = {
    "mathbb": (0x1D538, 0x1D552, 0x1D7D8, dict(C="ℂ", H="ℍ", N="ℕ", P="ℙ", Q="ℚ", R="ℝ", Z="ℤ")),
    "mathcal": (0x1D49C, 0x1D4B6, None, dict(B="ℬ", E="ℰ", F="ℱ", H="ℋ", I="ℐ", L="ℒ", M="ℳ", R="ℛ", e="ℯ", g="ℊ",
                                             o="ℴ")),
    "mathfrak": (0x1D504, 0x1D51E, None, dict(C="ℭ", H="ℌ", I="ℑ", R="ℜ", Z="ℨ")),
    "mathbf": (0x1D400, 0x1D41A, 0x1D7CE, {}),
    "boldsymbol": (0x1D468, 0x1D482, 0x1D7CE, {}),
    "mathsf": (0x1D5A0, 0x1D5BA, 0x1D7E2, {}),
    "mathtt": (0x1D670, 0x1D68A, 0x1D7F6, {}),
}
ALPHABETS["mathscr"] = ALPHABETS["mathcal"]
ALPHABETS["bm"] = ALPHABETS["boldsymbol"]
BOLD_GREEK = {chr(0x3B1 + n): chr(0x1D736 + n) for n in range(25)}

NOTHING = '<mo form="prefix" lspace="0em" rspace="0em">'
THIN = '<mspace width="0.1667em"></mspace>'


@dataclass
class Atom:
    """A piece of a formula. Its kind decides the spaces beside it, and its width is a rough guess in em."""

    kind: str
    xml: str
    width: float = 0.6
    limits: bool = False
    bar: str = ""


class Formula:
    """Reads one formula from left to right, as TeX does, and writes MathML."""

    def __init__(self, source: str, display: bool):
        self.source = source
        self.at = 0
        self.display = display
        self.small = 0  # more than zero inside an index or an exponent

    def error(self, message: str) -> SourceError:
        return SourceError(f"{message} in the formula ${self.source.strip()}$")

    # reading

    def skip(self) -> None:
        while self.at < len(self.source) and self.source[self.at].isspace():
            self.at += 1

    def next(self) -> str:
        self.skip()
        return self.source[self.at:self.at + 1]

    def sees(self, token: str) -> bool:
        if not self.source.startswith(token, self.at):
            return False
        after = self.source[self.at + len(token):self.at + len(token) + 1]
        return not (token[0] == "\\" and token[-1].isalpha() and after.isalpha())

    def take(self, token: str) -> None:
        self.skip()
        if not self.sees(token):
            raise self.error(f"{token} is missing")
        self.at += len(token)

    def command(self) -> str:
        found = re.compile(r"\\([A-Za-z]+|.)", re.S).match(self.source, self.at)
        if not found:
            raise self.error("a backslash with nothing after it")
        self.at = found.end()
        return found.group(1)

    def raw(self) -> str:
        """The plain text between two braces."""
        self.take("{")
        start, depth = self.at, 1
        while self.at < len(self.source):
            character = self.source[self.at]
            self.at += 2 if character == "\\" else 1
            depth += (character == "{") - (character == "}")
            if not depth:
                return self.source[start:self.at - 1]
        raise self.error("a brace is not closed")

    # building

    def row(self, *closers: str) -> list[Atom]:
        """Everything up to one of the closing signs, which is left standing."""
        atoms: list[Atom] = []
        while True:
            self.skip()
            if self.at >= len(self.source):
                if "" in closers:
                    return atoms
                raise self.error("something that was opened is not closed")
            if any(token and self.sees(token) for token in closers):
                return atoms
            atom = self.nucleus(atoms, closers)
            atoms.append(atom if atom.kind == "space" else self.scripts(atom))

    def join(self, atoms: list[Atom]) -> tuple[list[str], float]:
        """Put the pieces side by side, with the spaces that TeX would leave between them."""
        parts: list[str] = []
        width = 0.0
        before = ""
        for index, atom in enumerate(atoms):
            if atom.kind == "space":
                parts.append(atom.xml)
                width += atom.width
                continue
            after = next((other.kind for other in atoms[index + 1:] if other.kind != "space"), "")
            kind, xml = atom.kind, atom.xml
            if kind == "bin" and (before in ("", "bin", "rel", "open", "punct", "big", "fn")
                                  or after in ("", "rel", "close", "punct")):
                kind = "ord"
                xml = xml.replace("<mo>", NOTHING, 1)
            elif kind in ("bin", "rel") and self.small:
                xml = xml.replace("<mo>", '<mo lspace="0.05em" rspace="0.05em">', 1)
            elif kind == "rel" and not (before and after):
                xml = xml.replace("<mo>", '<mo form="infix">', 1)
            elif kind == "punct" and not after:
                xml = xml.replace(' rspace="0.1667em"', ' rspace="0em"', 1)
            if (kind == "fn" and before in ("ord", "close", "inner", "fn")) or (
                before == "fn" and kind in ("ord", "inner", "big")
            ) or (not self.small and (
                (kind == "inner" and before in ("ord", "close", "inner"))
                or (before == "inner" and kind in ("ord", "open", "big"))
            )):
                parts.append(THIN)
                width += 0.17
            parts.append(xml)
            width += atom.width + {"bin": 0.45, "rel": 0.55, "punct": 0.17}.get(kind, 0)
            before = kind
        return parts, width

    def group(self, atoms: list[Atom]) -> Atom:
        parts, width = self.join(atoms)
        return Atom("ord", parts[0] if len(parts) == 1 else f"<mrow>{''.join(parts)}</mrow>", width)

    def argument(self, small: bool = False) -> Atom:
        """What a command or an index applies to: a group in braces, or the next single sign."""
        sign = self.next()
        if not sign:
            raise self.error("something is missing at the end")
        shown, self.display = self.display, self.display and not small
        self.small += small
        if sign == "{":
            self.at += 1
            atoms = self.row("}")
            self.at += 1
        elif sign.isdigit():
            self.at += 1
            atoms = [Atom("ord", f"<mn>{sign}</mn>", 0.5)]
        else:
            atoms = [self.nucleus([], ())]
        result = self.group(atoms)
        self.small -= small
        self.display = shown
        return result

    def scripts(self, base: Atom) -> Atom:
        above = below = None
        primes = 0
        limits = base.limits and self.display and not self.small
        while True:
            sign = self.next()
            if sign == "'":
                self.at += 1
                primes += 1
            elif sign == "^" and above is None:
                self.at += 1
                above = self.argument(small=True)
            elif sign == "_" and below is None:
                self.at += 1
                below = self.argument(small=True)
            elif sign in ("^", "_"):
                raise self.error("two indices or two exponents on one sign")
            elif sign == "\\" and (self.sees("\\limits") or self.sees("\\nolimits")):
                limits = self.command() == "limits"
            else:
                break
        if primes:
            if primes > 4:
                raise self.error("more than four primes")
            letter = base.xml
            if below is not None and not limits:
                letter, below = f"<msub>{letter}{below.xml}</msub>", None
            # Beside the letter and not as an exponent, where most typefaces would hang them too high.
            mark = f'<mo lspace="0em" rspace="0em">{"′″‴⁗"[primes - 1]}</mo>'
            base = Atom(base.kind, f"<mrow>{letter}{mark}</mrow>", base.width + 0.3, base.limits, base.bar)
        if above is None and below is None:
            return base
        if base.xml.startswith("<mo") and "minsize" in base.xml:  # a large bracket keeps its size only in a row
            base = Atom(base.kind, f"<mrow>{base.xml}</mrow>", base.width, base.limits, base.bar)
        names = ("munder", "mover", "munderover") if limits else ("msub", "msup", "msubsup")
        if above is None:
            xml, side = f"<{names[0]}>{base.xml}{below.xml}</{names[0]}>", below.width
        elif below is None:
            xml, side = f"<{names[1]}>{base.xml}{above.xml}</{names[1]}>", above.width
        else:
            xml = f"<{names[2]}>{base.xml}{below.xml}{above.xml}</{names[2]}>"
            side = max(above.width, below.width)
        width = max(base.width, 0.7 * side) if limits else base.width + 0.7 * side
        return Atom(base.kind, xml, width, base.limits, base.bar)

    def nucleus(self, atoms: list[Atom], closers: tuple) -> Atom:
        sign = self.next()
        if sign == "\\":
            return self.named(self.command(), atoms, closers)
        if sign == "{":
            self.at += 1
            inner = self.row("}")
            self.at += 1
            return self.group(inner)
        if sign in ("^", "_", "'"):
            return Atom("ord", "<mrow></mrow>", 0)
        number = re.compile(r"\d+(?:\{,\}\d+)*(?:\.\d+)?|\.\d+").match(self.source, self.at)
        if number:
            self.at = number.end()
            figures = number.group().replace("{,}", ",")
            return Atom("ord", f"<mn>{figures}</mn>", 0.5 * len(figures))
        self.at += 1
        if sign == "|":
            return self.upright_bar("|", atoms)
        if sign in "([":
            return Atom("open", f'<mo form="prefix" stretchy="false">{sign}</mo>', 0.39)
        if sign in ")]":
            return Atom("close", f'<mo form="postfix" stretchy="false">{sign}</mo>', 0.39)
        if sign in "=<>:":
            return Atom("rel", f"<mo>{escape(sign)}</mo>", 0.75)
        if sign in "+-*":
            return Atom("bin", f"<mo>{dict(zip('+-*', '+−∗'))[sign]}</mo>", 0.75)
        if sign in ",;":
            return Atom("punct", f'<mo separator="true" lspace="0em" rspace="0.1667em">{sign}</mo>', 0.28)
        if sign in "./":
            return Atom("ord", f'<mo lspace="0em" rspace="0em">{sign}</mo>', 0.3)
        if sign == "!":
            return Atom("close", '<mo form="postfix" lspace="0em" rspace="0em">!</mo>', 0.28)
        if sign == "~":
            return self.space(" ")
        if sign.isalpha():
            return Atom("ord", f"<mi>{sign}</mi>", 0.56)
        raise self.error(f"the sign {sign!r} is not known")

    def upright_bar(self, sign: str, atoms: list[Atom]) -> Atom:
        """A bar opens, closes, or stands alone: look at what is open and at what is still to come."""
        if sum((atom.kind == "open") - (atom.kind == "close") for atom in atoms if atom.bar == sign) > 0:
            return Atom("close", f'<mo form="postfix" stretchy="false" lspace="0em" rspace="0em">{sign}</mo>', 0.28,
                        bar=sign)
        depth, at = 0, self.at
        while at < len(self.source):
            character = self.source[at]
            twin = self.source.startswith("\\|", at)
            if depth == 0 and ((character == "|" and sign == "|") or (twin and sign == "‖")):
                return Atom("open", f'<mo form="prefix" stretchy="false" lspace="0em" rspace="0em">{sign}</mo>', 0.28,
                            bar=sign)
            if character in "{([":
                depth += 1
            elif character in "})]":
                depth -= 1
            if depth < 0 or character == "&":
                break
            at += 2 if character == "\\" else 1
        return Atom("rel", f'<mo stretchy="false">{sign}</mo>', 0.28)

    def space(self, name: str) -> Atom:
        return Atom("space", f'<mspace width="{SPACES[name]}em"></mspace>', SPACES[name])

    def bracket(self) -> str:
        """The sign after \\left, \\right or \\big. A full stop stands for none."""
        sign = self.next()
        if sign == "\\":
            name = self.command()
            if name in BRACKETS:
                return BRACKETS[name]
            raise self.error(f"\\{name} is not a bracket")
        self.at += 1
        if sign and sign in "()[]|/":
            return sign
        if sign == ".":
            return ""
        raise self.error(f"{sign!r} is not a bracket")

    def words(self) -> str:
        text = self.raw()
        text = re.sub(r"\\[ ,;:]", " ", text)
        strange = re.search(r"[\\${}]", text)
        if strange:
            raise self.error(f"{strange.group()!r} inside words")
        return text

    def named(self, name: str, atoms: list[Atom], closers: tuple) -> Atom:
        if name in GREEK:
            return Atom("ord", f"<mi>{GREEK[name]}</mi>", 0.56)
        if name in CAPITALS:
            return Atom("ord", f'<mi mathvariant="normal">{CAPITALS[name]}</mi>', 0.7)
        if name in SIGNS:
            return Atom("ord", f"<mi>{escape(SIGNS[name])}</mi>", 0.6)
        if name in RELATIONS:
            return Atom("rel", f"<mo>{RELATIONS[name]}</mo>", 0.8)
        if name in BINARIES:
            return Atom("bin", f"<mo>{BINARIES[name]}</mo>", 0.7)
        if name in SUMS:
            return Atom("big", f"<mo>{SUMS[name]}</mo>", 1.2, limits=True)
        if name in INTEGRALS:
            return Atom("big", f"<mo>{INTEGRALS[name]}</mo>", 0.9)
        if name in FUNCTIONS:
            return Atom("fn", f"<mi>{name}</mi>", 0.5 * len(name), limits=name in WITH_LIMITS)
        if name in ("liminf", "limsup"):
            return Atom("fn", f"<mi>lim {name[3:]}</mi>", 3, limits=True)
        if name in DOTS:
            return Atom("inner", f'<mo lspace="0em" rspace="0em">{DOTS[name]}</mo>', 0.9)
        if name in SPACES:
            return self.space(name)
        if name == "|":
            return self.upright_bar("‖", atoms)
        if name in OPENING:
            return Atom("open", f'<mo form="prefix" stretchy="false">{BRACKETS[name]}</mo>', 0.45)
        if name in CLOSING:
            return Atom("close", f'<mo form="postfix" stretchy="false">{BRACKETS[name]}</mo>', 0.45)
        if name == "colon":
            return Atom("punct", '<mo lspace="0em" rspace="0.1667em">:</mo>', 0.28)
        if name == "operatorname":
            if self.next() == "*":
                self.at += 1
                return Atom("fn", self.upright(self.words()), 2, limits=True)
            text = self.words()
            return Atom("fn", self.upright(text), 0.5 * len(text))
        if name == "mathrm":
            text = self.words()
            return Atom("ord", self.upright(text), 0.5 * len(text))
        if name == "rm":  # the old way: upright up to the end of the group
            found = re.compile(r"\s*([A-Za-z0-9 ]+)").match(self.source, self.at)
            if not found:
                raise self.error("\\rm before something that is no word")
            self.at = found.end()
            return Atom("ord", self.upright(found.group(1).strip()), 0.5 * len(found.group(1)))
        if name == "boxed":
            inner = self.argument()
            return Atom("ord", f'<mrow class="boxed">{inner.xml}</mrow>', inner.width + 0.6)
        if name == "tag":
            text = self.words()
            return Atom("ord", f'<mspace width="2em"></mspace><mtext>({escape(text)})</mtext>', 3 + 0.5 * len(text))
        if name in ("text", "textrm", "mbox", "textit", "textbf"):
            text = self.words().replace(" ", "\u00a0").replace("\n", "\u00a0")
            style = {"textit": ' style="font-style:italic"', "textbf": ' style="font-weight:bold"'}.get(name, "")
            return Atom("ord", f"<mtext{style}>{escape(text)}</mtext>", 0.46 * len(text))
        if name in ALPHABETS:
            return self.alphabet(name)
        if name == "mathit":
            return Atom("ord", "".join(f"<mi>{escape(letter)}</mi>" for letter in self.words()), 1)
        if name == "overline":  # a line, because few typefaces have a bar that grows
            inner = self.argument()
            return Atom("ord", f'<mrow class="over">{inner.xml}</mrow>', inner.width)
        if name in ACCENTS or name in WIDE_ACCENTS:
            base = self.argument()
            wide = name in WIDE_ACCENTS
            sign = WIDE_ACCENTS[name] if wide else ACCENTS[name]
            return Atom("ord", f'<mover accent="true">{base.xml}<mo stretchy="{str(wide).lower()}">{sign}</mo></mover>',
                        base.width)
        if name in ("frac", "tfrac", "dfrac", "binom"):
            return self.fraction(name)
        if name == "sqrt":
            if self.next() == "[":
                self.at += 1
                index = self.group(self.row("]"))
                self.at += 1
                inner = self.argument()
                return Atom("ord", f"<mroot>{inner.xml}{index.xml}</mroot>", inner.width + 0.9)
            inner = self.argument()
            return Atom("ord", f"<msqrt>{inner.xml}</msqrt>", inner.width + 0.8)
        if name == "left":
            return self.fenced()
        if name.rstrip("lrm") in SIZES:
            size, side = SIZES[name.rstrip("lrm")], name[len(name.rstrip("lrm")):]
            sign = self.bracket()
            kind = {"l": "open", "r": "close", "m": "rel"}.get(side, "ord")
            form = {"l": ' form="prefix"', "r": ' form="postfix"'}.get(side, "")
            return Atom(kind, f'<mo{form} stretchy="true" symmetric="true" minsize="{size}em" maxsize="{size}em">'
                              f'{sign}</mo>', 0.5)
        if name == "begin":
            return self.environment()
        if name in ("overset", "stackrel", "underset"):
            mark = self.argument(small=True)
            base = self.argument()
            tag = "munder" if name == "underset" else "mover"
            return Atom("rel", f"<{tag}>{base.xml}{mark.xml}</{tag}>", max(base.width, 0.7 * mark.width))
        if name in ("underbrace", "overbrace"):
            base = self.argument()
            tag, sign = ("munder", "⏟") if name == "underbrace" else ("mover", "⏞")
            return Atom("ord", f'<{tag}>{base.xml}<mo stretchy="true">{sign}</mo></{tag}>', base.width, limits=True)
        if name == "not":
            struck = {"=": "≠", "\\in": "∉", "\\equiv": "≢", "\\subset": "⊄", "\\mid": "∤", "<": "≮", ">": "≯"}
            self.skip()
            for token, sign in struck.items():
                if self.sees(token):
                    self.at += len(token)
                    return Atom("rel", f"<mo>{sign}</mo>", 0.8)
            raise self.error("\\not before a sign that the converter does not know")
        if name == "pmod":
            inner = self.argument()
            return Atom("ord", f'<mrow>{THIN}<mo stretchy="false">(</mo><mi>mod</mi>{THIN}{inner.xml}'
                               f'<mo stretchy="false">)</mo></mrow>', inner.width + 3)
        if name == "bmod":
            return Atom("rel", "<mo>mod</mo>", 1.5)
        if name in ("displaystyle", "textstyle"):
            shown, self.display = self.display, name == "displaystyle"
            rest = self.group(self.row(*(closers or ("",))))
            self.display = shown
            return Atom("ord", f'<mstyle displaystyle="{str(name == "displaystyle").lower()}" scriptlevel="0">'
                               f'{rest.xml}</mstyle>', rest.width)
        raise self.error(f"unknown command \\{name}")

    @staticmethod
    def upright(text: str) -> str:
        single = ' mathvariant="normal"' if len(text) == 1 else ""
        return f"<mi{single}>{escape(text).replace(' ', chr(0xA0))}</mi>"

    def alphabet(self, name: str) -> Atom:
        capitals, small, figures, older = ALPHABETS[name]
        inner = self.raw() if self.next() == "{" else self.source[self.at]
        if not inner or self.source[self.at - 1:self.at] != "}":
            self.at += 1
        out = []
        for letter in re.findall(r"\\[A-Za-z]+|\S", inner):
            if letter[0] == "\\" and letter[1:] in GREEK and name in ("boldsymbol", "bm"):
                out.append(BOLD_GREEK.get(GREEK[letter[1:]]) or "")
            elif letter in older:
                out.append(older[letter])
            elif "A" <= letter <= "Z":
                out.append(chr(capitals + ord(letter) - 65))
            elif "a" <= letter <= "z":
                out.append(chr(small + ord(letter) - 97))
            elif letter.isascii() and letter.isdigit() and figures:
                out.append(chr(figures + ord(letter) - 48))
            else:
                out.append("")
            if not out[-1]:
                raise self.error(f"\\{name} has no letter for {letter!r}")
        xml = "".join(f"<mi>{letter}</mi>" for letter in out)
        return Atom("ord", xml if len(out) == 1 else f"<mrow>{xml}</mrow>", 0.65 * len(out))

    def fraction(self, name: str) -> Atom:
        shown = self.display
        if name != "frac":
            self.display = name == "dfrac"
        inline = not self.display
        top = self.argument(small=inline)
        bottom = self.argument(small=inline)
        self.display = shown
        width = max(top.width, bottom.width) * (0.7 if inline else 1) + 0.2
        if name == "binom":
            return Atom("ord", f'<mrow><mo form="prefix">(</mo><mfrac linethickness="0">{top.xml}{bottom.xml}</mfrac>'
                               f'<mo form="postfix">)</mo></mrow>', width + 0.8)
        xml = f"<mfrac>{top.xml}{bottom.xml}</mfrac>"
        if name == "tfrac" and shown or name == "dfrac" and not shown:
            xml = f'<mstyle displaystyle="{str(name == "dfrac").lower()}" scriptlevel="0">{xml}</mstyle>'
        return Atom("inner", xml, width)

    def fenced(self) -> Atom:
        def fence(sign: str, form: str) -> str:
            return f'<mo form="{form}" stretchy="true" symmetric="true">{sign}</mo>' if sign else ""

        out = [fence(self.bracket(), "prefix")]
        width = 1.0
        while True:
            parts, inner = self.join(self.row("\\right", "\\middle"))
            out += parts
            width += inner
            if not self.sees("\\middle"):
                break
            self.take("\\middle")
            out.append(fence(self.bracket(), "infix"))
        self.take("\\right")
        out.append(fence(self.bracket(), "postfix"))
        return Atom("ord", f"<mrow>{''.join(out)}</mrow>", width)

    def environment(self) -> Atom:
        name = self.raw()
        if name not in ENVIRONMENTS:
            raise self.error(f"unknown environment {name}")
        columns = re.sub(r"[^lcr]", "", self.raw()) if name == "array" else ""
        rows: list[list[Atom]] = [[]]
        shown = self.display
        self.display = name in ("aligned", "align", "align*", "split", "gathered")
        while True:
            rows[-1].append(self.group(self.row("&", "\\\\", "\\end")))
            if self.sees("&"):
                self.at += 1
            elif self.sees("\\\\"):
                self.at += 2
                extra = re.compile(r"\s*\[[^\]]*\]").match(self.source, self.at)
                self.at = extra.end() if extra else self.at
                rows.append([])
            else:
                break
        self.display = shown
        self.take("\\end")
        if self.raw() != name:
            raise self.error(f"\\begin{{{name}}} ends as something else")
        if len(rows) > 1 and len(rows[-1]) == 1 and rows[-1][0].xml == "<mrow></mrow>":
            rows.pop()
        aligned = name in ("aligned", "align", "align*", "split")

        def side(index: int) -> str:
            if aligned:
                return ("mr", "ml")[index % 2]
            if name == "cases":
                return "ml"
            return {"l": "ml", "r": "mr"}.get(columns[index:index + 1], "")

        body = "".join(
            "<mtr>" + "".join(
                f'<mtd class="{side(index)}">{cell.xml}</mtd>' if side(index) else f"<mtd>{cell.xml}</mtd>"
                for index, cell in enumerate(row)
            ) + "</mtr>"
            for row in rows
        )
        opening, closing = ENVIRONMENTS[name]
        kind = ' class="aligned" displaystyle="true"' if aligned or name == "gathered" else ""
        most = max(len(row) for row in rows)
        width = sum(max((row[index].width for row in rows if index < len(row)), default=0) + 0.8 for index in range(most))
        left = f'<mo form="prefix" stretchy="true" symmetric="true">{opening}</mo>' if opening else ""
        right = f'<mo form="postfix" stretchy="true" symmetric="true">{closing}</mo>' if closing else ""
        return Atom("ord", f"<mrow>{left}<mtable{kind}>{body}</mtable>{right}</mrow>", width + 1)


@lru_cache(maxsize=None)
def mathml(source: str, display: bool) -> tuple[str, float]:
    """The formula as MathML, with its LaTeX kept beside it for machines, and a guess of its width in em."""
    formula = Formula(source, display)
    parts, width = formula.join(formula.row(""))
    if not parts:
        raise SourceError("an empty formula")
    kind = ' display="block"' if display else ""
    return (
        f'<math{kind}><semantics><mrow>{"".join(parts)}</mrow><annotation encoding="application/x-tex">'
        f"{escape(' '.join(source.split()))}</annotation></semantics></math>",
        width,
    )


UPRIGHT = re.compile(r"\\(?:text(?:rm|it|bf)?|mbox|mathrm|operatorname\*?|tag)\s*\{[^{}]*\}|\\rm\s+[A-Za-z0-9 ]+")
SIZED = re.compile(r"\\(?:left|right|middle|[Bb]igg?[lrm]?)\s*(?:\\[A-Za-z]+|\\?.)|\\\\\s*(?:\[[^\]]*\])?|\\.", re.S)
PROSE = set(
    "and are but dollars each for from has million billion not of on or per than that the then this to was with "
    "US AU NZ HK USD AUD".split()
)


def expect_formula(source: str) -> None:
    """Refuse what stands between two dollar signs only because two prices stand in one sentence."""
    bare = UPRIGHT.sub(" ", source)
    for word in bare.split():
        word = word.strip(".,;:!?")
        if word in PROSE or word.lower() in PROSE:
            raise SourceError(f"the word {word!r} in the formula ${source.strip()}$: \\text{{...}} is for words, and "
                              "\\$ for money")
    bare = SIZED.sub(" ", bare)
    if bare.count("(") + bare.count("[") != bare.count(")") + bare.count("]"):
        raise SourceError(f"a bracket without its partner in the formula ${source.strip()}$ (for money write \\$)")


def pieces(source: str) -> list[str]:
    """A displayed formula, cut at every \\qquad that stands outside all brackets: there a narrow screen may break it."""
    out, depth, start = [], 0, 0
    for found in re.finditer(r"\\(?:[A-Za-z]+|.)|[{}]", source, re.S):
        sign = found.group()
        depth += (sign in ("{", "\\left", "\\begin")) - (sign in ("}", "\\right", "\\end"))
        if sign == "\\qquad" and not depth:
            out.append(source[start:found.start()])
            start = found.end()
    out.append(source[start:])
    return [piece for piece in out if piece.strip()]


def dollar_end(text: str, start: int) -> int:
    """Where the formula that begins at text[start] == '$' ends, or -1 if this dollar begins none.

    As in Pandoc: no space after the first dollar, none before the second, and no figure after the second.
    """
    if text[start + 1:start + 2].strip() == "":
        return -1
    at = start + 1
    while True:
        at = text.find("$", at)
        if at < 0:
            return -1
        slashes = len(text[:at]) - len(text[:at].rstrip("\\"))
        if slashes % 2 == 0 and not text[at - 1].isspace() and not text[at + 1:at + 2].isdigit():
            return at
        at += 1


# ---------------------------------------------------------------- the Lean library

DECLARATION = re.compile(
    r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:protected|private|noncomputable|scoped|local|nonrec|unsafe|partial)\s+)*"
    r"(theorem|lemma|def|abbrev|structure|class|inductive|instance)\s+([^\s:({\[]+)"
)


def without_comments(text: str) -> str:
    """The same Lean file with every comment blanked out, line for line."""
    out: list[str] = []
    depth = at = 0
    while at < len(text):
        pair = text[at:at + 2]
        if pair == "/-":
            depth += 1
            at += 2
        elif pair == "-/" and depth:
            depth -= 1
            at += 2
        elif depth:
            out.append("\n" if text[at] == "\n" else " ")
            at += 1
        elif pair == "--":
            while at < len(text) and text[at] != "\n":
                at += 1
        else:
            out.append(text[at])
            at += 1
    return "".join(out)


def lean_names() -> dict[object, tuple[str, int, str]]:
    """Every name that the Lean files declare, and every end of it, with file, line and kind.

    `Law.share_whole` finds InsideKernel.Law.share_whole. An end that two names share is left out, unless the file
    is named with it: such a pair, ("Patterns.lean", "side"), finds the one in that file.
    """
    found: dict[str, set] = {}
    files = [RELEASE / "formal" / "InsideKernel.lean", *sorted((RELEASE / "formal" / "InsideKernel").glob("*.lean"))]
    for path in files:
        spaces: list[str] = []
        for number, line in enumerate(without_comments(path.read_text(encoding="utf-8")).split("\n"), 1):
            opened = re.match(r"^\s*(?:noncomputable\s+)?namespace\s+(\S+)", line)
            closed = re.match(r"^\s*end\s+(\S+)", line)
            declared = DECLARATION.match(line)
            if opened:
                spaces.append(opened.group(1))
            elif closed and spaces and spaces[-1] == closed.group(1):
                spaces.pop()
            elif declared:
                parts = ".".join([*spaces, declared.group(2)]).split(".")
                place = (path.relative_to(RELEASE).as_posix(), number, declared.group(1))
                for start in range(len(parts)):
                    found.setdefault(".".join(parts[start:]), set()).add(place)
    single: dict[object, tuple[str, int, str]] = {}
    for name, places in sorted(found.items()):
        if len(places) == 1:
            single[name] = next(iter(places))
        for file in {place[0] for place in places}:
            here = [place for place in places if place[0] == file]
            if len(here) == 1:
                single[posixpath.basename(file), name] = here[0]
    return single


# ---------------------------------------------------------------- Markdown: the blocks

@dataclass
class Block:
    kind: str                # heading, words, formula, code, quote, list, table, rule, picture
    line: int
    text: str = ""           # heading, words, formula, code, picture (its caption)
    level: int = 0           # heading
    blocks: list = field(default_factory=list)   # quote
    items: list = field(default_factory=list)    # list: one list of blocks for each item
    ordered: bool = False
    start: int = 1
    loose: bool = False
    rows: list = field(default_factory=list)     # table: lists of cells, the head first
    sides: list = field(default_factory=list)    # table: left, right, centre or nothing for each column
    target: str = ""         # picture
    ids: list = field(default_factory=list)


FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})\s*([^`]*)$")
HEADING = re.compile(r"^ {0,3}(#{1,6})(?:[ \t]+(.*?))?(?:[ \t]+#+)?[ \t]*$")
RULE = re.compile(r"^ {0,3}([-*_])(?:[ \t]*\1){2,}[ \t]*$")
BULLET = re.compile(r"^( {0,3})([-*+])( +)(?=\S)")
NUMBER = re.compile(r"^( {0,3})(\d{1,9})([.)])( +)(?=\S)")
DASHES = re.compile(r"^ {0,3}\|?[ \t]*:?-+:?[ \t]*(?:\|[ \t]*:?-+:?[ \t]*)*\|?[ \t]*$")
PICTURE = re.compile(
    r"!\[(?P<caption>(?:[^\[\]]|\[[^\[\]]*\])*)\]\(\s*(?:<(?P<odd>[^<>\n]+)>|(?P<target>(?:[^()<>\s]|\([^()\s]*\))+))"
    r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)\s*"
)
DEFINITION = re.compile(r"\[[^\]]+\]:\s*(?:<[^<>]*>|\S+)(?:\s+(?:\"[^\"]*\"|'[^']*'|\([^()]*\)))?\s*$")


def cells(line: str, number: int) -> list[str]:
    """The cells of a table row. A bar inside a formula or inside code does not divide."""
    text = line.strip()
    out, start, at = [], 0, 0
    while at < len(text):
        character = text[at]
        if character == "\\":
            at += 2
            continue
        if character == "`":
            run = re.compile(r"`+").match(text, at).group()
            end = re.compile(rf"(?<!`){run}(?!`)").search(text, at + len(run))
            if not end:
                raise SourceError(f"line {number}: a backtick is not closed")
            code = text[at:end.end()].replace("\\|", "|")  # in a table \| is a bar, inside code as well
            text = text[:at] + code + text[end.end():]
            at += len(code)
            continue
        if character == "$":
            end = dollar_end(text, at)
            if end > 0:
                if "\\|" in text[at:end]:
                    raise SourceError(f"line {number}: \\| in a formula in a table is one bar on GitHub and two in "
                                      "LaTeX: write \\lvert and \\rvert, or \\lVert and \\rVert")
                at = end + 1
                continue
        if character == "|":
            out.append(text[start:at])
            start = at + 1
        at += 1
    out.append(text[start:])
    if text.startswith("|"):
        out = out[1:]
    if not out[-1].strip() and text.endswith("|"):
        out = out[:-1]
    return [cell.strip() for cell in out]


def starts_block(lines: list, at: int) -> bool:
    """Whether the line begins something that ends a paragraph."""
    line = lines[at][1]
    numbered = NUMBER.match(line)
    return bool(
        FENCE.match(line) or HEADING.match(line) or RULE.match(line) or BULLET.match(line) or line.startswith(">")
        or (numbered and numbered.group(2) == "1") or starts_table(lines, at)
    )


def starts_table(lines: list, at: int) -> bool:
    return (
        at + 1 < len(lines) and "|" in lines[at][1] and "|" in lines[at + 1][1]
        and bool(DASHES.match(lines[at + 1][1])) and "-" in lines[at + 1][1]
    )


def read_blocks(lines: list[tuple[int, str]]) -> list[Block]:
    """Divide numbered lines into blocks."""
    blocks: list[Block] = []
    at = 0
    while at < len(lines):
        number, line = lines[at]
        if not line.strip():
            at += 1
            continue
        fence = FENCE.match(line)
        heading = HEADING.match(line)
        bullet = BULLET.match(line) or NUMBER.match(line)
        if len(line) - len(line.lstrip(" ")) >= 4:
            held = []
            while at < len(lines) and (not lines[at][1].strip() or lines[at][1].startswith("    ")):
                held.append(lines[at][1][4:])
                at += 1
            blocks.append(Block("code", number, "\n".join(held).strip("\n")))
        elif fence:
            mark = fence.group(1)
            held = []
            at += 1
            while True:
                if at >= len(lines):
                    raise SourceError(f"line {number}: a block of code is not closed")
                if re.match(rf"^ {{0,3}}{mark[0]}{{{len(mark)},}}\s*$", lines[at][1]):
                    break
                held.append(lines[at][1])
                at += 1
            at += 1
            blocks.append(Block("code", number, "\n".join(held)))
        elif heading:
            blocks.append(Block("heading", number, heading.group(2) or "", level=len(heading.group(1))))
            at += 1
        elif RULE.match(line):
            blocks.append(Block("rule", number))
            at += 1
        elif line.lstrip().startswith("$$"):
            at = read_formula(lines, at, blocks)
        elif line.lstrip().startswith(">"):
            at = read_quote(lines, at, blocks)
        elif bullet:
            at = read_list(lines, at, blocks)
        elif starts_table(lines, at):
            at = read_table(lines, at, blocks)
        else:
            at = read_words(lines, at, blocks)
    return blocks


def read_formula(lines: list, at: int, blocks: list[Block]) -> int:
    number = lines[at][0]
    text = lines[at][1].strip()[2:]
    while "$$" not in text:
        at += 1
        if at >= len(lines) or not lines[at][1].strip():
            raise SourceError(f"line {number}: a displayed formula is not closed")
        text += "\n" + lines[at][1]
    formula, _, rest = text.partition("$$")
    blocks.append(Block("formula", number, formula))
    if rest.strip():
        return read_words([*lines[:at], (lines[at][0], rest.strip()), *lines[at + 1:]], at, blocks)
    return at + 1


def read_quote(lines: list, at: int, blocks: list[Block]) -> int:
    number = lines[at][0]
    held: list[tuple[int, str]] = []
    while at < len(lines):
        line = lines[at][1]
        if line.lstrip().startswith(">"):
            held.append((lines[at][0], re.sub(r"^ {0,3}> ?", "", line)))
        elif line.strip() and held[-1][1].strip() and not starts_block(lines, at):
            held.append((lines[at][0], line.strip()))
        else:
            break
        at += 1
    blocks.append(Block("quote", number, blocks=read_blocks(held)))
    return at


def read_list(lines: list, at: int, blocks: list[Block]) -> int:
    first = BULLET.match(lines[at][1]) or NUMBER.match(lines[at][1])
    ordered = first.re is NUMBER
    sign = first.group(3) if ordered else first.group(2)
    block = Block("list", lines[at][0], ordered=ordered, start=int(first.group(2)) if ordered else 1)
    expected = block.start
    while at < len(lines):
        found = (NUMBER if ordered else BULLET).match(lines[at][1])
        if not found or (found.group(3) if ordered else found.group(2)) != sign or RULE.match(lines[at][1]):
            break
        if ordered and int(found.group(2)) not in (expected, 1):
            raise SourceError(f"line {lines[at][0]}: item {found.group(2)} follows item {expected - 1}")
        expected += 1
        gap = len(found.group(4) if ordered else found.group(3))
        indent = found.end() if gap <= 4 else found.end() - gap + 1
        if re.match(r"\[[ xX]\](?:\s|$)", lines[at][1][indent:]):
            raise SourceError(f"line {lines[at][0]}: boxes to tick are not supported")
        held = [(lines[at][0], lines[at][1][indent:])]
        at += 1
        blank = False
        while at < len(lines):
            line = lines[at][1]
            if not line.strip():
                blank = True
                held.append((lines[at][0], ""))
            elif len(line) - len(line.lstrip(" ")) >= indent:
                held.append((lines[at][0], line[indent:]))
                blank = False
            elif not blank and not starts_block(lines, at) and not NUMBER.match(line):
                held.append((lines[at][0], line.strip()))
            else:
                break
            at += 1
        while held and not held[-1][1].strip():
            held.pop()
            blank = True
        inner = read_blocks(held)
        more = at < len(lines) and (NUMBER if ordered else BULLET).match(lines[at][1])
        texts = [text for _, text in held]
        if (blank and more) or any(
            not text.strip() and len(inner) > 1 and inner[1].kind != "list" for text in texts
        ):
            block.loose = True
        block.items.append(inner)
    blocks.append(block)
    return at


def read_table(lines: list, at: int, blocks: list[Block]) -> int:
    number = lines[at][0]
    head = cells(lines[at][1], number)
    sides = []
    for dashes in cells(lines[at + 1][1], lines[at + 1][0]):
        left, right = dashes.startswith(":"), dashes.endswith(":")
        sides.append("centre" if left and right else "right" if right else "left" if left else "")
    if len(sides) != len(head):
        raise SourceError(f"line {number}: {len(head)} cells in the head of the table and {len(sides)} below it")
    block = Block("table", number, rows=[head], sides=sides)
    at += 2
    while at < len(lines) and "|" in lines[at][1]:
        row = cells(lines[at][1], lines[at][0])
        if len(row) != len(head):
            raise SourceError(f"line {lines[at][0]}: {len(row)} cells in a table with {len(head)} columns")
        block.rows.append(row)
        at += 1
    blocks.append(block)
    return at


def read_words(lines: list, at: int, blocks: list[Block]) -> int:
    """A paragraph, up to a blank line or the next block. Displayed formulas inside it become blocks of their own."""
    number = lines[at][0]
    held = [lines[at][1].lstrip()]
    at += 1
    if DEFINITION.match(held[0]):
        raise SourceError(f"line {number}: links by reference are not supported: write [words](address)")
    if held[0].startswith("| "):  # lines that keep their breaks, one after another
        while at < len(lines) and lines[at][1].startswith("| "):
            held.append(lines[at][1])
            at += 1
        blocks.append(Block("words", number, "\\\n".join(line[2:].strip() for line in held)))
        return at
    while at < len(lines) and lines[at][1].strip():
        inside = "\n".join(held).count("$$") % 2
        underline = re.match(r"^ {0,3}(=+|-+)[ \t]*$", lines[at][1])
        if underline and not inside:
            level = 1 if underline.group(1)[0] == "=" else 2
            blocks.append(Block("heading", number, " ".join(part.strip() for part in held), level=level))
            return at + 1
        if not inside and starts_block(lines, at):
            break
        held.append(lines[at][1].lstrip())
        at += 1
    for index, line in enumerate(held):
        if re.match(r"#{2,6}[^#\s]", line):
            raise SourceError(f"line {number + index}: a heading needs a space after its {re.match('#+', line).group()}")
    text = "\n".join(held)
    if len(held) > 1 and sum(bool(re.match(r"`[^`]+` [0-9a-f]{64}$", line.strip())) for line in held) > 1:
        text = "\\\n".join(line.strip() for line in held)  # a list of fingerprints: one to a line
    parts = re.split(r"(?<!\\)\$\$", text)
    if len(parts) % 2 == 0:
        raise SourceError(f"line {number}: a displayed formula is not closed")
    for index, part in enumerate(parts):
        place = number + "$$".join(parts[:index]).count("\n")
        if index % 2:
            blocks.append(Block("formula", place, part))
        elif part.strip():
            place += part[:len(part) - len(part.lstrip())].count("\n")
            pictures = list(PICTURE.finditer(part.strip()))
            if pictures and "".join(picture.group() for picture in pictures) == part.strip():
                for picture in pictures:  # each becomes a figure, and its words the caption
                    line = place + part.strip()[:picture.start()].count("\n")
                    blocks.append(Block("picture", line, picture["caption"], target=picture["odd"] or picture["target"]))
            else:
                blocks.append(Block("words", place, part.strip("\n")))
    return at


# ---------------------------------------------------------------- Markdown: inside a line

@dataclass
class Span:
    """Plain words, a finished piece of HTML, or a run of * or _ that may open or close emphasis."""

    kind: str               # words, html, formula, run
    text: str = ""          # what a reader sees
    html: str = ""
    names: object = None    # the document that this piece names, for "section 9" after it
    count: int = 0          # run: how many signs are left
    whole: int = 0          # run: how many there were
    opens: bool = False
    closes: bool = False
    before: list = field(default_factory=list)
    after: list = field(default_factory=list)


OTHER = "another file"
REFERENCE = re.compile(
    r"\b(?P<word>[Ss]ections?|[Ll]eaps?|Theorems?) "
    r"(?P<numbers>\d+(?:\.\d+)*(?![\d′″])(?:(?:, | and |, and | to | or )\d+(?:\.\d+)*(?![\d′″]))*)"
    r"|(?P<mark>\[(?:Lean|P|D|H|F)\])"
    r"|(?P<end>[.!?](?=[\s”’)]|$))"
)
CLOSERS = re.compile(r"^[,.;:!?)\]”’%]+")


def place(word: str, number: str) -> str:
    """The anchor of "Section 4.2" or "Theorems 3"."""
    return f"{word.lower().rstrip('s')}-{number.replace('.', '-')}"


def is_punctuation(character: str) -> bool:
    return unicodedata.category(character)[0] in "PS"


class Line:
    """Turns the text of one paragraph, heading or cell into HTML."""

    def __init__(self, book: "Book", document: "Document", number: int, links: bool = True, defines: tuple = ()):
        self.book = book
        self.document = document
        self.number = number
        self.links = links
        self.defines = defines  # the theorem that is stated here needs no link to itself

    def html(self, text: str) -> str:
        spans = self.scan(text)
        self.pair(spans)
        self.curl(spans)
        done = self.write(spans)
        for tag in ("em", "strong"):
            depth = 0
            for found in re.finditer(rf"<(/?){tag}>", done):
                depth += -1 if found.group(1) else 1
                if depth > 1:  # allowed, and never meant
                    raise SourceError(f"stars inside stars of the same kind: {text[:60]!r}")
        return done

    # first: what is code, formula, link or plain words

    def scan(self, text: str) -> list[Span]:
        spans: list[Span] = []
        words: list[str] = []

        def put(span: Span) -> None:
            if words:
                spans.append(Span("words", "".join(words)))
                words.clear()
            spans.append(span)

        at = 0
        while at < len(text):
            character = text[at]
            if character == "\\":
                following = text[at + 1:at + 2]
                if following == "\n":
                    put(Span("html", " ", "<br>\n"))
                elif following and not following.isalnum() and not following.isspace():
                    put(Span("html", following, f"&#{ord(following)};"))
                else:
                    raise SourceError("a backslash outside code and formulas")
                at += 2
            elif character == "`":
                run = re.compile(r"`+").match(text, at).group()
                end = re.compile(rf"(?<!`){run}(?!`)").search(text, at + len(run))
                if not end:
                    raise SourceError("a backtick is not closed")
                code = " ".join(text[at + len(run):end.start()].split("\n"))
                if code.startswith(" ") and code.endswith(" ") and code.strip():
                    code = code[1:-1]
                put(self.code(code, text[end.end():]))
                at = end.end()
            elif character == "$":
                end = dollar_end(text, at)
                if end < 0:
                    raise SourceError(f"a lone dollar sign (write \\$ for money) before {text[at + 1:at + 25]!r}")
                expect_formula(text[at + 1:end])
                source, width = mathml(text[at + 1:end], False)
                # A long one may need a box that scrolls, which must be reached without a mouse as well.
                long = "long" if width > 15 else "longish" if width > 11 else ""
                put(Span("formula", re.sub(r"<annotation.*?</annotation>|<[^>]+>", "", source),
                         f'<span class="{long}" role="group" aria-label="Formula" tabindex="0">{source}</span>'
                         if long else source))
                at = end + 1
            elif text.startswith("![", at) and self.bracketed(text, at + 1):
                raise SourceError("a picture has to be a paragraph of its own")
            elif character == "[":
                found = self.bracketed(text, at)
                if found:
                    label, target, at = found
                    put(self.link(label, target))
                elif re.compile(r"\[\^[^\]]+\]").match(text, at):
                    raise SourceError("footnotes are not supported")
                else:
                    words.append(character)
                    at += 1
            elif character == "~" and re.compile(r"(~{1,2})(?=[^\s~])[^~]*(?<=[^\s~])\1(?!~)").match(text, at):
                raise SourceError(f"struck text is not supported: {text[at:at + 25]!r}")
            elif re.compile(r"(?<![0-9A-Za-z])[0-9a-f]{64}(?![0-9A-Za-z])").match(text, at):  # a fingerprint
                put(Span("html", text[at:at + 64], f"<code>{text[at:at + 64]}</code>"))
                at += 64
            elif character == "<" and re.compile(r"<https?://[^\s<>]+>").match(text, at):
                end = text.index(">", at)
                put(self.link(text[at + 1:end], text[at + 1:end], plain=True))
                at = end + 1
            elif character == "<" and re.compile(r"</?[A-Za-z!]").match(text, at):
                raise SourceError(f"HTML inside Markdown: {text[at:at + 25]!r}")
            elif character == "h" and re.compile(r"(?<![\w/])https?://[^\s<>\"|]+").match(text, at):
                address = re.compile(r"https?://[^\s<>\"|]+").match(text, at).group().rstrip(".,;:!?'*_")
                while address.endswith(")") and address.count(")") > address.count("("):
                    address = address[:-1].rstrip(".,;:!?'*_")
                put(self.link(address, address, plain=True))
                at += len(address)
            elif character in "*_":
                run = re.compile(re.escape(character) + "+").match(text, at).group()
                before = text[at - 1] if at else " "
                after = text[at + len(run):at + len(run) + 1] or " "
                left = not after.isspace() and (
                    not is_punctuation(after) or before.isspace() or is_punctuation(before))
                right = not before.isspace() and (
                    not is_punctuation(before) or after.isspace() or is_punctuation(after))
                opens = left if character == "*" else left and (not right or is_punctuation(before))
                closes = right if character == "*" else right and (not left or is_punctuation(after))
                put(Span("run", character, count=len(run), opens=opens, closes=closes))
                at += len(run)
            elif character == "&" and re.compile(r"&(?:#\d+|#x[0-9A-Fa-f]+|[A-Za-z]+);").match(text, at):
                end = text.index(";", at) + 1
                words.append(html.unescape(text[at:end]))
                at = end
            elif character == "\n":
                if "".join(words).endswith("  "):
                    put(Span("html", " ", "<br>\n"))
                else:
                    words.append(" ")
                at += 1
            else:
                words.append(character)
                at += 1
        if words:
            spans.append(Span("words", "".join(words)))
        return spans

    def bracketed(self, text: str, start: int) -> tuple[str, str, int] | None:
        """[label](target) at this place, with whatever the label holds, or nothing."""
        depth, at = 0, start
        while at < len(text):
            character = text[at]
            if character == "\\":
                at += 1
            elif character == "`":
                run = re.compile(r"`+").match(text, at).group()
                end = re.compile(rf"(?<!`){run}(?!`)").search(text, at + len(run))
                at = end.end() - 1 if end else at
            elif character == "$" and dollar_end(text, at) > 0:
                at = dollar_end(text, at)
            elif character == "[":
                depth += 1
            elif character == "]":
                depth -= 1
                if not depth:
                    break
            at += 1
        else:
            return None
        if text[at + 1:at + 2] != "(":
            return None
        found = re.compile(r"\(\s*(?:<([^<>\n]*)>|((?:[^\s()\\]|\\.|\((?:[^\s()\\]|\\.)*\))*))"
                           r"(?:\s+(?:\"[^\"]*\"|'[^']*'))?\s*\)").match(text, at + 1)
        if not found:
            raise SourceError(f"a link that cannot be read: {text[start:at + 40]!r}")
        return text[start + 1:at], found.group(1) or found.group(2) or "", found.end()

    def link(self, label: str, target: str, plain: bool = False) -> Span:
        inner = escape(label) if plain else Line(self.book, self.document, self.number, links=False).html(label)
        address, named = self.book.address(target, self.document)
        words = re.sub(r"<annotation.*?</annotation>|<[^>]+>", "", inner)
        kind = ' class="web"' if plain else ""
        return Span("html", html.unescape(words), f'<a{kind} href="{attribute(address)}">{inner}</a>'
                    if self.links else inner, names=named)

    def code(self, text: str, following: str) -> Span:
        body = f"<code>{escape(text)}</code>"
        address = named = None
        file = re.match(r"(?:,| \()\s*`(?:[^\s`]*/)?(\w+\.lean)`", following)
        place = self.book.lean.get(text) or (file and self.book.lean.get((file.group(1), text)))
        if place:
            address = f"{FILES}{FOLDER}/{place[0]}#L{place[1]}"
            kind = "name"
        else:
            address, named = self.book.file_named(text, self.document)
            kind = "file"
            lines = re.match(r",\s+lines?\s+(\d+)(?:\s+to\s+(\d+))?", following)
            if address and text.endswith(".lean") and lines:
                address += f"#L{lines.group(1)}" + (f"-L{lines.group(2)}" if lines.group(2) else "")
        if address and self.links:
            body = f'<a class="{kind}" href="{attribute(address)}">{body}</a>'
        return Span("html", text, body, names=named)

    # second: which stars belong together (the rules of CommonMark)

    def pair(self, spans: list[Span]) -> None:
        open_runs: list[Span] = []
        for span in (span for span in spans if span.kind == "run"):
            whole = span.count
            while span.closes and span.count:
                for index in range(len(open_runs) - 1, -1, -1):
                    other = open_runs[index]
                    if other.text == span.text and other.count and not (
                        (other.closes or span.opens) and (other.whole + whole) % 3 == 0
                        and (other.whole % 3 or whole % 3)
                    ):
                        break
                else:
                    break
                used = 2 if other.count > 1 and span.count > 1 else 1
                tag = "strong" if used == 2 else "em"
                other.after.insert(0, f"<{tag}>")
                span.before.append(f"</{tag}>")
                other.count -= used
                span.count -= used
                del open_runs[index + 1:]
                if not other.count:
                    open_runs.pop()
            if span.opens and span.count:
                span.whole = whole
                open_runs.append(span)
        for span in spans:
            if span.kind == "run" and span.count and (span.count > 1 or span.opens or span.closes):
                raise SourceError(f"{span.text * span.count} opens or closes nothing (for the sign itself write "
                                  f"\\{span.text})")

    # third: straight quotation marks become curly ones

    def curl(self, spans: list[Span]) -> None:
        seen = [span.text * span.count if span.kind == "run" else span.text for span in spans]
        for index, span in enumerate(spans):
            if span.kind != "words" or not re.search(r"[\"']", span.text):
                continue
            before = "".join(seen[:index])[-1:]
            after = "".join(seen[index + 1:])[:1]
            out = []
            for place, character in enumerate(span.text):
                if character in "\"'":
                    previous = span.text[place - 1] if place else before
                    following = span.text[place + 1] if place + 1 < len(span.text) else after
                    opening = not previous or previous.isspace() or previous in "([{“‘–-/"
                    if character == '"':
                        character = "“" if opening else "”"
                    else:
                        character = "‘" if opening and not following.isdigit() else "’"
                out.append(character)
            span.text = seen[index] = "".join(out)

    # last: write it down

    def write(self, spans: list[Span]) -> str:
        out: list[str] = []
        named = None      # the document that this sentence has named so far
        bound = False     # whether a section of it has been named too
        since = ""        # what came since it was named
        for index, span in enumerate(spans):
            if span.kind == "run":
                out += [*span.before, span.text * span.count, *span.after]
            elif span.kind == "html":
                out.append(span.html)
                if span.names:
                    named, bound, since = span.names, False, ""
                else:
                    since += span.text
            elif span.kind == "formula":
                tail = ""
                if index + 1 < len(spans) and spans[index + 1].kind == "words":
                    closers = CLOSERS.match(spans[index + 1].text)
                    if closers:  # a comma does not begin the next line
                        tail = closers.group()
                        spans[index + 1].text = spans[index + 1].text[closers.end():]
                        if re.search(r"[.!?]", tail):
                            named, bound, since = None, False, ""
                if not tail:
                    out.append(span.html)
                elif span.html.startswith("<span"):
                    out.append(f"{span.html.removesuffix('</span>')}{escape(tail)}</span>")
                else:
                    out.append(f'<span class="keep">{span.html}{escape(tail)}</span>')
                since += span.text + tail
            else:
                at = 0
                following = next((other for other in spans[index + 1:] if other.kind != "run"), None)
                for found in REFERENCE.finditer(span.text):
                    out.append(escape(span.text[at:found.start()]))
                    since += span.text[at:found.start()]
                    at = found.end()
                    if found["end"]:
                        out.append(found["end"])
                        named, bound, since = None, False, ""
                        continue
                    if found["mark"]:
                        kind = found["mark"].strip("[]").lower()
                        out.append(f'<span class="mark {kind}">{found["mark"]}</span>')
                        since += found["mark"]
                        continue
                    where = self.meaning(found, span.text[found.end():], following, named, bound, since)
                    bound = bound or (where is not None and where is named)
                    out.append(self.references(found, where))
                    since += found.group()
                out.append(escape(span.text[at:]))
                since += span.text[at:]
        return "".join(out)

    def meaning(self, found: re.Match, rest: str, following: Span | None, named, bound: bool, since: str):
        """The document that "section 9", "leap 5" or "Theorem 1" speaks of, or nothing if that is not plain."""
        if found["word"].lower().startswith("leap"):
            return self.book.documents.get("leaps")
        called = re.match(rf"\s+(?:of|in)\s+the\s+({'|'.join(CALLED)})\b", rest)
        if called:
            return self.book.documents.get(CALLED[called.group(1)])
        if named:
            near = re.fullmatch(r"\s*[,:(]?\s*(?:in |see )?", since)
            return named if isinstance(named, Document) and (near or bound) else None
        of = re.match(r"\s+(?:of|in)\s+(?:the\s+)?$", rest)
        if of and following is not None and following.kind == "html":
            return following.names if isinstance(following.names, Document) else (
                None if rest.strip().startswith("of") else self.document)
        if re.match(r"\s+of\b(?! this\b)", rest):
            return None
        if place(found["word"], re.match(r"[\d.]+", found["numbers"]).group()) in self.document.anchors:
            return self.document
        return self.book.documents.get(self.document.page.numbers, self.document)

    def references(self, found: re.Match, where) -> str:
        word, numbers = found["word"], found["numbers"]
        several = word.endswith("s")
        out = []
        for index, part in enumerate(re.split(r"(\d+(?:\.\d+)*)", numbers)):
            label = f"{word} {part}" if index == 1 else part
            anchor = place(word, part)
            if index % 2 and (several or index == 1) and self.links and where is not None \
                    and anchor in where.anchors and not (where is self.document and anchor in self.defines):
                address = ("" if where is self.document else f"../{where.page.slug}/") + f"#{anchor}"
                out.append(f'<a class="ref" href="{address}">{escape(label)}</a>')
            else:
                out.append(escape(label))
        return "".join(out)


# ---------------------------------------------------------------- the papers together

VERDICT = re.compile(r"^\*\*(?:[^*]|\*(?!\*))+\*\*\s+\*(Landed|Failed|Agrees|Out of reach)\b")
VERDICTS = {"Landed": "landed", "Failed": "failed", "Agrees": "agrees", "Out of reach": "open"}


class Document:
    """One paper: its blocks, its title and every place in it that a link can lead to."""

    def __init__(self, page: Page):
        self.page = page
        path = RELEASE / page.source
        if not path.is_file():
            raise SourceError(f"{page.source} is missing")
        text = with_dollars(path.read_text(encoding="utf-8").replace("\r\n", "\n")).expandtabs(4)
        try:
            self.blocks = read_blocks(list(enumerate(text.split("\n"), 1)))
        except SourceError as problem:
            raise SourceError(f"{page.source}: {problem}") from None
        if not self.blocks or self.blocks[0].kind != "heading" or self.blocks[0].level != 1:
            raise SourceError(f"{page.source}: the file does not begin with its title")
        self.title = page.title or self.blocks.pop(0).text
        if page.title:
            self.blocks.pop(0)
        self.version = self.take_byline()
        self.anchors: set[str] = set()
        self.slugs: dict[str, str] = {}     # GitHub's name for a heading, and ours
        self.leaps: dict[int, str] = {}     # for the ledger: number and verdict
        self.figures: list[str] = []
        self.words = 0
        self.level_headings()
        self.name_places(self.blocks)

    def take_byline(self) -> str:
        """The line with author and date goes into the head of the page. Only its date is kept from it."""
        if self.blocks and self.blocks[0].kind == "words":
            found = re.match(rf"\*\*{AUTHOR}\*\* · {PROGRAMME} · (.+)$", self.blocks[0].text, re.S)
            if found:
                self.blocks.pop(0)
                return " ".join(found.group(1).split())
        return ""

    def level_headings(self) -> None:
        """One title to a page: further headings of the first level, and all below them, move down by one."""
        moved = 0
        last = 1
        for block in self.blocks:
            if block.kind != "heading":
                continue
            if block.level == 1:
                moved = 1
            block.level += moved
            if block.level > last + 1:
                raise SourceError(f"{self.page.source}: line {block.line}: this heading skips a level")
            last = block.level

    def claim(self, anchor: str) -> str:
        name, number = anchor, 2
        while name in self.anchors:
            name, number = f"{anchor}-{number}", number + 1
        self.anchors.add(name)
        return name

    def name_places(self, blocks: list[Block]) -> None:
        for block in blocks:
            if block.kind == "heading":
                plain = re.sub(r"[`*$]|\[|\]\([^)]*\)|\]", "", block.text)
                number = re.match(r"(\d+(?:\.\d+)*)\.?\s", plain)
                slug = re.sub(r"[^\w\- ]", "", plain.lower()).strip().replace(" ", "-")
                short = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFKD", plain.lower()).encode(
                    "ascii", "ignore").decode()).strip("-")
                while len(short) > 60:
                    short = short.rpartition("-")[0] if "-" in short[:61] else short[:60]
                block.ids = [self.claim(f"section-{number.group(1).replace('.', '-')}" if number else short or "part")]
                self.slugs[slug] = block.ids[0]
            elif block.kind == "words":
                block.ids = [
                    self.claim(f"theorem-{number}")
                    for number in re.findall(r"Theorem (\d+)(?:, [^.\[]{1,80})? \[Lean\]", block.text)
                    if f"theorem-{number}" not in self.anchors
                ]
            elif block.kind == "quote":
                self.name_places(block.blocks)
            elif block.kind == "list":
                for index, item in enumerate(block.items):
                    verdict = VERDICT.match(item[0].text) if item and item[0].kind == "words" else None
                    if self.page.slug == "leaps" and block.ordered and verdict:
                        number = block.start + index
                        if number in self.leaps:
                            raise SourceError(f"{self.page.source}: line {item[0].line}: leap {number} is there twice")
                        self.leaps[number] = VERDICTS[verdict.group(1)]
                        self.anchors.add(f"leap-{number}")
                    self.name_places(item)


class Book:
    """All papers, the Lean names and the files of the release, and the way from one to the other."""

    def __init__(self) -> None:
        self.lean = lean_names()
        self.problems: list[str] = []
        self.documents: dict[str, Document] = {}
        for page in PAGES:
            try:
                self.documents[page.slug] = Document(page)
            except SourceError as problem:
                self.problems.append(str(problem))
        self.by_source = {document.page.source: document for document in self.documents.values()}
        self.pictures: dict[str, Path] = {}
        self.sizes: dict[str, tuple[int, int]] = {}

    def address(self, target: str, document: Document) -> tuple[str, object]:
        """Where a link of the Markdown leads on the site, and the paper that it names."""
        if re.match(r"https?://", target):
            return target, None
        if re.match(r"[A-Za-z][A-Za-z0-9+.\-]*:", target):
            raise SourceError(f"a link that is neither to a file nor to the web: {target}")
        path, _, fragment = target.partition("#")
        path = unquote(path)
        here = posixpath.dirname(document.page.source)
        inside = posixpath.normpath(posixpath.join(here, path)) if path else document.page.source
        other = self.by_source.get(inside)
        if other:
            place = ""
            if fragment:
                place = other.slugs.get(fragment) or (fragment if fragment in other.anchors else "")
                if not place:
                    raise SourceError(f"a link to a place that is not there: {target}")
                place = f"#{place}"
            return (place or "#top") if other is document else f"../{other.page.slug}/{place}", other
        whole = posixpath.normpath(posixpath.join(FOLDER, here, path))
        if whole.startswith("..") or not (ROOT / whole).exists():
            raise SourceError(f"a link to a file that is not there: {target}")
        home = FOLDERS if (ROOT / whole).is_dir() else FILES
        named = OTHER if whole.endswith((".md", ".lean")) else None
        return home + percent(whole) + (f"#{fragment}" if fragment else ""), named

    def file_named(self, text: str, document: Document) -> tuple[str | None, object]:
        """The address of a file that is only named, in backticks, or nothing if there is no such file."""
        command = re.match(r"python3? (?:-\S+ )*(\S+\.py)(?= |$)", text)
        name = command.group(1) if command else text
        if not re.fullmatch(r"[\w.\-/]+(?:\.(?:md|py|lean|html|json|txt|pdf|toml|png)|/)", name):
            return None, None
        if posixpath.basename(name) in MOVING and (SITE_FOLDER / MOVING[posixpath.basename(name)]).is_file():
            return f"../../{MOVING[posixpath.basename(name)]}", None
        here = posixpath.dirname(document.page.source)
        for folder in (here, "", "patterns", "formal", "formal/InsideKernel", "formal/InsideKernel/.."):
            inside = posixpath.normpath(posixpath.join(folder, name))
            if inside.startswith("..") or inside == ".":
                continue
            other = self.by_source.get(inside)
            if other:
                return "#top" if other is document else f"../{other.page.slug}/", other
            path = RELEASE / inside
            if path.is_dir() if name.endswith("/") else path.is_file():
                home = FOLDERS if path.is_dir() else FILES
                return home + percent(f"{FOLDER}/{inside}"), OTHER if name.endswith((".md", ".lean")) else None
        if name.endswith(".lean") and ".." not in name and (ROOT / "formal" / name).is_file():  # the older library
            return FILES + percent(f"formal/{name}"), OTHER
        return None, None

    def picture(self, target: str, document: Document) -> tuple[str, int, int]:
        """Take a picture along, and say where it will be and how large it is."""
        path = (RELEASE / posixpath.dirname(document.page.source) / unquote(target)).resolve()
        if not path.is_file() or RELEASE.resolve() not in path.parents:
            raise SourceError(f"a picture that is not there: {target}")
        if self.pictures.setdefault(path.name, path) != path:
            raise SourceError(f"two pictures with the name {path.name}")
        if path.name not in self.sizes:
            with path.open("rb") as file:
                head = file.read(24)
            if head[:8] != b"\x89PNG\r\n\x1a\n":
                raise SourceError(f"only PNG pictures are known: {target}")
            self.sizes[path.name] = struct.unpack(">II", head[16:24])
        if path.name not in document.figures:
            document.figures.append(path.name)
        return f"../figures/{percent(path.name)}", *self.sizes[path.name]


# ---------------------------------------------------------------- from blocks to HTML

TAGS = re.compile(r"<annotation.*?</annotation>|<[^>]+>", re.S)


def plain(source: str) -> str:
    """What is left of a piece of HTML when all tags are taken away."""
    return " ".join(html.unescape(TAGS.sub("", source)).split())


def in_italics(block: Block) -> bool:
    """Whether a paragraph, or every item of a list, stands in italics from its beginning to its end."""
    if block.kind == "list":
        return all(item and all(in_italics(part) for part in item) for item in block.items)
    bare = re.sub(r"\$[^$]+\$|`[^`]*`", "", block.text).strip()
    return block.kind == "words" and bool(re.fullmatch(r"\*[^*]+\*", bare))


def statement_end(blocks: list[Block], at: int) -> int:
    """Where the statement of the theorem ends that begins here, or 0 if none begins here.

    A statement may go on in a formula or a list, and after that in a paragraph in italics or one that begins with
    "Then".
    """
    if blocks[at].kind != "words" or not re.match(r"\*\*Theorem \d", blocks[at].text):
        return 0
    bare = re.sub(r"`[^`]*`", "", blocks[at].text).strip()
    goes_on = not re.search(r"[.!?)\]][*_]*$", bare) or bool(re.fullmatch(r"\*\*[^*]+\*\*(?: \([^()]*\))?\.?", bare))
    end = at + 1
    while end < len(blocks):
        block, before = blocks[end], blocks[end - 1].kind
        if not (
            (block.kind in ("formula", "list") and (goes_on or in_italics(block)))
            or (block.kind == "words" and before != "words" and (
                in_italics(block) or (goes_on and block.text.startswith("Then "))))
        ):
            break
        end += 1
    return end


MATH = re.compile(r"<math.*?</math>", re.S)


def room(text: str) -> float:
    """About how wide a piece of text is in a table, in rem."""
    return sum(0.23 if sign in " .,:;|()'’il" else 0.48 for sign in text)


def widest(cell: str) -> float:
    """The room for the widest piece of a cell that cannot be broken: a word or a whole formula."""
    pieces = [plain(formula) for formula in MATH.findall(cell)] + plain(MATH.sub(" ", cell)).split()
    return max((room(piece) for piece in pieces), default=0)


class Writer:
    def __init__(self, book: Book, document: Document):
        self.book = book
        self.document = document
        self.contents: list[tuple[int, str, str]] = []
        self.heading = plain(self.line(document.title, 1, links=False))

    def line(self, text: str, number: int, links: bool = True, defines: tuple = ()) -> str:
        try:
            return Line(self.book, self.document, number, links, defines).html(text)
        except SourceError as problem:
            self.book.problems.append(f"{self.document.page.source}: near line {number}: {problem}")
            return ""

    def blocks(self, blocks: list[Block], tight: bool = False) -> str:
        out = []
        at = 0
        while at < len(blocks):
            end = statement_end(blocks, at)
            inner = "\n".join(self.block(block, tight) for block in blocks[at:max(end, at + 1)])
            out.append(f'<div class="theorem">\n{inner}\n</div>' if end else inner)
            at = max(end, at + 1)
        return "\n".join(out)

    def block(self, block: Block, tight: bool) -> str:
        return getattr(self, f"write_{block.kind}")(block, tight)

    def write_heading(self, block: Block, tight: bool) -> str:
        level = min(block.level, 6)
        inner = self.line(block.text, block.line)
        self.contents.append((level, block.ids[0], self.line(block.text, block.line, links=False)))
        self.heading = plain(inner)
        return f'<h{level} id="{block.ids[0]}">{inner}</h{level}>'

    def write_words(self, block: Block, tight: bool) -> str:
        inner = self.line(block.text, block.line, defines=tuple(block.ids))
        place = f' id="{block.ids[0]}"' if block.ids else ""
        rest = "".join(f'<a id="{name}"></a>' for name in block.ids[1:])
        if tight and not block.ids:
            return inner
        return f"<p{place}>{rest}{inner}</p>"

    def write_formula(self, block: Block, tight: bool) -> str:
        try:
            expect_formula(block.text)
            parts = [mathml(piece, True) for piece in pieces(block.text) or [""]]
        except SourceError as problem:
            self.book.problems.append(f"{self.document.page.source}: near line {block.line}: {problem}")
            return ""
        scrolls = ' role="group" aria-label="Formula" tabindex="0"' if max(width for _, width in parts) > 15 else ""
        return f'<div class="formula"{scrolls}>{" ".join(source for source, _ in parts)}</div>'

    def write_code(self, block: Block, tight: bool) -> str:
        return f'<pre tabindex="0"><code>{escape(block.text)}\n</code></pre>'

    def write_rule(self, block: Block, tight: bool) -> str:
        return "<hr>"

    def write_quote(self, block: Block, tight: bool) -> str:
        inner = self.blocks(block.blocks)
        alone = len(block.blocks) == 1 and re.fullmatch(r"\*\*[^*]+\*\*", block.blocks[0].text.strip())
        kind = ' class="law"' if alone else ""
        return f"<blockquote{kind}>\n{inner}\n</blockquote>"

    def write_picture(self, block: Block, tight: bool) -> str:
        try:
            source, width, height = self.book.picture(block.target, self.document)
        except SourceError as problem:
            self.book.problems.append(f"{self.document.page.source}: near line {block.line}: {problem}")
            return ""
        caption = self.line(block.text, block.line)
        words = plain(caption)
        if not block.text.strip():
            self.book.problems.append(f"{self.document.page.source}: near line {block.line}: a picture without words")
        short = ""
        for sentence in re.findall(r".+?[.!?](?=\s|$)|.+$", words):
            if len(short) > 50:
                break
            short = f"{short} {sentence.strip()}".strip()
        first = re.match(r"([^.:?!<>]{4,90}[.?!])(\s.+)$", caption, re.S)
        if first and short:
            caption = f"<b>{first.group(1)}</b>{first.group(2)}"
        return (
            f'<figure>\n<a href="{source}"><img src="{source}" width="{width}" height="{height}" loading="lazy" '
            f'decoding="async" alt="{attribute(short)}"></a>\n'
            f'<figcaption>{caption} <a class="larger" href="{source}">Open the picture</a></figcaption>\n</figure>'
        )

    def write_list(self, block: Block, tight: bool) -> str:
        tag = "ol" if block.ordered else "ul"
        start = f' start="{block.start}"' if block.ordered and block.start != 1 else ""
        out = []
        ledger = False
        for index, item in enumerate(block.items):
            number = block.start + index
            verdict = self.document.leaps.get(number) if block.ordered and item and item[0].kind == "words" \
                and VERDICT.match(item[0].text) else None
            place = f' id="leap-{number}" class="{verdict}"' if verdict else ""
            ledger = ledger or bool(verdict)
            out.append(f"<li{place}>{self.blocks(item, tight=not block.loose)}</li>")
        kind = ' class="ledger"' if ledger else ""
        return f"<{tag}{start}{kind}>\n" + "\n".join(out) + f"\n</{tag}>"

    def write_table(self, block: Block, tight: bool) -> str:
        rows = []
        for index, row in enumerate(block.rows):
            number = block.line + index + (index > 0)
            rows.append([self.line(cell, number) for cell in row])
        texts = [[plain(cell) for cell in row] for row in rows]
        head, body = rows[0], rows[1:]
        columns = range(len(head))
        longest = [max((len(row[column]) for row in texts), default=0) for column in columns]
        numbers = [
            longest[column] < 16 and any(row[column] for row in texts[1:]) and all(
                re.fullmatch(r"[\d\s.,%±+−–×/:]*[a-z%]{0,3}", row[column]) for row in texts[1:])
            for column in columns
        ]
        short = [numbers[column] or all(len(row[column]) < 12 for row in texts[1:]) for column in columns]
        # What its columns need: figures stay on one line, and words may break into lines of some 16 letters.
        width = sum(
            max(
                max(widest(row[column]) for row in rows),
                min(max((room(row[column]) for row in texts[1:]), default=0), 60 if short[column] else 7),
                min(room(texts[0][column]), 4.5),
            ) + 0.9
            for column in columns
        )
        # On a phone a table of sentences is easier to read as a list of cards, and a table of numbers as a table.
        sentences = sum(length > 45 for length in longest)
        stacked = len(head) > 1 and sentences > 0 and (
            sentences > 1 or width > 21 or (len(head) > 2 and max(longest) > 90))
        # On a card every piece carries its heading, with two exceptions. The heading of the piece that begins the card
        # stands once above all cards, and so does the other one if the table has only two columns. And the heading of
        # a column of figures stands before the figure, as in "Step 1".
        numbered = not head[0] and all(re.fullmatch(r"\w{1,3}", row[0]) for row in texts[1:])
        counted = not numbered and any(row[0].isdigit() for row in texts[1:])
        above = {1} if numbered else set() if counted else {0}
        if len(head) == 2:
            above.add(1)
        above = {column for column in above if stacked and head[column]}
        labels = [name if stacked and column not in above else "" for column, name in enumerate(texts[0])]

        def cell(tag: str, inner: str, column: int) -> str:
            side = {"right": "right", "centre": "centre"}.get(block.sides[column], "")
            kinds = [side] if side else []
            if numbers[column]:
                kinds.append("figures")
            elif short[column] and tag == "td":
                kinds.append("short")
            if tag == "th" and column in above:
                kinds.append("shown")
            given = f' class="{" ".join(kinds)}"' if kinds else ""
            if tag == "th":
                given += ' scope="col"'
            elif labels[column] and inner:
                given += f' data-label="{attribute(labels[column])}"'
            return f"<{tag}{given}>{inner}</{tag}>"

        top = ""
        if any(head):
            names = "".join(cell("th" if inner else "td", inner, column) for column, inner in enumerate(head))
            begin = '<thead class="above">' if above else "<thead>"
            top = f"{begin}<tr>{names}</tr></thead>\n"
        under = "\n".join(
            "<tr>" + "".join(cell("td", inner, column) for column, inner in enumerate(row)) + "</tr>" for row in body
        )
        kind = f' class="stacked{" numbered" if numbered else ""}"' if stacked else ""
        wide = not stacked and width > 21
        style = f' style="min-width:{min(round(width), 60)}rem"' if wide and (width > 28 or not all(short)) else ""
        label = attribute(f"Table: {self.heading}")
        scrolls = f' role="region" aria-label="{label}" tabindex="0"' if wide else ""
        return (
            f'<div class="table"{scrolls}>\n<table{kind}{style}>\n{top}<tbody>\n{under}\n</tbody>\n</table>\n</div>'
        )


# ---------------------------------------------------------------- a whole page

def json_for_page(value: object) -> str:
    return json.dumps(value, ensure_ascii=False, indent=1).replace("<", "\\u003c")


PERSON = {
    "@type": "Person",
    "@id": ORCID_URL,
    "name": AUTHOR,
    "givenName": "Daniel John",
    "familyName": "Murray",
    "identifier": ORCID_URL,
    "url": PROFILE,
    "sameAs": [ORCID_URL, PROFILE],
}
SERIES = {"@type": "CreativeWorkSeries", "name": PROGRAMME, "url": SITE}


def head(title: str, description: str, address: str, kind: str, base: str, extra: str) -> str:
    return f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)} | {PROGRAMME}</title>
<meta name="description" content="{attribute(description)}">
<meta name="author" content="{AUTHOR}">
<meta name="color-scheme" content="light dark">
<link rel="canonical" href="{address}">
<link rel="license" href="{LICENCE}">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}style.css">
<link rel="stylesheet" href="{base}reading.css">
<meta property="og:type" content="{kind}">
<meta property="og:site_name" content="{PROGRAMME}">
<meta property="og:locale" content="en_GB">
<meta property="og:title" content="{attribute(title)}">
<meta property="og:description" content="{attribute(description)}">
<meta property="og:url" content="{address}">
<meta property="og:image" content="{CARD}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{attribute(CARD_ALT)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{attribute(title)}">
<meta name="twitter:description" content="{attribute(description)}">
<meta name="twitter:image" content="{CARD}">
<meta name="twitter:image:alt" content="{attribute(CARD_ALT)}">
{extra}
</head>
"""


def status_box(body: str = "", several: bool = False) -> str:
    what, it = ("Working papers", "them") if several else ("Working paper", "it")
    marks = "\n".join(
        f'<div><dt><span class="mark {mark.lower()}">[{mark}]</span></dt><dd>{meaning}</dd></div>'
        for mark, meaning in MARKS if mark != "F" or "[F]" in body
    )
    return f"""<aside class="status" aria-label="Status and marks">
<p><strong>{what}, not peer reviewed.</strong> Nobody outside has checked {it} yet. What the marks in the papers mean:</p>
<dl>
{marks}
</dl>
</aside>"""


def contents(entries: list[tuple[int, str, str]]) -> str:
    """The table of contents: headings of the second level, with those of the third inside."""
    out: list[str] = []
    inside = False
    for level, place, text in entries:
        if level > 3:
            continue
        if level == 3 and out:
            if not inside:
                out[-1] = out[-1].removesuffix("</li>") + "\n<ol>"
                inside = True
            out.append(f'<li><a href="#{place}">{text}</a></li>')
        else:
            if inside:
                out.append("</ol></li>")
                inside = False
            out.append(f'<li><a href="#{place}">{text}</a></li>')
    if inside:
        out.append("</ol></li>")
    return "\n".join(out)


FEW = 60  # a source with fewer words than this is only holding the place of a text


def minutes(words: int) -> str:
    """A rough time to read, at 230 words a minute."""
    time = max(1, round(words / 230))
    if time > 10:
        time = 5 * round(time / 5)
    return "1 minute" if time == 1 else f"{time} minutes"


def split_title(title: str) -> str:
    """The part after the colon is set smaller. The words of the heading stay as they are."""
    name, colon, rest = title.partition(": ")
    if not colon or len(name) > 60:
        return escape(title)
    return f'{escape(name)}<span class="colon">:</span> <span class="rest">{escape(rest)}</span>'


def ledger(document: Document, warn: list[str]) -> str:
    """All leaps at one glance: one square each, in the colour of what became of it."""
    if not document.leaps:
        return ""
    words = {"landed": "landed", "agrees": "agree with published data", "failed": "failed", "open": "out of reach"}
    count = {kind: sum(verdict == kind for verdict in document.leaps.values()) for kind in words}
    if any(not re.search(rf"\b{number}\b", document.page.description) for number in count.values()):
        warn.append(f"{document.page.source} now counts {count}: the sentences about it in PAGES say something else")
    single = {"landed": "landed", "agrees": "agrees with published data", "failed": "failed", "open": "out of reach"}
    squares = "\n".join(
        f'<li class="{verdict}"><a href="#leap-{number}" aria-label="Leap {number}, {single[verdict]}">{number}</a></li>'
        for number, verdict in sorted(document.leaps.items())
    )
    legend = "\n".join(f'<li class="{kind}">{count[kind]} {text}</li>' for kind, text in words.items() if count[kind])
    return f"""<nav class="glance" aria-label="All {len(document.leaps)} leaps at a glance">
<p>All {len(document.leaps)} leaps at a glance. Each number leads to its story.</p>
<ul class="legend">
{legend}
</ul>
<ol class="squares">
{squares}
</ol>
</nav>
"""


def paper_page(book: Book, document: Document, warn: list[str]) -> str:
    page = document.page
    address = f"{SITE}read/{page.slug}/"
    writer = Writer(book, document)
    title = writer.heading
    body = writer.blocks(document.blocks)
    document.words = len(re.findall(r"\w[\w'’\-]*", plain(re.sub(r"<math.*?</math>|<pre.*?</pre>", " ", body, flags=re.S))))
    document.heading = title
    placeholder = document.words < FEW
    pdf = pdf_of(page)
    if placeholder:
        warn.append(f"{page.source} holds only {document.words} words: its page gets no PDF and asks not to be indexed")
        pdf = None
    document.pdf = pdf
    source = f"{FILES}{FOLDER}/{page.source}"

    keywords = [*page.about, *COMMON]
    extra = [
        f'<link rel="alternate" type="text/markdown" title="The same text as Markdown" href="{RAW}{FOLDER}/{page.source}">',
        f'<meta name="citation_title" content="{attribute(title)}">',
        '<meta name="citation_author" content="Murray, Daniel John">',
        f'<meta name="citation_author_orcid" content="{ORCID_URL}">',
        f'<meta name="citation_publication_date" content="{DATE.replace("-", "/")}">',
        '<meta name="citation_language" content="en">',
        f'<meta name="citation_keywords" content="{attribute("; ".join(keywords))}">',
        f'<meta name="citation_fulltext_html_url" content="{address}">',
        f'<meta property="article:published_time" content="{DATE}">',
        f'<meta property="article:author" content="{ORCID_URL}">',
    ]
    encodings = [{"@type": "MediaObject", "encodingFormat": "text/markdown", "contentUrl": f"{RAW}{FOLDER}/{page.source}"}]
    if pdf:
        extra.append(f'<link rel="alternate" type="application/pdf" href="{address}{pdf.name}">')
        extra.append(f'<meta name="citation_pdf_url" content="{address}{pdf.name}">')
        encodings.insert(0, {"@type": "MediaObject", "encodingFormat": "application/pdf", "contentUrl": f"{address}{pdf.name}"})
    if placeholder:
        extra.append('<meta name="robots" content="noindex">')
    data = {
        "@context": "https://schema.org",
        "@type": "ScholarlyArticle",
        "@id": address,
        "url": address,
        "mainEntityOfPage": address,
        "headline": title,
        "name": title,
        "description": page.description,
        "inLanguage": "en-GB",
        "datePublished": DATE,
        "author": PERSON,
        "license": LICENCE,
        "isAccessibleForFree": True,
        "creativeWorkStatus": "Working paper, not peer reviewed",
        "isPartOf": SERIES,
        "about": [{"@type": "Thing", "name": name} for name in page.about],
        "keywords": keywords,
        "image": CARD,
        "encoding": encodings,
        "isBasedOn": source,
    }
    if page.moving:
        data["subjectOf"] = {"@type": "WebPage", "name": f"{page.name}, in pictures that move", "url": SITE + page.moving}
    extra.append(f'<script type="application/ld+json">\n{json_for_page(data)}\n</script>')

    buttons = []
    if pdf:
        size = pdf.stat().st_size / 1e6
        buttons.append(f'<a class="button main" href="{percent(pdf.name)}">PDF <small>{size:.1f} MB</small></a>')
    if page.moving:
        buttons.append(f'<a class="button{"" if pdf else " main"}" href="../../{page.moving}">Pictures that move</a>')
    buttons.append(f'<a class="button" href="{source}">Source <small>Markdown on GitHub</small></a>')

    version = document.version
    if len(re.findall(r"\d{1,2} \w+ \d{4}", version)) == 1:  # the date of the release stands there already
        version = version.removesuffix(DATE_IN_WORDS).rstrip(", ")
    version = "" if version in ("", "Working paper") else f"<br>\nText: {escape(version[0].lower() + version[1:])}"
    opening = f'<p class="opening">{escape(page.says)}</p>\n' if page.opening else ""
    entries = contents(writer.contents)
    aside = f"""<nav class="contents" aria-label="Contents">
<details>
<summary>Contents</summary>
<ol>
{entries}
</ol>
</details>
</nav>
""" if len(writer.contents) > 1 else ""

    order = [slug for _, _, slugs in GROUPS for slug in slugs]
    place = order.index(page.slug)
    neighbours = []
    if place:
        other = book.documents[order[place - 1]].page
        neighbours.append(f'<a rel="prev" href="../{other.slug}/"><small>Before this</small> {escape(other.name)}</a>')
    if place + 1 < len(order):
        other = book.documents[order[place + 1]].page
        neighbours.append(f'<a rel="next" href="../{other.slug}/"><small>After this</small> {escape(other.name)}</a>')

    return (
        head(title, page.description, address, "article", "../../", "\n".join(extra))
        + f"""<body class="reading" id="top">
<a class="skip" href="#text">Skip to the text</a>
{top_bar("../../", "../")}
<main class="sheet{'' if aside else ' plain'}">
<header class="opener">
<p class="kind">{escape(page.kind)}</p>
<h1>{split_title(title)}</h1>
{opening}<p class="by"><a rel="author" href="{PROFILE}">{AUTHOR}</a> · <a href="{ORCID_URL}">ORCID {ORCID}</a><br>
{PLACE}<br>
<time datetime="{DATE}">{DATE_IN_WORDS}</time>{f" · about {minutes(document.words)} to read" if not placeholder else ""}{version}</p>
<p class="buttons">{" ".join(buttons)}</p>
{status_box(body)}
</header>
{aside}<article class="text" id="text">
{ledger(document, warn)}{body}
</article>
</main>
{footer(document, address, title, neighbours)}
</body>
</html>
"""
    )


def top_bar(home: str, pages: str) -> str:
    here = ' aria-current="page"' if pages == "./" else ""
    return f"""<header class="bar">
<a class="brand" href="{home}">{PROGRAMME}</a>
<nav aria-label="Site"><a href="{pages}"{here}>This edition</a> <a href="{home}records570.html">R570</a> <a href="{home}papers.html">Reading guide</a> <a href="{REPOSITORY}">GitHub</a></nav>
</header>"""


HOW_MADE = (
    "The author set the questions, the framework and the direction. Claude, made by Anthropic, wrote and ran the Lean "
    "proofs and the programs, drew the figures, searched the literature and drafted most of the text, in conversation "
    "with the author. Other AI systems were used as critics. The author is responsible for what is claimed. Nobody "
    "outside has reviewed it."
)


def footer(document: Document | None, address: str, title: str, neighbours: list[str]) -> str:
    notice = f"{FILES}{FOLDER}/NOTICE.md"
    parts = []
    if document:
        around = f'<nav class="around" aria-label="Other papers">\n{chr(10).join(neighbours)}\n</nav>\n' if neighbours else ""
        key = "murray2026" + document.page.slug.replace("-", "")
        parts.append(f"""{around}<section aria-labelledby="cite">
<h2 id="cite">How to cite</h2>
<p>Murray, D. J. (2026). <cite>{escape(title)}</cite>. Working paper, {PROGRAMME}, {DATE_IN_WORDS}. <a class="web" href="{address}">{address}</a></p>
<details>
<summary>The same as BibTeX</summary>
<pre tabindex="0"><code>@misc{{{key},
  author = {{Murray, Daniel John}},
  title  = {{{escape(title)}}},
  year   = {{2026}},
  month  = dec,
  note   = {{Working paper, {PROGRAMME}. Not peer reviewed}},
  url    = {{{address}}}
}}
</code></pre>
</details>
</section>""")
    terms = [FIGURE_TERMS[name] for name in (document.figures if document else []) if name in FIGURE_TERMS]
    parts.append(f"""<section aria-labelledby="licence">
<h2 id="licence">Licence</h2>
<p>Text and figures: <a rel="license" href="{LICENCE}">CC BY 4.0</a>. Programs and Lean proofs: MIT. Data of other people, and what is made from them, keep their own terms: see the <a href="{notice}">notice on data of others</a>.</p>
{"".join(f"<p>{term}</p>" for term in terms)}</section>""")
    parts.append(f"""<section aria-labelledby="made">
<h2 id="made">How it was made</h2>
<p>{HOW_MADE}</p>
</section>""")
    return f'<footer class="end">\n<div class="inner">\n{chr(10).join(parts)}\n</div>\n</footer>'


def pdf_of(page: Page) -> Path | None:
    path = (RELEASE / page.source).with_suffix(".pdf")
    return path if path.is_file() else None


def list_page(book: Book) -> str:
    address = f"{SITE}read/"
    title = "The papers, to read on any screen"
    description = (
        "The One Law and its companion papers as plain web pages with PDFs: what is proved and machine-checked, what is "
        "a bet, and every failed test. Working papers, not peer reviewed."
    )
    order = [slug for _, _, slugs in GROUPS for slug in slugs]
    data = {
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": address,
        "url": address,
        "name": title,
        "description": description,
        "inLanguage": "en-GB",
        "datePublished": DATE,
        "author": PERSON,
        "license": LICENCE,
        "isPartOf": SERIES,
        "hasPart": [
            {"@type": "ScholarlyArticle", "@id": f"{SITE}read/{slug}/", "url": f"{SITE}read/{slug}/",
             "name": book.documents[slug].heading}
            for slug in order
        ],
    }
    groups = []
    for index, (name, note, slugs) in enumerate(GROUPS, 1):
        entries = []
        for slug in slugs:
            document = book.documents[slug]
            page = document.page
            more = []
            if document.pdf:
                more.append(f'<a href="{slug}/{percent(document.pdf.name)}">PDF</a>')
            if page.moving:
                more.append(f'<a href="../{page.moving}">Pictures that move</a>')
            links = "".join(f" · {link}" for link in more)
            entries.append(f"""<li>
<h3><a href="{slug}/">{split_title(document.heading)}</a></h3>
<p>{escape(page.says)}</p>
<p class="small">{escape(page.kind)} · {f"about {minutes(document.words)}" if document.words >= FEW else "the text is still to come"}{links}</p>
</li>""")
        tag = "ol" if index == 1 else "ul"
        groups.append(f"""<section aria-labelledby="group-{index}">
<h2 id="group-{index}">{escape(name)}</h2>
<p>{escape(note)}</p>
<{tag} class="list">
{chr(10).join(entries)}
</{tag}>
</section>""")
    picture = ""
    if "law_skeleton.png" in book.pictures:
        width, height = book.sizes["law_skeleton.png"]
        picture = f"""<figure>
<a href="the-one-law/"><img src="figures/law_skeleton.png" width="{width}" height="{height}" alt="Eight small drawings: the law, the whole, the cut, the part with an arrow, the part with a clock, the way back, gravity, and the outside."></a>
<figcaption>The whole account in eight drawings. <a href="the-one-law/">The One Law</a> goes through them one by one.</figcaption>
</figure>
"""
    return (
        head(title, description, address, "website", "../",
             f'<script type="application/ld+json">\n{json_for_page(data)}\n</script>')
        + f"""<body class="reading" id="top">
<a class="skip" href="#text">Skip to the list</a>
{top_bar("../", "./")}
<main class="sheet plain listing">
<header class="opener">
<p class="kind">Release of {DATE_IN_WORDS}</p>
<h1>{escape(title)}</h1>
<p class="opening">Nothing is ever less than nothing, however many alike travellers go. These papers ask what follows from that one sentence if nothing is put in first from outside, and they keep every test that was lost.</p>
<p class="by"><a rel="author" href="{PROFILE}">{AUTHOR}</a> · <a href="{ORCID_URL}">ORCID {ORCID}</a></p>
{status_box(several=True)}
</header>
<article class="text" id="text">
{picture}{chr(10).join(groups)}
</article>
</main>
{footer(None, address, title, [])}
</body>
</html>
"""
    )


# ---------------------------------------------------------------- looking at what was made

class Reader(HTMLParser):
    """Reads a finished page the way a careful visitor would: words, places, links, headings and pictures."""

    EMPTY = {"meta", "link", "br", "hr", "img", "input", "wbr"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=False)
        self.stack: list[str] = []
        self.ids: list[str] = []
        self.links: list[str] = []
        self.headings: list[int] = []
        self.problems: list[str] = []

    def handle_starttag(self, tag: str, attrs: list) -> None:
        given = dict(attrs)
        if tag not in self.EMPTY:
            self.stack.append(tag)
        if given.get("id"):
            self.ids.append(given["id"])
        for name in ("href", "src"):
            if tag != "link" and given.get(name):
                self.links.append(given[name])
        if re.fullmatch(r"h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag == "img" and not given.get("alt"):
            self.problems.append(f"a picture without words for it: {given.get('src')}")
        if tag == "a" and "a" in self.stack[:-1]:
            self.problems.append(f"a link inside a link: {given.get('href')}")

    def handle_endtag(self, tag: str) -> None:
        if not self.stack or self.stack[-1] != tag:
            self.problems.append(f"</{tag}> closes {self.stack[-1:]}")
        else:
            self.stack.pop()

    def handle_data(self, data: str) -> None:
        if {"script", "style", "annotation", "code", "pre"} & set(self.stack):
            return
        stray = re.search(r"\*\*|~~|\]\(|[$`\\]", data) or (
            "math" not in self.stack and "|" in data and "title" not in self.stack)
        if stray:
            self.problems.append(f"unconverted Markdown or LaTeX: {data.strip()[:80]!r}")


def look_over(files: dict[str, bytes]) -> list[str]:
    """Every fault in the finished pages: leftovers, links that lead nowhere, places that are there twice."""
    problems: list[str] = []
    read: dict[str, Reader] = {}
    for name, content in files.items():
        if name.endswith(".html"):
            reader = Reader()
            reader.feed(content.decode("utf-8"))
            reader.close()
            read[name] = reader
            problems += [f"{name}: {problem}" for problem in reader.problems]
            if reader.stack:
                problems.append(f"{name}: never closed: {reader.stack}")
            if len(set(reader.ids)) != len(reader.ids):
                twice = sorted({place for place in reader.ids if reader.ids.count(place) > 1})
                problems.append(f"{name}: places that are there twice: {', '.join(twice)}")
            if reader.headings[:1] != [1] or reader.headings.count(1) != 1:
                problems.append(f"{name}: a page needs one title, at its beginning")
            for before, after in zip(reader.headings, reader.headings[1:]):
                if after > before + 1:
                    problems.append(f"{name}: a heading of level {after} right after one of level {before}")
    for name, reader in read.items():
        for link in reader.links:
            if re.match(r"https?:", link):
                continue
            path, _, place = link.partition("#")
            target = posixpath.normpath(posixpath.join("read", posixpath.dirname(name), unquote(path))) if path else f"read/{name}"
            if path.endswith("/") or (path and not posixpath.splitext(target)[1]):
                target = posixpath.normpath(posixpath.join(target, "index.html"))
            inside = target.removeprefix("read/") if target.startswith("read/") else None
            if inside is not None and inside in files:
                if place and place not in read[inside].ids:
                    problems.append(f"{name}: no place #{place} in {inside}")
            elif target.startswith("..") or not (SITE_FOLDER / target).is_file() or inside is not None:
                problems.append(f"{name}: a link that leads nowhere: {link}")
    return problems


def line_numbers(book: Book) -> list[str]:
    """Places where a paper names a theorem and a line of a Lean file, and the theorem stands on another line."""
    warnings = []
    pattern = re.compile(
        r"`(?P<name>[\w.]+)`(?: \(| \| |, )(?:`(?:[^\s`]*/)?(?P<file>\w+\.lean)`, )?line (?P<line>\d+)"
        r"|`(?:[^\s`]*/)?(?P<only>\w+\.lean)`"
    )
    for document in book.documents.values():
        text = (RELEASE / document.page.source).read_text(encoding="utf-8")
        for number, line in enumerate(text.split("\n"), 1):
            file = ""  # the file that this paragraph has named last
            for found in pattern.finditer(line):
                file = found["file"] or found["only"] or file
                place = book.lean.get(found["name"] or "") or book.lean.get((file, found["name"]))
                if place and file and (posixpath.basename(place[0]), place[1]) != (file, int(found["line"])):
                    warnings.append(f"{document.page.source}: line {number}: {found['name']} is in "
                                    f"{posixpath.basename(place[0])}, line {place[1]}, and the text says {file}, "
                                    f"line {found['line']}")
    return warnings


def build() -> tuple[dict[str, bytes], list[str]]:
    """Every file of site/read/, by name, and what the person who runs this should know."""
    book = Book()
    if book.problems:
        raise SourceError("\n".join(book.problems))
    warnings: list[str] = []
    files: dict[str, bytes] = {}
    for document in book.documents.values():
        name = f"{document.page.slug}/index.html"
        files[name] = paper_page(book, document, warnings).encode("utf-8")
        if document.pdf:
            files[f"{document.page.slug}/{document.pdf.name}"] = document.pdf.read_bytes()
    files["index.html"] = list_page(book).encode("utf-8")
    for name, path in sorted(book.pictures.items()):
        files[f"figures/{name}"] = path.read_bytes()
    if book.problems:
        raise SourceError("\n".join(book.problems))
    problems = look_over(files)
    if problems:
        raise SourceError("\n".join(problems))
    warnings += line_numbers(book)
    if not (SITE_FOLDER / "card-one-law.png").is_file():
        warnings.append("site/card-one-law.png is not there yet, and the previews of these pages point to it")
    return dict(sorted(files.items())), warnings


def same(name: str, wanted: bytes, path: Path) -> bool:
    found = path.read_bytes()
    if name.endswith(".html"):  # Git may have changed the ends of the lines
        found = found.replace(b"\r\n", b"\n")
    return found == wanted


def main() -> int:
    parser = argparse.ArgumentParser(description="Build the reading pages in site/read/ from the papers.")
    parser.add_argument("--check", action="store_true", help="write nothing, and fail if site/read/ is out of date")
    chosen = parser.parse_args()
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    try:
        files, warnings = build()
    except SourceError as problem:
        print(problem, file=sys.stderr)
        print("Nothing was written.", file=sys.stderr)
        return 1
    for warning in warnings:
        print(f"note: {warning}", file=sys.stderr)
    there = {path.relative_to(OUT).as_posix(): path for path in OUT.rglob("*") if path.is_file()} if OUT.is_dir() else {}
    changed = [name for name, content in files.items() if name not in there or not same(name, content, there[name])]
    stale = sorted(set(there) - set(files))
    if chosen.check:
        for name in changed:
            print(f"out of date: site/read/{name}", file=sys.stderr)
        for name in stale:
            print(f"not needed any more: site/read/{name}", file=sys.stderr)
        if changed or stale:
            print("Run: python site/build_reading.py", file=sys.stderr)
            return 1
        print(f"site/read/ is up to date: {len(files)} files")
        return 0
    for name in changed:
        path = OUT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(files[name])
    for name in stale:
        there[name].unlink()
    for folder in sorted((path for path in OUT.rglob("*") if path.is_dir()), reverse=True):
        if not any(folder.iterdir()):
            folder.rmdir()
    pages = sum(name.endswith(".html") for name in files)
    print(f"site/read/: {pages} pages, {len(files) - pages} pictures and PDFs, {len(changed)} written, {len(stale)} removed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

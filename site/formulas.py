"""GitHub's safe way to write a formula, turned back into dollars.

GitHub runs Markdown before it looks for formulas. Between plain dollars it takes the backslash off
signs like \\, and \\{ and reads stars as italics. So the papers write such formulas as $`...`$ or in a
block marked math. The builders of this site want plain dollars. .github/scripts/formulas.py goes the
other way and finds formulas that GitHub would spoil.
"""
import re


def with_dollars(text):
    """The same text with every formula between dollars, line for line."""
    text = re.sub(r"^```math\n(.*?)\n```$", lambda m: "$$\n" + m[1] + "\n$$", text, flags=re.S | re.M)
    text = re.sub(r"\$`\\displaystyle (.+?)`\$", lambda m: "$$" + m[1] + "$$", text)
    return re.sub(r"\$`(.+?)`\$", lambda m: "$" + m[1] + "$", text)

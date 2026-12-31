# Scope of the proof checks

[Guide](README.md) · [Statement templates](Questions.in) · [Names](comparator.json) · [Export replay](compare.py) · [Verifier](verify.py)

[Cycles](Cycles.lean) checks the mean length and reward inequalities, number of starts, coefficient and final combination of the two estimates. [Five reports](Cycles-log.txt). [Quality](Quality.lean) checks the two channel statistics, the decomposition of the horizon term, conversion to accuracy and a convexity inequality for merging two categories. [Five reports](Quality-log.txt).

All ten reports list propext, Classical.choice and Quot.sound. Con-leche and con-ron accepted the exported answers against the templates. Con-leche detected a changed denominator from 60 to 30 in the final combination. The physical construction, control reduction and random-length argument in [Feedback](Feedback.md) are written proofs. No single Lean declaration certifies the full result.

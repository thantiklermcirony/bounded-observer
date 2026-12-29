# R367 · Can the phases calibrate the second wait?

[Lean proof](Ratio.lean) · [Axiom report](Ratio-log.txt)

Yes, given three correctly matched phases at each wait, measured exactly in turns, with no nonzero integer linear relation among the three **unwrapped** first-wait values. Any alternative lifts add integers to those values. Matching the second readings then implies that the difference between the two proposed wait ratios times the original triple is a linear combination of two integer vectors.

If the ratios differed, the cross product of those integer vectors would give an integer relation on the triple. Independence forces the cross product to vanish. Pairwise elimination then forces both vectors to vanish, which would make the original triple zero. This contradiction establishes `ratio_unique`. For an irrational ratio, `lifts_unique` also rules out all six integer shifts.

Two matched phases do not give a uniform guarantee. For any positive values x and y, the distinct positive ratios (x+1)/y and x/y agree after shifting the first pair by (1,0) and the second by (0,1). The theorem `two_alias` checks this construction. This is an existence example for each pair of first-wait values. It does not assert an ambiguity at every prescribed ratio.

The result identifies a relative time scale under the stated assumptions. Frequency matching, verification of independence, noise tolerance and recovery of an absolute time scale require separate arguments.

Check in the pinned Lean environment with `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Ratio.lean`.

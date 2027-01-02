# Bounded Observer · When can the observer tell?

**R577 · Daniel John Murray · 2 January 2027 · Local research review**

[Try the two experiments](Draft-R577/Nine.html) · [R577 papers and verification guide](Draft-R577/README.md) · [Review of Agent 3's work](Draft-R577/Collaboration.md) · [R576 overview](Where-we-stand-R576.md)

Last time we found two miniature worlds an observer could confuse. This time we asked what the observer would actually have to build to tell them apart, whether a cheaper method could work and how the answer changes if we guessed the allowed paths incorrectly.

## Three results to take seriously

**The most important mathematical advance concerns the number of directions.** The earlier proof required a limit on how many slow modes existed. The [new argument](Draft-R577/Sign.md) uses a different set of conditions. It counts independent controls, starting with three of them. A preparation that reveals a fourth direction forces a signed interference score down to at most one eighth when the initial score is one and pulse gains are calibrated. A [four-direction construction](Draft-R577/signcheck.txt) hits that ceiling. A separate argument gives [a lower bound on a hidden memory](Draft-R577/Scramble.md) if a large system appears small in the stated tests.

**The most striking experiment concerns the observer itself.** Nine laws in the study have exactly the same ordinary frequency list. An observer with a finite clock, an exchangeable spin pair and coherent controls can ask whether the reference law is present. [Five forward calls suffice](Draft-R577/Five.md). [Four cannot](Draft-R577/Nine.md) under that launch and access convention. The decision is exact in the ideal model. Under stronger controls the full label can be identified in five calls too. The [companion-wave and mass studies](Draft-R577/Partner.md) give other ways to constrain the rule.

**The most useful failure concerns the assumptions behind the instrument.** In the lower panel of the [interactive experiment](Draft-R577/Nine.html), select a quarter turn and then the setting between checks. A wider-range model can agree on every quarter turn and still differ by 72.86 percentage points at 67.5°. Even finitely many local derivatives can be hidden. [The proof](Draft-R577/Range.md) explains which additional knowledge of physical range is enough and what can be said without it.

## Why this matters for the larger programme

A model that reproduces familiar observations may still have the wrong hidden rule. Each result above identifies either a way to distinguish competing descriptions or a limitation on how much confidence that distinction warrants. The thread linking them is experimental access. We must learn which comparisons an observer built from the dynamics can actually carry out.

The direction proof assumes linear quantum generators and calibrated response. The eight-mark model is one supplied realization. The known range and access assumptions remain substantial. The conclusions about independent controls and reachable modes do not yet establish the physical dimension of our universe or the complete set of laws governing it. Gravity, matter selection, constants and experience are still open parts of that goal.

## Evidence in this archive

- [R577 strict replay](R577-replay.txt) covers 16 computation transcripts, including four supplied by Agent 3, and 12 Lean declarations across two files. The [formal sign argument](Draft-R577/Sign.lean) and [filter estimate](Draft-R577/FilterPath.lean) have specific scopes described in their papers.
- [The corrected detector](Draft-R577/Branchcheck.md) fixes a reversed bit order in an exported circuit. [The noise analysis](Draft-R577/Readerror.md) separates two error conventions. These are simulated results.
- [Follow-up on ten further exports](R577-Circuit-followup/README.md) checks the separate two-copy detector by parsing and simulating the actual files in Qiskit. All ten matched their stated ideal means to six decimals.
- [R575](Draft-R575/README.md), [R576](Draft-R576/README.md), the [measurement register](Observation-Lab-R576/README.md) and earlier audits are included so local evidence links resolve. Earlier readings are preserved with their original scope. R577 supplies subsequent corrections.

Extract the archive before following its links. All preparation and checking were AI-assisted. The theory has not been physically confirmed. No hardware, public release or journal submission is part of this edition.

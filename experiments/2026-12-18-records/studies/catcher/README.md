# The catcher

18 December 2026 · Synthetic sequence prediction

Can the probabilities a network assigns to short continuations reveal the process that generated its training data? The test compares simulated qubits with four-state classical models. It fits a quadratic cone to predictions and checks how much each symbol distorts it. The network can be queried repeatedly from the same state. This is a stronger form of access than observing a single sequence.

The [first test failed](RESULT.md) despite 16 correct labels out of 18. The revised rule got 19 of 20 new trained networks right and labelled none of 300 untrained controls as round. Both runs used selected synthetic worlds with detectable variation. The comparison does not identify a physical quantum system or establish a general law. The language model gate failed and the transformer work stopped at practice.

## Check the records

Run `python -I check_records.py` here with Python 3 and NumPy. The check reads text only. It verifies nine SHA-256 entries in [LOCK.txt](LOCK.txt) and [LOCK-2.txt](LOCK-2.txt), reconstructs the two seeded label orders and scores the saved verdicts. It also checks the first rule against the stored residuals. The second file omits some inputs to that rule and gives aggregate control counts. Its individual classifications cannot be fully reconstructed from the saved scores. The locks cover rules and code only. They cannot independently establish timing or blinding.

## Scope and safety

This public edition preserves the two rules and their locked source files byte for byte. It includes selected exploratory source and a revised account of the results. No private files, binary data, weights or training checkpoints are included. The archived training and diagnostic scripts may write files, run on import, or load local pickle and PyTorch files. Treat them as source for inspection. Never load untrusted model or key files. The record check imports none of those scripts and requires no model.

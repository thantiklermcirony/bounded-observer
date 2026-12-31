# R453 · What does a world have to remember?

Imagine a source that seems to roll a fresh die every moment. Could one finite device give the same answers without receiving new dice, instructions or a list of future rolls during the experiment?

**For a finite interval and a specified accuracy, yes.** We have a written proof for a broad family of quantum models. The harder question is what size the device must be to work with every permitted measuring apparatus.

## A quantity that survives changes of description

Prepare the quantum system, possibly together with a reference. Ask how quickly its state starts to leave the exact state you prepared. Find the preparation with the largest initial rate. Call that rate $R$. The rate is defined by the effective noise model. Changing the hidden labels used to describe that same model leaves it alone.

The optimization already appears in [quantum metrology](Draft-R453/Context.md). The finding investigated here is what it says about **how large a single closed source must be**.

* For a unit interval, look at the upper tail of a Poisson count of mean $R$.
* Find the smallest count cutoff $k$ with tail strictly below the tolerated probability error. This rule applies away from equality at a threshold.
* If the allowed energy width of the laboratory is $W$, the required source dimension grows as $(1+W)^k$ up to constant factors. This holds for a pure start. It also holds for mixed starts if the source has to report its own detailed event record.

At $R=1$ and one percentage point error, $k=4$. Allowing faster, more resolving laboratories is expensive for the source. A fourth power refers to Hilbert-space dimension. The corresponding number of qubits grows logarithmically with the width. The claim is about a family of increasingly demanding experiments, not the size of the universe.

## Why the observer changes the question

An isolated excited two-level system can give up its excitation once. Connect it to a laboratory that carries its own energy and memory, and a departure can automatically start a return to the sensitive state. It can respond again. In a numerical example, the probability of at least two emissions reached **37.61%**. The apparatus used a single fixed Hamiltonian for the laboratory controls inside the effective decay model. No one pressed a reset button.

We also found a place where the first idea was wrong. Stopping all dissipation when memory fills can exceed the claimed error bound even if the laboratory never sees the source record. [Two explicit counterexamples](Draft-R453/Failure.md) and an exact rational calculation establish the failure. A [different completion of the last slot](Draft-R453/Cap.md) preserves the part of the history that still has to be right.

## How far this goes

[R452](Where-we-stand-R452.md) built and tested the phase-flip case. [R453](Draft-R453/Main.md) extends the argument to arbitrary finite-dimensional, time-independent Lindblad generators under a specified laboratory contract. The upper construction and lower experiment are different devices. The calculations are synthetic. Several inequalities have Lean proofs. The full operator theorem needs independent review.

We still assume the quantum rules, a time parameter, a specified generator, preparations and access to the test apparatus. An unexplained part remains. **Which of these effective laws could observers actually build, sustain and distinguish using the resources of their own world?**

[Reading guide](Draft-R453/README.md) · [Numerical checks and Lean replay](R453-replay.txt)

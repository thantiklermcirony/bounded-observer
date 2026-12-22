# One cell, two contacts, a hidden third correlation

**Bounded Observer · Daniel John Murray · 23 December 2026 · R23 · Working paper**

[Published R22](https://github.com/thantiklermcirony/bounded-observer/tree/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Absorption) · [Five Lean lemmas](TwoContacts.lean) · [Compiler output](TwoContacts-log.txt) · [Independent calculation](test.py) · [Results](results.txt)

**Two observers can each receive an exactly fresh contact from a single randomly filled cell.** A third observer can receive the right count, and even all three observers comparing their count strings can find exactly the right statistics. One change of measurement reveals the reuse. This is an engineered finite quantum example. It uses the contact from R22 and changes the control basis between uses.

## What must agree

Allow any operation on the accessible system between forward contacts, including saving the returned group, retaining an entangled reference, preparing a new group, or selecting a branch of an experiment. Require the accessible output for every such test to agree with using fresh cells. The observer cannot inspect the hidden cell or put the order of clock readings into superposition. These are tests at the circuit steps. They do not equate the whole stationary states.

### The controlled contact

Set M = n(n−1). In R22 a cell supplies an unordered pair and a flip flag. For each pair let R project onto the ordered input 20 on that pair. Let U exchange 11 and the normalized symmetric combination of 02 and 20 with phase −i. In the two eigenstates of the flag flip the operations on the group are U and U(I−2R). Label these M unitaries Vᵢ. A maximally mixed cell controlling them produces the average of the M unitary channels. This is exactly R22's group channel. An initial change of address basis has no effect on the mixed cell.

### Two uses

Use the same cell twice. Rotate it by F after the first interaction. It starts diagonal with probability 1/M per label i. Given i, the first contact applies Vᵢ. The intermediate operation on the returned group and observer resources may be arbitrary. After the second contact, tracing out the hidden cell leaves a sum over labels i,j with weights

    w(i,j) = |F(j,i)|² / M.

A discrete Fourier matrix has every squared entry equal to 1/M. The weights therefore factor exactly. This argument applies separately to each branch of the intermediate operation before normalization. A change of basis within the cell preserves total group charge, so the second gate can still be incorporated into the programmed path in R22.

For this contact, flatness of the transition probabilities is also necessary within this two-use architecture. At total k=n the M operators Vᵢ are linearly independent. For each pair, test the transition from 02 to 11 with all spectators at 1, then from 20 to 11. Only that pair can change both specified sites. The two matrix elements recover the sum and the difference of the two coefficients in a candidate linear relation. Both coefficients must vanish. Repeat for each pair.

Retain a reference maximally entangled with each input. The M conditional output vectors are the normalized vectorizations of these operators, hence independent. Their projectors are independent too, as testing on the dual vectors shows. Tensor products of the projectors for the two contacts recover every weight w(i,j). Exact agreement forces flatness. A successful count test alone does not.

## An exact dimension bound for even numbers of contacts

Use T independent maximally entangled inputs and save every output. The fresh joint state has rank M^T by independence above. If the only hidden system has dimension d and initial rank r, the global input, including all references, has rank r. Unitary evolution preserves it. Tracing out a d-dimensional system multiplies rank by at most d, so

    M^T ≤ d r ≤ d².

The bound includes all discarded degrees of freedom. No measurements, resets or uncounted classical random source inside the device are free. For T = 2t, the exact minimum is **d = M^t**. Use t independent mixed cells twice each. For a pure initial environment r = 1, the minimum is M^T, attained by the original fresh pure cells. An autonomous clock in a fixed known position is excluded from the capacity count only if it ends at a known position, carrying no extra information.

For odd T the argument gives a lower bound of the ceiling of M^(T/2) and an upper bound of M^ceil(T/2). We have not proved the odd case sharp. With 61 sites and 249 contacts, pair the first 248 and use one more cell. Including the sample address and output bit, the capacity of this implementation falls from **2,954.5001 to 1,486.6342 bits**. This is log₂ of dimension and excludes the group, clock and control circuitry. The output bit is the only blank cell in either mixed construction. The rank bound concerns the full sequence under interventions, a stronger requirement than reproducing one final count.

## A third use that counts cannot expose

Use n=2 and a new copy of b = (|02⟩+|20⟩)/√2 each time. Keep the three returned pairs. In the output basis

    |0⟩ₒ = −i|11⟩,     |1⟩ₒ = (|02⟩−|20⟩)/√2

the controlled operations return exactly the two basis labels. These are coherent states of the same total charge. Apply a Hadamard to the cell between successive contacts. Given initial label x and final label z, the amplitude for middle label y is H(z,y) H(y,x) = (−1)^[y(x+z)]/2. Average over x and trace over z. Every count string has probability 1/8. In this output basis the density matrices are

    fresh = I/8,     reused = (I + Z ⊗ X ⊗ Z)/8.

Indeed, given the two outer labels, the middle is the equal superposition with relative sign (−1)^(x+z). Read the outer counts and measure the middle pair in the plus/minus basis of the two output states. The middle sign matches the outer parity with probability **1** for this reuse protocol and **1/2** for independent cells. Each single and each two-output reduced state agrees exactly with the fresh model. The distinguishing information is entirely in the three-output correlation.

That last comparison requires coherent storage of the middle return or a phase measurement made instead of a count on that pair. Measuring its count first destroys the effect. An idealized decision rule is to use 10 independent triples and require 10 matches. The calculated false-selection probability under the fresh model is 1/1024. This has not been preregistered or tested on hardware. Phase calibration, independent repetitions and other sources of correlation matter.

## Checks and scope

The Lean file proves the finite weighting identities, the even-horizon dimension inequality given the rank premise and the parity arithmetic. The operator reduction, linear independence and rank argument above are written proofs. The calculation starts from the actual R22 unitary, recovers its controlled form, checks the complete channel for two through four sites, compares two-use reference states for two and three sites and simulates the two-site three-use experiment. It also retains the same-basis failure on two uses.

Run with the [R22 package](https://github.com/thantiklermcirony/bounded-observer/raw/refs/heads/main/papers/memory-2026-12-23/downloads/Bounded-Observer-Inside-Absorption.zip) extracted. Use its Python and Lean dependencies. Pass the folder containing apparatus.py.

    python -B test.py path/to/Inside-Absorption
    lean -j4 -DwarningAsError=true TwoContacts.lean

For related work on dephasing and reusable sources of randomness see [Boes and colleagues, Catalytic Quantum Randomness](https://doi.org/10.1103/PhysRevX.8.041016). The application here is a specific controlled channel and an intervention test. No priority claim is made.

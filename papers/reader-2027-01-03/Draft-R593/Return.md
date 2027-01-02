# If a record survives, can the pressure program still come back?

**R593 · An ideal reversible test with seven inputs**

[Programme states](Weights.md) · [Tidal readout](Seven.md) · [Aer replay](machine.py) · [Output](machine.txt) · [Autonomous reader](Reader.md)

Seven initial pressures produce seven distinct frequency bands under the classical assumptions of [Seven](Seven.md). Suppose a proposed quantum implementation leaves a physical record of which pressure occurred. What would it cost to undo the preparation? The answer depends on whether that record survives the reversal.

## A sharp bound

Prepare the uniform program on the seven allowed labels. Apply the controlled elastic permutations. A record system starts blank, reads the occupation configuration and leaves it in place. It may include any environment with access to that pattern. Purify all such systems together. Reverse the elastic permutations exactly. The field configuration returns to its initial value. The remaining pure state has form

```math
 |\Psi\rangle=7^{-1/2}\sum_{j=0}^6 |j\rangle |e_j\rangle,\quad
 \|e_j\|=1,\qquad
 F=\left\|7^{-1}\sum_j e_j\right\|^2.
```

Here $F$ is the probability of projecting the program onto its initial superposition, with phases calibrated as prepared. Let $P$ be the probability of guessing the input label from the surviving external record under uniform testing of the seven basis inputs. Then
$$
 \boxed{P\le\frac{(\sqrt F+\sqrt{6(1-F)})^2}{7}.}
$$
Thus a lasting perfect record requires $F=1/7$. Perfect return leaves the external observer guessing at $1/7$. For a 90% return score no record can do better than about 42.42%. A damaged return by itself does not diagnose an informative record.

**Proof.** A measurement on the record can be realized by an isometry with orthogonal outcome subspaces, using the square roots of its positive effects. This preserves inner products. Denote the correct-label projector by $P_c$ on program and outcome together. Let $Q=|+\rangle\langle+|\otimes I$ project onto the uniform program. Since each label has overlap squared $1/7$ with that program and the outcome spaces are orthogonal, $P_c Q P_c=P_c/7$. Thus $P_c$ restricted to the range of $Q$ has norm $1/\sqrt7$ and on its complement at most $\sqrt{6/7}$. Apply the triangle inequality to $P_c Q\Psi+P_c(I-Q)\Psi$ and square.

For any $F$ take the unit record vectors

```math
 e_j=\sqrt F\, |+\rangle+\sqrt{7(1-F)/6}\,(|j\rangle-|+\rangle/\sqrt7)
```

in a new seven-dimensional record space. Their mean has squared norm $F$. Reading in that basis attains the bound. This is a form of multipath complementarity. Related symmetric-state discrimination appears in [Bagan, Calsamiglia, Bergou and Hillery](https://arxiv.org/abs/1708.03968). The quantity tested here is the return to a particular pressure program. It can be reduced by deterministic phase errors even without information loss.

## What was simulated

The [circuit](machine.py) uses 17 qubits, including three program bits, eleven occupied or vacant lanes and three record bits. Eight conditional pair exchanges implement the seven routes, with disjoint program sectors. The recording gate is controlled only by lanes 1, 2 and 8. It applies a real reflection in the memory to write the desired unit vector. It never reads the program directly. Inverse routing restores the occupied lanes. The three memory bits are assumed degenerate internal states of the resting controller. No claim is made that a physical reflection is free. [Local CPU Aer](machine.txt) checks the complete launch amplitudes, returned occupations and all conditional record amplitudes at five values of $F$. The probability calculation uses statevectors. There are no hardware counts.

A record of a gravitational field could only be inserted into this test by specifying a quantum evolution that preserves the branch populations and permits the stated reversal. The classical frequency calculation does not supply such an evolution. This is a **consistency test for a proposed coupling**. If its retained record predicts almost certain identification and its program also has almost unit return under these conditions, the two predictions are incompatible. The [autonomous ring reader](Reader.md) returns a different signal, whose two alternatives are already orthogonal. It stores the sign and does not restore the relative coherence of an unknown superposition while retaining the sign.

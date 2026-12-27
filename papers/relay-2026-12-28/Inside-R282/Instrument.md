# Constructing one rival at the original count rates

[Equivalence theorem](Records.md) · [Read one more outcome](Test.md) · [Algorithm and proof](rates.py) · [Checks](rates.txt)

A separate fit to every input is cheap. Physically implementing all those fits with a single copy of the input requires an operation that preserves whatever coherence the next step needs. Here a sequence of two-outcome measurements does it.

## 1 · Implementing three-rail effects

Consider finitely many linear maps $F_j$ from three one-particle rails to the eight-dimensional even sector of four fermionic modes. Assume $\sum_j F_j^\dagger F_j\le I$ and $F_j^T J F_j=0$ for each branch, where the symmetric unitary $J$ gives

$$
 f^T J f=2(w z_f-u v+\det M)
$$

in the order empty, AA, four AB amplitudes, BB, full. Then an adaptive Gaussian instrument with an optional failure can realize the maps, including their absolute weights.

**Equal-Gram frames.** Two such maps with the same Hermitian Gram can be related by a Gaussian output rotation. Restrict to the same nonzero right singular directions and normalize their columns. In a unitary basis where the symmetric form becomes the identity, the real and imaginary parts times $\sqrt2$ form an orthonormal real frame. There are at most six vectors in eight dimensions, so one can choose matching orientations of the completed bases. The proper real rotation between the frames is Gaussian. The 28 distinct Majorana bilinears preserve the symmetric form and are skew in these coordinates. Their trace Gram is eight times identity, since products of two or four distinct Majoranas have zero trace on the even sector. They therefore span the Lie algebra of real rotations in eight dimensions. [Generator calculation](rates.py) and [four-mode background](https://arxiv.org/abs/1406.1577)

**One mode measurement.** Given a desired effect $0\le E\le I$, use a passive change of the three input modes so that its eigenvalues are $\lambda_1\ge\lambda_2\ge\lambda_3$. Add two empty orbitals. With $c_i$ the annihilators measure the occupation of the canonical mode

```math
 d=\sqrt{\lambda_1-\lambda_2}\,c_1+
   \sqrt{\lambda_2-\lambda_3}\,c_3^\dagger+
   \sqrt{\lambda_3}\,c_4^\dagger+
   \sqrt{1-\lambda_1}\,c_5.
```

The creation and annihilation supports are disjoint and the squares sum to one. Two passive rotations and one pairing rotation implement this mode. On the input subspace, $d^\dagger d$ compresses to $\lambda_2 I+(\lambda_1-\lambda_2)|1\rangle\langle1|-(\lambda_2-\lambda_3)|3\rangle\langle3|$. Thus the effects are precisely $E$ and $I-E$. After either measurement the four remaining modes are Gaussian on every pure rail input, possibly zero. When needed, flip parity using the measured orbital and one remaining mode by an even Majorana product. Both frames are now even. This is where access to pairing and occupation measurements enters. [Gaussian measurement background](https://arxiv.org/abs/quant-ph/0404180)

**Recursion.** Suppose the current unnormalized rail vector is $Rx$, initially $R=I$. Use $E=(F_jR^+)^\dagger(F_jR^+)$ with the Moore–Penrose inverse. The remaining budget implies $F_j^\dagger F_j\le R^\dagger R$, so the map kills the kernel of $R$, $E\le I$, and $R^\dagger E R=F_j^\dagger F_j$. On yes, rotate the equal-Gram frame to $F_j$. On no, rotate to a fixed occupied anchor wedged with the three-rail vector $\sqrt{I-E}Rx$. Set aside the fixed anchor and continue. The new rail Gram is the old one minus the selected effect. No new copy or preparation label is used.

## 2 · Apply it to the marker problem

Use any two-entry decomposition $G=\sum_j v_jv_j^\dagger$, writing $v_j=(p,q,h)^T$ for a single branch. Its AB entries on input $(x,y,z)$ are $(px,qy,qy,hz)/2$. Take AA and BB zero. If $q\ne0$ then $ph=0$, so set $w=z_f=qy/2$. If $q=0$ use $w=px/2$, $z_f=-hz/2$. In either case the Gaussian identity holds on **every** superposition.

Let $H_1,H_3$ be the sums of $|p|^2,|h|^2$ on the $q=0$ branches. Add one empty-only branch $`\sqrt{1-H_1}\,x/2`$. The empty effect is now exactly $\mathrm{diag}(1,1,0)/4$ and the total effect before adding failures is

$$
 \mathrm{diag}(1/2,1,(1+H_3)/4).
$$

Add two full-only branches covering the remaining diagonal deficits. The precursor is trace preserving. The energy cutoff removes the high outcomes. A classical mixture of three equally spaced total-number phases can erase any unreported coherences between sectors of different number.

On input two the desired Bell ray has mass $1/2$. Each pure refined AB determinant has absolute value half that branch's AB probability. The Gaussian identity with AA absent and Cauchy–Schwarz force full mass at least $1/4$ given empty mass $1/4$. The total is one already. A multiplier above one is impossible. The construction attains one.

A narrower one-draw strategy randomly selects a single Gaussian contraction with untested failure. Its optimal common multiplier is $8/11$ at real uniform overlap $1/2$ and $4/5$ at the identity Gram. The [derivation](rates.py) charges the sum of squared branch norms and gives matching contractions. Adaptive measurements can use the input budget more efficiently. The implementation needs external work, fresh vacuum orbitals and feed-forward. The source in [Motion](Motion.md) uses different resources.

## 3 · Least hidden mass when a new category is retained

Let the three original effects be multiplied by $\eta>0$. Count additional mutually exclusive events outside those even blocks with basis probabilities $o_1,o_2,o_3$. Require a diagonal effect for that additional category, as in the explicit source. Other failures remain unclassified. If the [triangle criterion](Records.md) holds, the additional requirements are exactly

$$
 o_1\le1-\eta/2,\qquad o_2\le1-\eta,\qquad
 o_3\le1-\eta(1+|G_{13}|^2)/4 .
$$

Here the extra category may be an odd outcome with a discarded spectator or a trusted equivalent flag. This result does not prescribe its internal quantum state.

The first bound counts the two retained masses. The second is the Bell argument above. For the third, the empty row has no $z$ term because its probability on input three is zero. The $xz$ coefficient of the Gaussian identity gives $`w_{j1}(z_f)_{j3}=-\eta p_jh_j/4`$. Sum absolute values and apply Cauchy–Schwarz using $\sum_j|w_{j1}|^2=\eta/4$. Thus the full mass on input three is at least $\eta|G_{13}|^2/4$.

For simultaneous equality, factor each edge with at most one vector carrying both ends, placing residual diagonal weights in singleton vectors. The 13 edge then has $|ph|=|G_{13}|$. On that branch use $w=x/2$ and $z_f=-phz/2$. On all other branches with $q=0$ use zero empty and full. If the 13 edge is absent use a separate empty-only $x/2$ branch. Leave the $q\ne0$ construction unchanged. Scale these maps by $\sqrt\eta$. Their combined effect is exactly the three required minimum masses. Supply the specified flags by single-rail branches, and put leftover mass in untested full-only branches. A flagged empty preparation can be routed to one occupied output by making a filled pair and discarding its spectator. [Full reconstruction checks](tail.txt) include all nine input matrix units.

For the source in [Motion](Motion.md) the extra probabilities are $\eta(1/2,1/4,3/4)$. The middle bound is tightest, giving $\eta\le4/5$ on top of the triangle criterion. This exact 80% threshold concerns uniform scaling and a specified readout. Uncontrolled setting-dependent loss is a different problem.

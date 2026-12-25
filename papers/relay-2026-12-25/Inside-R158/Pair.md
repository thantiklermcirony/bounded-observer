# A finite way to label the same momentum

**R158 · A control model for the [three-level comparison](README.md)**

How could a laboratory tell that three different internal states carry the same momentum without inferring it from their energies? In a finite model there is an answer. Label a change by its response to translation. Apply the same relative phase step to all three internal states. A second body takes the opposite step. Read both energy differences within each setting, so the energy of the second body drops out if its contribution is common.

## 1. Seven positions per body

Take distinguishable bodies on a cyclic set of $N=7$ positions. Assume a physical operation that translates the first body by one site, and a corresponding operation on the second. Choose an orientation. No distance in metres or link to an energy law enters this labelling.

$$
\langle x,y|k,-k\rangle=N^{-1}\exp(2\pi i k(x-y)/N).
$$

These normalized waves are orthogonal for distinct residues, by the finite geometric sum. They are invariant under joint translation and carry opposite translation phases for the two factors. The single unitary multiplication

$$
(W\psi)(x,y)=\exp(2\pi i(x-y)/N)\psi(x,y)
$$

commutes with joint translations and carries the wave at $k$ to the wave at $k+1$ with the second label changed oppositely. Let $W$ act as the identity on the internal label. Assuming preparation at zero, apply it zero, one, two or three times. Each component of the internal superposition then has the same first-body translation label. The entire pair has conserved zero total label. The permitted access includes implementing this relative phase and preparing the initial wave. A reference with known control of its translation, or a comparison with an independent translation operation, is essential.

This is a way to set labels within a model. The labels are characters of a finite translation group. They do not determine an unbounded continuum momentum. The seven residues can distinguish the signed representatives $-3$ through $3$, the smallest cyclic set doing so without identifying opposite signs. States at continuum indices $k$ and $k+7$ have exactly the same sampled wave. The assumption that no such hidden alias contributes, the location of the physical origin and whether squared momentum grows as $k^2$ have to be defended or tested. A cyclic shift cannot enforce a quadratic law globally since seven steps return to the initial label. A finite generator realizing any chosen table exists by assigning energies to the character sectors. This assignment makes no promise of short-range coupling.

## 2. What the reference body cancels

On the prepared subspace at $k$, suppose the three tracked eigenvectors are the specified internal states and the energies are

$$
L_j(k)=E_j(k)+S(-k),\qquad j=0,1,2.
$$

The unknown scalar $S$ can include recoil and a setting-dependent offset. It cancels exactly in $L_j-L_0$. A spectator that entangles differently with the three internal branches or a branch-dependent interaction can change the conclusion. Conservation of **total** translation alone is insufficient. For instance, a diagonal energy correction $c_j(k)$ in this same basis commutes with both translations, while the two measured gaps change by arbitrary $c_j(k)-c_0(k)$. It can reproduce any desired three-level spectrum.

As a control, repeat the comparison with different reference states $a$. Let $L_{ja}$ be their labelled table at one setting. In a common calibration its entries split as $E_j+S_a$ if and only if every rectangle $L_{ja}-L_{0a}-L_{j0}+L_{00}$ vanishes. For sufficiency take $E_j=L_{j0}-L_{00}$ and $S_a=L_{0a}$. Comparing ratios with uncalibrated times across different reference states is a weaker check. Even passing every rectangle leaves corrections common to all references indistinguishable from intrinsic energy. These controls test separability of the observed table.

## 3. Reading one ratio in finite time

Assume one can prepare $(|0\rangle+|j\rangle)/\sqrt2$ in the chosen sector and project back onto that state after an interval $\tau_k$ repeated identically for $j=1,2$. The return probability is

$$
p_j=\frac{1+\cos((E_j-E_0)\tau_k)}{2}.
$$

On the independently established branch $0<(E_j-E_0)\tau_k<\pi$ the ratio is exactly

$$
x_k=\frac{\arccos(2p_2-1)}{\arccos(2p_1-1)} .
$$

The duration can change between settings. A genuine clock is needed to reproduce it within a setting. State preparation, phase coherence, control work, measurement bias, independent repetitions and the single-branch condition are supplied. Larger phases can wrap and give wrong ratios. The time convention cancels only when the same interval and phase reference apply to both readings. In the absence of a justified band bound, further time comparisons or spectroscopy are necessary.

If simultaneous probability intervals are $[l_j,h_j]$ within $[0,1]$, angle intervals follow by reversing endpoints through $\arccos(2p-1)$. Divide the smallest possible numerator by the largest denominator for a lower bound. Reverse those choices for an upper bound. A possible zero denominator leaves the upper bound uncontrolled. For illustration, eight independent-ensemble means of Bernoulli outcomes with $M$ independent repetitions per mean admit a simultaneous two-sided radius $\sqrt{\log(16/\alpha)/(2M)}$ by Hoeffding's inequality and a union bound at failure probability $\alpha$. Add verified systematic allowances before transforming. The small ratio boxes in the paper illustrate a precision target. There is no claim that a current device meets it.

[finite.py](finite.py) checks all seven waves, a phase alias, cancellation at three spectator energies and recovery of the ratios with a changing synthetic clock. [Transcript](finite.txt). No hardware data enter. The next physical question is how to establish the preparation, translation control and shared exposure without assigning an external control law to the apparatus.

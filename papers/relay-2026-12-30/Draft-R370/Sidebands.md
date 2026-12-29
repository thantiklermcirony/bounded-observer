# R370 · Two orders that cannot both agree

[Lean source](Sidebands.lean) · [Axiom report](Sidebands-log.txt)

The order $(a,b)$ means that $a$ acts first, so the recorded product is $Y_bY_a$. Let $f\delta>0$. Suppose a chosen amplitude can be nonzero only for

$$
(-2f,2f+\delta)\quad\text{or}\quad(\delta-2f,2f).
$$

Reversing the first pair misses both allowed paths. Its reversed amplitude must be zero. Yet the two frequencies in that pair are nonzero and have different absolute values. If such components commute, their order cannot change any fixed readout. This rules out a nonzero first amplitude irrespective of the second amplitude.

## Why separated bands commute in the site model

The proof works in a real algebra with finitely many pairwise commuting site subalgebras. Each site contributes a generator $h_i$ with $h_i^2=r_i I$ and an observable $X_i$. Set $H=\sum_i h_i$, $X=\sum_i X_i$, and $Lx=Hx-xH$. The spectral extraction maps $P_w$ are assumed real linear, satisfy $P_w L=wP_w$, and fix every eigenvector of $L$ with eigenvalue $w$.

Lean derives $L^3X_i=4r_i LX_i$. An active nonzero frequency on that site must therefore satisfy $w^2=4r_i$. Its extracted component stays on that site because

$$
2w^2 P_w X_i=L^2 X_i+w LX_i
$$

on an active band. Different nonzero absolute frequencies must reside on distinct sites. This proves the required commutation for $Y_w=P_w X$, even when several sites have the same strength.

## What the reference calculation requires

The matrix proof works in an energy eigenbasis. It assumes source and destination energies $z+f,z+\delta+f$ and that every contributing intermediate state has energy $z-f$ or $z+\delta-f$. It derives the two allowed orders. The first amplitude is the **sum** of path products over the full $z-f$ sector. That sum must be nonzero, since individual contributions may cancel.

The theorem `two_order_obstruction` compares only the two ordered amplitudes of the first frequency pair. The reference and competing algebras may differ. Physical access to these amplitudes, the assumed energy structure, and a nonzero sector sum must be established separately. The proof makes no finite-precision claim.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Sidebands.lean` in the pinned environment.

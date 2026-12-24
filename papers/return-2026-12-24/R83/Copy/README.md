# A pair of spins can write its sector onto another pair

[Back to R83](../README.md) · [Exact matrices](check.py) · [Results](results.txt) · [Lean](Copy.lean) · [Axiom log](Lean-log.txt)

**One singlet blank gives two perfect records of the singlet/triplet label.** Even a completely mixed blank gives two records, each with exactly half the input contrast. For these two disjoint readouts that half is optimal among all four-spin unitaries. The circuit uses only the partial swaps of R82, with a supplied schedule.

## The write operation

Use spin slots 12 as the signal and 34 as the blank. Write $P_{ab}$ for a swap, $S=(I-P)/2$ for a pair's singlet projector and $T=I-S$ for its triplet projector. One pulse on the chosen pair is

$$
R(d)=\frac{dI-iP}{d-i}=T+\frac{d+i}{d-i}S.
$$

Put $k=1+\sqrt2$. Apply the following rows **in order**. Pulses on disjoint pairs commute.

| Pair | Signed shorthand | Positive arguments in chronological order |
|---|---:|---|
| 14 | $-1$ | $1,1,1$ |
| 23 | $1$ | $1$ |
| 13 | $k$ | $k$ |
| 24 | $-k$ | $1,1,1,k$ |

Indeed $R(1)^4=I$, $R(k)^2=R(1)$ and $R(-d)=R(d)^\dagger$. This gives **nine positive pulses**. Alternatively use sixteen identical $R(k)$ pulses with multiplicities $6,2,1,7$ on the four successive pairs. The intervening pair selection is still essential. Reversing every sign conjugates the map and preserves its sector-copy property.

This is controlled exchange. It assumes addressable spins, repeat encounters, prescribed durations or gap parameters, and isolated storage between operations. A single passage of straight rapidity lines cannot execute the positive sequence because a pair must meet repeatedly. No independent clock, routing mechanism or laboratory implementation is derived.

## Why the circuit works

With rightmost factor first the unitary is

$$
U=e^{-i\pi(P_{13}-P_{24})/8}e^{i\pi(P_{14}-P_{23})/4}.
$$

Each swap commutes with total spin. In total spin zero, the spins of two complementary pairs must agree when coupled to zero. Complementary swaps therefore act identically there, so both differences vanish. In particular $U$ fixes the product of two singlets.

In the one-down basis ordered by the position of the down spin define

$$
A=(1,-1,0,0)/\sqrt2,\quad B=(0,0,1,-1)/\sqrt2,\quad
X=(A+B)/\sqrt2,\quad Y=(A-B)/\sqrt2,\quad Z=(1,1,-1,-1)/2.
$$

The three multiplicities of total spin one are represented by $A$ (singlet 12), $B$ (singlet 34) and $Z$ (two triplets coupled to one). The first exponential takes $X$ to $-iZ$, $Z$ to $-iX$ and fixes $Y$. The second mixes $Y,Z$ with diagonal $1/\sqrt2$ and off-diagonal $i/\sqrt2$. Hence

$$
UA=Y,\qquad UB=-iZ,\qquad UZ=-iX.
$$

In particular a triplet signal and singlet blank leave as two triplets. Commutation with collective lowering extends this calculation to every magnetic component and every superposition. In the basis $X,Y,-iZ$, real coordinates transform as $(x,y,w)\mapsto(-w,(x+y)/\sqrt2,(x-y)/\sqrt2)$, checked in Lean.

The two labels always agree for a singlet blank. A signal superposition is carried into a coherent superposition of the two label branches. An initial spin-up triplet becomes an entangled state of two triplets in $Z$. The orientation changes. No unknown spin state has been cloned. Repeating on one output with another singlet blank can distribute the label again. Reversing the pulses can recover the initial state if all correlations remain coherent.

## The blank determines the best achievable contrast

Allow any signal density matrix with singlet probability $p$, independent of an isotropic blank $\rho_b=rS+(1-r)T/3$. The exact two-record law is

$$
\Pr(SS)=pr,\qquad
\Pr(ST)=\Pr(TS)=\frac{(1-r)(1+2p)}6,\qquad
\Pr(TT)=1-\Pr(SS)-\Pr(ST)-\Pr(TS).
$$

To see this, an incoming $ST$ gives the balanced $Y$. Of an incoming signal triplet coupled to a uniformly mixed triplet, one third lies in total spin one. This follows by tracing its rank-three projector over a triplet, obtaining the identity by rotation symmetry. That component goes to the balanced $-iX$. The spin-zero and spin-two components remain in $TT$. Signal coherences between sectors cannot alter the scalar probabilities, because the isotropic blank and invariant readout induce a rotation-invariant effect on 12. The [exact check](check.py) computes the complete effective operators on all four signal dimensions.

Each yes rate is

$$
m(r,p)=\frac14+\frac{1+2r}{3}\left(p-\frac14\right).
$$

**Sharp bound.** Consider any four-spin unitary conserving total spin with the same preparation and disjoint final projectors. At $p=1$ the probability of both yes is at most $r$, since that event lies in total spin zero. Thus the two yes probabilities sum to at most $1+r$ by inclusion–exclusion. If each record has calibrated response $1/4+G_j(p-1/4)$, the smaller gain is at most $(1+2r)/3$. Our circuit attains it. Perfect agreement with the input label for all inputs requires a pure singlet blank. This necessity also holds for any independent blank without isotropy by the same $p=1$ argument.

For $r\ge1/4$ the singlet is a largest eigenstate of the blank. Even a unitary that breaks spin symmetry cannot raise the probability of a rank-one event above the input's largest eigenvalue $r$ at $p=1$. The bound therefore survives arbitrary four-spin unitaries in this range, including white $r=1/4$. Extra pure ancillas or postselection change the problem.

## What small pulse errors can spoil

Suppose the input has a definite sector and the nine gates have argument errors $|\delta_j|\le\eta$. After removing half the relative eigenphase as a global phase, a gate has derivative norm $1/(1+d^2)\le1$. Telescoping the nine unitaries bounds the final vector error by $9\eta$ up to phase. The ideal branch has zero projection onto either wrong label. The probability that **at least one** record is wrong is therefore at most $\min(1,81\eta^2)$ with a perfect blank, also for mixtures in the chosen sector. For an isotropic blank it is at most $1-r+r\min(1,81\eta^2)$. This bound concerns coherent tuning errors with the correct pair sequence. It excludes leakage, misrouting and final readout errors.

## Work under an explicit storage Hamiltonian

Suppose both pairs are stored with Hamiltonian $H_0=\Delta(T_{12}+T_{34})$, $\Delta>0$. A Gibbs blank at inverse temperature $\beta$ gives $r=1/(1+3e^{-\beta\Delta})$. For an isolated driven circuit starting and ending with $H_0$, the mean energy supplied to the spins equals

$$
\Delta[(2-2m)-(2-p-r)]=\frac{\Delta}{3}(4r-1)(1-p).
$$

The perfect blank adds one gap per signal triplet. The white blank costs zero mean energy change under this Hamiltonian. Pulse control, source preparation, cooling, readout and reset remain separate costs. In particular a perfect copy needs an energy source when $\Delta>0$. If the source records the work branch it can disturb coherence.

## A competing rule on the very same schedule

Replace every pulse by an independent random swap with probability $1/(1+d^2)$. With a white blank and the nine-pulse sequence, the effective marginal is $1/4+(p-1/4)/8$, and both yes has rate $1/16+(p-1/4)/16$. The calibrated detector changes with the dynamics. For the [R82 equal-gap comparison](../../R82/Synthesis/README.md) using the corresponding law in both the source and writer, coherent exchange gives $1/4$ per record and $1/16$ jointly. The random law gives $463/1690$ and $1007/13520$, respectively. These are calculated predictions with supplied pair-sector readout. A perfect stored sector label by itself does not implement the final measurement.

Run `python check.py` with SymPy 1.14.0. Run `lean -j3 -DwarningAsError=true Copy.lean` in the project Lean 4.37.0-rc2 Mathlib environment. Lean covers the supplied real rotation, probability algebra, gain bound given joint constraints and energy arithmetic. The four-spin matrices use symbolic Python. The representation and preparation arguments are given above.

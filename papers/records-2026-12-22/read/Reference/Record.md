[All studies](../../ORDER.md) · [Original source](../../collection/Reference/Record.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A charge that can write a record

[Overview](README.md) · [Why these charges](Classification.md) · [Numerical method](../../collection/Reference/record.py) · [Run results](../../collection/Reference/record.txt)

## The question from the inside

Can a pulse of matter leave an observer with a usable prediction of how another pulse will behave? Use the internal charges left by the particle calculation. Give the first pulse a finite energy source. If it can go round a loop, it changes the electric field on that loop and spends the source. We can read the source to predict whether a second identical preparation will do the same. Repetition requires another prepared apparatus or a physical reset.

A nontrivial central holonomy is a change in **relative transport around a path**. Changing coordinates at a point is gauge redundancy and cannot serve as a signal. On the central circle the mixed charge transforms by $z^q$. If $|q|>1$, some nonidentity central transports have phase one. The same obstruction in the electric basis is that repeated passages in either orientation only shift flux by multiples of $q$. A single mixed channel with $|q|=1$ has no such blind subgroup. This explains the proposed single-channel assumption in the [classification](Classification.md). Several channels can do the same job together. A battery capable of writing one mark does not grant unbounded winding.

## A gauge-invariant model

Keep the complete $G=S(U(3)\times U(2))$ of the selected branch. Take the ideal electric Hamiltonian on a spatial loop with holonomy $U\in G$. Supply a source and its conjugate at a base point in an irreducible mixed representation $\rho$ and its dual. Use square-integrable matrix-valued wavefunctions with normalized Haar measure and inner product from normalized matrix trace, satisfying
$$
F(hUh^{-1})=\rho(h)F(U)\rho(h)^\dagger .
$$
Both $F_0(U)=I$ and $F_1(U)=\rho(U)$ have norm one and satisfy this equation. Multiplication $MF(U)=\rho(U)F(U)$ preserves the condition and is unitary. A normalized trace of a general Wilson matrix would not itself be a unitary shift. The source pair retains the indices we need.

Take the positive electric energy to be the sum of the two quadratic group Laplacians and the central Laplacian with independent positive coefficients $\alpha,\beta,\gamma$. The constant has energy zero. Acting twice with the left generators on a representation matrix gives its Casimir, so the mixed triplet-doublet matrix has energy
$$
E_q=\tfrac43\alpha+\tfrac34\beta+\gamma q^2 .
$$
The simple-factor values follow from $(n^2-1)/(2n)$ in the defining normalization. This keeps the nonabelian energy of the source channel. A pure nonabelian singlet would have $q$ divisible by six. See [Yang–Mills theory on the circle](https://arxiv.org/pdf/hep-th/9705102#page=5) and [compact electric shifts](https://arxiv.org/pdf/hep-lat/0111045#page=2) for background. The choice of electric Hamiltonian, source-pair degeneracy and controlled winding are inputs.

Introduce two battery states $e,g$ with gap $`E_*=E_1`$. Put $X=M|g\rangle\langle e|+M^\dagger|e\rangle\langle g|$. Then $X=X^\dagger$, $X^2=I$, and it exchanges $F_0 e$ and $F_1 g$. Hence the internal pair closes exactly. Their energy difference is
$$
\delta=\gamma(q^2-1).
$$
A battery tuned to an alternative charge would favour that charge. The setting above implements the proposed lowest mixed electric cost. The gap to the nearest shifted alternatives, $q=-5,7$ or their conjugates, is at least $24\gamma$ regardless of the two nonabelian coefficients.

## The two-site apparatus

Couple a left and right position by a link of strength $J$ carrying $X$. The complete Hamiltonian is the internal energy plus $J[I-(|R\rangle\langle L|+|L\rangle\langle R|)X]$. Beginning on the left with $F_0 e$ leaves only two reachable states. After subtracting a common energy their matrix and probability of finding the spent battery are

```math
\begin{pmatrix}0&-J\\-J&\delta\end{pmatrix},\qquad
P_g(t)=\frac{4J^2}{4J^2+\delta^2}\,
\sin^2\!\left(\tfrac12\sqrt{4J^2+\delta^2}\ t\right).
```

Use $\hbar=1$ and $J=\gamma/2$. At $t=\pi/\gamma$ the ordinary mixed channel writes with certainty. A shifted channel writes with probability at most $1/577$ **at any time**. The two-site battery oscillates back. Reading it requires timing.

## A record with a longer reading window

Use a chain of 180 sites labelled 0 through 179. The kinetic operator has diagonal $2J$ and hopping $-J$ with hard walls. On the one bond between 79 and 80 insert $X$ into the hopping. Starting on the left with the excited battery, every crossing changes the battery state. Reversing a crossing undoes the change. The physical subspace reduces exactly to the chain with a potential step $\delta$ on the right. The Hamiltonian is time independent and includes the energy of the record.

Choose $\gamma=1$, $J=1/2$, and a normalized incident amplitude proportional to $i^a\exp[-((a-30)/12)^2]$ for $a<80$ and zero elsewhere. The initial kinetic expectation is one since neighbouring amplitudes are in quadrature. Positivity of the kinetic term bounds the probability on the high side by $1/\delta$ at all times if $\delta>0$. The actual numerical separation is much greater.

| Central charge | Probability of a spent battery at time 50 | Time 75 | Time 100 |
|---|---:|---:|---:|
| $1$ | 0.517090 | 0.9999970 | 0.999999989 |
| $-5$ | 0.00011359 | below $10^{-8}$ | below $10^{-8}$ |
| $7$ | 0.00002839 | below $10^{-8}$ | below $10^{-8}$ |

[Three integration steps](../../collection/Reference/record.txt) show a timing difference during passage and agreement at late readout to the displayed precision at time 100. These are samples of a unitary Crank–Nicolson calculation with step $1/32$ in the table. The code checks norm and energy at each listed time and two more. An output rounded to zero is not an exact zero. The far wall eventually returns the packet. This is finite retention.

## What the first reader can predict

If the possible sources are a selected ordinary mixed channel or a selected shifted one, the spent battery forecasts passage in a second similarly prepared apparatus. The unspent battery forecasts reflection. With equal priors and the two-site timing above the first classification has error at most $1/1154$ in the ideal model. Flipping the stored decision flips that prediction. This calculation supplies a physical record and an external interpretation. It leaves a self-calibrating reader and physical implementation of the forecast open.

A shifted **spectrum** also includes ordinary charges. Seeing an ordinary channel once cannot exclude that spectrum. A search for the other channels needs a production and sampling model. The separate [collider argument](Data.md) addresses their effects on known processes.

The charged representation, the battery transition, the loop and the readout are specified. The link is an effective winding operation on a whole loop. Its local microscopic construction, confinement, Higgs dynamics, preparation cost, gravity and reset are unresolved. This test shows how the same charge found by the inverse calculation can enter an autonomous record. It gives no evidence that the universe requires all forms of matter to serve this device.

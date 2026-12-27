# The error remembers when the radiation left

**Daniel John Murray · R276 · Research draft · 27 December 2026 UTC**

[Guide](README.md) · [Size limit](Limit.md) · [Stability](Alignment.md) · [Calculations](row.py) · [Proof scope](Checks.md)

## 1 · Setup

In a parallel local calculation, a model body holds $n$ qubits. One qubit of a falling row enters at each tick. Two leave as radiation and are never touched again by the body. The body has $b=n+2-e$ live qubits just before emission $e$, including the entrant. The emitted qubits are the entrant wire and the last older wire after mixing. The initial $n$ zeros undergo $8n$ gates. Every emission follows $5b$ independent Haar two-qubit gates on independently uniform distinct pairs among the live qubits. This is an imposed circuit. Nothing here makes the light, measures a real horizon or ties one site to a specified mass.

The question concerns a norm used to compare a row description with an exterior one. Related constructions include [Akers et al.](https://arxiv.org/abs/2207.06536) and [DeWolfe and Higginbotham](https://arxiv.org/abs/2304.12345). The emission and row model comes from the collaborator's local falling-body calculation. We solve for the average of the diagnostic without sampling the histories.

At reading time $t\ge e$, let $\rho$ be the density of the $t$ fallen sites, $A$ the selected row qubit and $X$ the other sites. Write $P_0=I$ and $P_1,P_2,P_3$ for the three Pauli matrices. For $1\le k\le3$ and $0\le a\le3$ form twelve signed Hermitian insertions

```math
B_k=\mathrm{Tr}_A[(P_k\otimes I)\rho],\qquad
Y_{ak}=R^\dagger (P_a\otimes B_k)R.
```

Here the tensor factors are restored to row order, and $R^\dagger$ undoes the known evolution behind the boundary. The row gates are deterministic and independent of the body mixing. These matrices represent how the chosen question depends on earlier inputs. They need not be density matrices.

## 2 · From the local turn to twelve insertions

For clarity, let $U$ be the row-to-output isometry including $R^\dagger$. Write $\phi_{ixw}$ for a purification of the row, $i$ for the selected site, $x$ the remaining row sites, and $w$ the reference. The two-qubit question $g$ acts on that site and a radiation partner. Its scalar reading is

$$
Z(g)=\sum_{r,y,w}\left|\sum_{a',s,i,x}g_{a's,ir} U_{sy,a'x}\phi_{ixw}\right|^2 .
$$

Here $s$ indexes the selected emitted qubit and $y$ all the other outputs. This is a squared norm. The error is $Z-1$. An average near zero does not certify every question.

To derive the turn average, expand $|i\rangle\langle j|$ in the Pauli basis inside $g(|i\rangle\langle j|\otimes I)g^\dagger$. The identity term gives one by isometry. For the rest, expand each rotated Pauli in the fifteen nonidentity Pauli products with coefficients $\mathrm{Tr}[P g(P_k\otimes I)g^\dagger]/4$. The three output products with identity on the radiation wire give zero by isometry and the tracelessness of the first factor. Each remaining coefficient multiplies half of

```math
c_{aks}=\mathrm{Tr}[(P_s^\top\otimes I)\,U(P_a\otimes B_k)U^\dagger],\quad s=1,2,3.
```

For a Haar turn the expansion coefficients have zero means, vanishing cross moments and second moment $1/15$. Independent left and right Pauli sign changes kill the cross terms. Output unitary invariance and unit squared coefficient sum give the common second moment. Thus

$$
\mathbb E_g (Z-1)^2=\frac{1}{60}\sum_{a,k,s} c_{aks}^2 .
$$

The [standard second-moment formula](https://arxiv.org/pdf/2307.08956#page=8) gives the same calculation. The private R275 supplement also gives a 36-scalar reconstruction at fixed history.

## 3 · Why the emission event matters

Every later body operation cancels in this trace. For a fixed question, a later isometry $V$ on the remaining outputs contributes $V^\dagger V=I$ across the trace. Entrants after $e$ are therefore traced out of $Y_{ak}$. This is the matrix identity behind **later_cancels** in [Lean](Record.lean). Later changes to the row, the question or its reference can still change the answer through $Y_{ak}$. Postselection on another output would invalidate the cancellation.

For a benchmark let the final mix just before emission be a Haar unitary on the entire live register of dimension $D=2^b$. Let $X_{ak}$ be the signed operator at its input, tracing out earlier radiation. A traceless Pauli on the selected output has squared Frobenius norm $D$. The Haar average spreads it uniformly in the second moment over $D^2-1$ traceless axes. Consequently

$$
\mathbb E (Z-1)^2=\frac{D}{20(D^2-1)}
\sum_{a,k}\left[\mathrm{Tr}(X_{ak}^2)-\frac{(\mathrm{Tr}X_{ak})^2}{D}\right].
$$

This equation separates available size from the actual signal. If every earlier mix also covers its entire live register, the squared traces can be calculated using two copies. For each insertion start with the squared trace norm in the Hilbert–Schmidt sense, $v=\mathrm{Tr}(Y_{[1,e]}^2)$, where brackets retain just those entrants. At each earlier emission $j=1,\ldots,e-1$ of a four-dimensional pair update

$$
v\leftarrow\frac{D_j^2-16}{4(D_j^2-1)}v+
\frac{15D_j}{4(D_j^2-1)}\mathrm{Tr}(Y_{[j+1,e]}^2),
\qquad D_j=2^{n+2-j}.
$$

Indeed the two-copy swap of the surviving register, tensored with identity on the emitted pair, averages to $\alpha F+\beta I$ with $F$ the full swap. Tracing this with $F$ and $I$ gives $D_j\alpha+\beta=D_j/4$ and $\alpha+D_j\beta=4$. Solve for the displayed coefficients. The other term discards the entire live register, leaving the reduced insertion on future inputs. The initial body is pure. This verifies the global benchmark by a different recursion.

## 4 · Finite pair mixing, without a global randomness approximation

Propagate a uniformly chosen nonidentity Pauli from the emitted wire backwards. Squared coefficients follow the known [Brown–Fawzi support process](https://arxiv.org/pdf/1210.6644#page=12). An empty pair stays empty. A nonempty pair becomes left only, right only or both with probabilities $1/5,1/5,3/5$. The axes are uniform on occupied sites. This follows by the same Haar second moment on four dimensions. At each gate the coefficient covariance stays diagonal. A transpose can change signs without changing these squares.

We need only the number $h$ of affected old sites and a bit $f$ marking the latest entrant. Conditional on these two values, the counts of old-old pairs touching $j$ affected sites are $\binom{h}{j}\binom{b-1-h}{2-j}$. There are $h$ or $b-1-h$ choices involving the entrant and an affected or unaffected old site. This gives the column transition in [chain.py](chain.py).

1. Start equally on the last older wire and on the fresh wire, or request either separately. Apply the transition $5b$ times.
2. Save the entrant bit. Divide the weight of a saved one by three to index a particular Pauli axis. Insert identities for the two outputs of the previous emission. Both are outside the backward question, so the previous entrant bit begins at zero. Repeat.
3. At the initial body use $8n$ reverse steps. A product of zeros gives squared expectation one for a string of identities and $Z$ axes, zero otherwise. Average this as $3^{-h_{\rm total}}$.

Let $w_e(S)$ be the resulting weight for one specified string on entrant support $S$. For each signed insertion use its ordinary trace against each Pauli string $P$, extended by identities after $e$. The exact ensemble mean square is

```math
\frac1{20}\sum_{a,k}\sum_{P\ {\rm on}\ 1,\ldots,e}
w_e(\mathrm{supp}\,P)\,|\mathrm{Tr}(P Y_{ak})|^2.
```

The factor three relative to $1/60$ sums the output axes. This procedure integrates the indicated random gates and choices mathematically. The numerical implementation uses floating point. It still needs the row insertions. It never constructs the enormous joint radiation history.

## 5 · Reading the experiment

For the specific deterministic row in [row.py](row.py) and equal widths of one emission, the exact ensemble RMS at final readout is

| Initial sites | First | Second | Third | Fourth | Fifth | Sixth | Seventh |
|---|---:|---:|---:|---:|---:|---:|---:|
| 5 | .01243 | .01697 | .02077 | .04090 | .06824 | — | — |
| 7 | .00519 | .00598 | .00683 | .00722 | .01169 | .03073 | .04503 |

For seven sites, terms supported only on the newest entrant account for **81.67%** of the last emission's mean square. All terms involving it account for **90.68%**. For five sites the corresponding shares are 79.52% and 92.81%. This is a decomposition of the averaged squared response. It does not assign individual pieces of radiation to particular infalling particles.

The row uses the half-filled Slater state of the lowest eigenphases of two alternating nearest-neighbor layers. On the single-excitation pair the gate is $`\cos a\,I+i\sin a\,X`$, with $a=1$ before a link falls. The links behind evolve for four ticks using the prescribed length and age schedule in **row**. This chosen geometry is an input. See the [all-tick results](row.txt), [independent small circuits](direct.txt) and [limitations on extrapolation](Limit.md).

**A reversal.** With two entrants, no behind-row rotation, one polarized site and an independent maximally mixed other site, query the polarized site. If the first entrant was polarized the two RMS errors are .21826 and .09761. If it was the second they are .09764 and .21824. The two preparations have the same dimension and spectrum. No universal order follows from the emission sizes.

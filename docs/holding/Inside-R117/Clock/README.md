[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Clock/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much clock must an observer bring?

**R117 · An exact count for repeated repair**

[Overview](../README.md) · [One fixed detector](Fixed.md) · [Approximate reuse](../Reuse/README.md) · [Lean](../../../../papers/records-2026-12-25/Inside-R117/Bridge.lean) · [Exact arithmetic](../../../../papers/records-2026-12-25/Inside-R117/Clock/check.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Clock/check.txt)

For one use, a reader can spend a fresh copy of the **known energy distribution with its phases**, even if it does not know the logical message carried along with it. Does the observer need one separate clock per use? Count the distinct energy values in the **whole** supply. Coincidences among sums of energies matter.

## 1. The answer

Let $E$ be the finite set of occupied signal energies measured from its lowest occupied level. Define

```math
 \Sigma_N= \{e_1+\cdots+e_N \mid e_j\in E\}.
```

Repeated indices are allowed. Assume the recorded port probabilities available at the different settings span all real functions on $E$. The reader must return the physical signal exactly after each of $N$ successive measurements, whatever the reported settings and results. The initial resource is independent of the future choices.

**The least possible number of occupied clock energies is $|\Sigma_N|$.** More precisely, if the initial clock has lowest occupied energy $b$, its support must contain $b+\Sigma_N$. At minimum count, the energy probabilities are uniquely the $N$-fold convolution of the signal weights, shifted by $b$. The least spectral width is $N\max E$. Coherence is needed for attainment. Populations alone give necessary conditions.

| Signal energies in gap units | Three repairs | General count |
|---|---:|---:|
| $0,1$ | 4 | $N+1$ |
| $0,1,2$ | 7 | $2N+1$ |
| $0,1,\sqrt2$ | 10 | $\binom{N+2}{2}$ |
| $0,1,3,8$ | 18 | Count distinct sums directly |

With $s$ energies and $s-1$ rationally independent gaps the count is $\binom{N+s-1}{s-1}$. Each vector of nonnegative occupation counts totaling $N$ corresponds to a different energy, giving the formula by counting weak compositions. With a progression of $s$ equally spaced energies the count is $N(s-1)+1$. Even one exact repair of the three-energy signal $0,1,\sqrt2$ is impossible with any finite reference on a single equally spaced ladder of any spacing. One cannot infer exact rational independence from finitely precise data.

### What the observer has to supply

The signal is a known pure state or a pure encoding $W|\psi\rangle$ of any unknown logical input, with $W$ isometric. A port $z$ at setting $j$ is a single diagonal Kraus operator with known complex amplitude on each energy eigenspace. Its probability there is $f_{jz}(e)$. Phases can be undone in each sector. The flag is classical and cannot be erased coherently. The recovery may depend on the history but must work on all inputs, with no postselection. A history can be tested by a fixed schedule of settings. For the lower bound we need all such schedules.

Take a finite independent pure reference. Allow energy-preserving dilations, with independent stationary auxiliaries, degenerate classical registers and arbitrary waste. The restored signal has its own additive Hamiltonian at the end of every cycle. All degrees of freedom that supply time coherence, including a switching field if used, count as resources. Known free rotations may be removed. Dilation can keep every earlier waste register as a spectator and defer further discards. Independent stationary registers can be decomposed into energy eigenstates and their fixed input energies subtracted. Arbitrary finite mixed references can be purified into an extra zero-energy space. Granting this access leaves the same energy distribution and can only help. This proves the population bounds for mixed resources as well.

The spanning assumption can be realized with weak binary tests. Choose a real $\kappa>0$ for which $x_e=\cos(2\kappa e)$ are distinct, for instance $0<2\kappa\max E<\pi$. At settings $j=1,\ldots,s-1$ the cosine port has probability $(1+T_j(x_e))/2$ with $T_j$ the Chebyshev polynomial. Both flags together supply the constant. The polynomials have successive degrees, so interpolation gives the required span. This needs calibrated contrasts and offsets relative to the chosen base. Inversion may be badly conditioned.

## 2. First determine whether any clock could succeed

Write $A_e=W^\dagger\Pi_eW$, $`p_e=\mathrm{tr}\,A_e/k>0`$, with code dimension $k$. Form the matrix polynomial $A=\sum A_e X^e$ in a formal real exponent. Use $P=\sum p_e X^e$ and $P_f=\sum p_e f(e) X^e$ for a single **unnormalized** flag. Products mean convolution of finite supports. Cancellation is legitimate because the least exponent in a product of nonzero scalar polynomials has a unique pair of least terms. Matrix polynomials can be treated entry by entry.

For an unknown input, pure exact restoration in a flag means the final map has the form $W|\psi\rangle\otimes|\xi_f\rangle$ with the same unnormalized waste vector for every input. Indeed purity forces a product and linearity on superpositions forces the second vector to be fixed, allowing a zero branch. Let $R$ be the initial clock energy distribution, $D_f$ the energy weights of this waste, including the probability of the flag. Conservation of inner products in each total energy sector gives
$$
 R\sum_e f(e) A_e X^e = D_f A,\qquad R P_f=D_f P.
$$
The second equation is the normalized trace of the first. Cancel $R$ to get $P\sum f(e) A_e X^e=P_f A$. By spanning, replace $f$ by the indicator of any single energy. Thus $P A_e=p_e A$. At $X=1$ this gives
$$
                      A_e=p_e I_k .
$$
Every occupied sector must be able to carry a full isometric copy of the message. Even one flag whose value at the lowest energy differs from every other value suffices. Order the energies increasingly. The coefficient at $e_j$ in the canceled equality gives $(f(e_j)-f(0))(p_0 A_{e_j}-p_{e_j}A_0)=0$ by induction, since pairs of lower terms cancel. Sum to normalize. This is a constraint on one fixed physical encoding. A joint carrier whose compared energy differs from its conserved total energy is [a different experiment](../Relative/README.md).

Conversely with these scalar compressions, equality $R P_f=D_f P$ for each flag with finite nonnegative $D_f$ is sufficient for a pure reference and one perfect restoration. Choose a waste vector with these weights. In each total energy the input and desired output maps have identical Gram matrices. Mapping corresponding vectors to each other is a well-defined isometry on their spans, extendible with enough degeneracy. A common offset accommodates negative book-keeping energies. The required unitary acts independently in every energy.

## 3. Why every total must be present

Assume scalar compressions from now on, including the case $k=1$. For each complete history $h$ multiply the single-step identities, keeping earlier waste coherently. Write $F_h$ for the final unnormalized waste distribution. Then
$$
             P^N F_h=R\prod_{\ell=1}^N P_{f_\ell}.
$$
The normalization convention includes the full path probability. Summing over all outcomes of any one schedule gives $P^N\sum_h F_h=R P^N$. Cancel and use nonnegativity. **Every** $F_h$ is supported inside $`\mathrm{supp}\,R`$, even for different schedules. Fixed shifts from fresh energy eigenstates are removed on each path.

Pick a total $a\in\Sigma_N$. Each $X^{e_\ell}$ is a real linear combination of $P_f$ because the detector table spans the functions and every weight is positive. Multiply the $N$ combinations. Thus there is a possibly signed combination $T_a$ of the $F_h$ with
$$
                 P^N T_a=X^a R .
$$
It is still supported inside the initial clock. Since the least exponent of $P^N$ is zero, the least exponent of $T_a$ must be $a+b$. Different totals force different occupied levels. This argument needs no inference about signs of intermediate terms. [Lean](../../../../papers/records-2026-12-25/Inside-R117/Bridge.lean) proves the first-shift and counting argument for arbitrary finite real shifts from the supported linear-combination identity.

Taking $a=0$ gives $R=P^N T_0$. If the count is minimal the required levels are the entire support. Its width is exactly the width of $P^N$. Widths add by the extreme-term rule, so $T_0$ has a single term, fixed by normalization. This proves uniqueness of the minimum-count populations and also uniqueness at minimum width.

## 4. Attainment and limits

Identify the occupied part of the input as $\sum_e\sqrt{p_e}|e\rangle|\psi\rangle$ using the sector isometries. Bring $N$ copies of the known first factor, including its phases. Swap a fresh one with the damaged factor at each step. This preserves energy, retains every flag and works for every logical input and schedule. The total supply occupies exactly $\Sigma_N$, even if there are many ways to assemble each sum. A coherent superposition on one level per sum can be expanded isometrically into the corresponding normalized copy vectors using degeneracy. No message is copied. The unused blank registers and the control system are resources too.

For one fixed nonblind detector without spanning, the full count can fail. [Fixed settings](Fixed.md) gives an exact resonance and stronger results for independent gaps. [Repeated approximate repair](../Reuse/README.md) shows why an exact count is not a practical lifetime bound. [Choosing one wavelength after preparation](../Menu/README.md) is a different use of an energy budget. None of these conclusions makes a physical observer accept a particular choice of memory.

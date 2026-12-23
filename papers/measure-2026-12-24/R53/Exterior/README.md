# What one active probe can tell about a conserved exterior

**R53 · A finite test at specified values of the scale**  
[Checks](check.py) · [Results](results.txt)

One active square can sense the distribution of the **total** exterior load. Even an adaptive sequence of operations on that square cannot tell whether different loads began in a coherent superposition or a classical mixture with the same conditional probe states. An initial classical label and a suitable local probe Hamiltonian reproduce every such test exactly.

A narrower distinction survives. If the exterior can change only the speed of the probe's ordinary clock, an interference experiment separates that class from the square-root law. The difference shrinks as the number of squares grows.

## 1. Exact reduction, including entangled preparations

Let $A$ be the laboratory and $B$ the unobserved exterior. Its conserved load has distinct values $l$ with orthogonal spectral projections $P_l$. Suppose every interval between interventions has propagator
$$
U=\bigoplus_l U_l^A\otimes V_l^B
$$
on the spaces $A\otimes P_l B$. Arbitrary degeneracy and exterior motion within each sector are allowed. A generator $f_y(H_A(y)+H_B)$ with time-independent $H_B$ has this form, with implicit tensor identities. Here $y=\log b$ denotes the scale reading.

For an arbitrary joint preparation $\rho$, retain the unnormalized positive matrices

```math
\sigma_l=\mathrm{Tr}_B[(I\otimes P_l)\rho(I\otimes P_l)] .
```

For any local instrument with outcome map $\mathcal M_a$ update
$$
\sigma_l\ \longmapsto\ \mathcal M_a(U_l^A\sigma_l U_l^{A\dagger}) .
$$
The sum of the final traces gives the probability of that entire outcome history. Indeed each diagonal block evolves separately and tracing removes the exterior unitary. Off-diagonal blocks never contribute. Induction allows arbitrary local operations, a retained ancilla, stopping, and choosing the next scale from previous outcomes.

A local simulation draws $l$ once with probability $`\mathrm{Tr}\,\sigma_l`$, prepares $`\sigma_l/\mathrm{Tr}\,\sigma_l`$ and retains that label throughout the run. For product inputs the probe state and load probabilities suffice. Entangled inputs can require the full conditional states. The Bell states $(|00\rangle+|11\rangle)/\sqrt2$ and $(|01\rangle+|10\rangle)/\sqrt2$ have identical marginals. An exterior-controlled probe flip leaves the first probe certainly zero and the second certainly one.

**When does this work?** In finite dimension, given conservation of each $P_l$, the product form within each sector is also necessary for sufficiency for *all* initial states and probe measurements over that interval. Restrict to one sector. If the initial probe marginal determines every final probe probability, $U^\dagger(D\otimes I)U$ must be $D'\otimes I$ for every probe observable $D$. Otherwise its orthogonal component outside the probe algebra in the trace inner product is a Hermitian perturbation with zero probe marginal. Adding small multiples of either sign to the maximally mixed state distinguishes the outputs. Conjugation therefore induces an automorphism of the finite full matrix algebra of the probe. Its images of the matrix units are matrix units in a new orthonormal basis, so a probe unitary implements it. Removing that unitary leaves an operator commuting with all probe matrices, hence an exterior unitary alone.

## 2. Does every distinct load matter?

Take $n$ ordinary squares. Each square is the four-cycle Laplacian $H$ with diagonal two and edge entries $-1$, with energies $0,2,2,4$. Write $x=e^{-y}$ and $\Omega=10^6$. For one active square the branch generator conditional on the sum $l$ of all other energies is
$$
G_l(E,y)=4n\Omega x^{-3} h_l(E,y),\qquad
h_l(E,y)=\sqrt{(1+x^3)^2+x^4(l+E)/(2n)} .
$$
The exterior values are $0,2,\ldots,4(n-1)$. For each label the exact local generator can be written $aI+bH+cH^2$ by interpolating the three distinct energies. This permits a two-edge coupling **inside** the probe.

Here the list $`\{\sigma_l\}`$ is identifiable in principle. The gap $G_l(2)-G_l(0)=4\Omega x/(h_l(2)+h_l(0))$ is positive and strictly decreasing in $l$. Pick short nonzero scale intervals so the integrated gap $A_{il}$ on interval $i$ lies in $(0,\pi/2)$. Reset the probe to an equal superposition of a zero and a two eigenstate before each interval. Measuring the negative Pauli $Y$ in that ordered pair yields a positive result with probability $p_{il}=(1+\sin A_{il})/2$. These probabilities separate all labels.

For $m$ possible labels, use $m-1$ intervals, resetting each time. For any desired label $j$ assign each other label $k$ a distinct interval $i(k)$. Let $X_i$ be the indicator of a positive report. Then
$$
W_j=\prod_{k\ne j}\frac{X_{i(k)}-p_{i(k),k}}{p_{i(k),j}-p_{i(k),k}},
\qquad \mathbb E[W_j\mid l]=\mathbf1_{l=j}.
$$
The resets give conditional independence. With a preliminary local effect $D$ at launch, the expectation of its hit indicator times $W_j$ equals $\mathrm{Tr}(D\sigma_j)$. Varying $D$ over a finite spanning set determines every matrix. No two distinct lists agree on every allowed experiment.

This is identification across repeated preparations. The future report laws after reset have rank $m$ by the dual functions above. A simulator with $d$ hidden classical states whose future laws are fixed independently of preparation therefore needs $d\ge m$, even allowing arbitrary mixtures. This count excludes additional preparation-dependent memory. The five-load [test](results.txt) already has scores above $10^7$. There is no practical large-$`n`$ recovery claim.

## 3. Repeat the R52 contrast with the very same flags

Launch the probe at vertex zero. At $Y=10\pi\sqrt5/\Omega$, write $A_l,B_l$ for the two integrated gaps $0\to2$ and $2\to4$. The opposite-corner probability is $|e^{iA_l}+e^{-iB_l}-2|^2/16$. Compare two distributions on the exterior sum for odd $n$.

* **Independent.** $l$ is twice a binomial variable with $2(n-1)$ trials of probability one half. This comes from independent energies $0,2,4$ with probabilities $1/4,1/2,1/4$.
* **Correlated.** $l$ is $n-1$ or $3(n-1)$ with equal probabilities. Uniformly place half the exterior at energy 0 and half at 2, or half at 2 and half at 4, respectively.

Use identical vectors within degenerate levels. Each exterior marginal and the global mean agree. A deterministic mean law using only that unconditioned mean assigns the same probability to both cases.

Now use the **same load distribution as the branch**, and only the scalar probe generator

```math
G^{\rm local}_l(E,y)=\Omega x E/h_l(2,y).
```

This rate is fixed from the label and the initial probe mean of two. It agrees with the conditional mean law for the uninterrupted experiment because $H$ is conserved.

| $n=100000001$ | Independent hit | Correlated hit |
|---|---:|---:|
| Square-root branch | $\approx3.29\cdot10^{-13}$ | $\approx0.971673068$ |
| Local scalar rate with same flags | $\approx3.29\cdot10^{-13}$ | $\approx0.971673068$ |
| Unconditioned mean rate | $\approx1.92\cdot10^{-13}$ | $\approx1.92\cdot10^{-13}$ |

The matching rounded values have a uniform explanation. Here $h_l\ge1+x^3>1.9997$, so
$$
\partial_EG_l=\Omega x/h_l,\qquad
|\partial_E^2G_l|=\Omega x^5/(4n h_l^3)<\Omega/(31n).
$$
After subtracting a label-dependent scalar, Taylor's formula about 2 bounds the generator discrepancy in operator norm by $2\Omega/(31n)$. Variation of constants bounds the unitary difference by this times the interval length, hence the trace distance on any input with ancilla by the same quantity. Local instruments with outcomes retained contract trace distance. Telescoping gives total variation at most $2\Omega Y/(31n)<4.59\cdot10^{-8}$ at the displayed $n$ for **any** local protocol with this fixed schedule of rates over total scale length at most $Y$. For adaptive timing, at each node charge its interval length plus the maximum remaining length among its children. Average over the same initial label. This comparison keeps the preassigned rates even when interventions change the probe mean.

## 4. A finite test that scalar clock changes cannot copy

Launch at zero as before. In the vertex basis read the bounded Hermitian observable
$$
W=i(|2\rangle\langle0|-|0\rangle\langle2|).
$$
This requires interference between two vertices within the laboratory. In the phase frame of the central energy the two amplitudes are $(e^{iA_l}+e^{-iB_l}\pm2)/4$ at vertices zero and two respectively. Thus $\langle W\rangle=(\sin A_l-\sin B_l)/2$. Any scalar rate multiplying $H$ gives equal gaps and zero expectation, even after arbitrary classical mixing of such rates.

Use the shorter interval $Y_0=1/(2\Omega)$. Both integrated gaps lie in $[0,1]$ since $\partial_EG_l\le\Omega$. Strict concavity makes $A_l>B_l$. Integrating over adjacent gaps gives

```math
A_l-B_l=\int_0^{Y_0}\int_0^2\int_0^2
 -\partial_E^2G_l(u+v,y)\,du\,dv\,dy
\ge \frac{(1-Y_0)^5}{2n\,6^{3/2}}>\frac{0.03}{n}.
```

Here $x\ge1-Y_0$ and $h_l^2\le6$. Since $\cos t\ge1/2$ on $[0,1]$, the effect $(I+W)/2$ has hit probability **above $1/2+0.00375/n$** for every load and every mixture with this launch. Its probability is exactly one half under scalar clocks. The advantage can be extremely small.

**Exact optimum for one known load.** Remove the common midpoint gap $(A_l+B_l)/2$ by a scalar clock rotation. Write $d=(A_l-B_l)/2$. The branch now multiplies the outer energies 0 and 4 by $e^{id}$ relative to energy 2. The same $W$ test gives trace distance at least $|\sin d|/2$ from any mixture of scalar rotations for the vertex-zero input. This lower bound is optimal even for worst-case input with reference. Mix zero and $\pi$ residual gaps in proportions $(1+\cos d)/2$ and $(1-\cos d)/2$. Both preserve the diagonal blocks for the outer-versus-middle partition. Their mixture multiplies the off-diagonal block $C$ by $\cos d$. The channel difference therefore gives trace distance $`|\sin d|\,\|C\|_1\le|\sin d|/2`$ for any input. The inequality follows first for pure states by multiplying the two block norms, then by convexity. The extra random clock choice is allowed in this optimum.

## Scope and replay

The scalar test separates a restricted clock law. The exact local generator with its extra $H^2$ term survives it. A flag available at launch is a preparation resource. The calculation does not establish a causal route by which exterior information could reach the laboratory, or any remote operation to change it. Interventions that mix exterior sectors, expose another active probe, or modify the joint generator require a new analysis.

Run the check script with Python and NumPy. It tests entangled input and adaptive instruments against a full tensor-space calculation, verifies the finite-label inversion and the optimal scalar mixture, and integrates phase gaps without subtracting extensive square roots. Large independent sums use mode-relative binomial weights with omitted tails bounded by decreasing successive probability ratios. The table is numerical. The uniform bounds follow from the inequalities above.

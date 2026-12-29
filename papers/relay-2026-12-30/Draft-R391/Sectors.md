# Three levels reveal an ambiguity that all the motion can hide

**Daniel John Murray · R391 · Written result conditional on equilibrium**

[Operational parts](Parts.md) · [Independent one-leaf test](Heat.md) · [Calculation](sectors.py) · [Replay](sectors.txt)

The motion test leaves a freedom. On a whole connected component an invisible sign can reverse the ordering of energy while conjugating all the measurements. Every prepared motion record is unchanged. Does a second preparation have to be introduced to find that sign?

**One source suffices under an extra physical hypothesis.** Use fresh samples of the same faithful equilibrium source. Sometimes erase the visible information by the unread probes of [Parts](Parts.md) and identify the motion. Sometimes read the original source directly. Three distinct energies on one component then determine the inverse temperature in clock units. The data determine which combinations of hidden orientations occur, their probabilities, and the minimum extra dimension required to reproduce them. The temperature need not be supplied.

The price is important. Equilibrium here means complete passivity of the **whole reachable system**, including any hardware. It is stronger than local passivity, stationarity or a failure to extract work using the available buttons.

## 1. Precise hypotheses

Assume the exact closure test of [Parts](Parts.md) succeeds. Use its aligned axes and components, with a root convention fixed in each. Assume a faithful initial state completely passive under the same total $H$, meaning no unitary on any finite number of independent copies lowers their total mean energy. Assume at least one component has three or more distinct visible energies and that the state is not tracial. Count only active components, those whose visible Hamiltonian is nonscalar. For a scalar component the orientation is thermally invisible and needs no extra sector in the minimal realization.

For clarity, the finite-dimensional equilibrium implication used here is established work. See [Pusz and Woronowicz](https://doi.org/10.1007/BF01614224) and [the virtual temperature proof](https://arxiv.org/abs/1412.5485). Its short argument is instructive. Passivity implies stationarity by varying a unitary in both directions. In a common eigenbasis populations must decrease weakly with energy by pair swaps. Unequal populations at equal energy would, by repetition, overpower a fixed strict energy step, producing a more populated higher level on some number of copies. For any two positive gaps $a,b$, let $u,v$ be the logarithms of their lower-to-higher population ratios. A strict difference $`u/a<v/b`$ permits positive integers $m,n$ with $ma>nb$ and $`mu<nv`$, by rational density (also when $u=0$). Take $m$ steps up the first gap and $n$ down the second. Energy increases and so does population, contradicting passivity. Thus all slopes agree and the state is $e^{-\beta H}/Z$ with $0<\beta<\infty$. Conversely tensor powers of such a state have ordered populations and no unitary can lower their mean energy.

## 2. The observed mixture

For the **unmodified** source collect the means of all simultaneous word readings on separate trials. These determine a unique Hermitian trace-one table $\sigma$ by visible Pauli expansion. In the assumed model this table must have the form

```math
\sigma=\sum_{s\in\{+1,-1\}^k} w_s \bigotimes_{g=1}^k R_{g,s_g},\qquad
 R_{g,\pm}=\frac{e^{\mp\beta h_g}}{\mathrm{Tr}\,e^{\mp\beta h_g}} .
```

Suppress independent maximally mixed inactive factors. The weights sum to one and are nonnegative. To see this, decompose the hidden space by the joint signs. In a negative sector the Hamiltonian on that component is $-\bar h_g$ and every visible word is conjugated. Conjugating both back in the real expectation yields $R_{g,-}$. The hidden Hamiltonian commutes with all signs and contributes a scalar partition weight after tracing over the sector. All present sectors have strictly positive weight by faithfulness. The same sector calculation applies to subsequent sequences of the allowed probes and waits.

## 3. Three levels determine the temperature

For the selected component take any three distinct energies $`a<b<c`$. The measured population **per eigenvector** at level $E$ is the expectation of the spectral projector divided by its rank, evaluated in the marginal of $\sigma$. It must equal

$$
r(E)=u e^{-\beta E}+v e^{\beta E}
$$

with $u,v\ge0$ and at least one positive. Eliminating the two unknown coefficients gives

$$
r(b)=
r(a)\frac{\sinh(\beta(c-b))}{\sinh(\beta(c-a))}
+r(c)\frac{\sinh(\beta(b-a))}{\sinh(\beta(c-a))}.
$$

The right side decreases strictly from the linear interpolation at zero to zero at infinity. Indeed $x\coth x$ increases on $x>0$ since $\sinh x\cosh x>x$. Taking a logarithmic derivative gives strict decrease of each ratio. There is one positive solution precisely when the observed middle population lies strictly between zero and that linear interpolation. If the levels are equally spaced by $\Delta$, then

$$
\cosh(\beta\Delta)=\frac{r(a)+r(c)}{2r(b)} .
$$

No reversal convention affects the inferred $\beta$. Rescaling the clock changes its units. All other triples must agree, and the full state must still fit. Strict upward bending of **log** population between the three energies is equivalent within this model to both orientations being occupied, since $(\log r)''=4\beta^2uv/r^2$. A straight line forces a single orientation. Thus a tilt and a curvature answer different questions.

## 4. Count the sectors and test the model

At this $\beta$, each pair $R_{g,+},R_{g,-}$ is linearly independent, even for a two-level active component. Their tensor products are independent. Solve for $w_s$ and check **every** word, including coherences and intercomponent correlations. Negative weights, missing factorization within a sector, or mismatches of the full table reject this explanation. A fit does not prove that the actual preparation was completely passive.

For the specified model the least hidden dimension is exactly the number of strictly positive joint weights. Necessity follows from orthogonality of the joint sign spaces and uniqueness of the decomposition. For sufficiency use one hidden basis vector per occupied string with those signs and choose its hidden energy

```math
e_s=-\beta^{-1}\log\left(w_s\Big/\prod_g Z_{g,s_g}\right),\qquad
Z_{g,s}=\mathrm{Tr}\,e^{-\beta s h_g}.
```

This realizes the table, the erased motion, and all allowed sign histories on the two preparations. Inactive factors may use a fixed sign. Comparing to the physical dimension of the system would require knowing that the model applies. Different hidden splittings within one sign sector can remain indistinguishable.

## 5. What defeats the inference?

One active two-level component with energies $-1,1$ has observed population difference $(2w_+-1)\tanh\beta$. A continuum of temperatures and weights produces the same nonzero difference. A tracial state hides every orientation. Without the equilibrium assumption, the connected-component mixture above can be taken directly as the initial visible state with no hidden sign at all. It reproduces the observed probabilities under the visible dynamics, including the response to erasure. The lower bound on dimension is therefore **conditional on a law for the source**.

The calculation combines a four-level interacting component and a two-level one. It reconstructs the temperature and three occupied joint sectors from their visible density table, compares to a direct total Gibbs calculation, and keeps an explicit two-level ambiguity. It is synthetic. Exact vanishing of a weight cannot be established with finite noisy samples, and near zero temperature or very small energy gaps the estimates can be poorly conditioned.

# A reader can forget a history that its hardware must still contain

**R563 · Reusable records · Written proof and independent counterchecks**  
[Single prediction](Budget.md) · [Finite examples](history.py) · [Transcript](history.txt)

## 1. Sharp capacity for a sequence of perfect reports

Take a workspace of dimension D with initial density operator of rank r. It includes memory, environment, pointer, controllers and any degrees of freedom that change. Independent classical letters arrive, each with k possible values of strictly positive probability. At each step the incoming value selects a unitary on the workspace. The letter itself is left unchanged. No past letter is accessible again as a control, and no waste or information is exported. Fixed unitaries between arrivals are allowed. A report is a measurement that **could** distinguish the current value. No fresh measurement apparatus or reset is supplied.

**Exactly T perfect successive reports are possible up to the boundary**

$$
 r k^T\le D.
$$

Here the boundary means that a sequence of length T can be achieved if and only if the inequality holds. At each step every conditional output has the preceding unconditional rank by independence and unitarity. Perfect current decoding forces their supports to be mutually orthogonal. Thus rank multiplies by k at every step. More strongly, the supports for any two different complete past histories are orthogonal. At their last different letter they enter orthogonal sectors and subsequently undergo the same unitaries. The observer may have no practical way to decode them.

For attainment, use an $r k^T$ dimensional sector factored as an r-dimensional spectator and T k-valued slots initialized at zero by choosing coordinates adapted to the initial support. At each step cyclically rotate the slots by one and add the incoming value modulo k into the designated first slot. The arriving slot was unused for the first T steps. A fixed measurement of the first slot always works. Extend the operation by identity on the complement. This construction requires no external counter.

A clean bit with four blank binary slots can therefore make five perfect reports. An additional requirement to restore the first bit after the last report changes the budget. If instead one can access the previous letter again, subtraction of that letter clears the same slot. A swap that exports the old memory to the source also evades this theorem. Fresh entropy sinks, discarded readouts and correlations between arrivals must be included in the model.

[Lean](History.lean) verifies the classical reconstruction and capacity inequality. Each step can depend on time, each current-letter readout must work on reachable states, and every letter acts injectively. The quantum support argument above is on paper.

## 2. Imperfect reports

Use bits. Let $X_t$ have distribution $p_t$. With $\rho$ the prior unconditional workspace state, the new conditional states are $U_x\rho U_x^\dagger$ and their average is $\rho'$. The entropy increase $S(\rho')-S(\rho)$ is exactly their Holevo information. By the [accessible information bound](https://arxiv.org/abs/quant-ph/9611032) it dominates the information of any report. For actual error $e_t$, conditioning on whether the report is wrong leaves at most $k-1$ choices on error. Thus

```math
 \sum_t \max\{0,H(X_t)-h_2(e_t)-e_t\log_2(k-1)\}
 \le S(\rho_T)-S(\rho_0)\le\log_2 D-S(\rho_0).
```

The argument uses conditional unitaries on the **whole** workspace. It requires no fresh factorization of memory and environment before each reset. If the workspace consists of memory M and environment E with the final memory entropy at most its initial entropy, the rightmost capacity can be tightened to $`\log_2 d_E-S(E_0)+I(M:E)_0`$ by subadditivity. A bias of 99 to 1 in a binary source gives about 0.081 bits per perfectly identified event in the entropy bound even though its zero-error rank cost remains one bit.

## 3. What fails in the stronger reservoir claim

For a unitary on ME the exact identity is

```math
 \Delta S_E=S(M_{\rm pre})-S(M_{\rm post})+
 I(M:E)_{\rm post}-I(M:E)_{\rm pre}.
```

This follows by expanding mutual information and conserving joint entropy. Compare the hypotheses in [Reeb and Wolf](https://arxiv.org/abs/1306.4352). An initially correlated fair classical bit copied in M and E can be erased from M by adding E modulo two. E remains maximally mixed and absorbs zero entropy. One bit of initial mutual information is consumed. Tracking a global unitary does not eliminate the subtraction. Moreover, positive entropy of the letters alone does not make them uniform. A blank pointer can read one fair bit even with a fully mixed independent reservoir if the pointer need not be restored at the end.

This establishes a conditional need for initial capacity. It gives no production mechanism for that capacity, distribution over possible cosmic histories, direction of cosmological expansion or proof that any particular physical memory is isolated. The spatial preparation in [Inside](Inside.md) is an explicit example of a resource that would be missed by counting internal registers alone.

## 4. A finite experiment does not set a universal cutoff

The accompanying external analysis fitted a power to a particular free propagator at five resolutions and one separation. That may test that observable. A general rate for all bounded local measurements would require a class of states, a regulator, a notion of locality and uniform estimates. Even on a single countable basis, take probabilities $p_j=1/[j(j+1)]$ and the bounded projector onto even j. Truncate at dimension q and park the tail on the first odd state. At even q the error is the even part of the omitted tail, of order $1/q$. This illustrates dependence on the state and prescription. It is not a counterexample to a specified local field regulator.

There is a different exact result for finite lists of correlations. Given a state vector and finitely many finite words in bounded operators, span all the intermediate vectors reached by applying the words from right to left, including the start. Compress each operator to this space. Every listed word now acts exactly on the start by induction, so all listed expectations agree. The dimension is at most one plus the sum of word lengths. A mixed state can be treated by purification. Compression need not preserve operator identities on other vectors, locality, a tensor decomposition or unitarity. If each letter was a unitary, its action on the span of its prescribed input vectors is an isometry into the finite space and admits a unitary extension. Include reversed prescribed transitions when adjoints are required. Even that extension need not preserve additional relations. This gives a precise finite interpolation result with no claim of equivalence to a continuum theory.

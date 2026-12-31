# Which assumption is doing the work?

**Bounded Observer R528 · Examples for [the main theorem](Record.md)**  
[Direct matrices](examples.py) · [Results](examples.txt) · [Additional tests](entangled.py)

## 1. A record-free counterfeit

Let Bob's three spins lie in the real $XZ$ plane at successive angles of $120^\circ$. Alice uses the corresponding normalized pair differences. Use $|\Phi^+\rangle$ on branch one. On branch zero use the mixture of that state with white noise at visibility $4/(3\sqrt3)$, meaning that fraction of the pure state with the balance $I/4$.

The signed sums are exactly four and $3\sqrt3$. All local marginals on both branches are $I/2$. No local test can reveal the source bit better than a guess from its prior. Nevertheless **every one of the nine branch-zero correlations and both sets of marginal probabilities** has a classical model. In triangle order the table is

```math
\frac13\begin{pmatrix}
2&-2&0\\
0&2&-2\\
-2&0&2
\end{pmatrix}.
```

Choose one of the six cycle edges uniformly to fail. Set one vertex to a fair sign and propagate the other five signs consistently. Each tested edge has mean signed product $5/6-1/6=2/3$. Each untested pair spans three edges and the failed edge occurs on that path with probability one half, giving zero. The [enumeration](examples.txt) reproduces the whole table.

This alternative lies outside the local hidden state assumption of [Record](Record.md). A model assigning answers can use values that no single local quantum state could supply with those instruments. In particular a classical fit to that branch cannot certify the physical premise. Even a perfect observed score can coexist with **zero readable information** if the premise is dropped.

## 2. Achieving the exact blind ceiling

Use Bob's programme qubit in a uniformly random $Z$ eigenstate on branch zero with the same sign known to Alice. On branch one the programmes share a Bell pair. Alice has a branch flag. Bob's programme marginal is identical on both branches. All of this is independent of the signal conditional on the branch.

Use matched signal values. On branch zero both signals are zero. On branch one let the pure signal be $\sqrt\eta|00\rangle+\sqrt{1-\eta}|11\rangle$. The value $\eta=1/2$ gives the original signal. At $\eta=1$ the signal is redundant and Bob's entire laboratory is blind. On both sides use the signal in the computational basis as a control.

When it is zero Bob's programme spins are

```math
c X+s Z,\quad c X-s Z,\quad -X,
\qquad c=1-2u_*^2,\quad s=2u_*\sqrt{1-u_*^2},
```

with $`u_*`$ from [Record](Record.md). The product contribution is $4s$ with Alice using the known sign. On branch one Alice aligns to the pair differences and obtains the perimeter $2s+2\sqrt{2+2c}$. When the control is one both use the ideal trine. The weighted sum is exactly $K_\eta$. On a fair source the one-blind ceilings are **4.4887394194** for the full lab and **4.5294921803** for the programme. [Direct checks](entangled.txt) include both complex laboratories and explicit attaining matrices.

## 3. The hidden choice of pair

Now the signals are exactly the original product and Bell pair, equally likely. On both branches the programmes are separable. Let Bob's programme have three orthogonal directions $q,t,r$. Use $`0<x<1`$. On branch zero send with equal probability

```math
v_\pm=\sqrt{1-x}\,q\pm\sqrt x\,t .
```

Tell Alice the sign and branch. On branch one send $t$ with probability $x$ and $r$ otherwise. Bob's two averaged programme states are diagonal with weights $(1-x,x,0)$ and $(0,x,1-x)$. Even their best discrimination has error $e=x/2$. Including the signal gives $e_{\rm lab}=x/4$ since the shared mass on the zero signal is then halved on branch one.

Use Bob's ideal trine $N_1=Z$, $N_{2,3}=-Z/2\pm\sqrt3 X/2$. Always use $Z$ for setting one. On setting two use $-Z$ on the $v_+$ subspace and $N_2$ on its complement. On setting three do the same for $v_-$ and $N_3$. These are fixed joint instruments. The two tests of the programme need not commute. On branch zero one pair always has opposite certain responses and Alice knows which, giving four. Alice uses the ideal trine replies on branch one. On $t$ the two tilted settings each retain alignment $1-x/2$, while on $r$ all alignments are perfect. This gives

```math
\Delta=\sqrt3\,x^2/2=2\sqrt3\,e^2=8\sqrt3\,e_{\rm lab}^2 .
```

As $x$ goes to zero this breaks **every** proposed positive constant in $\Delta\ge c e$. At $x=0.01$ the classical law would allow 0.03961% error, while the actual minimum is 0.5%. This example works even though Bob's two averaged states commute. A forced reading in their common basis erases correlations with Alice's sign. The [sharp construction](Sharp.md) improves the leading deficit by another factor of two through a coherent joint measurement.

For a symmetric example toss a shared fair role flag independent of the branch. On half the trials exchange the readers with the appropriate cycle relabelling. Each memory now has error $x/4$ with the same deficit, so the square-root dependence can be necessary on both sides at once. This does not assert simultaneous attainment of the best individual constant.

The fixed sign pair case in [Pure](Pure.md) keeps a linear bound. What changes here is the ability of one reader to know which of the other reader's two different tests will answer with certainty.

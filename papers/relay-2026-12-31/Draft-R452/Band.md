# A scan the same source has to pass

**Daniel John Murray · Bounded Observer R452 · Written refinement for review**

[Energy and interaction theorem](Supply.md) · [Code](detune.py) · [Numerical transcript](detune.txt) · [Main theorem](Main.md)

Change only the detector offset $a$. How much total response can a fixed interaction produce? In magnetic resonance, a related question connects the energy in a selective pulse to the range of frequencies it excites. See [Epstein, Minimum energy pulse synthesis via the inverse scattering transform](https://pubmed.ncbi.nlm.nih.gov/15040975/). Here the starting subspace, departing subspace and their internal evolution can have arbitrary finite dimensions. We use a direct analytic bound. We make no priority claim.

## Which part of the coupling counts?

Write the ready and departing blocks as

```math
 H(a)=\begin{pmatrix}A&B^\dagger\\ B&D+aI\end{pmatrix}.
```

Use a unit launch $\psi$ in the first block. Put $`p(a)=\|Qe^{-iH(a)}\psi\|^2`$ and $F(a)=\langle e^{-iA}\psi,P e^{-iH(a)}\psi\rangle$. Strengthen the right side of the integrated bound in [Supply](Supply.md) to the coupling actually sampled by the undisturbed ready motion,

```math
 \boxed{\int_{\mathbb R}-\log(1-p(a))\,da\le 2\pi b,\qquad
 b=\int_0^1\|B e^{-itA}\psi\|^2\,dt.}
```

In the lower half plane at $a=-iy$, the two components $u_y(t),v_y(t)$ obey

```math
 v_y(t)=-i\int_0^t e^{-y(t-s)} e^{-i(t-s)D}B u_y(s)\,ds .
```

They have combined norm at most one. Thus $`\|v_y(t)\|\le\|B\|/y`$ and $u_y(t)$ tends uniformly to $e^{-itA}\psi$ with error at most $`\|B\|^2/y`$. For $t>0$, substituting $x=y(t-s)$ and using dominated convergence gives $yv_y(t)\to-iB e^{-itA}\psi$. Integrate the first component in its free frame. This gives

```math
 y(1-F(-iy))=i\int_0^1\langle B e^{-itA}\psi,yv_y(t)\rangle\,dt\longrightarrow b .
```

Consequently $-y\log|F(-iy)|\to b$. The same disk inequality and monotone convergence as in Supply give the result. For a mixed initial state, average the right side over the mixture and use convexity on the left. No assumption of stationarity is needed for this inequality.

If $F$ has a known zero at $-iy_0$, $y_0>0$, divide by $(z+iy_0)/(z-iy_0)$. The zero cancels, the real-axis modulus is unchanged, and the quotient remains bounded by one in the lower half plane by the disk Schwarz lemma. The new limit is $b-2y_0$. Thus the integrated bound can be strict even for a two-level system.

## A finite test with explicit settings

A physical scan cannot integrate an entire continuum. For real $a,a'$ a Duhamel comparison, after subtracting the scalar $(a-a')/2$ from their Hamiltonian difference, gives a vector distance up to phase at most $|a-a'|/2$. The difference of any two corresponding event probabilities is no larger than that distance, by the pure-state trace distance formula. With a common mixture the same bound follows by averaging.

Choose disjoint intervals with midpoints $a_i$ and lengths $w_i$. For certified lower bounds $p_i$ on the midpoint probabilities, simultaneous under the chosen uncertainty procedure, the device must satisfy
$$
 \boxed{\sum_i w_i\big[-\log(1-\max(0,p_i-w_i/4))\big]\le2\pi b.}
$$
A violation with an independently certified upper bound on $b$ rejects that combination of interaction, initialization and calibration. Retuning the source with the detector destroys the common analytic function. The code demonstrates this failure by setting $D(a)=-a$ at every offset. It also checks the large imaginary argument, a noncommuting five-level example and the real-axis integral numerically. These examples are synthetic. They establish no physical source limit by themselves.

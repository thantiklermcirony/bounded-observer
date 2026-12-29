# An observer that writes its answer without a timed switch

**Daniel John Murray · Bounded Observer · R383 · 29 December 2026 · Written proof for review**

[Calculation](reader.py) · [Results](reader.txt) · [Selected formal steps](Reader.lean) · [Axiom report](Reader-log.txt)

**Claim.** Take the two length-$`n`$ chains from R382 whose free channels coincide at a sampling period. Any protocol restricted to those free queries is blind. We give a common time-independent local attachment to the first site. One occupied source site, two empty arms and a blank three-state memory suffice to write the answer. No gate is switched during the run. In a requested finite reading window the probability that **every** reading is correct is at least $1-\epsilon$ for any finite schedule of ideal projective inspections. At fixed error and fixed ratio of last to first inspection the wait and number of sites are $O(n)$. Any observer connected only at the near end needs at least order $n$ time at fixed error below one half under the hidden bond strength bound.

The proof concerns a designed sensor for a known family. Energy, geometry, direction-dependent phases and a blank memory are supplied. It leaves the origin of the preparation and the problem of an enduring observer open.

## 1. The previous ambiguity

Multiply the R382 one-excitation matrices by eight. For $n\ge2$ set

$$
 x_j=(2j+1)/(2n),\qquad \nu_j={2n-1\choose j}/2^{2n-2},
 \quad w_j=x_j\nu_j,\quad j=0,\dots,2n-1 .
$$

Each alternative uses one parity of $j$. On that parity $\nu$ and $w$ each sum to one by the alternating binomial identity. In the $w$ measure orthonormalize $1,x,\ldots,x^{n-1}$ with positive leading coefficients. Multiplication by $x$ gives a positive real tridiagonal matrix $J$ with positive adjacent entries. The eigenvector at $x_j$ can be chosen with first component $\sqrt{w_j}$. The hidden spin Hamiltonian is $\sum 8J_{ij}c_i^\dagger c_j$ with $c_i$ lowering a two-level site.

The $w$ moments from degree $-1$ through $2n-3$ coincide by the finite difference of order $2n-1$. Thus the first $n-1$ polynomials coincide. Both $J$ and $J^{-1}$ agree on their first $(n-1)$-site square. The devices differ only at their last bond and final site. The time-averaged linear response matrices for transverse flips from vacuum are $2(8J)^{-1}$ and agree on the visible block. At $P=\pi n/4$ both one-excitation propagators are $-I$. In each $r$-excitation sector they are $(-1)^rI$, since nearest-neighbour hops of occupied sites in increasing order implement the exterior power without crossings. Free channel queries at multiples of $P$ agree even with intervening auxiliary memory and control.

## 2. A port with two possible readings

Write $c=n-1$, $E=x_c$, $v=\nu_c$. **Pole** means the parity containing $c$ and **off** the other. Let $a$ be the first hidden basis vector. An exact off-parity identity is

$$
 m=\sum_{\rm off}\frac{w_j}{E-x_j}=-(1+E).
$$

Extend $\nu$ by zero at index $-1$. Pair indices $c-d,c+d$ for positive odd $d\le n$. The binomial ratio gives $(n+d)\nu_{c-d}=(n-d)\nu_{c+d}$. Thus $n(\nu_{c-d}-\nu_{c+d})/d=-(\nu_{c-d}+\nu_{c+d})$. Sum and use $x_j/(E-x_j)=E/(E-x_j)-1$.

The apparatus has a source site, three central sites $e_0,e_1,e_2$ and two arms of length $L$ attached to $e_1,e_2$. Give all apparatus sites energy $8E$. In the one-excitation sector subtract $8E I$ as a common phase. Put

$$
 P_3 e_j=e_{j+1\bmod 3},\quad D=i(P_3-P_3^\dagger),\quad b=e_0-e_2,
 \quad g^2=\frac8{nv},\quad U=\frac{1+E}{nv}.
$$

Use central block $D+Ubb^\dagger$, coupling $g|b\rangle\langle a|$ and its adjoint to the hidden path, source hopping $-\eta$ to $e_0$, and hopping $-1$ along the arms including their first edges. Take $0<\eta\le1$. No coefficient depends on which alternative is present. The device uses $n$ in its calibration. Since $v$ is maximal and each parity sums to one, $nv\ge1$. Strengths and degrees stay bounded.

**Energy accounting.** Before subtracting the common phase, eliminating the positive hidden block by Schur complement subtracts $(g^2/8)bb^\dagger$ since $\langle a,J^{-1}a\rangle=1$. This leaves a positive coefficient on $bb^\dagger$. The remaining hopping and triangle terms have norm in sum at most $2+\sqrt3+1<8E$. Thus the full one-particle matrix is positive. Lifting it to $\sum K_{ij}c_i^\dagger c_j$ preserves positivity by factoring $K$. The source excitation has mean energy $8E$ above vacuum and variance $\eta^2$ in the coupled dynamics. Its state is nonpassive and has no initial phase superposition between sites. Vacuum alone writes nothing.

**Writing locally.** Add a degenerate trit initialized to zero. An outward hop onto arm $j$ adds $j$ modulo three to the trit. The reverse hop subtracts it. The only altered terms involve a junction site, the adjacent arm site and the trit. Equivalently conjugate the untagged Hamiltonian by the shift of the trit by $N_1+2N_2$ modulo three, where $N_j$ is occupation of arm $j$. This proves positivity, total number conservation and the exact reduction to arm tags in the one-excitation sector. No measuring gate is required to create the record. A returning excitation can erase it.

## 3. Matching the field at the junction

Let $r=1$ off resonance and $r=2$ at the pole. Set $y=e_0+e_r$ and choose the following hidden vector for the proof only,

```math
 d_{\rm off}=g[8(EI-J)]^{-1}a,\qquad
 d_{\rm pole}=-2i\,\phi_c/(g\sqrt{w_c}).
```

Here $\phi_c$ is the unit eigenvector at the pole. These vectors are absent from the initial preparation. Direct substitution gives

```math
 8(J-EI)d+ga\,b^\dagger y=0,\qquad
 (D+Ubb^\dagger)y+gb\,a^\dagger d+i(e_0-e_r)=0 . \tag{1}
```

In the first case $U+g^2m/8=0$. In the second $b^\dagger y=0$ and the resonant component cancels $2ib$. A source term $if e_0$ and an outgoing boundary term $-if e_r$ balance exactly at the carrier.

In both cases $`\|(y,d)\|\le B_n=\sqrt{2+2n/3}`$. For the pole, $`\|d\|^2=n/(2E)\le2n/3`$. Off resonance, $w_j\le2v$ and $\sum_{k\ge0}(2k+1)^{-2}\le5/4$ by comparing the tail to $1/[4k(k+1)]$. Consequently $`\|d\|^2=(g^2/64)\sum_{\rm off} w_j/(E-x_j)^2\le5n/8`$.

## 4. The error of a finite arm

Write $A_L$ for the path matrix with zero diagonal and hopping $-1$ on $L$ sites, $`k_L(t)=(e^{-itA_L})_{11}`$. The half-line comparison kernel is

```math
 k(t)=\frac2\pi\int_0^\pi \sin^2\theta\,e^{2it\cos\theta}d\theta.
```

This follows directly by the sine basis, since multiplication by $-2\cos\theta$ maps each normalized sine to minus its two neighbours with sine zero absent.

We need $\int_0^\infty k(t)dt=1$ and a quantitative bound on $R(t)=\int_t^\infty k(s)ds$. Put $z(x)=\pi^{-1}\int_0^\pi\cos(x\cos\theta)d\theta$. Differentiating and integrating by parts gives $z''+z'/x+z=0$, $k(t)=-2z'(2t)/(2t)$. For $u=\sqrt x z(x)$ one has $u''+(1+1/(4x^2))u=0$. The energy $u'^2+(1+1/(4x^2))u^2$ decreases and is at most $3.5$ at one since $|z|,|z'|\le1$. Thus $|z|\le2/\sqrt x$ for $x\ge1$ and $k(t)=O(t^{-3/2})$. Integrating $e^{-\alpha t}k(t)$ first over time gives the integral of $\alpha/(\alpha^2+x^2)$ against the spectral density $\sqrt{4-x^2}/(2\pi)$ on $[-2,2]$. Substitute $x=\alpha s$ and let $\alpha\downarrow0$ to obtain one.

For $2t\ge1$, integrate $-z'(x)/x$ by parts to get $|R(t)|\le(10/3)(2t)^{-3/2}$. Otherwise $|R(t)|\le1+t$. In particular $\int_0^\infty |R(t)|dt\le3/4+10/3=49/12$.

For a piecewise smooth pulse $f$ supported on $[0,T)$ and extended by zero on both sides, the causal convolution obeys $`k*f-f=-R*df`$, with jumps counted in the total variation. This follows by integration by parts, taking $R$ causal. For $f=i\eta e^{-\eta^2t}$ up to $T$ and zero thereafter, the variation is $2\eta$.

For any deadline $H\ge T>0$ take integer $L\ge6H$. A return visiting the missing site $L+1$ needs $2L$ hops. The Taylor expansions of $k_L$ and $k$ agree through degree $2L-1$. Both spectra are contained in $[-2,2]$, so for $t\le H$ the difference is at most $`2(2t)^{2L}/(2L)!\le2(eH/L)^{2L}\le2\,4^{-L}`$. Integrating the extra convolution error costs at most $\eta H^2 4^{-L}\le\eta$. It follows that

```math
 \int_0^H |(k_L*f)(t)-f(t)|dt\le10\eta . \tag{2}
```

The half-line was a calculation of error. The apparatus has only finite paths.

## 5. All the readings can be right together

Use the following trial trajectory. Up to $T$ assign amplitude $s(t)=e^{-\eta^2t}$ to the source and vector $f(t)(y,d)$ to the junction and hidden chain, with $f=i\eta s$. Set those components to zero from $T$ on. Leave the wrong arm empty. The correct arm follows the exact forced path from zero,

```math
 z(t)=i\int_0^t e^{-i(t-u)A_L}|1\rangle f(u)\,du .
```

**Only the comparison trajectory is truncated.** The physical Hamiltonian and exact state evolve unchanged. The source equation is exact away from the jump since $i\dot s=-\eta f$. By (1) the junction and hidden residuals in the Schrödinger equation cost at most $`B_n|f'|+|k_L*f-f|`$. This includes the time after the cut. The lead equation has no residual.

By unitarity the norm of an error grows by at most the integral of the residual norm plus jump sizes. The initial discrepancy is at most $\eta B_n$, the smooth derivative costs $\eta B_n(1-s(T^-))$, the jump costs at most $s(T^-)(1+\eta B_n)$ and the boundary error is bounded by (2). Thus the total is bounded by

$$
 \delta=e^{-\eta^2T}+\eta(2B_n+10). \tag{3}
$$

Now include any finite number of ideal inspections in $[T,H]$, with no minimum separation. Copy the current trit to a fresh label at each inspection by an isometry. In the comparison trajectory each label says $r$, since only the correct arm remains. The isometries preserve distances and all subsequent errors accumulate by the very same estimate. Project the exact final vector on the event that at least one label is wrong, including blank. The comparison vector is annihilated, so

$$
 \Pr(\text{any failed inspection})\le\min(1,\delta^2).
$$

This proof does not need the comparison vector to have norm one. Copying into orthogonal labels and leaving them alone implements the joint statistics of sequential projective readings with Lüders update. The claim concerns each prescribed finite schedule separately. It does not assign simultaneous values to unrealized measurement histories. Additional readers, memory to keep every copy and the inspection scheduling are outside the free writing dynamics. A single observer can also inspect just once at any unknown time in the window.

For $0<\epsilon<1/2$ choose

$$
 \eta=\frac{\sqrt\epsilon}{2(2B_n+10)},\qquad
 T=\eta^{-2}\log(2/\sqrt\epsilon),\qquad L=\lceil 6H\rceil.
$$

Then every schedule meets the target. At fixed error $T=O(n)$. For fixed $H/T$ the number of two-level sites is $4+n+2L=O(n)$. The prefactors are conservative. For $n=4$, $\eta=0.18$, $L=170$, direct numerical evolution at nine equally spaced times from 66 to 144 gives joint success about 0.984 and 0.969. This **smaller example** does not satisfy the sufficient size conditions for (3). Reversing the sign of $D$ makes both cases overwhelmingly favor arm two at the last time. The phases matter.

Under a fixed perturbation of norm $\xi$ on the accessible sector and an initial vector error $\alpha$ the bound acquires at most $H\xi+\alpha$ in amplitude by comparing the two exact unitary evolutions. Fixed calibration error independent of size is not covered by this estimate. A common rescaling of every energy changes only the time units. No absolute speed can be obtained from the trit.

## 6. A speed limit for any reader on this port

Give the observer arbitrary initial memory and controls touching only the first site of the hidden chain. The initial state, instruments and controls are common to the two cases. Take a norm-one pointer observable. Model any intermediate measurements of the apparatus by common dilations. At the end of the protocol propagate the observable backwards for length $t$. Truncate the hidden chain after site $j$ and call the propagated observable $O_j(t)$. The observables for $`j<n`$ agree in the two alternatives, regardless of the initial state.

Let every hidden bond have norm at most $J_0$ (16 suffices). Adding the bond from $j$ to $j+1$ changes $O_j$ by at most the integral of the commutator with that bond, by Duhamel comparison. A new isolated on-site term commutes with $O_j$. For $j\ge2$ the commutator also annihilates $O_{j-1}$ since this observable has no support on either endpoint. Thus the first extension costs at most $2J_0t$, and later differences obey

```math
 \|O_{j+1}(t)-O_j(t)\|\le
 2J_0\int_0^t\|O_j(u)-O_{j-1}(u)\|\,du.
```

For time-dependent common controls use backwards elapsed time from a fixed final time. Common instantaneous controls preserve the bound. Iteration bounds each final extension by $(2J_0t)^{n-1}/(n-1)!$. The two alternatives differ by at most twice this. If both decision errors are at most $\epsilon<1/2$, the expectations of the signed decision differ by at least $2(1-2\epsilon)$. Hence

$$
 1-2\epsilon\le\frac{(2J_0 t)^{n-1}}{(n-1)!},\qquad
 t\ge\frac{(n-1)(1-2\epsilon)^{1/(n-1)}}{2eJ_0}.
$$

The upper and lower time orders therefore match. This is an operational lower bound on this family, without a metric in the surrounding space. Access to the far end or a hypothesis-dependent preparation can defeat it.

## 7. What kind of observation has been built?

The sensor runs on a single excitation. Its travel and depletion take the place of a scheduled pulse. The blank memory becomes correlated with a distinct location of that excitation. The observer can check it late, without knowing the arrival instant. The construction supplies a finite record inside a closed model. The reader does not manufacture its own pure excitation, reset itself or send an answer outside by a prescribed deadline without further equipment.

[Reference](Reference.md) explains why conserving the total interacting energy is compatible with this measurement even though preserving both bare energies by the same coupling would be fatal. [Cost](Cost.md) explains why repeated reading is more demanding than choosing one instant. The arm construction grows linearly with the requested deadline, meeting the order of the repeated-inspection size bound at fixed chain length and fixed formation time in the accessible one-excitation sector.

Relevant precedents include [Childs, Gosset and Webb on continuous quantum walks](https://arxiv.org/abs/1205.3782), [Xu et al. on three-port transport with complex hoppings](https://arxiv.org/abs/1703.03969) and [Chakrabarti on a side-coupled finite chain](https://arxiv.org/abs/cond-mat/0611211). The present problem combines the specific free-channel ambiguity of R382 with a finite, repeatedly readable memory. We make no priority claim.

Lean checks the pair cancellation algebra, two junction cancellations, a general finite recursion for error propagation through contractions, scalar error and rank estimates, and the integral iteration in the speed bound. The Hamiltonian construction, operator analysis, memory implementation and continuous-time residual estimates are written proofs. Numerical results describe models. No laboratory validation is claimed.

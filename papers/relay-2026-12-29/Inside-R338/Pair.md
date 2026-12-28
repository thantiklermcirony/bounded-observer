# A two-pulse test for opposite internal motion

**Bounded Observer · R338 · Finite conditional theorem on paper**

[Guide](README.md) · [Numerical check](pair.py) · [Results](pair.txt)

A clock can transfer the correct population between two pairs of levels while both pairs undergo the same unwanted internal rotation. Keeping an idle qubit as a reference makes the rotation visible. Two identical forward pulses suffice under a bandwidth bound. There is no need to reverse the generator, recover its entries or estimate a derivative.

## The experiment

At one fixed setting take the Hermitian generator

```math
H=\begin{pmatrix}A&mI_2\\mI_2&B\end{pmatrix},\qquad
m>0,\qquad D=(A+B)/2 .
```

Write $P_1,P_2$ for the projections onto the two pairs. We assume a known pairing of the internal labels. If the original coupling is $mW$ with $W$ unitary, use the second-pair basis that makes the coupling $mI_2$. Then $B$ above means the original second block conjugated by $W$. The measured probabilities are invariant under this basis change.

1. Prepare the first pair and an idle reference qubit in $|\Phi_1\rangle=(|1,0\rangle|0\rangle+|1,1\rangle|1\rangle)/\sqrt2$. The system alone is maximally mixed on the first pair.
2. Apply $U=e^{-i\tau H}$ for a positive duration $\tau$. Measure which pair the system occupies, preserving coherence within each pair. Write $p$ for the probability of finding pair 2.
3. On that outcome apply the same $U$ again. Test for the initial joint state $|\Phi_1\rangle$. Write $q$ for the **joint** probability of passing both tests, using all launches as denominator.

The final projection uses the entanglement-fidelity idea of [Schumacher](https://arxiv.org/pdf/quant-ph/9604023), here applied to a selected two-step path. The two probabilities can be estimated in one experimental configuration with three outcomes.

**Claim.** Suppose the spectrum lies in some interval of width at most $2\Lambda$ and $\tau\Lambda<\pi/2$. The centre of that interval need not be known. Then

$$
q\le p^2,\qquad
q=p^2\quad\Longleftrightarrow\quad D\text{ is scalar}.
$$

For instance, $\tau=\pi/(4m)$ works if both diagonal blocks have operator norm strictly below $m$, by the triangle inequality. For a pencil linear in the controls a nonzero test on each basis direction then suffices for the scalar conclusion everywhere. Without linearity the conclusion applies only at the settings tested.

Population transfer by itself fails even with unlimited time sampling. With $A=B=D$ the evolution factors into the pair oscillation and a common internal rotation. Then $p=\sin^2(m\tau)$ for every $D$. At $m=1$ and $\tau=0.6$, the choices $D=0$ and $D=\mathrm{diag}(0.4,-0.4)$ both give $p\approx0.31882$. The second test separates them, with $q\approx0.10165$ and $0.07997$ respectively.

## Proof and error bound

Use $X=P_2UP_1$ and $Y=P_1UP_2$ as two-by-two transition blocks. We write $`\|M\|_F^2=\mathrm{tr}(M^\dagger M)`$. Unitarity gives equal squared norms of $X$ and $Y$ by taking traces of the first block row and column identities. Direct evaluation in the initial entangled state gives

```math
p=\tfrac12\|X\|_F^2=\tfrac12\|Y\|_F^2,\qquad
q=\tfrac14|\mathrm{tr}(YX)|^2.
```

Cauchy–Schwarz gives $q\le p^2$. A useful exact identity, valid without the bandwidth bound, is

```math
p-\sqrt q=\min_{\alpha\in\mathbb R}
\big\|P_2\cos\big(\tau(H-\alpha I)\big)P_1\big\|_F^2 .
```

Indeed the block inside the norm is $(e^{i\tau\alpha}X+e^{-i\tau\alpha}Y^\dagger)/2$. Expanding its squared norm and minimizing the single phase gives the identity. The experiment already supplies the minimum.

Both probabilities are invariant under a common energy shift. Shift to a frame with $`\|H\|_{\rm op}\le\Lambda`$, and choose a minimizing $\alpha$ with $|\tau\alpha|\le\pi/2$ by periodicity. Put $Z=(H-\alpha I)^2$ and $f(z)=\cos(\tau\sqrt z)$. On the spectrum of $Z$ we have $\tau\sqrt z\le\gamma=\pi/2+\tau\Lambda<\pi$. Thus $f$ is one-to-one there. If the cosine block vanishes, the entire Hermitian matrix $f(Z)$ is block diagonal. By finite spectral calculus so is $Z$. Its lower left block is

$$
P_2 Z P_1=m(A+B-2\alpha I_2)=2m(D-\alpha I_2).
$$

This proves necessity. Conversely, if $D=\alpha I_2$ then $Z$ is block diagonal and so is its cosine function, at **every** duration.

For a quantitative version set $`d=\|D-\tfrac12\mathrm{tr}(D)I_2\|_{\rm op}`$ and $`\mathrm{sinc}\,\gamma=\sin\gamma/\gamma`$. Under the same bandwidth bound,

```math
2m^2\tau^4\mathrm{sinc}^2\gamma\,d^2
\ \le\ p-\sqrt q\ \le\ 2m^2\tau^4 d^2 .
```

To see this, diagonalize $Z$. In that basis the entries of $[P_1,Z]$ are multiplied by secant slopes of $f$ to obtain $[P_1,f(Z)]$, with equal-eigenvalue entries already zero. On the stated interval their absolute values lie between $`\tau^2\mathrm{sinc}\,\gamma/2`$ and $\tau^2/2$ by the derivative and monotonicity of $\sin x/x$ on $[0,\pi]$. For either Hermitian matrix the squared commutator norm is twice its lower left squared block norm. At the minimizer,

```math
\|P_2 Z P_1\|_F^2=4m^2\|D-\alpha I_2\|_F^2\ge8m^2d^2 .
```

This gives the lower bound. For the upper bound evaluate the cosine at $\alpha=\mathrm{tr}(D)/2$, using $|f'|\le\tau^2/2$ on the entire nonnegative axis.

Exact equality is a statement about probabilities. With finite counts a simultaneous upper bound $p_{\rm hi}$ and lower bound $q_{\rm lo}\ge0$ give a bound on $d$ through $p_{\rm hi}-\sqrt{q_{\rm lo}}$. The lower coefficient deteriorates as the bandwidth margin closes.

## Without a bandwidth bound, four durations suffice

Choose four positive durations whose pairwise ratios are irrational, for example a common time unit times $1,\sqrt2,\sqrt3,\sqrt5$. Equality $q=p^2$ at all four is equivalent to scalar $D$ for an arbitrary finite spectrum in this model.

In an eigenbasis of $H$, call $(r,s)$ active if $\lambda_r\ne\lambda_s$ and $`(P_1)_{rs}\ne0`$. At least one pair is active since $m>0$. At a passing duration $\tau_j$, the identity above supplies a common shift $\alpha_j$ for which the cosine commutes with $P_1$. Equality of the two cosines on every active pair implies either

$$
\tau_j(\lambda_r-\lambda_s)\in2\pi\mathbb Z
\quad\text{or}\quad
\tau_j(\lambda_r+\lambda_s-2\alpha_j)\in2\pi\mathbb Z .
$$

The first alternative holds at most once for each active pair. Compare any two active pairs. At least two durations remain at which both use the second alternative. Subtraction and the irrational ratio force their eigenvalue sums to agree exactly. All active pairs therefore have one sum $2\alpha$, giving $[P_1,(H-\alpha I)^2]=0$. The block calculation above finishes the proof.

**Three durations can always be fooled if one checks only these equalities.** Given positive $\tau_1,\tau_2,\tau_3$, take diagonal $D=\mathrm{diag}(0,\pi/\tau_3)$ and $E=\mathrm{diag}(e_1,e_2)$. Set $A=D+E,\ B=D-E$. For $j=1,2$ choose integers $k_j$ large enough that $\Omega_j=k_j\pi/\tau_j>m$, and $e_j=\sqrt{\Omega_j^2-m^2}$. The blocks $X=Y$ are diagonal with entries

$$
-i e^{-i\tau D_{jj}}\frac{m}{\Omega_j}\sin(\tau\Omega_j).
$$

At each of the first two durations at least one entry vanishes. At the third, the entries share a phase up to real signs. In each case $q=p^2$ although $D$ is nonscalar. For pairwise irrational ratios all three $p$ values are positive. This establishes sharpness for these equality tests alone. The four-duration argument assumes exact timing and probabilities and supplies no uniform stability at unbounded frequencies.

## What remains to test

Scalar $D$ says the **traceless parts** of $A$ and $B$ are opposite. It leaves the trace difference undetermined. With $E=(A-B)/2$ the centred generator has diagonal blocks $E,-E$ and its square has two identical blocks $m^2I_2+E^2$. For example $E=\mathrm{diag}(1,2)$ passes the pair test with $D=0$ at every duration but gives two different squared frequencies.

The additional condition $`\mathrm{tr}\,A=\mathrm{tr}\,B`$ makes $E$ traceless, hence $E^2=\tfrac12\mathrm{tr}(E^2)I_2$. For linear $E$ polarization then gives the centred Clifford anticommutators. This route still requires the trace condition and a nondegeneracy check for the intended spatial rank.

Run `python pair.py` with NumPy. It evolves the eight-component system and reference explicitly, checks the formulas and stability bounds in 512 generated examples, and exhibits the three-duration failure. The numbers are floating-point checks of the proof, with no physical data.

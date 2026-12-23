# How a clock can count its own reunions

**R69 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [One pass](../Contact/README.md) · [Memory scaling](Family.md) · [Retention](../Keep/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Counter.lean) · [Compiler](Lean-log.txt)

We want a local observer to answer **which visit is this?** Positions alone repeat on a circle. The [free-wave tests](../Lattice/README.md) put a limit on what an observer can infer from one snapshot. Here we keep a memory of the intervening encounters.

A two-level shared clock and a three-level pointer suffice for three visit labels. We exhibit one Hamiltonian that both advances the clock and writes the pointer, including departures and finite traversal times. The equations include the contribution of the wave and its interaction to the homogeneous metric. All readings below are unconditional single-time probabilities. No time signal changes the gate.

| Returns completed | Example read period $s$ | Stored number | Probability of that number exceeds |
|---:|---:|---:|---:|
| 0 | 0.01–0.85 | 0 | 99.990% |
| 1 | 0.94–1.72 | 1 | 99.932% |
| 2 | 1.86–2.58 | 2 | 99.869% |
| 3 | 2.79–3.44 | 2 | 99.669% |
| 4 | 3.71–4.00 | 1 | 99.234% |

The last two entries describe failures of a literal count. The same pointer symbol that was evidence for the first reunion is reliable evidence for a different event later if we know which part of the cycle we are in. The device alone lacks that extra information.

## 1. A reversible writing rule

Use the [homogeneous source and orbital Hamiltonian](../Stress/README.md) with $P=2^{34},D=NP/L^2=2^{-14}$. Replace five in the two opposite rest mass offsets by $`m_*=9.61`$. Replace the qubit pointer by the states $0,1,2$ with zero free Hamiltonian. In the shared excitation code use the symmetric and antisymmetric states $|+\rangle,|-\rangle$. In this basis $Z$ from [Contact](../Contact/README.md) interchanges the two signs.

Let $J$ interchange the disjoint pairs
$$
 |-,0\rangle\longleftrightarrow |+,1\rangle,\qquad
 |-,1\rangle\longleftrightarrow |+,2\rangle,
$$
fixing $|+,0\rangle$ and $|-,2\rangle$. It is a Hermitian involution. The contact is $W=v(a)b_w(\xi)\pi J/2$ with $w=1/384$ and $d=w/2$ in the same compact cosine-cubed packet. Start at $|+,0\rangle$. All three pointer states belong to one carrier. The interaction has access to the joint excitation code only where the separation lies in the stated range. The ideal complete gate is $\exp(-i\pi J/2)=-iJ$.

Over one relative turn a sufficiently well tuned proper-time difference implements a flip of the two signs up to phase. Alternating a flip with $J$ gives the ideal orbit
$$
 (+,0)\to(+,1)\to(+,2)\to(-,2)\to(-,1)\to(-,0)\to(+,0).
$$
There is no irreversible reset. The third pass leaves the full pointer alone. The fourth uses the inverse of the writing transition that produced 2. The [formal proof](Counter.lean) derives the entire ideal orbit for any finite capacity. For this finite physical setting the error bounds below extend through four returns only.

## 2. Feedback for the longer trip

In units $s=t/L$ write $\alpha=\log a$, $\beta=\log b$, $A=\alpha'$, $B=\beta'$. The [source existence argument](../Stress/README.md) applies with the new finite matrix and width. We need fresh bounds for these parameters. Bootstrap $0\le\alpha,\beta\le0.04$ and $A,B>0$ up to $s=4$. The momentum commutes with the free evolution. Differentiating a translated wave, or using the commutator with the potential, gives

```math
 M=\|(q-P)\psi(s)\|\le\|g'\|+4(1.16)\pi^2/(4w^2).
```

Write $e(a)=\sqrt{1+a^{-2}}+\sqrt{4+a^{-2}}$. Relative to the central energy $Pe(a)$ and stress $Pv(a)$, the two expectation errors divided by $P$ are both bounded by
$$
 \frac{4M+40+2(1.16)\pi/(2w)}P<0.001 .
$$
Each free energy has momentum derivative of magnitude at most one, and its pressure has derivative at most two. The absolute mass perturbations sum to less than twenty. The interaction and its log-scale derivative are bounded as in Stress. These estimates deliberately allow orbital recoil.

On the bootstrap range, $\rho>p>0$. The rates obey the integrating-factor lower bound from $V=ab^2$, and each positive source term is less than $2.5D$. Consequently

```math
 \sqrt{3.649D/3}\,e^{-0.12}<A,B<\sqrt{3.66D/3}+10D<0.00924.
```

The strict inequalities continue the solution throughout the interval. For the central path $`x=\int_0^s v(a(r))\,dr`$ we get

```math
 1.08<x'<1.16,\qquad 0.0065x<\alpha(x)<0.00865x\quad(x>0).
```

A complete reading of pass $n$ is possible on the window $n+w+d\le x\le n+1-w-d$. Even the worst allowed speed range gives the common time intervals listed above. The memory itself takes no time as an input.

## 3. Comparing smooth contacts with ideal writes

The [transport reduction](../Contact/README.md) uses the same self-consistent metric. In units of path distance the drift is $-k(a)Z$, with

```math
 k(a)=\frac{3m_* a^2}{(2f+g_*)(f+g_*)},\quad
 f=\sqrt{1+a^2},\qquad g_*=\sqrt{1+4a^2}.
```

It increases with $a$ and is below 1.65 here. For a component launched at $z\in[-d,d]$, the centre of pass $n$ is $x=n-z$. Replace each full pulse by an impulse **at that component's centre**. To justify it rotate out the accumulated contact angle $\lambda(x)$. The conjugated drifts for two angle histories differ in norm by at most $2k_{\max}|\lambda-\tilde\lambda|$. Integrating this inequality controls the evolution error by unitarity.

For a full normalized pulse and a step at its centre the integral of the absolute cumulative difference is its first absolute moment, by integrating the left and right tails. Here this moment is
$$
 m_1=w(1/2-2/\pi^2).
$$
A full contact therefore costs at most $\pi k_{\max}m_1$ in state norm. At departure concentrate only the **remaining** pulse mass at the initial point. Its first one-sided moment is at most $d+m_1/2$ by the Lipschitz property of positive part. The ideal initial partial gate is a scalar phase on the prepared eigenvector, possibly depending on $z$. Retain that phase in the orbital comparison. The departure allowance is $\pi k_{\max}(d+m_1/2)$. No derivative of an artificially discontinuous comparison gate enters the kinetic estimate.

For each turn integrate $k$ between successive impulse centres. The first interval begins at zero. The error from a flip is at most the absolute difference of that integral from $\pi/2$. The [script](check.py) bounds the integrals by 128 monotone left and right sums with the log-scale bounds above and centre shifts $\pm d$. On the first interval extend $k$ at its initial value to negative arguments and allow the end correction $k_{\max}d$. The sum of flip errors through the second pass is below 0.012554.

## 4. Restore full dispersion

Use the derivative estimates of Contact on the smooth transport wave. Through $n$ returns set

```math
 T_1=\pi(n+1)/w,\quad T_2=\pi^2(n+1)/w^2,\qquad
 E_{\rm kin}=\frac{\min(4,(n+1)/1.08)}P
 \left[\|g''\|+2T_1\|g'\|+T_1^2+T_2+100\right].
```

The path intersects at most $n+1$ pulses including launch. After exit the remaining free internal drift acts only on the code. The comparison pointer is in the indicated basis state for every initial position. Projecting the actual wave onto the other pointer values therefore gives a norm at most the sum of kinetic, departure, full contact and flip errors. **The failure probability is bounded by the square of that sum.** This uses the orthogonality of the failure projector to the ideal output. [The transcript](results.txt) gives the individual terms.

The [scaling theorem](Family.md) makes an arbitrarily long finite sequence possible with a larger apparatus. The [last-encounter construction](../Keep/README.md) instead changes the expansion so that a second write never arrives. These are distinct ways to protect a record. Neither assumes the record can hold an unlimited history.

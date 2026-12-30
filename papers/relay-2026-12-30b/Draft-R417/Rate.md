# How fast can a fixed apparatus detect an unknown rate?

**Daniel John Murray · Bounded Observer R417 · 30 December 2026 · Mathematical draft for review**

[Guide](README.md) · [Programmed waits](Machine.md) · [Invariant readings](Invariant.md) · [Numerical checks](rate.py) · [Output](rate.txt)

Two devices differ only in the rate of a physical phase evolution. The apparatus, input, elapsed time and final test are identical. If the apparatus preserves the uncoupled energy for both rates and the test is insensitive to a direct turn of that phase, the two output distributions agree exactly. Approximate conservation permits a calculable signal. A coherent preparation can already show it at second order in time. With no coherence between rate sectors, the first response can move to third or fourth order.

## 1. The finite-rate bound

Use finite-dimensional Hermitian operators, $\hbar=1$, and a time-independent generator
$$
 B(w)=H_0+wN,\qquad [H_0,N]=0,\qquad H(w)=B(w)+K.
$$
The rate $w$ is unknown. The coupling $K$, the state $\rho$ and the final measurement are fixed. Every effect commutes with $N$. The commuting condition is on the effective test, including any final decoding. An independent ancilla can be included by extending $N$ with an identity. A controller or memory that feels the unknown rate must instead be included in the actual $N$.

Compare two rates $`a<b`$ at the same elapsed time $t\ge0$. Let $D$ be total variation distance between the entire output laws, equivalently the largest absolute probability difference over events. If $`\|[K,B(w)]\|\le\epsilon`$ in operator norm for both $w=a,b$, then

```math
 \boxed{D\le (b-a)\|[K,N]\|\,t^2/2\le\epsilon t^2.} \tag{1}
```

Always cap the right hand side at one. The first inequality needs no approximate conservation premise. Subtracting the two endpoint commutators proves the second.

**Rotating-frame proof.** Compare $U_a(t)=e^{-itH(a)}$ with $e^{i(b-a)tN}U_b(t)$. This rotation leaves every outcome probability unchanged. The second generator differs from $H(a)$ at time $s$ by
$$
 e^{i(b-a)sN}K e^{-i(b-a)sN}-K.
$$
Its norm is at most $`(b-a)s\|[K,N]\|`$, by integrating the derivative. Differentiating the relative propagator and integrating bounds its distance from identity by the integral of this norm. The trace distance of the two output states in these frames is at most the propagator distance, by expanding the difference of the two conjugations and using the trace norm triangle inequality. Any measurement has total variation at most that trace distance, giving (1).

The same argument for a common hidden time law gives $`D\le\epsilon\,\mathbb E[t^2]`$. If the time draw depends on the rate, its distribution can itself leak information. Acceptance flags count as outcomes. With acceptance probabilities $p_a,p_b>0$, the conditional variation is at most $D/\max(p_a,p_b)$. Take an accepted event where the conditional excess favours the more frequently accepted device. Its unconditional excess is at least that device's acceptance probability times the conditional excess.

## 2. A two-mode realization attaining the coefficient

Use one excitation shared by two modes. In the basis $|10\rangle,|01\rangle$, put $N=|10\rangle\langle10|$, $H_0=w_c(I-N)$ and $K=gX$, where $X$ exchanges the modes. Let $g,d>0$ and $w_c>d$. At $w=w_c\pm d$ the endpoint commutator norm is exactly $\epsilon=gd$. The coupling conserves total excitation but has a small energy mismatch away from resonance.

Prepare the same real equal superposition of the two modes and read the first occupation $N$. Removing a scalar phase leaves $gX\pm dZ/2$ with $Z=2N-I$ and square $\Omega^2 I$, $\Omega^2=g^2+d^2/4$. Expanding the exponential into sine and cosine gives probabilities

```math
 p_\pm=\tfrac12\pm\tfrac12 gd\,t^2\mathrm{sinc}^2(\Omega t),
 \qquad D=gd\,t^2\mathrm{sinc}^2(\Omega t),
```

where $\mathrm{sinc}(x)=\sin(x)/x$ with value one at zero. Both constants in (1) are therefore sharp as $t\to0$. The equal superposition is a preparation resource. It is coherent across the two eigenvalues of $N$ even though its amplitudes are real.

## 3. The extra cost of starting without that coherence

Write $\nu(A)=(\lambda_{\max}(A)-\lambda_{\min}(A))/2$ for Hermitian $A$. Use
$$
 \kappa=\nu(i[K,N]),\qquad
 G=\max_{w=a,b}\nu(-[H(w),[K,N]]),\qquad
 W=\max_{w=a,b}2\nu(H(w)).
$$
The endpoint bounds hold throughout the rate interval by convexity of the spectral width and affinity of the matrices in $w$. Also $G\le W\kappa$, by subtracting the midpoint of each spectrum before bounding a commutator.

**Result.** If $[\rho,N]=0$ as well as $[F,N]=0$ for every event $F$, then

```math
 \boxed{D\le (b-a)\min\{\kappa t^2/4,\,G t^3/12\}.} \tag{2}
```

If $H_0,K,N,\rho$ and all effects are real in a common basis, a further bound is
$$
 \boxed{D\le(b-a)WG t^4/12.} \tag{3}
$$
The extra bound also holds when $\rho$ commutes with every measurement effect, irrespective of reality. The condition $[\rho,N]=0$ allows arbitrary coherence within a degenerate rate sector. It does not imply stationarity under the full coupled generator.

**Proof.** Fix $w$ and write $A(s)=U_w(s)^\dagger A U_w(s)$. For an event $F$, differentiating the exponential gives

```math
 \partial_w p_w(F)=\int_0^t f(s)\,ds,\qquad
 f(s)=i\mathrm{Tr}\,\rho[N(s),F(t)].
```

Indeed $`U_w(t)^\dagger\partial_w U_w(t)=-i\int_0^t N(s)\,ds`$, obtained by differentiating in time. For the general parameter-generator technique see [Pang and Brun, equations 15–16](https://arxiv.org/pdf/1407.6091#page=4).

The detector condition gives $f(t)=0$. The input condition gives $f(0)=0$ by cyclicity. For any Hermitian $A$, $`\|[A,F]\|\le\nu(A)`$ since $`\|F-I/2\|\le1/2`$ and a scalar can be removed from $A$. The first and second derivatives of $N(s)$ are the evolved $i[K,N]$ and $L=-[H(w),[K,N]]$. Thus $|f'|\le\kappa$ and $|f''|\le G$. Integrating the tent $\kappa\min(s,t-s)$ gives the first term of (2). Integrating twice by parts gives

```math
 \int_0^t f(s)\,ds=-\tfrac12\int_0^t s(t-s)f''(s)\,ds .
```

This proves the second term after integration over $w$. With only $f(t)=0$, integrating $\kappa(t-s)$ also sharpens the norm in (1) to $\kappa$.

For (3) the initial scalar $`i\mathrm{Tr}\,\rho[L,F]`$ vanishes. In the real case it pairs a symmetric matrix with an antisymmetric one. In the commuting case use cyclicity. At time $s$,

```math
 f''(s)=i\mathrm{Tr}\!\left[U_w(s)\rho U_w(s)^\dagger [L,F(t-s)]\right].
```

Changing the state from its initial value costs at most $Ws$ in trace norm by integrating its derivative after removing a scalar from $H(w)$. Changing $F$ costs at most $W(t-s)/2$ in operator norm. The first change contributes at most $WsG$ to the scalar, the second at most $`2G\,W(t-s)/2`$. Hence $|f''(s)|\le WGt$. Apply the same integral identity.

**A diagnostic with imperfect preparations.** For any comparison state $\sigma$ commuting with $N$ put $`c=\|\rho-\sigma\|_1/2`$. Apply (2) to $\sigma$ and the one-ended derivative argument to the difference $\rho-\sigma$. Its derivative bound is $2c\kappa$, so add at most $(b-a)c\kappa t^2$ to (2). When (3) applies to $\sigma$ use the same addition there. For example, in the real case with a real comparison state and $\epsilon>0$,

```math
 D\le\epsilon t^2\min\{1,\,2c+\min(1/2,Wt/6,W^2t^2/6)\}. \tag{4}
```

One can use the state obtained by deleting coherence between different $N$ sectors. A measured excess over the incoherent bound places a lower bound on this preparation distance if all other premises hold.

## 4. Which powers can occur?

**Third order.** Use four levels with $N=\mathrm{diag}(0,0,-1,1)$, $H_0=0$, and $K$ coupling levels 1 to 3 and 2 to 4 with strength $g>0$ in both directions. Launch $(1,1,0,0)/\sqrt2$ and test the projector onto $(1,i,0,0)/\sqrt2$. Both commute with $N$ as density operators. The imaginary test inside the degenerate sector is an extra resource. At rate $w$ the two central survival amplitudes are $1-g^2t^2/2\mp i g^2 w t^3/6+O(t^4)$ by multiplication of the two-by-two blocks. Between $-d$ and $d$ the binary variation is $g^2 d t^3/3+O(t^4)$. Here $G=g\sqrt{4g^2+d^2}$. Sending $t$ to zero and then $d/g$ to zero makes the ratio to the cubic term in (2) approach one.

**Fourth order.** In the two-mode example launch $|10\rangle$ and test the second occupation. For detuning $h=w-w_c$ its probability is $g^2t^2\mathrm{sinc}^2(t\sqrt{g^2+h^2/4})$. Opposite detunings are indistinguishable. Between $h=0$ and $h=d$ the variation is $g^2d^2 t^4/12+O(t^6)$. The fourth power in (3) is necessary. We make no optimality claim for its constant.

## 5. What a relative measurement changes

Turn off $K$ in the two-mode example. Prepare and test the equal superposition. Its return probability is $\cos^2((w-w_c)t/2)$. Rates $w_c$ and $w_c+d$ are perfectly distinguishable at $t=\pi/d$ even though $\epsilon=0$. This test commutes with **total excitation** and fails to commute with the **single-mode occupation** $N$ whose coefficient is unknown. The reference mode supplies the comparison. Reading this projector off resonance would require a suitable final interaction or phase reference. If the unknown rate multiplies both occupations equally, the corresponding evolution is a common phase on the one-excitation sector and the signal disappears.

If a single terminal effect commutes with $B(a)$ and $B(b)$, subtraction already forces it to commute with $N$. If it commutes with both **full** generators, its expectation is the fixed launch value for both rates. [Invariant readings](Invariant.md) examines the consequences for a closed clock. A programmed phase in [the machine](Machine.md) is a supplied operation. Replacing it with a rate inside a static generator changes the experiment. A rate-dependent coupling, trigger time, initial state or readout can carry information excluded from (1).

[The calculation](rate.py) checks both two-mode schedules, the degenerate case, the relative comparator and 1,920 finite examples. In the examples it optimizes over allowed effects by projecting the output difference onto $N$ blocks, also taking its real part for real tests, then taking half the trace norm. [Transcript](rate.txt). These are synthetic checks of a specified model. No timing device was tested.

# A random ring before the first reading

**Daniel John Murray · Bounded Observer · R502 · Written theorem and error bound**

[Guide](README.md) · [The order test](Order.md) · [Synthetic fit](two_waits.py) · [Results](two_waits.txt)

A detector can start out of equilibrium. Can we still test a proposed equation of motion without recording time? For an independent exponential clock, one extra ring before the first read in some trials suffices. Skipping this step in a nonstationary example gives a negative value for what should be a squared error.

## The experimental contract

Use the finite Markov dynamics, faithful reset and sharp sign controls of [the order test](Order.md). Here each wait ends at an independent exponential ring with a common rate $\lambda>0$. Its numerical value is unnecessary. Measure time in units of the mean waiting time and write

```math
\ell=L/\lambda,\qquad \alpha_s=e^{s\ell},\qquad
R=\int_0^\infty e^{-s}\alpha_s\,ds=(I-\ell)^{-1},\qquad \omega=\rho R .
```

The last state is made by allowing one unread ring after reset. It is faithful since positive nonzero operators remain nonzero under the injective linear exponentials. Neither state has to be invariant. The inverse formula follows by integrating the derivative of $e^{-s}\alpha_s$.

For a tested sign $A$ propose $`D=i[H_*,A]`$. Define $Z=R(A-D)$ and $`\langle X,Y\rangle_\nu=\nu(\{X,Y\}/2)`$ on Hermitian matrices. The measured score is
$$
C_A=2\big(1-\langle A,Z\rangle_\rho-\langle D,Z\rangle_\omega\big).
$$
In the first expectation, read $A$ on the reset, wait one ring, then read a term of $A-D$. In the second, first wait one ring, read a term of $D$, wait one more independent ring, and read a term of $A-D$. Products of the two signed outcomes estimate these entries. Recombine the real coefficients after the trials. Thus the design uses one or two rings per trial and never measures a derivative. It requires access to the sharp terms in the expansion of $D$ as well as $A$.

## Exact result with a changing state

For Hermitian $F$ let

```math
Q(F)=\ell(F^2)-\{\ell F,F\}=\sum_\nu [J_\nu,F]^*[J_\nu,F]
```

using jumps scaled to dimensionless time. Then

```math
\boxed{C_A=\|Z-A\|_\rho^2+\|Z-A\|_\omega^2+\omega Q(Z).}
```

Indeed $\ell Z=Z-A+D$ and $\omega\ell=\omega-\rho$. Insert these identities on the right, cancel the two second moments of $Z$ and use $A^2=I$. The [Lean calculation](Rings.lean) checks the noncommuting algebra and the two additive evaluations.

Every term is nonnegative. With a faithful reset, zero forces $Z=A$, equivalently $\ell A=D$. Conversely that agreement also gives $Q(A)=0$ by the sign and commutator identities. On a generating set, every jump commutes with every tested sign. Agreement therefore extends to their algebra by the product rule, and to all times when the proposed generator preserves that algebra.

Change the proposed derivative by $zD'$ with real $z$. The coefficient of $z^2$ in the cost is

```math
\|RD'\|_\rho^2+\|RD'\|_\omega^2+\omega Q(RD').
```

It is strictly positive whenever $D'\ne0$. Thus a sum of the costs has a unique least-squares fit modulo the simultaneous commutant. A positive minimum in exact data rules out all the candidates under the assumed experimental contract. An arbitrary nonzero spectral gap in the fit does not follow.

For the three signs per site of R501, take one-site and two-site Pauli words of the recovered even factors as candidate terms. The nonzero commutators divided by $2$ and multiplied by $i$ are measurable signs if the assumed product controls exist. Independence follows from Pauli word orthogonality. Indeed a visible candidate commuting with all raw signs commutes with their even factors and is scalar there. The offered words are traceless. Consequently an exact fit identifies every one-site and two-site coefficient in units of the ring rate, even against unmodelled hidden couplings and dissipation. Motion commuting with the entire raw algebra stays invisible. The test recovers physical quantities only to the extent those states, products and repeated waits can be prepared.

## How much does a small score certify?

There is a direct interpretation using the vectors $v_s$ of [the order proof](Order.md), here in mean-wait units. Put

```math
r_A(t)=v_t(A)-v_0(A)-\int_0^t v_s(D)\,ds .
```

Then $`C_A=\int_0^\infty e^{-t}\|r_A(t)\|^2dt`$. To see this, the endpoint term gives $2-2\langle A,RA\rangle_\rho$. The two cross terms give $2\langle A,RD\rangle_\rho-2\langle D,RA\rangle_\omega$. The double integral contributes $2\langle D,RD\rangle_\omega$ by splitting into two triangles and integrating the final exponential tail. This is a mean-square check of the proposed evolution of a sign.

**A pointwise guarantee with extra settings.** Suppose one tests a full Hermitian sign basis $P_i$ of a visible factor, orthonormal in normalized trace, for example all Pauli words, and sets $C=\sum_i C_{P_i}$. The identity has zero cost. Write $`\mathcal B F=i[H_*,F]`$, $\beta_s=e^{s\mathcal B}$ and let $\Omega$ be the spectral width of $`H_*`$ in this factor. For every visible Hermitian $F$ of operator norm at most one,

```math
\|\alpha_s F-\beta_s F\|_\omega\le
\sqrt C\left[1+e^{s/2}+2\sqrt{1+\Omega^2}(e^{s/2}-1)\right].
```

This estimates the motion in the **pre-wait state**. It needs more settings than a generator-only fit.

To prove it put $E=R(I-\mathcal B)-I$. The score identity bounds $`\sum_i\|E P_i\|_\omega^2`$ by $C$. By linear expansion and Cauchy–Schwarz, $`\|E F\|_\omega\le\sqrt C\|F\|_\tau`$ for the normalized trace norm $`\|F\|_\tau=\sqrt{\tau(F^2)}`$. Also $\omega\alpha_s\le e^s\omega$ as positive functionals, by dropping the initial segment in the exponential integral. Schwarz gives $`\|\alpha_s Y\|_\omega\le e^{s/2}\|Y\|_\omega`$.

The resolvent identity yields $\ell(I+E)-(I+E)\mathcal B=E(I-\mathcal B)$ on the visible factor. Differentiate $\alpha_u(I+E)\beta_{s-u}F$ and integrate. The two endpoint errors contribute at most $(1+e^{s/2})\sqrt C$. In the integral use $`\|(I-\mathcal B)\beta_{s-u}F\|_\tau\le\sqrt{1+\Omega^2}`$ by skew symmetry and the spectral gap bound on the candidate commutator. Integration gives the remaining term. This argument needs no bound on the true generator, the dimension of an unseen spectator or the minimum eigenvalue of the reset. The factor $C$ is a sum over the whole basis and can be costly to estimate.

**What fails.** A small single-sign score does not bound its derivative. For a stationary mixed spin with tested $A=Z$ and proposal $D=0$, turn at angular frequency $m^2$ about a unit axis of transverse component $1/m$. The norm of $\ell A$ is $m$ while the score is $2m^2/(1+m^4)$. See [the simulation](forecast.txt). A high-frequency, small-amplitude motion can be nearly invisible. A common rescaling of the true rates and the clock rate is exactly invisible.

## Relation to R462

[R462 Bell](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R462/Bell.md) used a stationary state for a one-ring quadratic fit. When $\rho=\omega$ and the same signs are used, the present score is twice its score. The new ingredient here is the separate preparation for the derivative term. [The sign tables](two_waits.txt) include nonstationary examples, a change of rate units, an omitted pre-wait, a hidden coupling and a hidden flip. The latter disappears if the observer measures only the even factors. The examples use theoretical means. They supply no measured hardware performance.

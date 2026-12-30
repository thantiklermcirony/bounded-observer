# A clock comparison that does not need the inspection time

**Daniel John Murray · Bounded Observer R434 · 30 December 2026 · Written theorem for review**

[Guide](README.md) · [Local version](Local.md) · [When to stop](Count.md) · [Calculation](gate.py) · [Transcript](gate.txt)

[R433](../Draft-R433/Record.md) could discard the timestamp after each run. It still needed a calibrated distribution of waiting times. Here a finite instrument can be read at an unknown time, even the **same** unknown time on every run. A second reading tells the observer whether the opportunity to expose an error was present. The cost is a controlled interaction during the wait.

## 1. The test of an entire active law

Let $H$ be any time-independent Hermitian generator of an identified finite register and an arbitrary finite hidden system. Let $K$ be the proposed generator of the register, fixed before validation. All matrix norms $`\|X\|_2^2=\tau(X^\dagger X)`$ use normalized trace. Matrix operator norm is denoted by $`\|\cdot\|_{\rm op}`$. Use $\hbar=1$.

Add an isomorphic register, called the copy, on which we can run $K'$. No unknown quantum state is copied. Write
$$
 A=H+K',\qquad J=W,
$$
where $W$ swaps the two registers and acts trivially on the hidden system. Fix a positive coupling $g$. The following detector works for **any** Hermitian involution $J$ and any finite Hermitian $A$.

1. Let $P_s=(I+sJ)/2$. Prepare sector $s=\pm1$ with probability $\tau(P_s)$, with density $`P_s/\mathrm{Tr}\, P_s`$. Omit sectors of weight zero. Retain the sign internally. This is a resolution of the maximally mixed state. In the swap case one can sample an orthonormal symmetric and antisymmetric basis with the correct weights. For qubits, independent uniform Bell states of the corresponding pairs have total swap sign equal to the product of their signs. The spectator is maximally mixed.
2. Prepare a detection qubit in $+X$, and two reference qubits in $+Z$. Evolve all of them with one static Hamiltonian, in sector $s$ of the **sign memory**,
$$
 G_s=A+g Z_{\rm det}(J-sI)+2g X_1+2g X_2.
$$
Here the memory is a separate register with no transitions between its two states. The evolving data need not remain in their initial sector. The two reference terms act on separate qubits. No intervention is required during the wait.
3. At a shared inspection, count **red** if the detector is in $-X$. Count **green** if both references are in $-Z$. They are separate events and can coincide. Call their probabilities $p(t)$ and $r(t)=\sin^4(2gt)$.

Assume the duration is common to all three readings and is independent of the selected sector, preparation and outcomes within the trial. It may be selected based on past trials. The clock coupling, its equality across the specified terms and the operator $J$ are trusted. The uncontrolled $H$ must be the same generator as in the free experiment. The reference is an internal check of inspection opportunity. It does not determine an absolute time scale.

**Prediction theorem.** Define the free observable error at time $T$ by

```math
 \mathcal E(T)=\sup_{\|X\|_{\rm op}\le1}
 \|e^{iTH}Xe^{-iTH}-e^{iTK}Xe^{-iTK}\|_2
```

where $X$ acts on the identified register and spectator identities are implicit. Put $u=2g|T|$ and $C(u)=\sqrt{(2+u)^2+u^2}$. For the swap design,
$$
 \boxed{\quad r(t)\mathcal E(T)^2\ \le\ 32 C(u)^2 p(t) .\quad} \tag{1}
$$
This holds for **every** $t,T$, without a frequency bound on $H$, a proposed frequency list or a specified law of waiting. It controls every normalized trace response against a contraction by Cauchy–Schwarz. The estimate holds with the probabilities replaced by their averages over the same inspection schedule. A zero red probability and a positive green probability force $H=K+I\otimes L_s$ for some hidden Hermitian generator $L_s$. Conversely this form gives no red at any time.

The condition concerns exact probabilities. A finite number of trials produces a confidence statement, treated in [Count](Count.md). A small bound on free records does not imply that the unseen system has a small generator or that the approximation works for every microscopic preparation.

## 2. Why the detector responds

In the detector's $Z$ basis the two branches act by $e^{-it(A+gJ)}e^{igts}$ and $e^{-it(A-gJ)}e^{-igts}$. Taking the difference in the $X$ readout, multiplying by a unitary on the left and summing the squared norms on the orthogonal input sectors gives

```math
 4p(t)=\|e^{it(A-gJ)}e^{-it(A+gJ)}-e^{-ivJ}\|_2^2,\qquad v=2gt .
```

These products are mathematical expressions. No inverse evolution is applied to the device. Define the self-adjoint map on matrices
$$
 \mathcal L X=\frac{[A,X]}{2g}+\frac{JX+XJ}{2}
 =\frac{(A+gJ)X-X(A-gJ)}{2g}.
$$
Then $\mathcal L I=J$. The adjoint of the first product in the probability formula is $e^{iv\mathcal L}I$. The adjoint of the second is $`(\cos v+i\sin v\,\mathcal L)I`$. Let $\mu$ be the spectral measure of the unit vector $I$ for $\mathcal L$. Equivalently draw eigenstates of $A+gJ$ and $A-gJ$ with weights given by squared overlaps divided by dimension. The variable $x$ is the difference of their eigenvalues divided by $2g$. Consequently

```math
 4p(t)=\int|e^{ivx}-\cos v-ix\sin v|^2\,d\mu(x).
```

The first term has modulus one. The squared modulus of the proposed second term is $1+(x^2-1)\sin^2 v$. Their disagreement in length cannot be undone by any number of extra turns.

More precisely, the difference of the squared lengths factors through their sum and difference as real vectors. Cauchy–Schwarz gives
$$
 (x^2-1)^2\sin^4 v
 \le 2(1+\cos^2 v+x^2\sin^2 v)|e^{ivx}-\cos v-ix\sin v|^2.
$$

Since $1+\cos^2 v+x^2\sin^2 v\le2(1+x^2)$, this proves

```math
 \boxed{\quad \eta^2 r(t)\le16p(t),\qquad
 \eta^2=\int\frac{(x^2-1)^2}{1+x^2}\,d\mu(x).\quad} \tag{2}
```

The first attempt to use $8p$ here failed. At $x=0$ the scalar comparison would require $(1+\cos v)^2\le2$ whenever $\cos v\ne1$. [Alias](Alias.md) gives a physical limiting example. [Finite.lean](Finite.lean) checks the corrected scalar inequality and the failed stronger version.

## 3. From the perturbed detector to free motion

A small $p$ constrains a perturbed device. We must still bound the motion **without** it. Using the spectral theorem set

```math
 Y=\frac{2\mathcal L}{1+\mathcal L^2}I,\qquad
 a=\|Y-J\|_2,\qquad b=\|\mathcal L Y-I\|_2.
```

We use $Y$ only in the proof. Spectral expansion gives
$$
 a^2+b^2=\eta^2
$$
because the two scalar differences are $x(1-x^2)/(1+x^2)$ and $(x^2-1)/(1+x^2)$. In fact $Y$ minimizes $`\|Z-J\|_2^2+\|\mathcal L Z-I\|_2^2`$ over all matrices, by completing the square with $J=\mathcal L I$.

Write $\gamma_T$ for free evolution under $A$. Since $(J J+J J)/2=I$ and the anticommutator map divided by two is a contraction in normalized Hilbert–Schmidt norm,

```math
 \|[A,Y]\|_2\le2g(b+a).
```

Integrate the derivative of $\gamma_T(Y)$ and pay $a$ to replace $Y$ by $J$ at each end. This proves the general estimate

```math
 \|\gamma_T(J)-J\|_2\le(2+u)a+ub\le C(u)\eta . \tag{3}
```

It controls the motion of the tested involution for any $A$. No derivative of measured data is used.

## 4. Why the swap controls everything on the active register

For the swap choice set $U=e^{-iTK}e^{iTH}$ on the original and hidden systems. Because $W$ commutes with simultaneous identical active evolutions, unitary invariance gives

```math
 \|\gamma_T(W)-W\|_2=\|[U,W]\|_2 .
```

Here $U$ acts trivially on the copy. Write $U_0=I_{\rm active}\otimes(\tau_{\rm active}\otimes{\rm id})(U)$. Expanding $U$ in a normalized trace orthonormal basis of active matrices with identity first gives

```math
 \tau(W U W U^\dagger)=\|U_0\|_2^2,\qquad
 \|[U,W]\|_2^2=2\|U-U_0\|_2^2 .
```

Only identity on both registers survives the first trace after swapping one expansion onto the copy. For an active contraction $X$, its free error equals $`\|[U,X]\|_2\le2\|U-U_0\|_2`$. Thus $\mathcal E(T)\le\sqrt2 C(u)\eta$. Squaring and using (2) proves (1). The zero case also follows from $\eta=0$ giving $\mathcal L J=I$ and $[A,J]=0$. In the swap case the latter means $H-K$ equals its copy after swapping registers. Taking the partial trace over the copy forces the original active factor to be identity. Hidden motion may still be arbitrary.

## 5. What the observer has exchanged

The observer can avoid a specified waiting-time distribution by using a trusted coupling during the comparison. The rate $g$ supplies the time unit. Unknown inspection times can all be uninformative. [The stopping rule](Count.md) then refuses to certify anything. Even genuine progress here leaves the preparation, physical coupling and opportunity to read the record as assumptions.

The swap interaction acts on the entire active register and its copy. [Cost](Cost.md) explains when that is unavoidable. [Local](Local.md) supplies a different design using only terms touching the chosen spin when the proposed law is pairwise and local controls are available.

Hamiltonian testing already includes comparisons to known targets. See [Gao et al.](https://arxiv.org/abs/2505.13217) and [Escudero Gutiérrez, Lee and Zur](https://arxiv.org/abs/2610.03205) for different access and error models. The comparison here uses a static additional interaction, controls free trace predictions and ignores spectator-only motion. It supplies no claim of priority or improvement over bounds for free-evolution queries. See also the spectral comparison in [R427](../Draft-R427/Echo.md) and the mathematical swap in [R432](../Draft-R432/Filter.md).

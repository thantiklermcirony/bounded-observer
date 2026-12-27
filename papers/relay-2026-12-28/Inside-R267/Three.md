# Move the same clock between three carriers

**R266 · A second selection theorem, with no one-link bound on the clock coupling**

[Guide](README.md) · [Finite two-carrier tests](Scale.md) · [Counterexample code](three.py) · [Numbers](three.txt)

The [longer-range example](Scale.md) exposes a weakness in a finite comparison. It changes the clock to suit the carrier. Now require a single physical perturbation that can be moved unchanged between three different unperturbed waves. Can they agree near rest and disagree at higher speeds?

## 1 · Statement

Let $`0<c_1<c_2<c_3<1`$ be three different coin parameters in the [unperturbed two-state walk](Stay.md). Write

```math
U_{i,\lambda}(k)=V_{i,\lambda}(k)\,U_{c_i,0}(k),\qquad
V_{i,0}=I,\qquad \partial_\lambda V_{i,\lambda}|_0=iG(k).
```

The Hermitian generator $G$ is **the same matrix in the same physical direction basis** for all three carriers. It is real analytic as a function of momentum around the circle. This includes any fixed finite-range generator, of any length. The argument also allows analytic infinite-range couplings. The higher derivatives in control can differ. This hypothesis concerns the perturbation after the unperturbed step. A fixed perturbation at a different stage generally induces a different $G$.

Measure the magnitude of the eigenphase derivative at fixed momentum. Normalize its rest magnitude to one with a single choice of control units. On a sequence of distinct positive speeds tending to zero, suppose the readings agree

* across the three carriers,
* across both signs of velocity, and
* across both bands, including the two bands at the same momentum.

It is enough to use momenta near $+\pi/2$ for these comparisons. The readings need only be equal at each tested speed, with no prescribed curve.

**Conclusion.** Either the absolute response is identically one, or on every band of each of these carriers it is exactly

$$
R(v)=\sqrt{1-v^2}.
$$

One genuine departure from one eliminates the first case. These statements are about exact linear response. Finitely many approximate matches cannot justify analytic continuation. Section 4 gives a finite alternative when a range bound is known.

## 2 · Remove the momentum coordinates

Set $x=\cos k$, $\gamma_i=c_i/\sqrt{1-c_i^2}$, and $p=\gamma_i x$. Here $p$ is a dimensionless velocity coordinate, distinct from the total momentum used in [Contact](Contact.md). The unperturbed group velocity is $\sigma p/\sqrt{1+p^2}$ on band $\sigma=\pm1$. Write

```math
G(k)=t(k)I+\begin{pmatrix}Z(k)&f(k)\\ \overline{f(k)}&-Z(k)\end{pmatrix},\qquad
A(k)=\Re(e^{-ik} f(k)).
```

The eigenprojector is

```math
P_{i,\sigma}=\frac12\left[I+\frac{\sigma}{\sqrt{1+p^2}}
\begin{pmatrix}p&e^{ik}\\e^{-ik}&-p\end{pmatrix}\right].
```

This follows directly from the two eigenvalues in [Meet §1](Meet.md). Differentiating the eigenvalue and cancelling the derivative of the normalized eigenvector gives

$$
r_{i,\sigma}=\mathrm{Tr}(P_{i,\sigma}G)
=t(k)+\sigma\frac{A(k)+p Z(k)}{\sqrt{1+p^2}} .
$$

No common factor has been dropped. The scalar can be momentum dependent.

## 3 · Why three suffice

Near $+\pi/2$ use $k=\arccos x$ and regard $t,A,Z$ as real analytic functions of $x$. The square of the reading is analytic in $p$. All the equalities on the sequence hold throughout a neighbourhood of zero by the identity theorem.

Equal magnitudes in the two bands imply $t(x)(A(x)+\gamma_i x Z(x))=0$ for all three. If $t$ does not vanish identically then each second factor vanishes identically. Two distinct $\gamma_i$ imply $Z=A=0$. The squared scalar reading satisfies $t(p/\gamma_1)^2=t(p/\gamma_2)^2$. Comparing power series leaves only the constant term. Its value is one.

Otherwise $t=0$ and $A(0)=\pm1$. In a neighbourhood of zero the three functions $A(p/\gamma_i)+p Z(p/\gamma_i)$ have the same sign at both velocity orientations. Equality of magnitudes therefore gives one common **even** analytic function $F(p)$ before dividing by $\sqrt{1+p^2}$. In particular

$$
F(\gamma_i x)=A(x)+\gamma_i x Z(x).
$$

For fixed $x$ the right side is affine in $\gamma_i$. For any even power $n\ge2$, comparison of the $x^n$ coefficients says

$$
F_n\gamma_i^n=A_n+\gamma_i Z_{n-1}\qquad(i=1,2,3).
$$

The three points $(\gamma_i,\gamma_i^n)$ are strictly convex. No affine function passes through all three, since the derivative of the power is strictly increasing on positive arguments. Hence $F_n=0$. Odd powers vanish by reversal symmetry. Thus $F$ is constant of magnitude one.

The argument so far is local. The original response squared and $1-v^2$ are real analytic on the full momentum circle, with no band closure for any fixed interior $c_i$. Equality continues to every momentum. In fact $A$ is constant and $Z=0$ by subtracting the equations for two carriers, then continuing. The same generator gives the same rate on **every** coin of this family. The scalar case extends in the same way. A component of $f$ invisible to $A$ remains undetermined.

A useful failure mode follows by retaining odd powers. Without reversal, the same argument permits $F(p)=F_0+F_1p$. A direction-dependent term proportional to velocity survives.

## 4 · A finite test with a known range

Suppose the generator is known to be a trigonometric polynomial of degree at most $m$. Test $m+2$ distinct positive speeds below $c_1$, using all four momentum representatives and both bands for each carrier at each speed. Require equality of the magnitudes at each speed, plus the common rest calibration. This is sufficient in exact arithmetic.

Indeed $`t(A+\gamma_i\cos k\,Z)`$ has degree at most $2m+1$ and vanishes at $4(m+2)$ momenta by the two-band test. It vanishes identically since a trigonometric polynomial of degree $d$ with more than $2d$ distinct zeros is zero, by multiplying by the appropriate power of $e^{ik}$. So the squared rate times $1+p^2$ is

$$
H_i(k)=(1+p^2)t(k)^2+(A(k)+p Z(k))^2
$$

of degree at most $2m+2$. Its differences under $k\mapsto-k$ and $k\mapsto\pi-k$ also vanish at the $4(m+2)$ points, hence identically. Only even cosine harmonics remain. Thus $H_i$ is a polynomial in $\cos^2 k$ and equivalently in $p^2$ of degree at most $m+1$. The three polynomials agree at $m+2$ distinct squared velocity coordinates, so they are identical. The near-rest hypotheses of §3 now hold.

This count is a sufficient budget. It need not be minimal. The finite proof assumes knowledge of the range and exact rate data. [Scale §4](Scale.md) gives a noise bound in the more restricted nearest-neighbour model.

## 5 · Why two do not suffice even with every shared speed

Fix two values $\gamma_1,\gamma_2$ and choose one common generator

$$
t=0,\quad A=1-\eta\gamma_1\gamma_2\cos^2 k,\quad
Z=\eta(\gamma_1+\gamma_2)\cos k,\quad f=e^{ik}A .
$$

Its degree is three. Both carriers have $A+pZ=1+\eta p^2$. They pass every rest, band, reversal and mutual comparison, yet their rate need not be either of the two conclusions. A third carrier gives

$$
A+pZ=1+\eta p^2-\eta(\gamma_3-\gamma_1)(\gamma_3-\gamma_2)\cos^2 k.
$$

It disagrees near rest for any nonzero $\eta$. In particular choosing $\eta<0$ small makes the two original clocks run slower with motion throughout their common band. Asking for slowing alone does not repair the ambiguity.

An exact finite-range implementation uses independent rotations generated by the off-diagonal involutions $H_n$ from [Scale §6](Scale.md). For $C=\eta\gamma_1\gamma_2$, the off-diagonal part is $(1-C/2)H_1-(C/4)(H_3+H_{-1})$. Conjugating $(H_1+H_{-1})/2$ by the real Hadamard matrix gives $\cos k$ times the diagonal Pauli Z. Use the corresponding two conjugated rotations for the diagonal part. The derivative of the ordered product is the sum at zero control. No exponential of a general polynomial is needed.

## 6 · What the comparison buys

The rate of [the local stay clock](Stay.md) belongs to the nonconstant class. [The first-contact theorem](Contact.md) separately checks how that specific clock can be read when the apparatus detects both gap parities. The [implementation proof](Implementation.md) extends the limiting record law under uniform differentiability and an analytic generator. The exact finite records can differ. Neither theorem establishes that nature supplies the identical generator, the available carriers, or the agreement tests. The result is a consistency test for transportable clocks in the stated family. It is independent of a postulated continuum spacetime metric.

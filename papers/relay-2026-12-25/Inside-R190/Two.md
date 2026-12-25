# What two observers can calibrate without knowing their detectors

**Daniel John Murray · The Bounded Observer · R190 · Main inverse theorem**

[Guide](README.md) · [Four readings](Four.md) · [Worked reconstruction](Example.md) · [Lean](TwoViews.lean)

One observer can map a clock perfectly and still misidentify its energy floor. A second observer can resolve the ambiguity even with a different unknown detector. The requirement is precise. **Removing the direction seen by each observer must leave different spectra.** No angle between the two directions is supplied.

We work with a finite, lossless, coherently accessible clock and a calibrated additive load. These are experimental hypotheses. We derive no privileged dimension of space and make no inference from the sign of a fitted energy alone.

## 1. What a port measures

Write $X=E I-h$, with $h$ the internal energy operator and $E$ the reference against which the remaining energy is claimed. On the accessible space, the largest eigenvalue of $X$ is the energy available above the floor of $h$. It is unchanged if we shift $E$ and $h$ by the same scalar.

Each observer $j$ has a unit vector $w_j$ and reads

$$
 F_j(s)=w_j^\dagger(X-sI)^{-1}w_j,\qquad
 Y_j(s)=\frac{a_j F_j(s)+b_j}{c_j F_j(s)+d_j},\qquad a_j d_j-b_j c_j\ne0 .
$$

The four coefficients are unknown and may differ between observers. They stay fixed across all settings for that port. Limits are taken on the extended complex plane. A nonzero coupling magnitude can be absorbed into the coefficients. [A stationary cavity](Four.md) gives this law with fixed incident energy and a common additive detuning. Varying the incident energy instead can change the fixture.

Assume $X$ is Hermitian on $n$ states and both ports are **cyclic**. The vectors $w_j,Xw_j,\ldots,X^{n-1}w_j$ span the whole space. Equivalently the spectrum is simple and each port has nonzero weight on every eigenvalue. This can be stringent. We give a way to check it if the size is independently known.

## 2. The ambiguity left by an entire response

Use the monic characteristic polynomial $P(s)=\det(sI-X)$. Let $D_j(s)$ denote the monic characteristic polynomial of the compression of $X$ to $w_j^\perp$. Expanding the inverse in a basis starting with $w_j$ gives

$$
 F_j(s)=-D_j(s)/P(s).
$$

Cyclicity makes the fraction reduced. Its poles are simple with nonzero weights. The two coprime polynomials in the numerator and denominator of $Y_j$ therefore span precisely the same two-dimensional space as $P,D_j$. Taking the unique monic polynomial of degree $n-1$ in that span gives $D_j$. All monic degree $n$ candidates form a line

```math
 \mathcal L_j=\{P+\alpha D_j:\ \alpha\in\mathbb C\}.
```

This uses only polynomial arithmetic on the measured rational curve. The ambiguity is physical for real $\alpha$. Replacing $X$ by $X-\alpha w_j w_j^\dagger$ changes $P$ to $P+\alpha D_j$ by expansion of the first diagonal entry. The response becomes $F_j/(1-\alpha F_j)$. This change can be absorbed in the unknown fixture. A single port cannot eliminate it, even if recorded at **every** detuning. For this rank-one perturbation principle see [Liaw on the Aronszajn–Krein formula](https://arxiv.org/abs/1009.1353).

### The best lower bound from one port

In an adapted basis write $`X=\left(\begin{smallmatrix}a&b^\dagger\\b&D\end{smallmatrix}\right)`$ with compression matrix $D$. For $n>1$ its largest compression eigenvalue $`d_*`$ is strictly below $\lambda_{\max}(X)$ by cyclicity. Equality would make an extremizing vector in the complement an eigenvector of $X$ invisible to the port. Every larger bound $`B>d_*`$ is attainable as the top energy with a suitable first diagonal entry. Choose

$$
 a=B-b^\dagger(BI-D)^{-1}b .
$$

The Schur complement gives $BI-X\ge0$ with nontrivial kernel. Hence the exact range allowed by one unknown port is $`(d_*,\infty)`$ under the stated fixture freedom. With one level there is no compression and the ambiguity is unrestricted.

## 3. Two lines, one physical spectrum

**Theorem.** Suppose two cyclic measurements of the same clock give different compression polynomials $D_1\ne D_2$. Then $P$ is the unique intersection of the two lines. This recovers the whole energy spectrum relative to the reference and in particular its upper endpoint.

**Proof.** The actual $P$ lies on both lines. If a second candidate $P'$ does too, $P-P'=\alpha D_1=\beta D_2$. Comparing leading coefficients gives $\alpha=\beta$. Distinct monic polynomials force both to vanish. $\square$

The reconstructed spectrum gives the port probabilities as well. At a root $x$ of $P$ they are $D_j(x)/P'(x)$, the coefficients of $1/(x-s)$ in $F_j$. Conversely, given a common monic polynomial with distinct real roots, these positive weights summing to one construct the model by taking $X$ diagonal and the entries of each $w_j$ the square roots of the weights. The leading terms ensure their sums equal one. The measured numerator and denominator pairs are invertible linear combinations of the corresponding $P,D_j$, hence define the required fixtures. The construction assumes no independently fixed angle or phase between the ports. In that class these are **consistency checks**.

If the lines coincide, the method cannot choose a point. Taking identical directions gives an exact counterexample to any unconditional two-port assertion. Other supplied relations between ports could add information. If the lines fail to meet or give negative weights or nonreal energies, the model has failed. Nearly coincident lines can make the inverse unstable. [Example](Example.md) treats finite errors.

## 4. How many readings?

An upper bound $n$ on the number of participating states suffices. A rational response of numerator and denominator degrees at most $n$ is fixed by $2n+1$ distinct exact finite readings. Cross multiply two candidate answers. The difference polynomial has degree at most $2n$ and too many roots unless it vanishes. Solve the linear interpolation equations, cancel common factors and check that no measured point is lost. If the reduced degree is $n$ and the space has at most $n$ states, the spectral expansion forces exactly $n$ visible simple energies. This certifies cyclicity within that model.

The programme's [original return theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) gives a possible source of the integer. On a monoid of journeys with reversal and complex weights satisfying its full exchange positivity law, there is a finite matrix realization. Its dimension is the weight $W(1)$ of the identity. **If this realization contains the entire participating clock**, and the clock is represented there by a Hermitian matrix, its scalar response has rational degree at most $W(1)$ by the cofactor calculation. [The Lean file](TwoViews.lean) imports that law and proves the size and rational uniqueness implication as well as the final intersection step. It does not infer that the clock acts inside the realization from positivity alone. A normalized single-state signal is different from the full trace identity. Access to finitely many tests of positivity does not establish the law for every exchange.

Alternatively take two complete lists of settings giving two respective constant output values on one port. Each list of $n$ distinct finite roots yields a monic degree $n$ polynomial in its line. Their difference gives the direction $D_j$ after rescaling. Locating all those roots may take many measurements. The $2n+1$ result concerns predetermined settings and exact readings.

## 5. What remains invisible?

An extension $X\oplus X_{\rm dark}$ with ports $w_j\oplus0$ and controls preserving the original space leaves both response functions unchanged. A lower clock energy can live there. More generally if all preparation, dynamics and outcome maps restrict to the old model, induction over any adaptive record leaves every probability unchanged. The result measures the spectrum participating in the experiment. Applying it to a larger system requires a demonstrated coupling or a justified size bound.

Even in a fully visible clock, $X$ fixes $E-h$ only. The representation with $E=0,h=-X$ and the representation $E=\lambda_{\max}(X),h=E I-X\ge0$ agree on every measurement depending only on $X$. The experiment can resolve the internal allowance relative to its physical floor. It cannot choose between those two descriptions. This is where the R189 interpretation must change.

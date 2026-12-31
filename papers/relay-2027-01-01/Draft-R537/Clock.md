# Which time differences can a clock inside the experiment detect?

**Daniel John Murray · Bounded Observer R537 · Paper theorem**  
[Numerical and exact checks](phases.py) · [Transcript](phases.txt) · [Formal components](Clock.lean) · [Closed implementation](Whole.md)

Three instruments can agree at every specified tick, yet differ radically in their ability to detect a timing mistake. We derive the distinction by requiring that the comparison itself can take place under the allowed transformations. The most basic question is whether two paths to the same total energy can interfere.

## 1. The comparison without an outside label

A record has normalized components $\sqrt{\beta_j}|j\rangle$ in distinct energy spaces $j$, and the reference has components $\sqrt{\gamma_r}|r\rangle$. Use the occupied directions within any degeneracies. Write $Y_\theta$ and $R_\theta$ for their translates under phases $e^{-ij\theta}$ and $e^{-ir\theta}$. All spectra are finite. The labels may be ordinary integers, or residues for a cyclic action. For a circle use all offsets $\theta$ and for a cycle of order $L$ use the $L$ discrete offsets $2\pi n/L$.

A yes/no effect must accept every aligned pair $Y_\theta R_\theta$ with probability one. We allow any operation on these two inputs consistent with invariance under simultaneous translation. There is no third phase reference. For a shift $\phi$ of the reference, what is the **smallest possible false acceptance**?

Define

```math
 t_s=\sum_{j+r=s}\sqrt{\beta_j\gamma_r}|j,r\rangle,\qquad
 \delta_s=\|t_s\|^2,\qquad
 P=\sum_{s:\delta_s>0}\frac{|t_s\rangle\langle t_s|}{\delta_s}.
```

Sums are taken in the specified group. The answer is

$$
 w(\phi)=\sum_{s:\delta_s>0}
 \frac{\left|\sum_{j+r=s}\beta_j\gamma_r e^{-ir\phi}\right|^2}{\delta_s}.
$$

**Proof.** If a positive contraction accepts a unit vector with certainty, its complement annihilates the vector. Thus the effect equals the identity on the linear span of the aligned pairs. Fourier averaging isolates each $t_s$ and the aligned pairs are linear combinations of them. The smallest effect is their span projection $P$. It commutes with the simultaneous translations, so is allowed. Projecting the displaced pair gives the formula. If only one aligned input is specified but the effect must be invariant, the same proof applies. A comparison that may reject some perfectly good records has a different optimum.

The underlying comparison problem is related to [Barnett, Chefles and Jex](https://arxiv.org/abs/quant-ph/0202087). For the physical role of joint group averaging see [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030). Here the reference and test families are specified, and the question is what a relative displacement can reveal.

## 2. The exact obstruction and its first appearance

Let independent classical indices $J,R$ have distributions $\beta,\gamma$. The pass probability is the squared norm of the conditional mean of $e^{-iR\phi}$ given $J+R$. Equivalently

```math
 1-w(\phi)=\mathbb E\,\big|e^{-iR\phi}-\mathbb E[e^{-iR\phi}\mid J+R]\big|^2.
```

Thus detection is possible precisely when some total has two decompositions $j+r=j'+r'$ with positive weights and $e^{-i(r-r')\phi}\ne1$. This criterion does not appeal to a spatial ruler. It does assume the composition of phases and the permitted operations. Adding independent aligned records can only decrease $w$ because it adds independent noise to the sum revealing the reference index. The observable being detected is a coherent mismatch. In the conditional-mean calculation, less information about the reference energy allows more interference.

For a reference with two occupied levels separated by one unit and a mismatch $\phi=2\pi/3$, the record must contain two energies one unit apart. Let the single witness have energies $e_1,\ldots,e_d$ with strictly positive weights. For $k$ independent copies the first possible detection occurs at exactly

```math
 k_{\min}=\min\left\{\tfrac12\sum_i|u_i|:
 u\in\mathbb Z^d,\quad \sum_i u_i=0,\quad \sum_i u_i e_i=1\right\}.
```

The minimum of an empty set is infinity. Subtracting two occupation lists of length $k$ gives the lower bound. Taking positive and negative parts of any solution and padding with identical levels gives the converse. For integer energies a solution exists precisely when the greatest common divisor of the differences is one.

Use the R536 witness with weights $(7,1,1)/9$. The following energies give **the same three labelled pure states at all three sampled ages**, since their residues are $(0,1,2)$.

| Energies | First count that can reveal the wrong tick | Chance of rejection at that count |
|---|---:|---:|
| $0,1,2$ | 1 | $11/48$ |
| $0,4,11$ | 3 | $49/23976$ |
| $0,10,23$ | 7 | $84035/267961055256$ |
| $0,4,8$ | Never with the one-gap reference | 0 |

Here the clock weights are equal. For $0,10,23$, the adjacent sums at seven are $3\cdot23=69$ and $7\cdot10=70$, with unused slots filled by zeros. The full integer solutions of $10u+23v=1$ are $(u,v)=(7,-3)+t(23,-10)$. The absolute-count formula gives seven. The rejection probability there is about **three in ten million**. First possibility and practical power are very different. The three-copy experiment with the original energies gives a much larger gap.

## 3. A bound that survives arbitrarily many copies

For the equal two-level reference put $\gamma_0=\gamma_1=1/2$. Let $b_j$ denote the total record probabilities, extended by zero to all integers. Substituting $|a+e^{2\pi i/3}b|^2=(a+b)^2-3ab$ gives

```math
 w=\ 1-\frac32\sum_j\frac{b_j b_{j-1}}{b_j+b_{j-1}}
 =\frac14+\frac38\,D(b),\qquad
 D(b)=\sum_j\frac{(b_j-b_{j-1})^2}{b_j+b_{j-1}} .
```

Omit zero denominators. The same identities apply cyclically with the subscripts taken modulo the order in the three-tick problem.

For ordinary energies with mean $m$ and variance $V$, the finite sum of $(j-m-1/2)(b_j-b_{j-1})$ is $-1$. The sum of $(j-m-1/2)^2(b_j+b_{j-1})$ is $2V+1/2$. Cauchy–Schwarz gives

$$
 \boxed{\displaystyle w\ \ge\ \frac14+\frac{3}{4(4V+1)}.}
$$

The fair binomial distribution on $n$ trials attains equality. On its support extended through $n+1$ the ratio $(b_j-b_{j-1})/(b_j+b_{j-1})$ is $1-2j/(n+1)$, exactly proportional to the centered index. Hence $D=2/(n+1)$.

For the original energies and $k$ witnesses, $V=4k/9$. The single-copy law includes a component of weight $\lambda=2/9$ that is a fair coin on zero and one. Conditional on the number $M$ of such components selected in $k$ independent draws and the remaining draws, the total is a translated fair binomial. The function $(a-b)^2/(a+b)$ is convex on the nonnegative quadrant by weighted Cauchy–Schwarz. Mixture therefore gives

$$
 w\le\frac14+\frac34\mathbb E\frac1{M+1}
 =\frac14+\frac34\frac{1-(1-\lambda)^{k+1}}{\lambda(k+1)} .
$$

The expectation follows by integrating $(1-\lambda+\lambda x)^k$ on $[0,1]$. Both bounds converge to $1/4$ with corrections of order $1/k$. A single imperfect reference leaves a positive chance of accepting the wrong tick even with arbitrarily many independent witnesses. A direct explanation for the floor is the reference overlap $|\langle R_0,R_{2\pi/3}\rangle|^2=1/4$ with the true pair sharing the same records.

## 4. Where the simpler sampled description works

With three copies and only discrete symmetry the folded probabilities are $(43,19,19)/81$. The optimal wrong-tick pass probability is $125/372$, about 33.60%. For ordinary additive energies the unfurled weights are $(343,147,168,43,24,3,1)/729$. The best test now passes the wrong tick with probability $213448949/412234920$, about 51.78%. Multiplying all the record energies by four while leaving the reference unchanged gives 100%.

Folding the totals preserves the three nominal records. It also allows interference between energies that differ by three, which an ordinary energy-preserving comparator with no additional coherence cannot use. This explains the discrepancy. It is a loss of physical information on quotienting the dynamics. There is no inference that Euclidean coordinates are intrinsically wrong.

A useful bound on the soundness of the same device for an arbitrary submitted signal is given in [the source test](Joint.md). A separate question is whether the reference can come back untouched on every successful check. That requirement is [much stronger](Reuse.md). The checks in [Clock.lean](Clock.lean) cover the scalar identities, the moment estimate and the numerical difference. The representation of the physical comparator, first-detection formula and the upper bound are paper arguments.

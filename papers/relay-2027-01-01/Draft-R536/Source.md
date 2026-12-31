# Can one physical source really supply the independent records?

**Daniel John Murray · Bounded Observer R536 · Paper result and finite test**  
[Corroboration](Sharing.md) · [Arithmetic in Lean](Source.lean) · [Exact and numerical replay](origin.py) · [Results](origin.txt)

Independence was the most important gift in the previous calculation. Remove it. Give one device a single state from an unknown age, and require it to produce $k$ independent target records, each carrying that age. It may report failure but its probability of success must be the same at every age. The device has no access to the unknown age except through its physical input. What must the source contain?

This is a pure-state transformation problem. The Gram method has direct precedents in [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). Compare [Marvian and Spekkens](https://arxiv.org/abs/1105.1816) on symmetry and characteristic functions. We give the stationary argument here, including the uniform success criterion, a limit as the number of requested witnesses increases and a small example where all the pair tests miss the obstruction. No priority claim is made.

## 1. Stationary preparation theorem

Let $x_n=U^nx$ and $y_n=V^ny$ be unit pure states with $n\in\mathbb Z$. Write $\mu,\nu$ for the scalar spectral probability measures with moments $a_j=\langle x,U^j x\rangle$ and $b_j=\langle y,V^j y\rangle$ against $z^j$. A fixed physical operation is modelled by an isometry with orthogonal success and failure flags and arbitrary extra space. On success the target has to be exactly the pure product $y_n^{\otimes k}$ after discarding the rest. The device may be designed for the two entire families. It need not obey an extra geometry or Hamiltonian constraint.

**A uniform probability $0\le p\le1$ is possible precisely when some probability measure $\eta$ on the circle satisfies**

```math
             \mu\ \ge\ p\,\nu^{*k} * \eta .
```

Here convolution is multiplication of independent phases, and the inequality is domination on every measurable set. At $p=1$ it is equality. In a cyclic experiment of period $L$ the same criterion holds on the $`L`$th roots by averaging over that finite group. We can define a cyclic experiment directly by indexing the inputs and outputs modulo $L$.

**Necessity.** Suppose $p>0$. Since the successful reduced output is pure, the isometry sends each input to

```math
 \sqrt p\, y_n^{\otimes k}\otimes e_n\ \oplus\ d_n
```

with unit residual vectors $e_n$ and failure vectors of squared norm $1-p$. Put $C_{mn}=\langle e_m,e_n\rangle$. For every finite set of indices both $C$ and the matrix $`(a_{n-m}-p\,b_{n-m}^k C_{mn})`$ are positive semidefinite.

No stationarity of the hidden residual is assumed. Average $C_{m+s,n+s}$ over $-M\le s\le M$. The inequalities survive translation and averaging. Entries lie in the closed unit disk, so a diagonal subsequence converges on every pair. Shifting both indices by one changes the averages by at most $2/(2M+1)$, hence the limit depends only on $n-m$. Positive definiteness is closed on each finite set. A positive definite sequence is the moment sequence of a positive measure. To see this directly, form its Gram vectors labelled by the integers, quotient null vectors and complete. Translation is a surjective isometry and its scalar spectral measure at index zero gives the desired moments. Thus the averaged residual gives a probability measure $\eta$ and the failure gives a positive measure. Multiplication of moments corresponds to convolution. Uniqueness of measures from their Fourier coefficients proves the inequality.

**Sufficiency.** Represent $\eta$ by vectors $z^n$ in $L^2(\eta)$ and do the same for $`\mu-p\nu^{*k}*\eta`$ as the failure branch, with its actual mass. The displayed output vectors have exactly the input Gram matrix. Consequently their assignment extends to an isometry on the closed input span. Additional space can handle a complement. The isometry even intertwines the step with the product step on success and the residual step on failure. The case $p=0$ is immediate. Compactness under weak convergence of probability measures shows the maximum $p_k$ is attained.

The ideal map does not specify locality, available energy, a reset mechanism or a circuit. In particular it cannot be used to make new information from one original. If the target is the input family itself, a nonorthogonal pair of distinct rays with overlap magnitude $r\in(0,1)$ would require $r\le r^k$ for deterministic success. This already fails for two. Extra targets can only be supplied deterministically if they are suitably less informative than the source or the available labels are already perfectly distinct.

## 2. The part that buys arbitrarily many witnesses

Suppose $|b_j|<1$ at every nonzero lag, using nonzero residues for a finite cyclic experiment. With $m$ normalized Haar measure, let

```math
 h=\max\{t\in[0,1]:\mu\ge t m\}.
```

This is the essential infimum of the density of the absolutely continuous part of $\mu$ and, on a cycle, the number of phases times the smallest phase mass. Then

$$
                    \lim_{k\to\infty}p_k=h.
$$

Indeed, choose $\eta=m$ to achieve $h$ for any $k$. The maxima are nonincreasing by discarding a target. For maximizing $\eta_k$, every nonconstant moment of $`\nu^{*k}*\eta_k`$ vanishes in the limit since it is bounded by $|b_j|^k$. Uniform approximation by trigonometric polynomials gives weak convergence to $m$. Test the measure inequality on continuous nonnegative functions and take the limit. This yields $\mu\ge (\lim p_k)m$, finishing the proof.

There is an operational meaning to $h$. It is exactly the best constant success probability for producing an orthogonal age label, by the same theorem with target spectrum $m$. The successful component of the construction then lets a reader distinguish the age perfectly. Demanding unlimited exact independent reports at a fixed positive rate requires a source with some capacity for perfect heralded identification. This conclusion can fail if the target repeats at a proper subperiod or the input is replenished separately for each witness.

## 3. Two sources invisible to pair tests

Take a three-age cycle and phase masses

$$
 q(s)=\left((1+2s)/3,(1-s)/3,(1-s)/3\right),\qquad -1/2\le s\le1.
$$

A realization uses a diagonal step with the three cube roots of unity and an initial vector of square roots of the masses. Both nonconstant moments equal $s$, and $`q(s)*q(t)=q(st)`$. The two source spectra are $q(-1/4)$ and $q(+1/4)$. Each pair of ages has the same root fidelity $1/4$ for both sources. A three-way product of overlaps around the cycle has opposite signs. This sign survives arbitrary phases chosen separately for the vectors.

Request $k$ independent copies from target $q(2/3)$ and put $t=(2/3)^k$. For source $q(s)$ the attainable probability satisfies

$$
 p_k=\min\left(1,\frac{1+2s}{1-t},\frac{1-s}{1-t}\right).
$$

To prove it, note $`q(t)*\eta=(1-t)m+t\eta`$, so every component is at least $(1-t)/3$. Conversely if this minimum demand times $p$ fits under all three source weights, subtract the uniform demand. The remaining masses sum to $1-p(1-t)\ge pt$. Choose $pt\eta$ from those masses to complete the construction.

| Required records | Negative source | Positive source |
|---|---:|---:|
| 1 | 1 | 1 |
| 2 | 9/10 | 1 |
| 3 | 27/38 | 1 |
| 4 | 81/130 | 243/260 |
| Arbitrarily many, limiting probability | 1/2 | 3/4 |

For two outputs from the negative source, every pair allows deterministic conversion since $1/4\le4/9$. Yet the whole family requires at least 10% rejection. The first spectral mass is only $1/6$, while any successful normalized distribution needs at least $5/27$ there. Choosing residual masses $(0,1/2,1/2)$ and failure masses $(0,1/20,1/20)$ attains the bound. For three outputs the same residual and failure masses $(0,11/76,11/76)$ attain $27/38$. The positive source supports three deterministically with residual $q(27/32)$.

This is a finite, falsifiable check of the **device assumptions**. Prepare the three phases with a hidden uniform setting. Verify the conditional joint state against the product target, the single-source restriction and the probability of acceptance at each age. A second copy of the input, an age label reaching the device, approximate targets or unequal acceptance can change the bound. Agreement on marginal states alone does not establish the product. These exact bounds would need a noise allowance for laboratory use.

[Source.lean](Source.lean) checks five arithmetic implications for the two- and three-output cases, conditional on the displayed budgets. [The script](origin.py) compares exact residual witnesses with linear optimization for 232 parameter choices and checks another 56 finite cyclic pairs. Neither exercise establishes an experimental result. The isometry and limiting arguments are paper proofs.

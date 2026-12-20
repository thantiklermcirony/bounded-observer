# When does a larger region need a longer memory?

**Continuation of [Moving boundaries](FRONTS.md) · 20 December 2026**

[Illustrated paper](What-a-Record-Must-Keep.pdf) · [Quantum memory test](MEMORY.md) · [Formal steps](Resolution.lean) · [Calculations](resolution.py) · [Numbers](resolution.txt)

Two people agree on every particle in a line. One records each site and each tick. The other groups adjacent sites and samples less often. Can the second observer use the same rule on bigger boxes?

Even the simplest moving population in [the finite gas](Streams.md) gives a negative answer. An exact rule survives if the observer keeps enough history. The history requirement is a count of complete consecutive reports. A different record can replace that history. The question of which record to keep leads to a [single-copy quantum experiment](MEMORY.md).

## 1. One preparation, two resolutions

Choose the stream with label $c=(1/2,0,0)$ and ignore the two unused spatial coordinates. Its fine mean population obeys

$$
w_{t+1}(x)=\frac{w_t(x)+w_t(x+1)}2 .
$$

A packet stays or moves one place left with equal probability. A finite tape of independent fair bits implements this for any fixed finite horizon by a reversible permutation. These are ensemble means. The observer in sections 1 to 4 sees exact means, with no sampling noise. The update is a model assumption.

Group $q$ consecutive sites and take one report every $q$ ticks,

$$
Y_n(j)=\frac1q\sum_{r=0}^{q-1}w_{qn}(qj+r).
$$

Use a ring of length divisible by $q$ or a full line. Only order, neighbour relations, the grouping origin and the direction of time enter. The choice of one clock tick per hop is explicit. There is no spatial distance formula.

### The smallest obstruction

Take $q=2$ and four sites. Both $(1,0,0,1)$ and $(0,1,1,0)$ give the same full report $(1/2,1/2)$. After two fine updates the reports are $(1/4,3/4)$ and $(3/4,1/4)$. No predictor of the next report can work from the current one alone, even if allowed to inspect every group.

Write $u_j=w_{2n}(2j)$ and $v_j=w_{2n}(2j+1)$. The outgoing current that accounts for this difference is

$$
J_n(j)=\frac{3u_j+v_j}{8},\qquad
Y_{n+1}(j)-Y_n(j)=J_n(j+1)-J_n(j).
$$

The report is the average of $u,v$. The current also needs their split. With $E$ the shift by one **coarse** site, the observer can discard the split and use the last two reports instead,

$$
Y_{n+2}=\frac{1+E}{2}Y_{n+1}-\frac{(1-E)^2}{16}Y_n.
$$

[Lean](Resolution.lean) verifies the balance, the pair, the impossibility for one report and this recovery formula.

## 2. The exact number of reports

**Theorem.** For every integer $q\ge2$, $q$ consecutive full reports suffice for a universal next-report predictor. No predictor using only $q-1$ such reports works for all preparations, even on a ring of only two groups with every fine population between zero and one. Here universal means it must work for every allowed input, including at the first forecast. This is not a lower bound on bits or on the internal state dimension of arbitrary recorders.

**Upper bound.** Keep the $q$ within-group phases as a column. Their fine cyclic shift $S$ moves the last entry to the next block's first reading in the sense $`(Sv)_r=v_{r+1}`$ for $`r<q-1`$, $`(Sv)_{q-1}=Ev_0`$. Thus $S^q=EI$. A coarse tick acts on the column by $B=((I+S)/2)^q$. The entries of this matrix are polynomials in one common shift, so they commute. Its characteristic polynomial is monic of degree $q$. The Cayley–Hamilton identity applied to any fixed row, including the mean, gives the required recurrence. The checker builds its coefficients by the trace identities

$$
\mathrm{tr}(B^a)=q2^{-qa}\sum_{j=0}^{a}{qa\choose qj}E^j.
$$

The trace follows because only powers divisible by $q$ return a phase to itself. This prediction uses a finite spatial window. The negative coefficient in the two-report case cautions against applying it to inconsistent or noisy histories.

**Lower bound.** Use $2q$ fine sites and a difference of the form $(v,-v)$. On the first half the shift has $S^q=-I$. For each root $z$ of $z^q=-1$, the vector $(1,z,\ldots,z^{q-1})$ has shift eigenvalue $z$, block mean $2/(q(1-z))\ne0$ and report-time eigenvalue

$$
\lambda_z=((1+z)/2)^q.
$$

These $q$ eigenvalues are distinct. Equality of magnitudes on the unit circle requires equal or conjugate roots. Except for the possible single root $-1$, $\lambda_z^2=-|(1+z)/2|^{2q}$, so the conjugates have opposite nonzero imaginary values. The matrix of the first $q$ scalar reports on the first block is an invertible Vandermonde matrix times nonzero column weights in this eigenbasis.

The first $q-1$ real rows therefore leave one real null direction. Normalize it to maximum absolute value one. The two worlds with densities $(1\pm(v,-v))/2$ give identical reports for $q-1$ times and differ at the next. The rows are rational, so the witnesses can be rational. Scaling both perturbations by a common factor strictly between zero and one gives strictly positive examples. Nonlinear prediction cannot distinguish identical inputs.

This is a specific instance of spatiotemporal sampling. See [Aldroubi, Davis and Krishtal](https://arxiv.org/abs/1312.3203) for the broader reconstruction problem. Here the output to be predicted is a later coarse report. Fine states that never affect a report need not be reconstructed.

## 3. When an exact requirement becomes hard to see

On the ring of two groups, the null direction above gives the **largest possible next gap** for identical previous reports and fine densities in $[0,1]$. For any admissible difference, split it into a part periodic over $q$ sites and an antiperiodic part. The periodic part has zero mean by the initial agreement and contributes nothing thereafter. On the first half the antiperiodic part is half the difference of the two halves. Its entries are bounded by one. This leaves exactly the normalized null-line optimization just solved.

| Sites per report | Reports agreeing before separation | Largest next difference of one block mean |
|---:|---:|---:|
| 2 | 1 | $1/2$ |
| 3 | 2 | $3/32$ |
| 4 | 3 | $3/896$ |
| 6 | 5 | $7215/13019119616$ |
| 8 | 7 | about $8.60\times10^{-13}$ |
| 10 | 9 | about $9.44\times10^{-21}$ |

**Why the gap becomes small.** Choose a root $`z_*`$ of minimum $|\lambda|$ and put $`p(t)=\prod_{z\ne z_*}(t-\lambda_z)`$. At the first differing report, replace $B^{q-1}$ by $p(B)$. Earlier reports vanish and $p$ is monic. Only the selected spectral projection survives. Its contribution before multiplication by $`p(\lambda_*)`$ is bounded by one by Cauchy–Schwarz, since the signed shift is unitary, the input norm is at most $\sqrt q$, and the mean row has norm $1/\sqrt q$. The next gap is therefore at most

```math
2^{q-1}\prod_{z\ne z_*}|\lambda_z|
\ \le\ 2^{q-1}\left(\frac{q}{2^{q-1}}\right)^q .
```

The last inequality follows by evaluating $`(t^q-z_*^q)/(t-z_*)`$ as a polynomial at $t=-1$. The sum contains $q$ unit-modulus terms. This norm estimate describes finite report vectors. It introduces no physical spatial metric. The table assumes exact agreement at all previous samples. It does not bound uncertainty from noisy previous reports or other ring sizes.

## 4. Can a better local average restore the old law?

**No, even for a nonlinear meter using an arbitrary fixed finite window, if it always returns a value within the range of the local stream densities.** Suppose the coarse output $C_n(j)$ is constrained between the least and greatest fine values within radius $R$ in time and space of $(R+qn,R+qj)$. Suppose it obeys the same two-neighbour rule on the coarse grid. Only this one stream is required.

On the finite domain of dependence choose $w_0(x)=z^x$ with $z>1$. Then $w_t(x)=a^t z^x$ with $a=(1+z)/2$. Initially $C_0(j)\ge z^{qj}$. Positive propagation through the coarse recurrence implies $C_n(0)\ge b^n$ with $b=(1+z^q)/2$. But the latest window gives $C_n(0)\le (az)^{2R}a^{qn}$. Strict convexity gives $b>a^q$. Take $n$ large enough and these inequalities contradict each other. For each test it suffices to use $2qn+4R+1$ sites on a ring to avoid wrapping within the tested cone. Divide all initial values by the largest to stay in $[0,1]$. Both inequalities acquire the same common factor, regardless of the meter's linearity.

For $q=2,z=2,R=1$ the contradiction already holds at coarse tick 21 on 89 sites. [Formal calculation](Resolution.lean) · [Numerical replay](resolution.txt). The term “range” matters. A meter could store extra components, a flux, or a time history and change its effective update. The two-report rule does exactly that.

## 5. Implications for the gravity question

The earlier [uniform law](FRONTS.md) permits immediate and delayed responses on a moving front. A [grouping condition](Grouping.md) can remove this ambiguity on aligned isolated steps. A [conservative rule for the whole symmetric table](Coarse.md) reaches inhomogeneous fields under a stronger assumption. It averages different entries differently and can leave the physical matter cone. [A matched pattern](Match.md) with exactly the same mean in every gas lane as the uniform reference even admits an additional conserved reading invisible to uniform and planar tests. The different domains in these statements are essential.

The example in section 4 explains the risk in treating all changes of resolution as physically free. A single-stream stress has a fixed direction and local amplitudes proportional to $w$. A common range-preserving grouping of that ray, combined with the original coarse conservation equation, would give the forbidden two-neighbour update. The observer must relinquish at least one of those requirements. Additional records give an explicit alternative. The [quantum test](MEMORY.md) asks how much information this can cost when even the requested measurement is unknown at storage time.

**Reproduction.** [resolution.py](resolution.py) uses standard Python and exact arithmetic for all assertions. It reconstructs the largest-gap witnesses for $q=2$ to 20, evolves both raw states separately and checks the general predictor on translated impulses for factors 2 through 9 and four ring sizes. Printed decimals are rounded. The general proofs above are written arguments. [The audit](Proof-audit.txt) covers the named formal steps and the measurement inequalities. Independent experimental evidence is open.

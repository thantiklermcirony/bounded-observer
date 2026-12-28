# Can a clock inside the world identify the background?

**R360 · Conditional answer for a finite model · Internal control experiment**

[Energy versus degree](Matter.md) · [Scalar steps](Clock.lean) · [Log](Clock-log.txt) · [Test](clock.py) · [Output](clock.txt)

Consider a closed triangulated surface. A vertex has $d_i$ neighbours and belongs to $d_i$ triangles. Assigning the same weight to each place or distributing a weight equally over the three corners of each triangle gives different local baselines. On a sphere with $n$ vertices, $\sum_i d_i=6n-12$ by Euler's formula. A single global energy comparison between such surfaces at fixed $n$ loses the difference. The choice can still reverse a fitted slope of local energy against degree.

Write $e_i$ for the signed energy from all the specified fields before subtraction. After subtracting a common constant, which drops out below, the competing assignments have

$$E=e-sd.$$

For subtraction by place $s=0$. For subtraction proportional to the number of corners with a specified flat reference $E_6$, $s=E_6/6$. $E_6$ can have either sign. A least-squares slope against degree shifts by exactly $-s$ on any nonregular graph. The [matter results](Matter.md) constrain the raw slope. They cannot select $s$.

## 1. A clock that cannot tell

For a prescribed classical tick profile $f_i(t)$ and fixed geometry, the two Hamiltonians differ by $-s\sum_i f_i(t)d_i$ times the identity. This commutes with the entire history, even for noncommuting field terms at different times. It changes only the global phase. Any record produced during the same classical history has identical probabilities. This remains true for a classical adaptive sequence by conditioning on each past transcript. It requires that the shift be scalar in each branch, with no dynamical adjustment of the profiles or geometry.

The distinction matters. Treating a clock as a dynamical comparison of histories adds physical assumptions. We next ask what a specific rule for weighting those histories would allow an inhabitant to infer.

## 2. A test using only marked positions

Assume a repeated ensemble of marked copies of one unmarked web, with identifiable sites or symmetry classes. The model assigns to position $i$ of a probe of energy $q$ conditional probability

```math
p_i(q,h)\ \propto\ b_i(h)\exp[-\tfrac12(v_h+q\,\mathbf e_i)^T K(v_h+q\,\mathbf e_i)].
```

Here $\mathbf e_i$ is a coordinate vector, $v_h$ is the common energy profile including any control, $b_i(h)>0$ is an unknown multiplicity or bias independent of $q$, and $K$ is a fixed symmetric positive semidefinite matrix with $K\mathbf1=0$. Independent equal Gaussian relative clock fluctuations give $K=\beta(I-\mathbf1\mathbf1^T/n)$ in one convention for the weight, with any overall factor absorbed into $\beta$. Indeed averaging $\exp(i t^T E)$ over a centered Gaussian with covariance $K$ gives $\exp(-E^T K E/2)$. Using that weight for marked configurations is a separate model assumption. The locations must be sampled through that rule. A person choosing locations by hand does not generate those frequencies.

We allow arbitrary $K$ of the specified form, including unequal diagonal entries. Site multiplicities and the normalization for each run need not be known. For a fixed pair $i,j$ set $\ell(q,h)=\log[p_i(q,h)/p_j(q,h)]$, $a=\mathbf e_i-\mathbf e_j$. Expansion gives

```math
\ell(q,h)=\log(b_i/b_j)-q\,a^TKv_h-\tfrac12 q^2(K_{ii}-K_{jj}).
```

Use three equally spaced nonnegative probe energies $0,Q,2Q$ to extract

$$
D(h)=\frac{3\ell(0,h)-4\ell(Q,h)+\ell(2Q,h)}{2Q}=a^TKv_h.
$$

An empty mark at zero must leave the same positional bias. Three positive energies can instead be used with the corresponding quadratic interpolation. If $K_{ii}=K_{jj}$, two energies suffice. The third is a check for curvature. Even when the diagonal entries differ, a fourth energy tests the quadratic assumption.

## 3. Calibrating the subtraction itself

Suppose the raw profile $e$ is independently specified and one can add a known static profile $M\mathbf1-e+hd$, without changing $K$ or the graph. Choose $M$ large enough that every applied load is nonnegative. The overall pedestal drops out. This is a strong operational requirement. It assumes we can apply local shifts with the same coupling to clocks as the original energy.

Then $v_h=M\mathbf1+(h-s)d$, giving

$$
D(h)=(h-s)w,\quad w=a^TKd,\qquad
\boxed{s=\frac{-H D(0)}{D(H)-D(0)}} .
$$

Use two distinct controls $0,H$. The quotient needs $w\ne0$. The reference response $D(H)-D(0)$ checks this condition without prior knowledge of the clock covariance. Alternatively, vary $h$ until $D(h)$ vanishes. The dependence on $h$ should be linear. This supplies another falsification test. The reference need not be an external laboratory clock.

**Exact boundary.** If $Kd\ne0$, some pair works because $Kd$ is orthogonal to the constant vector. If $Kd=0$, the entire weight is invariant under $s\mapsto s+\delta$ for every probe and every control independent of $s$. No mark experiment of this form distinguishes the assignments, even on an irregular surface. For equal fluctuating relative clocks any two unequal degrees work at positive $\beta$. In a finite trial, if the estimated error intervals leave the denominator compatible with zero, the procedure has failed to resolve the subtraction. No samples from nature were used here.

There are two further limitations. A hidden energy profile can replace $(e,s)$ by $(e+zd,s+z)$ with no change in any physical energy. No data from this model alone can separate them. Also a position bias depending on probe energy can mimic the entire slope. The [calculation](clock.py) retains both failures. This is a criterion for measuring a coefficient in a specified model. It does not derive its value.

## 4. A coherent alternative and its price

Suppose one has independent coherent control of two web assignments $X,Y$ on identified sites and two relative clock profiles $f,g$ with equal total duration, expressed as integrated ticks divided by $\hbar$. Suppose the common field evolution can be undone with the same calibrated reference, so only the subtraction and arbitrary web-only and clock-only phases remain. The difference between the two candidate phase tables, modulo those local phases, is

$$
\Phi=s(d_X-d_Y)^T(f-g) \pmod {2\pi}.
$$

This follows by subtracting the two clock branches for each geometry and then the two differences. A nonzero mixed phase cannot be written as a sum of separate phases. The same construction with just one web requires an independently calibrated clock reference. If the clock profiles are pure gauge with no coherent branches available, this experiment is unavailable.

On balanced independent control superpositions the remaining amplitude matrix is equivalent up to local phases to $`\tfrac12\left(\begin{smallmatrix}1&1\\1&e^{i\Phi}\end{smallmatrix}\right)`$. Its largest singular value is $\cos(|\phi|/4)$ for the representative $\phi\in[-\pi,\pi]$. By the [product-overlap bound](Early.md) preparing that pure state requires at least $|\phi|/4$ interaction across the web and clock split. A $Z\otimes Z$ rotation with that action plus local phases realizes the entire gate. Reading the labels alone gives a uniform table at every phase. Interference or other local measurement bases are essential. The action here charges the ideal residual gate. Implementing and undoing the background field can cost more.

These two experiments make different assumptions. Reweighting configurations, coherently comparing branches and recording an ordinary prescribed clock history are three distinct ways a clock might enter a theory. None is forced by the existence of an internal record alone.

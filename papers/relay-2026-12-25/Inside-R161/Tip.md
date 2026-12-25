# A state hidden at the last corner

**R161 · Matching lower bounds for two different readings**

[Main result](README.md) · [Derivative result](Short.md) · [Try the last pulse](index.html) · [Arithmetic](tip.py) · [Results](tip.txt)

The number of preparations needed depends on what the observer keeps. At high momentum an entire coupling can disappear from the leading return signal. At bounded momentum it can still appear in a derivative.

## Add one more state

Use an orthonormal basis of subsets of $`\{0,\ldots,d\}`$. Write $F$ for the full subset and take the empty subset as seed. Let $\Gamma_i$ toggle membership of $i$ with a factor $(-1)^k$, where $k$ counts present indices below $i$. Each is a real symmetric involution. Distinct toggles anticommute since the lower toggle changes exactly one sign in the two possible orders.

Take the reference $H_0(p)=\Gamma_0+\sum_i p_i\Gamma_i$, so $H_0(p)^2=(1+\sum_i p_i^2)I$. Attach one extra state $x$ on which the reference acts as zero. It is initially unreachable. Compare with

$$
H_\eta(p)=H_0(p)+\eta(|F\rangle\langle x|+|x\rangle\langle F|),\qquad \eta>0 .
$$

The new system is cyclic. Spatial toggles applied to the seed generate all subsets omitting zero. Applying the constant generator to each of those gives all remaining subsets. Applying it once more to $F$ and subtracting the known subset component yields $x$. Every nonzero direction now has **three** slopes on the reachable space, namely the two opposite slopes and zero. The law fails.

## Why arbitrary preparations of depth at most d miss it

On a vector through subset size $d-1$, a reference evolution at any fixed setting stays in the span of that vector and its image under $H_0(p)$, hence through size $d$. The coupling to $x$ annihilates this whole orbit. By uniqueness the new evolution is identical. Starting at the empty subset, up to $d$ arbitrary such preparation intervals therefore agree, including any choices based on independent earlier runs.

After these pulses the state may reach size $d$ but has no component on $x$. For every direction the slope projections are the same on the subset space. Within either sign projection the compression of $\Gamma_0$ vanishes by anticommutation and the attached coupling also has zero compression. The third slope has weight zero. Therefore every leading early and late return in the [main test](README.md) agrees, at all directions. Even a direction chosen after the preparation cannot separate them by these limits. This is a lower bound for this preparation and readout class. At finite radius, a subleading correction can distinguish the systems.

## A formula for the fourth pulse

Take $d=3$ and $\eta=1$. Use rest for time $\pi/2$ and the first and second axes for time $\pi/(2\sqrt2)$ each. Up to an overall phase the resulting vector is

```math
v=(|\{0\}\rangle-|\{1\}\rangle+|\{2\}\rangle-|\{0,1,2\}\rangle)/2 .
```

Run the third axis for an additional time $s$. Put $u=H_0(e_3)|F\rangle/\sqrt2$. On $u,F,x$ the matrix is a three-site chain with successive couplings $\sqrt2,1$. The orthogonal complement is invariant. Since $|\langle u,v\rangle|=1/(2\sqrt2)$ and there is no initial component on $F,x$, the extra state's probability is

```math
p=\frac{(1-\cos(\sqrt3\,s))^2}{36}.
```

Indeed the chain matrix $H$ satisfies $H^3=3H$, so its exponential has quadratic coefficient $(\cos(\sqrt3s)-1)/3$. Assign $x$ odd parity. All terms in the generator change parity and are real. Starting from a real odd vector the odd amplitudes remain real and the even ones imaginary. Thus the expectation of $\Gamma_3$ is zero. The two sign weights are each $(1-p)/2$.

On the third axis the leading fixed-delay probability is

$$
S_r=\big[p+(1-p)\cos(rT)\big]^2
=b+c_1\cos(rT)+c_2\cos(2rT),
$$

$$
b=p^2+(1-p)^2/2,\quad c_1=2p(1-p),\quad c_2=(1-p)^2/2.
$$

At a generic $T$ the deficit from the equality in the main test is

$$
\frac{(1-b)^2}{2}-(K-b^2)=c_1c_2=p(1-p)^3 .
$$

At $s=0$ the deficit is zero. At $s=\pi/\sqrt3$ we get $p=1/9$ and a deficit of $512/6561$. The reference has zero deficit at both settings. For very short fourth pulses $p$ grows as $s^4/16$. A positive weight need not be easy to detect.

**The shorter test.** At the three-pulse state $v$, the coefficient $[4]$ of the squared residual in [Short.md](Short.md) already detects the attachment without the fourth pulse. Its minimum on the third axis is $9/2$, against zero in the reference. A separate model shifting the energy of $F$ by one has minimum $15/4$. [Exact coefficient table](short.txt). These numbers have different units and meaning from the fixed-delay deficit.

The scripts use constructed examples. No measurements of a physical particle or human subject enter this test.

## A test with a finite number of bits

There is a much easier comparison **if the alternatives are exactly the two specified models**. Use the three-pulse preparation $v$ above. Interrogate at $e_3$ for $`t_*=5\pi/\sqrt2`$ in model time units and project back onto $v$. No fourth preparation is used. The leading large-setting limit is no longer the data.

For the reference the probability is exactly one. For the attachment the amplitude is

```math
\frac78\cos(\sqrt2\,t_*)+\frac18\frac{1+2\cos(\sqrt3\,t_*)}{3}.
```

The second term is the contribution of $u$ in the three-state chain. The rest of $v$ has no component on the chain, retains odd parity initially and evolves as in the reference. Since $6<5\sqrt{3/2}<6+1/8$, the final probability is in $[0.5625,0.573)$. [Rational bounds](finite.py) use $1-x^2/2\le\cos x\le1$ on the small remaining angle and bound $\pi$ by the Machin arctangent identity.

Fix the experiment and decision in advance. Suppose the total absolute error in each probability from preparation, controls, duration and detection is at most 0.02 and runs are independent. This is an engineering allowance to justify before use. The two hypotheses imply success probabilities of at least 0.98 or below 0.593, respectively.

| Decision from 20 runs | Worst error under the opposite model |
|---|---|
| Four or more failures, choose attachment | Below 0.00061 if the reference is true |
| Three or fewer failures, choose reference | Below 0.01368 if the attachment is true |

The [calculation](finite.txt) uses binomial upper tails at the allowed endpoints. The same inequalities hold for independent unequal probabilities within their respective bounds by monotonicity. At each run the absent or present coupling has strength zero or one as stated. Intermediate strengths, extra disturbances, a miscalibrated seed and other Hamiltonians can invalidate the decision. Twenty trials separate **these two alternatives** with those conditional error bounds. They cannot certify the general limiting theorem, and no laboratory runs are reported.

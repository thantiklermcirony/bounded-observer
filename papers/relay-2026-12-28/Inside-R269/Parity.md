# A moving clock read from positions alone

**R267 · Main result on paper · Daniel John Murray**

*Dependency from the R268 edition. Source references outside this selection are named in plain text. See the [verification guide](Checks.md).*

[Guide](README.md) · [Local counts](Counts.md) · [Contact proof used below](Contact.md) · Numerical run (R268, parity.py) · Results (R268, parity.txt)

## 1 · What has disappeared from the premises?

R266 built an internal clock and asked when different carriers would agree about its rate. This question is different. We start with two independent homogeneous quantum walks, each with two directions, one link of range, a possible stay and **no clock label**. The observer gets positions and ticks. The carriers need not use the same coin, the same perturbation or even a common control parameter. There is no test requiring their rates to agree.

A walk that always shifts by one alternates between the two classes of sites. A pause can break this alternation. At first contact the observer can use the parity of the endpoint relative to the starting site and the number of ticks. Quantum interference makes this a measure of elapsed phase in the limit below. This is a statistical clock. A single parity bit cannot report an unbounded duration.

## 2 · Preparation and local calibration

At each separation parameter $L$, perform the three independent short measurements of [Counts §1](Counts.md) on each species. Use the canonical coordinates of that result. Suppress the species and $L$ indices momentarily. Define

$$
q=1-p,\qquad c^2=f/q^2,\quad s^2=1-c^2,\qquad
d^2=\frac{o}{4q}-\frac{p c^2}{2},
\qquad h_L=\frac{2L\sqrt{d^2}}{s}.
$$

Use the nonnegative roots. In these coordinates $`d=\sqrt p\,s\cos\chi`$ can be chosen nonnegative by a stay sign, invisible to every allowed count. $h_L$ is dimensionless. It is calibrated before inspecting the long journey.

For species $i=1,2$ assume

$$
p_{i,L}\to0,\qquad c_{i,L}\to c_i\in(0,1),\qquad
h_{i,L}\to h_i<\infty .
$$

The case $h_i=0$ gives no useful clock on that carrier. We will show how a nonzero value operates. Neither $L\sqrt p$ nor $L(c_{i,L}-c_i)$ has to be bounded. For example there can be a stay probability of order $1/L$ with a much smaller coherent return. Nothing in the original return law guarantees this family of preparations.

## 3 · What to count on the long journey

Launch from $x_1(0)=-L,\ x_2(0)=+L$ with independent uniform directions. Remove and record the first pair with gap $`g=x_2-x_1\in\{0,1\}`$. Keep both final positions and the tick but neither direction. Record the two signs

$$
b_i=(-1)^{t+x_i(t)-x_i(0)} .
$$

Thus $b_1 b_2=(-1)^g$ identically. This requires either an absolute site origin and tick parity or the equivalent two-colour marking relative to launch. Losing that one-bit reference generally loses the individual readings. At a gap-only detector one can still count agreements. If one carrier strictly shifts, its sign is known and the gap gives the other.

Use the limiting uniform-direction free velocity distributions from [Meet §5](Meet.md),

```math
\mu_c(du)=\frac{\sqrt{1-c^2}}{\pi(1-u^2)\sqrt{c^2-u^2}}\,du,\qquad -c<u<c .
```

For $u>v$ put $\tau=2/(u-v)$, $X=(u+v)/(u-v)$ and define $P$ on the scaled coordinates $(t/L,x_2/L)$ by pushing forward

```math
K(u,v)\,\mu_{c_1}(du)\mu_{c_2}(dv),\qquad
K(u,v)=\frac{2(u-v)}{(1+u)(1-v)} .
```

**Position-clock theorem.** The unnormalized joint measure for a specified sign pair tends weakly to

$$
\frac{1+b_1\cos(h_1\tau\sqrt{1-u^2})}{2}
\ \frac{1+b_2\cos(h_2\tau\sqrt{1-v^2})}{2}\ P .
$$

The same-site detector alone gives the same limiting measures for the equal-sign pairs and zero for unequal signs. This latter experiment tests only gap zero, allowing crossings and later arrivals. The statement includes total hits on the line and every fixed scaled deadline. On finite cycles take enough room to avoid wrapping for the deadline. Probability statements at a single velocity pair mean disintegration of the limiting law, or shrinking regular bins **after** the separation limit. The two signs can be correlated when different velocities are pooled.

A common response factor has emerged after two independent local calibrations. No equality between full pulse generators has been assumed or inferred.

## 4 · Why the nuisance terms cancel

### A bookkeeping device

For one actual walk $V$ write $J|x\rangle=(-1)^x|x\rangle$. Its mathematical companion $-JVJ$ leaves the shifts unchanged and reverses only the stay. Choose independently which of the two symbols to use on each carrier, writing $\epsilon_i=+1$ for the actual symbol and $-1$ for the companion. Let $Y_\epsilon$ denote the array of first-hit amplitudes for fixed initial directions, retaining the internal components in the calculation.

Since all the survival and readout projections commute with $J$, changing one sign multiplies each entry by the observed $b_i$. Consequently

$$
Y^{(b_1,b_2)}=\frac14\sum_{\epsilon_1,\epsilon_2=\pm1}
\epsilon_1^{(1-b_1)/2}\epsilon_2^{(1-b_2)/2}Y_\epsilon
$$

is exactly the original amplitude array restricted to those two measured signs. This is a discrete Fourier identity on the records. No superposition, extra particle, physical inversion of the stay, or interferometer on the controls is required.

### The phase at the two incoming momentum representatives

The determinant of the canonical step is $-1$. Its trace divided by $2i$ is exactly

```math
a_{i,L}\sin k+\epsilon_i d_{i,L},\qquad
a_{i,L}=\sqrt{1-p_{i,L}}\,c_{i,L}.
```

Keep the actual $a_{i,L}$ until the end. The band eigenvalues are $\sigma\sqrt{1-w^2}+iw$ with $w=a_{i,L}\sin k+\epsilon_i d_{i,L}$ and $\sigma=\pm1$. At $d=0$ the phase derivative in $d$ is $\sigma/D_{i,L}$ with $D_{i,L}=\sqrt{1-a_{i,L}^2\sin^2 k}$. The product eigenprojectors approach those of the unperturbed limiting coins because the onsite blocks vanish. This requires no rate for that convergence.

Apply the free trace and first-visit renewal calculation in [Contact §§3–5](Contact.md). In that proof take total momentum $p_{\rm tot}$, first momentum $k$, second momentum $p_{\rm tot}-k$, and frequency $\theta$. For the baseline with the **moving** coefficients $a_{i,L}$ and zero offsets, denote the regular inward root by $k_L^0$ and its velocities by $u_L,v_L$. The two inward representatives are $k_L^0$ and $k_L^0+\pi$ with both band labels reversed. At each fixed compact regular patch the actual first root is

$$
k_L=k_L^0-
\frac{\epsilon_1 d_{1,L}\sigma_1/D_{1,L}+\epsilon_2 d_{2,L}\sigma_2/D_{2,L}}
{u_L-v_L}+O(L^{-2}).
$$

This follows by differentiating the sum of the two phases at fixed total momentum, whose momentum derivative is $u_L-v_L$. The denominators stay away from zero on the patch and the band functions have uniformly bounded second derivatives there. The other representative has the opposite shift. Thus the changes of the launch phase $L(p_{\rm tot}-2k)$ are opposite, with limiting magnitude and sign encoded by $\epsilon_1 z_1+\epsilon_2 z_2$, where

$$
z_i=\frac{\tau h_i}{2}\frac{\sigma_i\sqrt{1-c_i^2}}{\sqrt{1-c_i^2\sin^2 k_i}},
\qquad z_i^2=\frac{\tau^2 h_i^2}{4}(1-u_i^2),\quad (u_1,u_2)=(u,v).
$$

Only the splitting between representatives must be controlled on the $1/L$ scale. Replacing $a_{i,L}$ by $c_i$ in the large **common** phase prematurely would not be justified.

### The monitored result

On each regular patch the unperturbed baseline can be taken to be the strict walk of [Meet](Meet.md) with coins $a_{i,L}$. The actual and baseline symbols converge to the same Laurent matrix on any fixed compact momentum strip. They have exactly the root phase differences just computed, even if their matrices differ by much more than $1/L$. The two residues in [Contact §5](Contact.md) have matching projectors and Jacobians in the limit. The compressed free return inverse remains bounded by two and converges to the same diagonal blocks for the two gaps. Hence the two leading multipliers on the common baseline first-hit amplitude are

$$
\cos(\epsilon_1 z_1+\epsilon_2 z_2),\qquad
i e^{ik}\sin(\epsilon_1 z_1+\epsilon_2 z_2)
$$

for gaps zero and one. In the vertex-only experiment just the first multiplier survives. Its renewal matrix includes any later first hits after passing the vertex. Applying the discrete sign projection from §4 gives one cosine or sine per carrier, according to the observed sign. Squaring gives the product claimed in §3.

For clarity about uniformity, the domination estimate of [Contact §4](Contact.md) uses only fixed finite shifts in space and time, contraction of the first-hit sequence and convergence of the free operators. All hold here separately for the four auxiliary choices and the moving baseline. Thus removing compact regular cutoffs has arbitrarily small mean-square cost in the limit. In the scaled characteristic functions, the common baseline phase appears only in differences at arguments separated by $O(1/L)$. Its gradient converges to $(\tau,X)$ in frequency and total momentum, by uniform implicit differentiation of the **baseline** root. No assumption that $L(k_L^0-k_\infty^0)$ converges is needed. On the patches all the remaining factors converge uniformly. The [base measure calculation](Meet.md) therefore applies, including total mass. Averaging the four initial direction columns gives the two densities in §3. This completes the paper proof.

## 5 · Which geometry was measured?

At a limiting meeting we have $u=(X+1)/\tau,\ v=(X-1)/\tau$. The phases sampled by the two sign bits therefore have squares

$$
h_1^2[\tau^2-(X+1)^2],\qquad h_2^2[\tau^2-(X-1)^2].
$$

Time and displacement already have a discrete meaning. The sign between their squares follows from the walk and the record, without a spacetime metric supplied to the calculation. Another way to obtain the same factor is to compare the inward coefficient with a resting partner. At positive speed $u$, $K_0=2u/(1+u)$ gives $2\sqrt{1-K_0}/(2-K_0)=\sqrt{1-u^2}$. A total hit probability pooled over speeds cannot be substituted for this coefficient.

The comparison concerns this particular phase inferred by a position measurement. It is compatible with the split-angle clock (R268, Beat.md) giving a different rate, since the latter reads a different physical observable. The sign carries only a cosine, so phase orientation and whole turns cannot be recovered without extra data. A shared time step and the locality of a homogeneous quantum walk remain inputs. This does not establish universal Lorentz dynamics or tell us which other clocks nature supplies.

## 6 · Falsifiable checks inside the model

For a sequence of larger experiments, measure $p,f,o$ on each carrier before combining them. Retain all gaps zero and one and resolve $t,x_1,x_2$. The distribution in §3 determines the four binned frequencies with no later phase adjustment. Its velocity-bin prediction is an integral, not simply the value at the centre of the bin. A finite test should use the exact reconstructed walk and the appropriate measurement errors. The limit gives no universal finite-size error bar.

The direct propagation (R268, parity.py) uses $c_1=0.6,c_2=0.8$, stay probabilities $0.6/L,0.9/L$, and $h_1=\pi/2,h_2=\pi/3$. Thus $L\sqrt p$ grows. The routine independently recomputes both strengths from the three counts, evolves the four initial columns and compares the recorded masses and moments with quadrature. The second orientation is reversed as a further check. For deadline $3L$ the results (R268, parity.txt) are probabilities per launch.

| Case | Both plus | First plus only | Second plus only | Both minus | Total |
|---|---:|---:|---:|---:|---:|
| Wide, $L=32$ | 0.02195 | 0.01626 | 0.09351 | 0.07273 | 0.20445 |
| Wide, second reversed, $L=32$ | 0.02193 | 0.01601 | 0.09330 | 0.07276 | 0.20399 |
| Wide limit | 0.02159 | 0.01326 | 0.09072 | 0.07953 | 0.20510 |
| Vertex only, $L=32$ | 0.02435 | 0 | 0 | 0.08176 | 0.10611 |
| Vertex limit | 0.02159 | 0 | 0 | 0.07953 | 0.10112 |

Both finite wide calculations still differ measurably from the limit. Relative orientation affects exact short tests and can be ignored in this weak limit only under the given hypotheses. The trial cost (R268, Cost.md) for resolving a weak signal and the calibration error analysis (R268, Precision.md) explain why exact identifiability need not imply affordable measurement.

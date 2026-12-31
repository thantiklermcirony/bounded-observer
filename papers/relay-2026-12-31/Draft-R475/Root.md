# What can a returning wave leave behind?

**R475 · [Guide](README.md) · [Rational interval check](root.py) · [Transcript](root.txt)**

A carrier that crosses a sign twice in opposite directions restores that sign. It can still change the relative phase of two alternatives at the same cell. Here a reflected wave can write one bit into a coherently prepared detector. Its source sign survives on the reflected branch.

This is a stationary result on a line. We also bound the error with a finite mirror of 16 periods, including transmission as failure. A packet placed at a finite distance and interrogated at a particular tick needs a separate time-domain analysis.

## The device and conventions

Use the two-component sector with positive sine sign. Let $`d,s\in\{+1,-1\}`$ be the detector and source signs. Starting from a quiet left lead the cells are
$$
 d,\ 0,\ 0,\ s,\ 0,\ (-1,0),\ (-1,0),\ldots
$$
The mirror is either infinite or followed after 16 pairs by a quiet right lead. Each occupied cell has cosine $2/3$ and sine equal to its sign times $\sqrt5/3$. Its initial sign labels the bond leaving that site to the right. Each crossing reverses the sign, so every return to the left restores all signs. In the position basis dressed by crossing parity, the sign seen at the occupied site is its original sign. This gives a static transfer equation in each initial branch. The change of basis is identity on the left lead for every branch.

Write $E=2\sin(k/2)$, $`0<k<\pi`$. The compressed generator has eigenvalue $E/8$. For a cell of sign $j$, put $a=1+|j|/3$, $b=j\sqrt5/3$. Its equations are
$$
 E u_x=b u_x+a v_x-v_{x+1},\qquad E v_x=a u_x-b v_x-u_{x-1}.
$$
The transfer from $(u_{x-1},v_x)$ to $(u_x,v_{x+1})$ is

```math
 T_j=\frac1a
 \begin{pmatrix}1&E+b\\b-E&4a-3-E^2\end{pmatrix}.
```

The identity $a^2+b^2=4a-3$ gives determinant one. Write $A=T_0$, $M=AT_{-1}$ and $P_{ds}=AT_s A^2 T_d$. The rightmost factor acts first. A forward quiet-lead vector is $v=(1,-E/2+i\sqrt{1-E^2/4})^t$ with $Av=e^{ik}v$. Its conjugate travels the other way. Use the time branch $e^{i\theta}$ with $2\cos\theta=1+E/8$, omitting the common phase of the tick. The group velocity $-d\theta/dk$ is positive. The full walk lifts the compressed field $G$ to $VF+SVG$ with $F=(i-(1+i)e^{i\theta})G$. Both lead directions have identical norm factors since the ratio $F/G$ and the compression $E/8$ agree. Their flux magnitudes match. Equivalently every real determinant-one transfer preserves the antisymmetric form, hence the incident minus reflected current equals the transmitted current.

## A real equation for an orthogonal record

In the band below, $`\tau=\mathrm{Tr}\,M<-2`$, $M_{12}>0$. The decaying root and line are
$$
 \lambda=(\tau+\sqrt{\tau^2-4})/2,\qquad
 L=(M_{12},\lambda-M_{11})^t,\qquad -1<\lambda<0.
$$
With $[x,y]$ denoting the two-column determinant, set
$$
 w_{ds}=[L,P_{ds}v],\qquad r_{ds}=-w_{ds}/\overline{w_{ds}} .
$$
Indeed $P_{ds}(v+r_{ds}\bar v)$ must be on the decaying line. None of these determinants vanishes since the real and imaginary parts of $v$ are linearly independent and $P_{ds}$ is invertible. All four reflection amplitudes have unit magnitude.

Launch the detector in $(|+\rangle+|-\rangle)/\sqrt2$. For a fixed source $s$ the reflected detector has relative amplitude
$$
 z_s=r_{-,s}/r_{+,s}=C_s/\bar C_s,\qquad C_s=w_{-,s}\bar w_{+,s}.
$$
With component order positive then negative, the rays are $(1,z_s)^t/\sqrt2$. They are orthogonal exactly when
$$
 \frac{r_{++}r_{--}}{r_{+-}r_{-+}}=\frac{z_-}{z_+}=-1,
 \qquad\text{equivalently}\qquad f(E)=\mathrm{Re}(C_-\bar C_+)=0.
$$

Let $k_0=1.606133266289084$. The [integer check](root.py) certifies a unique such $`k_*`$ in $|k-k_0|\le0.01$ and places it strictly inside

```math
 1.606133266289083 < k_* < 1.606133266289085.
```

At these endpoints $10^{15} f$ lies respectively in $[-591,-590]$ and $[861,862]$. The derivative $df/dE$ is positive on the whole band, and $E$ increases there. The stable multiplier at the root is in $[-0.478930944594,-0.478930944593]$.

## A fixed readout with rational coefficients

Use the two orthogonal detector vectors
$$
 (1,\pm b_0)^t/\sqrt2,\qquad b_0=\frac{245+33i}{245-33i}=\frac{29468+8085i}{30557}.
$$
The positive outcome predicts the positive source. For $C_s=x+iy$ the error is
$$
 e_+=\frac{(245y-33x)^2}{61114(x^2+y^2)},\qquad
 e_-=\frac{(245x+33y)^2}{61114(x^2+y^2)},
$$
using the appropriate $C_s$ in each expression. Each is below $3\times10^{-12}$ across the root bracket for the infinite mirror. Measuring the sign basis alone gives equal odds even at exact orthogonality.

## A mirror of finite length

Write $L'=(M_{12},\tau-\lambda-M_{11})^t$ for the growing line and $`w'_{ds}=[L',P_{ds}v]`$. At the far edge of $n$ periods the outgoing direction is $v$. Pulling it back through the mirror gives the line
$$
 M^{-n}v\ \propto\ L+\lambda^{2n}\gamma L',\qquad
 \gamma=[L,v]/[v,L'] .
$$
Thus

```math
 r^{(n)}_{ds}=-\frac{w_{ds}+\lambda^{2n}\gamma w'_{ds}}{\bar w_{ds}+\lambda^{2n}\gamma\bar w'_{ds}} .
```

In particular the coefficient $\gamma$ is the same in numerator and denominator. If $`\eta=|\lambda|^{2n}|\gamma|\max_{d,s}|w'_{ds}/w_{ds}|<1`$, subtraction gives the uniform amplitude bound

```math
 |r^{(n)}_{ds}-r_{ds}|\le\delta=2\eta/(1-\eta).
```

The amplitude of a correct read **and** return into the left lead is $`(r^{(n)}_{+,s}+s\bar b_0 r^{(n)}_{-,s})/2`$. This changes by at most $\delta$. Its squared magnitude changes by at most $2\delta$ since both amplitudes have magnitude at most one.

| Wave number | Amplitude change at 16 pairs | Total failure, either source |
|---|---:|---:|
| Root bracket | $<1.42\times10^{-10}$ | $<3\times10^{-10}$ |
| Within 0.001 of $k_0$ | $<1.5\times10^{-10}$ | $<0.000033$ |
| Within 0.01 of $k_0$ | $<2.02\times10^{-10}$ | $<0.0038$ |

These are uniform bounds. They carry over to normalized incoming scattering amplitudes supported in a listed band by integration in the outgoing channels. Any spectral weight outside the band can instead be charged as failure in full. This orthogonal-mode statement concerns asymptotic scattering and does not presume exact band limitation for a compact launch.

## Coherent inputs

At $`k_*`$ the four infinite-mirror reflection coefficients form a diagonal two-sign unitary. The cross ratio $-1$ makes it a controlled sign change $\mathrm{diag}(1,1,1,-1)$ up to separate diagonal phases on the two signs. Fit the first three entries with a product of two diagonal matrices. The cross ratio then fixes the last entry. Equal superpositions of the two input signs on both cells produce a maximally entangled pair in this ideal model.

For a finite-band input there is a stronger check than probabilities in a single basis. In the reflected channel compare with the same diagonal unitary at $`k_*`$ times the common outgoing phase $`e^{ic(k-k_*)}`$, unobservable on the signs. Transmitted modes are orthogonal to the entire reflected channel. With unit incident flux the finite-mirror scattering isometry differs in operator norm from the infinite reflector at the same $k$ by at most $\sqrt{2\delta}$. Indeed, the squared norm of the difference on any unit input is two minus twice the real overlap of the two reflected vectors, and that overlap differs from one by at most $\delta$. The reflected map is diagonal since even crossings restore the signs. Transmitted signs may be reversed.

The derivative of $\arg r_{ds}$ is $`2\mathrm{Im}(\bar w_{ds}\,\partial_k w_{ds})/|w_{ds}|^2`$. On the narrower band the four derivatives lie in $[2.79,14.18]$. With $c=8.5$ their differences from $c$ are at most 5.71. On the wider band they lie in $[2.72,16.08]$. With $c=9.4$ the differences are at most 6.7. Integrating the derivative and adding the finite-mirror error gives

```math
 \|\text{actual output}-\text{ideal reflected output}\|
 \le\sqrt{2\delta}+\max_{d,s,k}|\partial_k\arg r_{ds}-c|\,(\text{radius}+10^{-15}).
```

This is below 0.00573 on the narrower band and 0.06703 on the wider band. The same inequality holds for an arbitrary additional untouched reference and a normalized superposition of incoming modes in the band. For a common incident envelope and balanced product input, the narrower bound implies fidelity above 0.99996 with the target entangled pair after tracing out the carrier. This uses squared overlap and counts all outgoing branches. This estimate concerns an ideal scattering channel with prepared coherence. It does not supply a device to prepare or measure that coherence, an irreversible memory or a derivation of the angle or the mirror.

## Verification

Run `python -B root.py` with standard Python 3 and assertions enabled. [Stored output](root.txt). The program brackets $2\sin(k/2)$ at rational endpoints by consecutive alternating Taylor sums. All subsequent operations round outward on a grid of spacing $2^{-192}$. For square roots it uses integer square roots of scaled endpoints. Alongside each interval it propagates a derivative interval by the product rule and the derivative of the positive square root. Each band is covered by 256 adjacent closed intervals in $E$, including both endpoints. The program checks the gap, denominators, derivative signs, detector errors and finite-length bounds over these entire intervals. The mathematical reduction to these quantities is a written argument.

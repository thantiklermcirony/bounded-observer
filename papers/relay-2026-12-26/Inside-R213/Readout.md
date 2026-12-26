# A finite list of places to look

[Guide](README.md) · [Pulse strength](Lab.md) · [Energy and finite preparations](Exchange.md)

There is a cheaper way to cover the unknown companion band in the ideal response problem. Compare two readings separated so that the incident phase would be exactly the same. One term cancels. Double the separation until the remaining wave can no longer hide. The test needs a time reference and calibrated propagation of the receiving field.

## 1 · Recover a complex solution using real probes

Use the notation $p=x\tau+k$, $q_-=z\tau-k$, $q_+=y\tau+k$, $D=y+z$, $s=\delta/(2RL)$ of [Lab](Lab.md). All three positive roots lie in $[m,R]$. Assume the gap satisfies $\Delta=x-y\ge\delta$. A pulse of phase width $L$, strength $\lambda I=\delta m/(2L)$, produces a companion with

```math
 h=s\frac{x+z}{x-y},\qquad s<h\le1/L,\qquad |\beta|>m/(8R).
```

Send the two incident phases $\Re(A e^{-isq_-(X)})$ with $A=1,i$ on separate runs. Here $X$ denotes an event. Each response $Y_A$ is the derivative with respect to input amplitude about zero. Then $Z=Y_1-iY_i$ is the complex solution with incident value $e^{-is q_-(X)}$. Everywhere after the pulse, absorbing constant phases into the two coefficients,

$$
Z(X)=\alpha e^{-is q_-(X)}+\beta e^{ihq_+(X)}. \tag{1}
$$

Take a spatial vector $w$ with $\tau(w)=0$ and $k(w)=1$. Set $v=e+zw$. Then $q_-(v)=0$, $q_+(v)=D$ and $p(v)=x+z>0$. These are offsets between records. No laboratory needs to move on this line. Since $v$ need not be a causal worldline, the clocks at different stations must already be synchronized in the chosen convention.

Replace each reading by an average against an identical nonnegative normalized kernel supported on offsets $a$ with $|q_+(a)|\le L/2$. Use centers so the entire support satisfies $p(X+a)>L$, with pulse interval $[0,L]$. Starting late enough at the first center suffices. One can use a conservative initial margin from the upper speed bounds. The Fourier factor of the companion has real part at least $\cos(1/2)\ge7/8$. The averaged incident contribution still cancels in the difference along $v$.

## 2 · How many offsets?

Set $\ell_0=L/(2R)$ and $\ell_j=2^j\ell_0$. Stop at the first $J$ with $\ell_J\ge1/(2ms)$. The initial phase $hD\ell_0\le1$, whereas $hD\ell_J\ge1$. At the first crossing $j$ one therefore has

$$
1\le hD\ell_j\le2 .
$$

The magnitude of the companion phase difference is $2\sin(hD\ell_j/2)\ge 2\sin(1/2)>9/10$ by the elementary sine bound on this interval. Denoting the averaged solution by $\bar Z$, it follows that

$$
\max_{0\le j\le J}|\bar Z(X+\ell_jv)-\bar Z(X)|
> \frac34|\beta|>\frac{3m}{32R}. \tag{2}
$$

The constant uses $(7/8)(9/10)>3/4$. The number of locations is $J+2$ including the base. They can be recorded in parallel. In the worked example $m=1,R=2,L=1,\delta=1/4$ the offsets are $1/4,1/2,1,2,4,8$ in the stated time units. Seven locations read twice suffice for this ordered test. The predicted difference exceeds $3/64$ in units of incident amplitude. The available time span must still grow inversely with the gap being tested.

## 3 · Rejection and its limits

Suppose each complex average differs from its exact response by at most $\epsilon$ simultaneously. If the observed maximum plus $2\epsilon$ is at most $3m/(32R)$, this ordered gap is excluded. Errors from aperture mismatch, imperfect phase resets, finite amplitude and clock offsets all matter. In particular a small error in $q_-(v)$ leaves an incident residual bounded by $|\alpha|s\ell_J |q_-(v)|$. From [the short-pulse bounds](Lab.md), $|\beta|\le 4\lambda I/[3s(x+z)D]\le R/(3m)$ and $|\alpha|\le\sqrt{1+(R/(3m))^2}$ in the tested alternative. Use a fresh margin for errors in $q_+(v)$ and the predicted crossing interval too.

A large difference by itself does not establish a faster front. When $X$ is slower, ordinary reflection can also change the readings. Resolving the phase sign, propagation direction and background then matters. The stated procedure is a **one-sided exclusion**. [Alignment](Alignment.md) uses exclusions for both orderings. The finite support and preparation argument is in [Exchange](Exchange.md). [Replay](readout.py) checks the numerical design with an independently integrated pulse.

## 4 · Removing the scan and rejecting a slower alternative

There is a stronger conclusion for **this placement of the detectors**, with pure incident initial data. It removes a possible ambiguity of the general reflection test. Use $u=q_+(X), v'=q_-(X)$ as the two variables of the planar solution. The linear equation is

$$
 D^2 Y_{uv'}+\lambda F(au+bv')^2Y=0 .
$$

Here $a=(x+z)/D$, $b=(x-y)/D$. For $b\le0$, go backwards from any detector where $p>L$ at fixed $u$, decreasing $v'$. The phase $au+bv'$ stays above $L$. Hence $Y_u$ is constant on that segment down to the initial lab slice, where the pure incident wave and its time derivative give $Y_u=0$. Therefore throughout this exterior $Y$ is constant along the displacement line used in §2. This includes $b=0$. It needs no assumption that the whole backwards cone was initially ahead of the pulse in these cases. The reflected wave on the other side cannot imitate the difference. The finite cutoff construction must include the relevant backward domains for the entire measured segments and support offsets. A common speed bound for those domains can be supplied conservatively.

Consequently the exact linear test has zero differences for $x\le y$ and the gap (2) for $x-y\ge\delta$. For intermediate positive gaps there is no guaranteed lower separation. With simultaneous error less than $3m/(128R)$ per complex average, a threshold halfway between zero and the lower bound separates the two specified alternatives.

**Optional single-phase version.** At each scale read one real phase at six centers $X+l\ell_j v$, $l=0,\ldots,5$. The incident contribution is constant. At the successful scale the six companion phases have gaps of at most two radians on the circle. Before a full turn the last gap is $2\pi-5\theta\le2$ for $\theta\in[1,2]$. After a full turn the first complete sweep already has gaps at most $\theta$. There is a sample within one radian of each extremum. The range of the real averaged readings is therefore at least $2\cos(1)\cos(1/2)|\beta|>0.94|\beta|$. The price for eliminating the second phase is a larger detector array. The same finite-start argument applies to that array.

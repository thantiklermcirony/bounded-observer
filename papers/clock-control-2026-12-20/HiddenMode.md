# How much geometry must be remembered to recover a source?

[Joint law](JointLaw.md) · [Two skies](TwoSkies.md) · [Local walk](Curl.md) · [Exact checks](HiddenMode.py) · [Results](HiddenMode.txt)

Two waves can push a measured surface in opposite directions. Their pushes disappear from its acceleration at one instant. If the waves have different frequencies, the cancellation wears off. Can a reversible device built from finite cells do this while conserving a positive quantity and giving the same response when sender and receiver exchange places?

**[P] Yes.** We construct one such device. The surface, velocity, curvature and even the centred first time derivative of curvature can agree everywhere while the independently calibrated material shear differs. For each integer $r\ge2$ there is a finite device in which the exact minimum radius of a centred geometry record is $r$ ticks. A separate experiment with controlled launches detects the coupling in two forward ticks, however large $r$ is.

This tests an inference in the [joint law](JointLaw.md). It concerns the amount of information retained by a field equation. [Two skies](TwoSkies.md) gives a continuum gravity example. Here the microscopic tick, readout and coefficients are specified. Identifying one amplitude with linear metric shear and one source with material stress is an additional calibration. This construction has a preferred lattice frame and a single shear sector. It cannot establish the physical field content of gravity.

## 1. A finite reciprocal device

Use a periodic row of $N\ge7$ sites, a tick as time unit and real wave amplitudes. Each site has finitely many qubits called lanes. In the sector with one excitation, a sitewise isometry $T$ embeds coarse coordinates into lanes. Reflect locally by $2TT^t-I$ and apply an orthogonal involution $S$ which swaps paired neighbouring lanes and assigns signs to stationary lanes. Thus

$$
 U=S(2TT^t-I),\quad W=T^t S T,\quad K=2(I-W),\quad Q_n=T^t U^n\Psi .
$$

Here $\Psi$ is a real unit vector in the one-excitation sector. Extend each site reflection by the identity in other local number sectors and implement the swaps and signs on qubits. Both tick directions propagate at most one site and conserve the nonnegative excitation number. The full matrix algebra has its ordinary positive trace.

**Signed readings.** Add a stationary reference lane at the read site and prepare $(|\mathrm{ref}\rangle+|\Psi\rangle)/\sqrt2$, with the excitation in one branch or the other. The local operator exchanging the reference and a chosen column of $T$, zero on the orthogonal complement, has expectation the corresponding entry of $Q_n$. Its three spectral projectors can each control a different cyclic shift of a blank three-state memory. This is reversible and leaves excitation number fixed. The sign changes below are relative to this reference. Each run reads once. Independent preparations with a calibrated relative phase are needed to estimate the histories. When the geometry projection vanishes, the entire reduced state of the reference and the geometry lanes is identical for the two signs at that tick. Interventions during a history are a different experiment.

Since $T^t(U+U^{-1})=2WT^t$, we have

$$
 (D_t^2+K)Q=0,\qquad D_t^2 Q_n=Q_{n+1}-2Q_n+Q_{n-1}.
$$

For a launch $\Psi=Tq$, the zeroth and first readings are $q,Wq$ in either time direction. The transfer $T^tU^n T$ is therefore the Chebyshev polynomial of the first kind of degree $|n|$ in $W$. Its symmetry gives reciprocity. This uses the reflection walk of [Curl](Curl.md) and the wave recurrence described by [Apers and Miclo](https://arxiv.org/abs/2402.07809). For consecutive readings $q,u$, the recurrence conserves

```math
 E=\tfrac12\|u-q\|^2+\tfrac12 u^tKq
 =\tfrac12 (u-q)^t(I-K/4)(u-q)+\tfrac18(u+q)^tK(u+q).
```

Subtract adjacent energies and use the recurrence to check conservation. The contraction $W$ is symmetric, so $0\le K\le4I$. This energy allows a zero mode.

## 2. A local shear and its sources

Write $Q=(h,z_0,\ldots,z_{r-1})$, with material port $m=z_0$. The index on $z_i$ labels a port. Use $L f(x)=2f(x)-f(x-1)-f(x+1)$, $a=1/4$, $A=aL$, $C=cL$, $B=D_t^2+A$. Take distinct $\lambda_i\in[1,2]$ and $`0<c\sqrt r<1/4`$. Let

```math
 K=F L+\Lambda,\quad
 F=\begin{pmatrix}a&c\mathbf1^t\\ c\mathbf1&a I_r\end{pmatrix},
 \qquad \Lambda=\mathrm{diag}(0,\lambda_0,\ldots,\lambda_{r-1}).
```

Site and port matrices act on separate factors. The extreme eigenvalues of $F$ are $a\pm c\sqrt r$. Stack four blocks to form the local isometry,

```math
 T_{\rm site}=\begin{pmatrix}
 (F/2)^{1/2}\\ (F/2)^{1/2}\\
 (I-F-\Lambda/4)^{1/2}\\ (\Lambda/4)^{1/2}
 \end{pmatrix}.
```

All square roots exist since $`0<F<I/2`$ and $0\le\Lambda\le2I$. Swap the first block at each site with the second block one site to its right. The last two blocks have signs $+,-$ respectively. Multiplication gives $T^tT=I$ and $T^t S T=I-K/2$. For spatial multiplier $\ell=2-2\cos k$, eliminating the gapped ports from the eigenvalue equation gives the low eigenvalue

$$
 \nu=a\ell-c^2\ell^2\sum_i(\lambda_i+a\ell-\nu)^{-1}
     =a\ell-c^2\ell^2\sum_i\lambda_i^{-1}+O(\ell^3).
$$

Since $\nu=2-2\cos\omega$, every member has limiting wave speed $1/2$ as the row grows. A measurement of that leading speed misses the extra coupling.

Define $y_i=-Cz_i$. The equations and the target reading $j$ are

$$
 Bh=\sum_i y_i,\qquad (B+\lambda_i)y_i=C^2 h,\qquad j=y_0 .
$$

Thus a pulse in $h$ drives each port and each port acts back. Calibrate $m$ independently before assigning $j$. In a plane shear interpretation $h=h_{23}(t,x^1)$, take the only stress perturbations to be $T_{23}=T_{32}=j(t,x^1)$, with electromagnetic field fixed at zero. The linear stress divergence vanishes by independence of $x^2,x^3$. The entire row of $h$ at ticks $-1,0,1$ supplies all centred first and second differences for this metric perturbation. The total source $Bh$ is already known from that record. The question is whether it determines the material part.

### A concrete pair

Set $r=2$, $c=1/8$, $(\lambda_0,\lambda_1)=(2,1)$ and let $e$ be a unit site impulse. Launch $T(0,-e,e)/\sqrt2$ or its negative. In the first case

$$
 h_{-1}=h_0=h_1=0,\qquad j(0)=Le/(8\sqrt2),\qquad h_{-2}=h_2=-j(0)/2.
$$

The signs reverse in the other case. The histories are even, so the centred first derivative of the time-time curvature component vanishes. The mixed components require care. Up to a fixed factor, their centred time derivative gives $D_x(h_2-2h_0+h_{-2})/4$ with $D_x$ the centred spatial difference. This usually separates these two launches. On an odd row $D_x$ kills only constants, so this extra reading across the whole row recovers $h_2+h_{-2}$ up to a constant. That suffices for $j$ by the formula below because $j$ has zero mean. On an even row the alternating mode also escapes $D_x$. For $r\ge3$ the following pair defeats every first curvature derivative with this stencil.

## 3. Exact length of the required record

Start with $b=Bh$, weights $w_i=1$, so $b=\sum_i w_i y_i$. For $s=1,\ldots,r-1$ make the simultaneous replacements

$$
 b\gets (B+\lambda_s)b-\left(\sum_i w_i\right) C^2h,\qquad
 w_i\gets w_i(\lambda_s-\lambda_i).
$$

The identity for $b$ persists. At the end only $w_0=\prod_{s>0}(\lambda_s-\lambda_0)$ survives, so $j=b/w_0$. This uses $h$ from ticks $-r$ through $r$ with spatial radius at most $r$. For the pair above, $j=2C^2h-(B+I)Bh$.

**Necessity.** Launch opposite signs of $T(0,d_0 f,\ldots,d_{r-1} f)$ where $d_i=1/\prod_{k\ne i}(\lambda_i-\lambda_k)$ and $f$ is a site impulse scaled to normalize the launch. Comparing leading coefficients in Lagrange interpolation of $x^p$ gives $\sum_i d_i\lambda_i^p=0$ for $`0\le p<r-1`$ and $1$ at $p=r-1$. In successive powers $K^s$ applied to the positive launch coordinates, the first possible arrival in $h$ at power $s$ is $C\sum_i d_i(A+\lambda_i)^{s-1} f$. All earlier arrivals vanish inductively for $`s<r`$. Power $r$ gives $Cf$. The leading coefficient of the degree $r$ transfer polynomial in $K$ is $(-1)^r/2$. Thus all $h_n$ vanish for $`|n|<r`$ and $h_{\pm r}=(-1)^r Cf/2$, yet $j(0)=-d_0 Cf\ne0$. This proves minimality even with the whole row available. It gives no uniform noise tolerance. Near coincident frequencies the recovery divisor can be very small. If $\lambda_0=\lambda_1$, opposite equal port amplitudes can cancel forever.

## 4. A shorter test with active controls

For any real reflection walk of section 1, partition the coarse space into measured geometry, calibrated matter and all other ports. Write the first block row of $W$ as $(H,G,Z)$, the present coordinates as $(h_0,m,u)$ and the target as $j=2Gm$. Then

$$
 h_{-1}+h_1-2Hh_0=j+2Zu.
$$

**[P]** For all allowed launches the three geometry slices uniquely determine $j$ exactly when $`\mathrm{ran}(G)\cap\mathrm{ran}(Z)=\{0\}`$. Indeed any difference in $j$ with equal records lies in the intersection. Conversely a nonzero common vector gives $Gm=-Zu\ne0$. Launch opposite signs of the normalized $T(0,m,u)$. Both neighbouring slices vanish. The criterion concerns the entire measured geometry vector. In section 2 the ranges coincide whenever there is an extra coupled port.

The unknown range equals the range of $ZZ^t$. This matrix can be recovered **without reading the other ports**. Launch a basis of geometry impulses through $T$ and measure geometry and calibrated matter after one forward tick, giving $H$ and $G^t$. Measure geometry after two ticks, giving $D$. The recurrence gives

$$
 ZZ^t=(I+D)/2-H^2-GG^t .
$$

An alternative tests for vanishing coupling directly. Coherently control the choice $U$ or $U^{-1}$ with equal amplitudes, then recombine. For input $Te_x$ at geometry port $x$ with no reference branch, the unnormalized plus output is $TW e_x$ since $(U+U^{-1})T=2TW$. Only gates on the one-step support need be controlled. With one excitation and complete detection of the calibrated port subspace, the probability of plus and no calibrated geometry or matter excitation is

```math
 p_x=\|Z^t e_x\|^2 .
```

All such probabilities vanish exactly when $Z=0$. This excludes every direct omitted contribution to the displayed row regardless of the number of ports. Other degrees of freedom may still exist. A positive probability alone establishes ambiguity when $\mathrm{ran}(Z)\subseteq\mathrm{ran}(G)$. For general ranges use the matrix test. The argument needs reciprocal reflection dynamics, known launch and detection subspaces, and access to the indicated preparations. Loss can mimic a missed excitation.

For two normalized histories compatible with the same three slices to within $\epsilon$ per reading each,

$$
 |\Delta j_x|\le4\sqrt{p_x}+4(1+\sum_y|H_{xy}|)\epsilon .
$$

This follows from $`\|\Delta u\|\le2`$ and the row equation. In the two-port example $Z=G=-L/16$, $p_x=3/128$. For exact slice agreement the sharp maximum is $4\sqrt{p_x/2}=\sqrt3/4$. Indeed $G\Delta m=-G\Delta u$ and $`\|\Delta m\|^2+\|\Delta u\|^2\le4`$. Opposite normalized launches with $m=-u$ proportional to $G^t e_x$ attain equality.

**[H] Test of the specified device.** Fix one launch in advance. Under independent ideal repetitions the two-port example predicts zero detections in 127 trials with probability $(125/128)^{127}<0.05$. Reject that prediction at the one-sided 5% level on this outcome. For $n$ zero detections the exact one-sided 95% upper endpoint is $1-0.05^{1/n}$. Finite silence cannot certify $Z=0$. Claims about a real device would need error bounds for preparation, reversal and detection.

## 5. Removing the reflection assumption

**[P]** The two forward ticks still suffice to decide exact identifiability for any finite real orthogonal tick $U$ and any calibrated linear source $j=Jm$, provided one can launch basis vectors of both measured subspaces, read signed transfers, and admit all real unit states. Split the full space into orthogonal coordinates $(h_0,m,u)$. Let $P$ project to geometry coordinates with $PP^t=I$. Define

```math
 \mathcal A=\begin{pmatrix}PU\\PU^t\end{pmatrix}
 =(\mathcal H,\mathcal G,\mathcal Z),\qquad D=PU^2P^t .
```

The columns are grouped by present coordinates. Forward one-tick transfers give $\mathcal H,\mathcal G$ by transposing the return transfers for the lower blocks. Multiplication gives

```math
 R=\mathcal Z\mathcal Z^t=
 \begin{pmatrix}I&D\\D^t&I\end{pmatrix}
 -\mathcal H\mathcal H^t-\mathcal G\mathcal G^t .
```

Let $\Pi$ be orthogonal projection onto $\ker R$. The exact criterion is

$$
 \ker(\Pi\mathcal G)\subseteq\ker J .
$$

Indeed a matter difference can hide in the two adjacent readings precisely when $\mathcal G\Delta m$ belongs to $\mathrm{ran}(\mathcal Z)=\ker\Pi$. Any violating vector supplies opposite normalized states with $h_0=0$ as in section 4. When the criterion holds, project the stacked readings $(h_1,h_{-1})$ after subtracting $\mathcal H h_0$. Solve the resulting linear equations for any compatible $m$ and apply $J$. The criterion makes the answer independent of the choice. Numerical rank decisions require additional error and conditioning bounds.

Both time directions in this algebra matter. The cyclic permutation $(h,m,u)\mapsto(m,u,h)$ has $h_1=m$, $h_{-1}=u$. Their sum mixes the source $m$ with the omitted port, while the pair supplies $m$ directly. The reflection proof in section 4 could use the sum because its cancelling preparations have equal forward and backward readings.

### The sharp ambiguity at any radius

For a scalar component of the source write $w^t\Psi$ with known $w$ in the calibrated matter space. Stack $PU^s$ for $-k\le s\le k$ into $O$. One can determine the following quantities with launches confined to the measured spaces and lags through $2k$. Negative lags use transposed forward transfers.

$$
 M_{st}=PU^{s-t}P^t,\qquad M=OO^t,\qquad b=Ow .
$$

Solve $M\alpha=b$, which is consistent because $\mathrm{ran}(M)=\mathrm{ran}(O)$. The residual $v=w-O^t\alpha$ belongs to $\ker O$ and has squared norm $`\|w\|^2-b^t\alpha`$. The largest possible source difference for identical records is exactly $`2\|v\|`$. Indeed the fitted part cancels, and opposite unit vectors along any nonzero residual attain the bound. This also gives a direct radius test for each source component.

For any proposed weights $a$ and Euclidean record error at most $\delta$ per history, a bound on the difference is

```math
 2\sqrt{\|w\|^2-2a^tb+a^tMa}+2\delta\|a\|.
```

This follows by subtracting $O^ta$ and bounding both terms. It permits short, stable combinations of readings when exact inversion is ill conditioned. Calibration errors in $M,b$ need separate allowances. The norm here comes from the specified amplitude model and measurement error convention. No spatial distance law is inferred from it.

Projection and memory have a long history, including [Mori's treatment of collective motion](https://doi.org/10.1143/PTP.33.423). Here the distinction is operational. Passive observation can demand arbitrarily many slices across this family. Controlled launches identify whether the present slices suffice using only the first two transfer matrices. Neither access to such launches in gravity nor the physical adequacy of the retained ports follows from bounded records.

[The calculation](HiddenMode.py) implements a rational 22-lane factorization on seven sites, checks all basis launches and Gram entries, and checks recovery and energy for $r=2$ through $8$. For one site's material shear in the two-port example, the largest **squared** differences compatible with identical geometry over one, three and five slices are respectively $3/8$, $3/16$ and zero. [The output](HiddenMode.txt) reconstructs these three numbers from forward transfers, using linear combinations for unnormalized inputs. No physical trials were run.

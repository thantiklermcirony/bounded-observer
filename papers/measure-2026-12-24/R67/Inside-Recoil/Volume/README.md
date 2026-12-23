# Give the clock a finite preparation

**R67 · A quantum crossing timed by gravitational expansion**  
[Signed kinetic coupling](../Mix/README.md) · [Exact phase design](../Mix/Price.md) · [Numerical bounds](results.txt) · [Source](check.py) · [Lean checks](Volume.lean)

The ideal experiment stopped at a prescribed field reading. What if the quantum field never gets there? There is also a preparation problem in the previous choice of time. A nonzero wave packet of compact momentum support for log scale cannot have both finite mean volume and finite mean inverse volume in the usual Fourier position representation. Exponential decay on both sides would give an analytic Fourier transform vanishing on an open set. [Angles §6](../Angles/README.md) gives the argument.

Here we use the same classical constraint as [Mix](../Mix/README.md) and a **different quantization**. The physical volume labels the slices. The clock field can be delocalized, spread, turn back or fail to complete its run. The proof controls failure at a finite deadline. It gives a finite matter energy expectation at each given volume in the model. It does not establish equivalence of the two quantum reductions.

## 1. A finite experiment

With angular charge $8192$, the calibrated nine-place settings in [Price §2](../Mix/Price.md), $h=1/8$ and the packet below, the three-way error is **less than $2.4\times10^{-6}$** at a volume less than four times the initial one. This includes unfinished crossings. The only final measurement is the three-state Fourier readout. No selecting trials by the position of the clock field is necessary.

The result is conditional on the common coherent memory control, homogeneous constrained equations, a specified ordering and ideal readout. The sign identifies an internal kinetic law. The metric of ordinary space is spatially flat in all three cases.

## 2. The expanding sector

Write $u=s/h$, $G=1/F=1/f^2$. Use the three original profiles for $|s|\le6h$, $`0<h\le1/8`$. Continue $G$ outside this domain by its values at the endpoints, so the potential is bounded and positive. Only its values in the inner domain enter the local error estimates. This extension is part of the model. A global spherical angular chart is not required.

Inside $|u|\le2$ use [either sign design](../Mix/Price.md) with $|b_j|=a\le1/4$. Attach the **same** coupling on every branch for $2<|u|<3$,

```math
             b_j=a\,t^2(3-2t),\qquad t=3-|u|.
```

Set it to zero outside. Thus $D=1-b_j^2G$ is common and continuously differentiable, even at sign jumps. The exterior ramps give the same phase for every memory label. For fixed $Q,R$ put

```math
 y=-3+\int_{-3}^u\sqrt{D(hz)}\,dz,\qquad
 L_j(s)=\int_{-3h}^s b_j G\,ds',\qquad
 M_j=\exp(iQ L_j).
```

In the last integral the coefficients are evaluated at $s'$. On the incoming side $y=u$. The transformation uses the actual law for analysis. No such law-dependent setting is supplied to the initial packet.

Take $\tau=\sqrt6(\alpha-\alpha_{\rm in})/h$ and $p_y=-i\partial_y$. Equation (2) of Mix on the expanding branch gives the following positive quantum generator on $L^2(\mathbb R,dy)$ in each memory alternative:

```math
        H_j=M_j A M_j^*,\qquad A=\sqrt{p_y^2+h^2(Q^2G+R^2)} . \tag{1}
```

Here $G$ is composed with $s=hu(y)$. We first take kinetic distance, then choose flat momentum squared in this coordinate at fixed charges. We do not assume a different operator ordering would give (1). The sign follows from $`M_jp_y M_j^*=p_y-Q\partial_y L_j`$. A bounded real potential added to $p_y^2$ gives a self-adjoint positive operator on $H^2$. Its positive square root and the unitary conjugations specify evolution even for the piecewise controls, with domains transformed accordingly. The absolute time assigned to this estimate is relational. The scale factor is a dynamical variable in the original constraint.

For any initial packet supported at $y<-3$, all $M_j$ start as identity. The exact background evolution in each branch is $M_j e^{-i\tau A}$. At $y\ge3$, all switching is finished because $D\le1$. There the memory has exactly the completed relative phases. Consequently
$$
 \Pr(\mathrm{error})\le\Pr(y<3)+\mathrm{phase\ loss}.
$$
The two spatial regions are orthogonal when tracing out the field. This estimate leaves the entire unfinished part free to give a wrong answer.

## 3. A transported comparison packet

Take $\psi_0=e^{iky}g(y)$ where $g$ is the real unit-normalized $\sin^3(\pi(y+5))$ on $[-5,-4]$, zero elsewhere. Its first two derivatives vanish at the boundaries and $`\|g^{(j)}\|_2\le(3\pi)^j`$ for $j=0,1,2,3$ by the two Fourier harmonics on that interval. Set
$$
 k=hP,\quad E=h\sqrt{P^2+Q^2+R^2},\quad v=k/E,\quad
 \mathcal D=p_y-k,\quad W=\frac{h^2Q^2}{2E}(G-1).
$$
Use $P>0$. Compare the exact group of $A$ with the first-order generator $E+C$, where $C=v\mathcal D+W$. Its solution is the explicit packet

```math
 \psi_\tau=e^{iky-iE\tau}g(y-v\tau)
       \exp\!\left[-\frac{i}{v}\int_{y-v\tau}^y W(r)\,dr\right].
```

At $`\tau_*=9/v`$ this lies in $[4,5]$. During the comparison the support stays in $[-5,5]$. We do **not** assume finite propagation speed for the quantum square root in the $y$ coordinate.

Here is the residual estimate. On these packets $A^2-E^2=2EC+\mathcal D^2$. With $r=(A-E-C)\psi_\tau$,
$$
 (A+E)r=\mathcal D^2\psi_\tau-(A-E)C\psi_\tau.
$$
Apply $`\|(A+E)^{-1}\|\le 1/E`$ twice, the second time to $(A-E)C\psi_\tau$. This gives

```math
 \|r\|\le \frac1E\left[
 \|\mathcal D^2\psi_\tau\|+2v\|\mathcal D C\psi_\tau\|
    +\frac{\|\mathcal D^2 C\psi_\tau\|}{E}
    +2\|WC\psi_\tau\|\right]. \tag{2}
```

No commutation between $W$ and momentum has been used. The transported packet has three weak derivatives in $L^2$ on its support and $C\psi_\tau$ has two. The domain needed for the identity is therefore available. Integrating the residual against the exact unitary group bounds the norm difference at $`\tau_*`$ by $`\tau_*\sup\|r\|`$. Projection to $y<3$ kills the comparison packet. The square of this norm bound controls all failures to cross.

## 4. Explicit constants

On the support tube, $|u|<6$. Indeed $D\ge7/8$ since $G\le2$ there and the distortion of the length of $[-3,3]$ is at most $6(1-\sqrt{7/8})<0.39$. For $|s|\le6h\le0.75$, the derivatives of $\sec^2s,1,\mathrm{sech}^2s$ give
$$
 |G-1|\le4s^2,\qquad |G_s|\le8|s|,\qquad |G_{ss}|\le16 .
$$
For example $|\tan s|\le2|s|$ and $|\tan s|\le1$ on this interval. The magnitude taper has dimensionless slope bounded by $2a$, so $`|D_u|\le 4a^2\,2+a^2\,48h^2<0.55`$. Thus $|u_y|<1.1$ and $|u_{yy}|=|D_u|/(2D^2)<0.36$. Consequently $|G_y|\le60h^2$ and $|G_{yy}|\le50h^2$. With $S=Q^2 h^4/E$, use bounds $M=72S$, $N=30S$, $T=25S$ on $|W|,|W'|,|W''|$ respectively.

The phase of the envelope in §3 has derivative bounds $2M/v,2N/v,2T/v$. By the product rule, norms of the first three powers of $\mathcal D$ applied to the packet are bounded by
$$
 d_1=3\pi+2M/v,\quad d_2=d_1^2+2N/v,\quad
 d_3=d_1^3+6d_1N/v+2T/v .
$$
For the corresponding norms of $C\psi_\tau$ of orders zero to two use
$$
 z_0=vd_1+M,\quad z_1=vd_2+Md_1+N,\quad
 z_2=vd_3+Md_2+2Nd_1+T.
$$
The final bound implemented in [check.py](check.py) is
$$
   \Pr(y<3)\le
     \left[\frac{9}{vE}\left(d_2+2vz_1+\frac{z_2}E+2Mz_0\right)\right]^2 . \tag{3}
$$
If it exceeds one it provides no useful information. It is a sufficient bound without a matching necessity claim for the required incoming momentum.

## 5. Volume and energy

With $P=2048Q$, $Q=8192$, $R=0$, $h=1/8$, (3) is less than $2.389\times10^{-6}$. Add the rounded completed-phase loss below $1.1\times10^{-16}$. The volume multiplier at the deadline is $\exp(27h/(v\sqrt6))<3.97$. At any slice of physical volume $V$, the matter energy density observable of the reduction has expectation
$$
 \langle\rho\rangle=\frac{\langle A^2\rangle}{2h^2V^2}
    \ \le\ \frac{P^2+(3\pi/h)^2+2Q^2+R^2}{2V^2}
$$
in the transformed representation. The inequality follows by evaluating on the input packet and conserving $A^2$ in this representation. Thus $V_{\rm in}=P$ in the specified units gives density below $0.501$ initially and smaller thereafter. The total matter energy $V\langle\rho\rangle$ is finite. Increasing $V_{\rm in}$ further lowers the density. No microscopic storage or gate energy for an actual distributed memory has been computed.

For the asymptotic design $Q\asymp h^{-3}$, with $P/Q$ a fixed positive constant and $R=0$, $E\asymp h^{-2}$ and $S=O(1)$. The crossing loss is $O(h^4)$ at the same charge scaling as the completed-phase error. So the sharp-area construction can tolerate incompletion without increasing the **power** of charge. These estimates give a sufficient launch and clock duration. They neither establish a lower bound on the physical size of every possible instrument nor an equality of quantum theories in different time variables.

**Verification.** The [Lean identities](Volume.lean) check the real vector residual rearrangement, norm arithmetic, projection bound and combination of losses. The unbounded operator argument and derivative bounds above are written proofs. [Arb results](results.txt) use outward rounding for the finite arithmetic in (3) and for selected phase errors. The derivative grid is a floating-point cross-check. All values are theoretical.

[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Transport/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Can six light rays rule out flat spacetime?

**Daniel John Murray · Bounded Observer R136 · Conditional transport test**

[Calculation](../../../../papers/signal-2026-12-25/Inside-R136/Transport/check.py) · [Exact examples](../../../../papers/signal-2026-12-25/Inside-R136/Transport/check.txt)

Send three labelled rays one way and three back. Compare both frequencies wherever a pair meets. **Every four-corner loop can look possible in flat space while the nine readings together are impossible there.** We construct such a table and calculate exactly how much error would rescue flat space. The numbers are synthetic. This is a mathematical test of a physical model.

## 1. What can be eliminated before choosing spacetime?

At crossing $(i,j)$ record positive frequencies $U,V$ against the same clock, in fixed units. First take locally opposite beams. R135's reciprocal directional gains motivate a testable assumption that motion multiplies these two frequencies by $b$ and $1/b$. Applying an energy calibration to frequency is an extra step. An independent change of the local clock convention multiplies both readings by $c$. Define

$$
Q_{ij}=\sqrt{U_{ij}V_{ij}},\qquad
H=\left(\frac{Q_{10}Q_{01}}{Q_{00}Q_{11}}\right)^2.
$$

The indices stand for any ordered pair of rows and columns. Motion drops out of $Q$. Any factors depending only on the first ray or only on the second drop out of $H$, including different initial frequencies. A change of clock contributes $2(\log c_{10}+\log c_{01}-\log c_{00}-\log c_{11})$ to $\log H$. Four forward records suffice. Nobody travels backwards or sends a clock around a rotating ring.

**Exact scope.** Every $H=1$ if and only if $Q_{ij}=r_i s_j$. Indeed, take $r_i=Q_{i0}$ and $s_j=Q_{0j}/Q_{00}$. Either pair of positive readings with that product is possible by choosing a local reciprocal gain. Hence this test detects failure of separability. It does not identify a gravitational field.

For one rectangle the smallest uniform bound on $|\log c|$ able to restore separability is exactly $|\log H|/8$. The triangle inequality gives necessity and four equal alternating errors attain it. Unrestricted clock drift can mimic *any* table by taking $c_{ij}=Q_{ij}/(r_i s_j)$. A second clock family can expose differential drift while shared errors remain possible.

## 2. A sharp finite alternative to a flat plane

Now test a stronger rival. Suppose the crossings occupy a single flat Minkowski chart with one time dimension and at least two spatial dimensions. Each row and column follows one future-directed straight null line with constant wavevector along that line. All pairs across families cross once, in strictly increasing order along every line. No mirrors, relays, waveguides, scattering, aliases or unaccounted clock errors. The chart assumption excludes global identifications allowing different windings. These requirements enter the rival model explicitly.

If the beams make measured angle $\theta$ in the observer's rest frame, use

$$
Q=\sqrt{UV(1-\cos\theta)/2}.
$$

For future null vectors $k,l$ and unit observer $w$, write $k=U(w+n)$ and $l=V(w+m)$ with spatial unit vectors $n,m$. Then $Q^2=-k\cdot l/2$. This recovers the earlier product at $\theta=\pi$ and removes transverse motion when the angle is known. Angular errors enter the uncertainty in $Q$.

**Finite theorem.** Form the normalized defect

$$
D_{ij}=1-\frac{Q_{ij}Q_{00}}{Q_{i0}Q_{0j}}.
$$

The positive table has a flat realization under the above conditions **if and only if** either

- $D=0$ everywhere, or
- $D_{ij}=a_i b_j$ with $a_0=b_0=0$, both sequences strictly increasing and every product below one.

This tests the frequencies and angles alone, allowing arbitrary observer velocities, ray scales and intersection spacings. Additional known positions, accelerations or emission schedules may exclude a realization. In particular, **every flat realization has rank at most two in $Q$**, even with arbitrarily many extra spatial dimensions. Rank alone is insufficient.

### Necessity

Use the first intersecting pair as null axes through the origin, with metric $`-2\,dx\,dy+|dz|^2`$. The first crossings of the remaining rays are at $(x_i,0,0)$ and $(0,y_j,0)$ in strictly increasing order, starting at zero. Rescale the future directions to

$$
p_i=(|A_i|^2/2,1,A_i),\qquad q_j=(1,|B_j|^2/2,B_j).
$$

Here $A_0=B_0=0$. A direction parallel to the axis it must cross cannot give a unique crossing. At an interior intersection,

$$
z=A_i y=B_j x,\qquad
x=x_i+|A_i|^2 y/2,\qquad y=y_j+|B_j|^2 x/2.
$$

Putting $t=A_i\cdot B_j/2$ gives $x(1-t)=x_i$ and $y(1-t)=y_j$. Thus $t<1$ and $A_i y_j=B_j x_i$. Every pair forces the same transverse vector $C=A_i/x_i=B_j/y_j$. Consequently

$$
-p_i\cdot q_j=(1-\lambda x_i y_j)^2,\qquad
\lambda=|C|^2/2,\qquad Q_{ij}=r_i s_j(1-\lambda x_i y_j)
$$

for positive ray scales $r_i,s_j$. This gives the two cases and the rank bound. No smooth surface between the crossings was assumed.

### Sufficiency

Use $r_i=Q_{i0}$ and $s_j=Q_{0j}/Q_{00}$. For $D=0$ take $C=0$ and arbitrary ordered axis locations. Otherwise choose $|C|^2=2$, $x_i=a_i$, $y_j=b_j$, $A_i=x_i C$, $B_j=y_j C$. The intersection coordinates are $x=x_i/(1-D_{ij})$, $y=y_j/(1-D_{ij})$, $z=A_i y$. They increase along the prescribed rays. Set $k_i=r_i^2p_i$ and $l_j=2s_j^2q_j$.

For opposite beams, $w=(k_i/U+l_j/V)/2$ is future unit timelike and reads exactly $U,V$. More generally put $h=1-\cos\theta>0$. The vector $(k_i/U+l_j/V)/h$ reads the required frequencies and has squared norm $-2/h$. Add an orthogonal spatial vector of squared length $2/h-1$ to make it unit. The measured angle then follows from the product formula. This completes the construction.

## 3. A false positive and a joint rejection

For one rectangle the theorem permits every $H\ge1$ in flat ambient spacetime. The calculation realizes $a_1=b_1=1/3$, giving $H=81/64$ with straight free rays, unit clocks and no ambient curvature. The two ray families lie on a bent timelike sheet. The local observer may also move transversely. In the example that triples the uncorrected $Q$ while the measured angle restores it exactly.

Now take the following nine values in common frequency units.

```math
Q=\begin{pmatrix}10&10&10\\10&9&8\\10&8&5\end{pmatrix}.
```

All nine rectangles have $H>1$. Each separately admits a flat construction. Together $\det Q=10$, so **no single flat construction fits**. The normalized interior defects are $0.1,0.2,0.2,0.5$. The first three require the fourth to be $0.4$ in the flat model. With those eight other entries fixed, it predicts $Q_{22}=6$ where the example gives $5$.

**Sharp error budget.** Allow independent absolute errors of at most $w$ in each $Q$, including clock and angle uncertainty. At $w=1/20$ the least determinant is $1/20$. The first possible flat fit is exactly $w=10/199$. The determinant is affine in each entry separately, so its value inside the box is a weighted average of the 512 corner values. At the threshold the exact calculation finds all corners nonnegative. Every interior point has positive determinant since some corners are positive and all interior weights are positive. The corner obtained by adding $(-1)^{i+j}10/199$ passes the full factorization and ordering test. This result uses bounded errors, with no probability assumptions.

## 4. When is the loop really curvature?

Assume a smooth two-dimensional sheet, coherent ray labels $u,v$ without caustics, and calibrated clocks obeying $`d\tau^2=L^2\,du\,dv`$ for all timelike motions on the sheet. This clock law is additional physics. With phase derivatives $A(u),B(v)>0$, the readings $`U=A\,du/d\tau`$, $`V=B\,dv/d\tau`$ give $Q=\sqrt{AB}/L$. Light paths alone leave $L$ unknown.

Under Levi-Civita transport for $`g=-L^2\,du\,dv`$, put $\sigma=\log L$. The only nonzero connection coefficients allowed are $\Gamma^u_{uu}=2\sigma_u$ and $\Gamma^v_{vv}=2\sigma_v$. Around the rectangle increasing $u$ first, then $v$, then returning, integration multiplies the two vector components by $H$ and $H^{-1}$. With $R_{uv}=-2\sigma_{uv}$ and $`d\mathcal V=L^2\,du\,dv/2`$,

```math
\log H=2(\sigma_{11}-\sigma_{10}-\sigma_{01}+\sigma_{00})
=\tfrac12\int R\,d\mathcal V.
```

This is integrated **intrinsic** curvature. A single zero integral allows cancellation. For the flat bent example the induced sheet metric from the construction is $`-2\,dx_i\,dy_j/(1-x_i y_j)^2`$ when the axis locations vary continuously. Its scalar curvature is $4$ in these units despite a flat ambient chart.

The rejected table also has a smooth physical model. On $[0,2]^2$ take $A=B=1$ and

$$
1/L=Q(u,v)=10-uv-u(u-1)v(v-1)/4.
$$

This is positive and agrees at integer crossings. Its scalar curvature $8(Q_u Q_v-Q Q_{uv})$ equals $100$ at $(0,0)$ and $98$ at $(1,1)$. One can append two flat transverse dimensions to obtain a curved spacetime with freely propagating rays at fixed transverse positions. In a simply connected local Lorentzian patch with the stated free-ray, calibration and crossing assumptions, the failed flat fit requires nonzero ambient curvature somewhere. It supplies neither a field equation nor a reconstruction of the full curvature tensor.

## 5. What to measure next

Preserve ray identities and independently bound drift and angles before fitting any geometry. Withhold the ninth crossing. Use the other eight to predict it, or test all allowed entries together as above. A rotating ring return-time difference does not supply these crossings. Even a stationary redshift can arise in a flat accelerated chart with $L=\exp[a(v-u)/2]$, giving $H=1$.

For perspective, Bothwell and colleagues reported an intra-cloud gradient of $-9.8(2.3)\times10^{-20}$ per millimetre in their [strontium clock study, p. 5](https://arxiv.org/pdf/2109.12238#page=5). That measurement lacks the six intersecting rays required here. No experimental rejection is claimed.

The background includes [Coll, Ferrando and Morales on emission coordinates](https://arxiv.org/abs/gr-qc/0602015), their [comparison of accelerated and gravitating systems](https://arxiv.org/abs/gr-qc/0607037), and [Foertsch, Hasse and Perlick on surfaces swept by two families of light rays](https://arxiv.org/abs/gr-qc/0306042). The finite argument above is given explicitly so its assumptions and scope can be checked. Priority has not been established.

Run **python check.py** with Python 3. No downloads or dependencies are needed. The program checks examples and error bounds by rational arithmetic. The general proof is on this page.

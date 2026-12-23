# A clock pays for a record that gravity can reveal

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Distance law](../Diamond/README.md) · [Quantum operation](Gate.md) · [Smooth comparison](../Bridge/README.md) · [Whole ring](ring.py) · [Trials](ring_results.txt) · [Calculation](check.py) · [Results](results.txt) · [Lean](Record.lean) · [Compiler](Lean-log.txt)

**Result in a finite model.** A wave passes two locations. The first writes its angular reading into a pair of moving carriers. The local gravitational costs on both outgoing edges are exactly what they would have been without the write. Yet the later receiver can infer the first reading from a difference in gravitational scale and use it with its own angle to distinguish four kinetic geometries. Direct inspection of the first carrier's stored symbol is excluded. In a static version of the model the gravitational contribution of that symbol vanishes identically.

This paper gives the classical branch equations and instrument tolerances. [Gate](Gate.md) constructs a coherent implementation on the allowed configuration states. [Bridge](../Bridge/README.md) relates the wave update to smooth continuum data. A physical test of the proposed coupling remains open.

## 1. What counts as a local gravitational constraint

Use vertices $(n,i)$ with $n+i$ even, $t=1+nh$, $x=ih$ and 64 sites of period one, $h=1/64$. The four corners about a cell $(n,i)$ with $n+i$ odd are

$$
S=(n-1,i),\quad L=(n,i-1),\quad R=(n,i+1),\quad N=(n+1,i).
$$

Let $U$ be the wave field with the [selected update](../Diamond/README.md), $T$ a material scalar clock, and $F=\sigma+\log(t)/4$ the log longitudinal scale with the vacuum contribution removed. On a future edge $X\to Y$ write $d=h/t_{\rm mid}$. Impose

$$
F_Y-F_X = \frac{(T_Y-T_X)^2}{2d}+
\frac{r_0^2 X_q(\ell(U_X,U_Y))}{2d}+B+E,\qquad r_0=1/4096. \tag{1}
$$

Here $X_q(\ell)=4 S_q(\ell/2)^2$. The positive base $B=h/16$ is common to all moving channels and $E$ is an additional occupied carrier cost. The opposite sides $SL,RN$ belong to one stream and $SR,LN$ to the other. These streams move between neighboring **cell centers** along the two null directions. The carrier on $SR$ therefore comes from the center on the right. Propagate each extra cost unchanged along its stream unless an interaction is specified.

Equation (1) is a discrete postulate for both null directions. For smooth fields, the two directional differences divided by $h$ tend to $t(|T_t\pm T_x|^2+r_0^2|U_t\pm U_x|^2)/2$ plus the carrier rates. Their half sum and difference are the energy and momentum constraints of the stated symmetry reduction with the corresponding null sources. With $T=\log t$ alone and no carriers one recovers $\sigma_t=1/(4t)$, as in [Ray](../Ray/README.md). We impose local equations throughout the ring. This does not prove a covariant continuum field theory for the measuring devices.

Let $d_-,d_+$ be the two successive clock steps and $\rho=d_+/d_-$. Away from the write use

$$
T_N=(1+\rho)(T_L+T_R)/2-\rho T_S. \tag{2}
$$

Then $(2T_N-T_L-T_R)/d_+=(T_L+T_R-2T_S)/d_-$. The clock obeys the two-route identity by squaring its edge increments as in [Lean](Record.lean). The wave obeys it by [Diamond](../Diamond/README.md). The carriers obey it by crossing to their opposite edges. These local identities make the new $F_N$ single-valued and preserve zero period on every subsequent spatial cut. More explicitly, replacing a pair of old edges on a zigzag cut by a pair of new edges preserves their signed sum. The initial signed sum below is zero.

## 2. Launch, charge and price

Initialize $U$ at the common radius 0.15 and zero angle on row 0. On row 1 use radius $0.15+hv/(1+h/2)$ everywhere. Only site 15 has nonzero angle $\alpha h$. Use $5.94\le v\le6.06$, $0.7\le\alpha\le1.3$. Every initial link has length below 0.1 by first moving radially then along the short angular arc. The [edge bound](../Diamond/README.md) propagates. Start $T$ with uniform first step $1/64.5$, $F=0$ on row 0, and use (1) for row 1. Both predecessors are identical. All carriers initially pay only the base.

The leading turn reaches $(8,8)$ and then $(16,0)$. Use the first vertex as the south input of the writing diamond centered at $(9,8)$. The two side clock readings are equal. Let $d=1/73.5$ be the outgoing undisturbed clock increment. In the ready state the clock charge of each edge, its increment divided by its undisturbed step, is one.

Give each outgoing record an equal positive fraction $f$ of that unit of charge, $0\le f\le1/4$. Requiring the total charge on each outgoing edge to remain one sets the new clock increment to $d(1-f)$. Also require the writing event to leave the total local cost on each outgoing edge unchanged. There is a unique extra carrier cost

$$
\boxed{E(f)=d(f-f^2/2)},\qquad
\frac{d(1-f)^2}{2}+E(f)=\frac d2 . \tag{3}
$$

Both costs are nonnegative. This is an explicit conversion rule in the adopted null units. It requires the stated local charge shares and compensation. The carrier spectrum is part of the device. The value of $d$ used to set that spectrum stays fixed after launch. A single uncompensated missing carrier gives unequal paths as soon as $f>0$.

The write changes $T$ at $(10,8)$ by $-df$ and leaves its $F$ unchanged. The field $U$ is unaffected by this interaction. Every later clock edge remains future-directed through the readout. Indeed (2) writes each outgoing deviation as a combination of the two incoming deviations with coefficients $(1+\rho)/2$ and $-(1-\rho)/2$, whose absolute values add to one. Thus every clock-step error stays below or equal to $d/4$, smaller than $1/81.5$.

## 3. Where the hidden record appears

The receiver uses $S=(16,0)$, $R=(17,1)$ and $L=(17,-1)$ in a diamond whose top is $(18,0)$. Its report is available at tick **18**. The first altered clock path reaches $R$ exactly. Neither $S$ nor $L$ has yet felt it. The carrier moving to smaller $x$ crosses the same incoming edge $SR$. On the front (2) has only one changed input each time. Put

$$
c=\prod_{n=10}^{16}\frac{64+n}{64+n+1/2},\qquad e=\frac{1}{80.5}.
$$

The clock increment on $SR$ is $e-cdf$. On $SL$ it is $e$. Measure $G=F_R-F_L=\sigma_R-\sigma_L$ by comparing the incoming scale increments at the common future. The base and the common vacuum term cancel. With $\zeta$ the difference of the wave terms in (1),

```math
\begin{aligned}
G-\zeta
&=\frac{(e-cdf)^2-e^2}{2e}+d(f-f^2/2)\\
&=K f+H f^2,\qquad
K=d(1-c),\quad H=\frac d2\left(\frac de c^2-1\right).
\end{aligned} \tag{4}
```

The model grants calibrated access to the two incoming log-scale increments. In the smooth conformal metric the corresponding observable is a difference of null redshifts for equally normalized comoving references. Along a longitudinal null ray the covector component $p_t$ is conserved because the time derivative of the conformal factor contracts with the null norm. The comoving frequency is $e^{-\sigma}|p_t|$. Implementing that calibration with microscopic hardware would require further physics.

## 4. Why the bounded addition law appears here

For general nondecreasing positive area factors $a_i$ at successive edge midpoints, $d_i=h/a_i$, put $\rho_i=a_i/a_{i+1}$ and $b_i=(a_{i+1}-a_i)/(a_{i+1}+a_i)$. The transfer is $c=\prod (1+\rho_i)/2$. Two successive bounded changes compose exactly as

$$
b_{02}=\frac{b_{01}+b_{12}}{1+b_{01}b_{12}},\qquad
\frac de c^2=\prod_i\frac{1}{1-b_i^2}.
$$

Thus $H\ge0$ and $K>0$ if there is any strict expansion. The conversion of record size into scale contrast is then strictly increasing, with inverse error amplification at most $1/K$. For static area $c=1,d=e$, and the contribution is identically zero. This concerns the particular compensated write. The original wave can still gravitate, and the carriers still contain the word.

The bounded composition is an identity of ratios for **every** field curvature. It cannot select $q=-1$. Moreover equal total expansion need not give the same readout. A single fourfold expansion has excess factor $25/16$. Two doublings have factor $81/64$. Timing information in the intermediate records matters even if the net bounded change agrees.

## 5. What can be decided

Take $J=65536$, angular period $P=0.008$, first word $j$, $f=j/(4J)$ and estimate of the earlier angle $4Pf$. Use the [quantum readers](Gate.md) with tolerances $10^{-5}$ radians at each angular reading and $5\cdot10^{-7}$ in log contrast. The angle range proven below keeps good outcomes away from the periodic seam. Invert (4) on $[0,1/4]$, clipping out-of-range measured contrasts to the two endpoints of its model range. Here $K>0.00060$. Each nonnegative wave term is below $2.5\cdot10^{-8}$ by the 0.1 length bound and the maximum chord at $q=-2$. The difference is bounded by the same number. The first angle reconstruction error is at most

$$
10^{-5}+\frac{4P(5\cdot10^{-7}+2.5\cdot10^{-8})}{K}<3.8\cdot10^{-5}.
$$

Divide the measured late turn by the reconstructed earlier turn. A zero denominator or an unmatched ratio is an invalid result.

| Field label | True ratio | Inferred ratio including all three errors |
|---|---:|---:|
| $+1$ | 0.697–0.705 | 0.686–0.717 |
| $0$ | 0.545–0.547 | 0.534–0.558 |
| $-1$ | 0.444–0.449 | 0.434–0.459 |
| $-2$ | 0.374–0.381 | 0.364–0.391 |

The intervals are disjoint. At $v=6$ each of $q=0,-1,-2$ attains the exact same late turn 0.0017 by varying $\alpha$. Thus a late-angle-only classifier cannot achieve this guarantee. [Follow the interval derivation](Enclosure.md) or examine the [independent whole-ring replay](ring_results.txt). The readout uses the geometry and the late turn, with no access to the encoded word. The result is conditional on the detector law, the known launch class and directions, the timing and the target family.

# One moving reader starts and collects 8,192 clocks

**R68 | Daniel John Murray | A conditional graph result**

[Earlier continuous exchange](../../R67/Inside-ChargeTransfer/Autonomous.md) · [Sign program](../../R67/Inside-ChargeTransfer/README.md) · [Site generator](../../R67/Inside-Recoil/Volume/README.md) · [Interval calculation](check.py) · [Results](results.txt) · [Lean steps](Front.lean) · [Compiler](Lean-log.txt)

A reader leaves the first cell carrying a superposition of three instructions. At each site it writes the instruction and starts a waiting clock. On its way home it stops the clocks and clears the instructions. The first cell receives the answer. All this happens under **one time-independent graph Hamiltonian**. The incoming clocks can have different positions and rates. A round trip brings a phase home even when charges have changed places.

**Theorem in this model.** With the settings below, reading the first cell at any graph time in $[9.76,10]$ distinguishes the three candidate internal kinetic laws with probability of a wrong or blank answer below $5.99\times10^{-9}$. The same bound allows us to count a residual instruction or a carrier outside its returned state as a failure. For each specified matched pair the probability of finding transferred charge exceeds $0.8625$. These are unconditional marginal bounds. No location or completion test is needed to select trials.

The new ingredient is an actual quantum variable for progress along a return route. Even a packet spread over thousands of writing events can work. In the comparison solution, clocks evolve for a duration set by the distance **between** two encounters with that packet. We pay for a very long rail in a fixed graph with a given time, degenerate idle stores, prepared matter and prescribed couplings. Section 6 shows why most of the rail energy cost survives even after optimizing the energy zero. The estimate concerns a single run. It gives no density bound compatible with gravity.

## 1. Writing and retrieving with local links

Take the $32\times16\times16$ grid, $n=8192$. Follow a row snake in each plane, reversing the plane route on alternate layers. Number the resulting nearest-neighbor path $i=1,\ldots,n$. Match sites $1,2$ then $3,4$ and so on, all immediate neighbors. Install a rail of positions $x$ from $-1$ to $11$ with step $d=2^{-84}$. Write $z=2^{-15}$ and place the events at

```math
 \xi_i=(i-1)z,\qquad \zeta_i=9+(n-i)z,\qquad x_*=9+n z=9.25.
```

All are rail points. The outward track visits the cells in increasing order, waits along a long segment in the last cell, then uses a separate track in reverse order. Assign each segment after an event to its receiving cell, with the initial and final segments at cell 1. Crossing to the next cell requires an edge of the grid. All other hops are internal to a cell.

One particle on the rail carries a trit. Each cell has a blank instruction slot plus three states indexed by $j=-1,0,1$. Cell 1 also has a separate blank output slot with three possible answers. Let $F_{jK}=e^{2\pi i jK/3}/\sqrt3$ for the same three labels. For an oriented hop **into** $x$, the link unitary $U_x$ does the following.

1. At $\xi_1=0$, apply $F$ to the trit initially in $|0\rangle$, then write cell 1. At every $\xi_i$ write by swapping blank and $j$ in that cell conditional on trit $j$. This copies basis labels coherently.
2. At $\zeta_i$ apply the inverse write for that site.
3. At $`x_*`$ apply $F^\dagger$ to the trit and transfer its state to the blank answer slot, leaving the trit in $|0\rangle$. The isometry $|j,\mathrm{blank}\rangle\mapsto |0,j\rangle$ extends to a unitary, for example by swapping each indicated pair.
4. Elsewhere use identity. A backward hop always applies the adjoint.

The rail term is
$$
 H_{\rm rail}=\frac{i}{2d}\sum_x |x\rangle\langle x-d|\otimes U_x
                   +\text{Hermitian conjugate},
$$
summing over existing links. This is the one-particle sector of hopping between neighboring modes, with operations on the particle and the visited cell only. A particle straddling two locations does not trigger a global switch.

The reference is local to cell 1. Even if each write has a different fixed phase for each label, the inverse removes it, provided that gates preserve those labels and use reciprocal phases. This is a calibration assumption. A systematic extra return phase $e^{2\pi i j/3}$ on even one link would report the ideal flat case as $+1$. The sign of an unknown matter law is identifiable here relative to a specified apparatus.

## 2. Matter, clocks and the Hamiltonian

We give all settings to fix the comparison. Put $h=1/8$, $u=s/h$ and $G=1/f_K(s)^2$ with $f_{-1},f_0,f_{+1}=\cosh,1,\cos$ on $|u|\le6$. Extend $G$ constantly past each endpoint. Thus $`0<G\le2`$. Set $a=0.194196295451$, $t=1.013532743907$ and $R(v)=v^2(3-2v)$. Use these [earlier controls](../../R67/Inside-ChargeTransfer/README.md).

- The three functions $b_j$ vanish for $|u|\le1/4$.
- They all equal $aR(4|u|-1)$ up to $|u|=1/2$.
- For $1/2<|u|<2$ take $`(-aw,aw\,\mathrm{sgn}(-u),aw)`$ in label order, with $w=1$ for $`t<|u|<t+3/4`$ and $w=-1$ otherwise.
- For $2\le |u|\le3$ use $aR(3-|u|)$, then zero.

Define

```math
 D(u)=1-b_j(u)^2G(hu),\quad y=-3+\int_{-3}^u\sqrt{D(v)}\,dv,\quad
 L_j(s)=\int_{-3h}^{s} b_j(s'/h)G(s')\,ds',\quad
 M_{ij}=\exp(iq_i L_j(s_i)).
```

Position $y$ is common to the labels for fixed $K$. Its transformation is used in the proof. All initial packets are on the incoming side where $y=u$ independent of $K$.

Take charge levels $q_i=0,1,2$, $p_i=-i\partial_{y_i}$, $A_i=\sqrt{p_i^2+h^2 q_i^2G(s_i)}$, $`k=h\,2^{52}`$, and arbitrary fixed rates $r_i\in[r_-,r_+]=[0.999,1.001]$. The site Hamiltonian is $r_i k I$ with a blank instruction and $`r_i M_{ij}A_i M_{ij}^*`$ with label $j$. Thus a waiting packet is stationary. The energy assigned to waiting packets and the complete degeneracy of the idle generator are engineering assumptions.

Use $g(u)=\cos^4(2\pi u)$ on $|u|\le1/4$ and zero elsewhere. Write $g_i=g(u_i)$ times the projector onto a filled instruction at site $i$. Let $v=|11\rangle$, $w_c=(|02\rangle+|20\rangle)/\sqrt2$, $J=i(|w_c\rangle\langle v|-|v\rangle\langle w_c|)$. Couple the clocks and charges by
$$
 V=\lambda\sum_{\rm pairs}g_i g_l J_{il}
       +\frac18\sum_{\rm edges}g_i g_l,\qquad \lambda=128\pi/35.
$$
This respects total charge. At contact $L_j$ is constant across the participating sites, so on a common filled label $V$ commutes with $M_j=\prod_i M_{ij}$. This works during partial activation because an inactive endpoint removes its coupling.

Add the site, interaction and rail terms, plus the scalar $1/d+n(\lambda/2+3/8)$. The interaction has norm at most $n(\lambda/2+3/8)$ and the rail has norm at most $1/d$. The diagonal sum of positive site operators is self-adjoint on the direct sum of its block domains. The bounded remaining terms give a self-adjoint positive generator. Even though the individual gates can exchange energy, this complete time-independent graph conserves its energy.

Start with all slots blank, one unit charge per site and normalized clock packets proportional to
$$
 e^{iky_i}\sin^3\left(\pi(y_i-c_i+0.02)/0.04\right),
 \quad |y_i-c_i|\le0.02,\quad c_i\in[-4.51,-4.49],
$$
zero elsewhere. Initially the reader has real amplitudes $`\sqrt d\,f(x)`$, where

```math
 f(v)=\sqrt{16/(5\ell)}\,\sin^3(\pi(v+1/2)/\ell),\quad
 -1/2\le v\le-1/4,\quad \ell=1/4,
```

and zero elsewhere. Its entire support is in the first cell. The expectation of the imaginary hopping term is zero. In this energy convention the total initial expectation is $\sum_i r_i k+1/d+n(\lambda/2+3/8)<1.935\times10^{25}$.

## 3. Follow the particle instead of assuming a schedule

Let $W_x=F^\dagger$ on the carrier for $x<0$, then recursively $W_x=U_x W_{x-d}$ starting at zero. Conjugate by the block diagonal $W$. The hopping becomes the centered difference $-i\nabla_d$ with zero exterior values. In this frame start the carrier in $F|0\rangle$ and hold all slots blank. This subspace tensored with arbitrary matter is invariant. Indeed, each $W_x$ maps that subspace onto the state of the instructions after the indicated prefix. Before launch and after return the matter is idle. Elsewhere each label block activates exactly

```math
 I(x)=\{i:\xi_i\le x<\zeta_i\}.
```

Consequently the exact dressed generator, after dropping the scalar shift and $\sum_i r_i k$, acts in each label by

```math
 -i\nabla_d+
 M_j\left[\sum_{i\in I(x)}r_i(A_i-k)+V_{I(x)}\right]M_j^* .
```

Here $V_I$ uses just the edges with both endpoints in $I$. All backtracking is included. This change of basis is an identity for the Hamiltonian, never a claim that individual quantum paths move only forwards.

Define a **comparison** using the continuous route coordinate. Starting with the matter state above at $x=-1$, solve
$$
 i\Phi'(x)=B(x)\Phi(x),\qquad
 B(x)=\sum_{i\in I(x)} r_i(p_i-k)+V_{I(x)} .
$$
It is unitary and piecewise a translation with a bounded matrix potential along its characteristics. A clock coordinate advances at rate $r_i$ only between its two encounters. Compare the dressed state at time $\tau$ with the three blocks
$$
 \Psi_j(x,\tau)=\frac{\sqrt d}{\sqrt3} f(x-\tau) M_j\Phi(x).
$$
It agrees exactly initially. The sum $d\sum_x f(x-\tau)^2$ equals one for every $\tau\in[0,10]$. Indeed $\ell/d$ is an integer larger than three and the nonconstant Fourier harmonics of $\sin^6$ cancel on those equally spaced samples across one period, including any offset. Endpoint values vanish. The translated support stays away from the rail ends.

If $-i\nabla_d$ were $-i\partial_x$ and the active $A_i$ replaced by $p_i$, the comparison would solve the equation exactly. The derivative of the envelope accounts for $i\partial_\tau$ and $-i\Phi'+B\Phi=0$. The next section pays for **both** discrepancies without approximating the write unitaries.

Every final coordinate satisfies $y_i\ge-4.53+r_-(9-(n-1)z)>4$. Hence the outgoing $M_j$ differ only by a phase fixed by total charge $n$. With $T_K=\tanh,\mathrm{id},\tan$ respectively, the relative phases are $j\phi_K$ with

```math
 \phi_K=2an\{2[T_K(h(t+3/4))-T_K(ht)]-T_K(2h)+T_K(h/2)\}.
```

This follows by integrating the middle sign-changing interval. The common outer pieces cancel and the odd label-zero middle piece integrates to zero. The rounded settings give $\max_K|\phi_K-2\pi K/3|<\eta=1.32\times10^{-11}$. At every $\tau\in[9.76,10]$ the full comparison support is past $`x_*`$. Undoing the change of basis there applies $F^\dagger$ and transfers the answer to the first cell, within norm $\eta$ of the desired output.

## 4. Error certificate

Write $\Delta_i=p_i-k$. For each order $l=1,2,3$ the derivative of $V_I$ in one coordinate has norm at most $m_l=(\lambda+6/8)(8\pi)^l$. This uses the degree bound and the unit slope $du/dy$ on the support of $g$. After removing the carrier wave, the initial derivative bounds are $(3\pi/0.04)^l$ by the two harmonics of the envelope. The elapsed contact time per coordinate is at most $t_0=0.58$ since $`(0.5+0.04)/r_-<t_0`$. The contact interval includes variation over the packet.

Differentiating the translated equation in that coordinate gives unitary homogeneous evolution, with sources from the derivatives of $V_I$. The first three source bounds are $m_1$, $2m_1 d_1+m_2$, $3m_1 d_2+3m_2 d_1+m_3$ using the bounds at the elapsed contact time. Integrating in succession as in [the continuous exchange proof](../../R67/Inside-ChargeTransfer/Autonomous.md) yields $`\|\Delta_i^l\Phi\|\le d_l`$, with
$$
 d_1=3\pi/0.04+m_1 t_0,\quad d_2=d_1^2+m_2 t_0,\quad
 d_3=d_1^3+3d_1m_2t_0+m_3t_0.
$$
Switching at fixed $x$ contributes no distributional derivative in $y_i$. These bounds are in the unshifted frame, so they never differentiate the jumps of $b_j$.

For $W_i=h^2 q_i^2 G\le8h^2$ the identity
$$
 (A_i+k)(A_i-p_i)=\Delta_i^2+W_i-(A_i-k)\Delta_i
$$
holds on the comparison states. Use $`\|(A_i+k)^{-1}\|\le1/k`$ and apply $(A_i+k)(A_i-k)=2k\Delta_i+\Delta_i^2+W_i$ to $\Delta_i\Phi$. The site residual is at most
$$
 \delta=[3d_2+8h^2+(d_3+8h^2d_1)/k]/k .
$$
The regularity just obtained suffices since the potential in $A_i^2$ is bounded. The kinetic discrepancy summed over active sites costs at most $n r_+\delta$ in norm per unit time.

Between events $`\|\Phi'\|\le C_1=n(r_+d_1+7)`$ and $`\|\Phi''\|\le C_2`$ where
$$
 C_2=n^2(r_+^2 d_2+14r_+d_1+49)+nr_+m_1 .
$$
Expand $B^2$, using $`\|V_I\|<7n`$ and commuting one momentum through $V_I$. Mixed derivatives have norm at most $d_2$ by Cauchy–Schwarz in the joint Fourier variables. At each switch the one-sided derivatives differ by at most $J_0=r_+d_1+\lambda+6/8$ because only one active site changes.

For $f$ and its first two derivatives use the respective supremum bounds $4,160,6500$. Thus the smooth second derivative bound for $f(x-\tau)\Phi(x)$ is $C=4C_2+320C_1+6500$. At a grid point compare the centered difference to the right derivative. Each one-sided increment has Taylor remainder at most $d^2 C$ because every switch lies on the grid. The centered residual is at most $dC$ plus half the derivative jump. We conservatively use $4J_0$ at each of the $2n$ switch points. The launch Fourier operation and final transfer introduce no extra derivative jump in this frame. Summing with weight $d$ in squared norm and using $12+d<16$ gives a discretization cost at most $4dC+4J_0\sqrt{2nd}$ per unit time.

By unitary variation of constants the norm distance up to time 10 is at most
$$
 E=10(nr_+\delta+4dC+4J_0\sqrt{2nd})<7.737\times10^{-5}.
$$
Projecting onto any departure from the correct answer, cleared instructions and returned carrier trit gives loss at most $(E+\eta)^2$. The same reasoning allows the entire carrier wave packet to be compared with its specified outgoing shape at that time. The clocks, charges and rail have been spent in the experiment. Clearing the instruction slots does not restore them.

**Two robustness checks.** First, replace $f(x)$ initially by $f(x-\sigma)$ for any unknown offset $|\sigma|\le0.1$. The support still starts at the first cell before any event. The same sampling identity and derivative bounds hold. For $9.86\le\tau\le10$ the support of the translated comparison has passed $`x_*`$ for every offset. The decision and transfer bounds are unchanged. The price estimate in §6 uses the original centered preparation.

Second, exact stationarity of the waiting packets can be relaxed. For example, add $\beta_i\tanh(y_i)$ to each idle block with $\sum_i|\beta_i|\le10^{-7}$. This leaves the total Hamiltonian positive, since each idle energy is much larger. Variation of constants then adds at most $10^{-6}$ in norm by time 10. For this variant insert $E+10^{-6}$ for $E$ in the decision and transfer bounds. This is a tolerance on the **sum** of idle disturbances across sites.

## 5. Exchange survives unequal rates

Inside the contact window $u=y+\mathrm{constant}$, with the same offset for both members of a pair. Its magnitude is below $3(1-\sqrt{1-2a^2})<0.12$. Both contact profiles along characteristics therefore lie in $`4<x<5.5`$, while all sites are active. Their arguments are affine there, with slopes in $[r_-,r_+]$. Since matched sites were written one step apart, their separation in this interval is bounded by
$$
 0.06+5.5(r_+-r_-)+r_+z<\rho=0.073.
$$
For the two profiles $g_i,g_l$, interpolate linearly between the affine arguments. The fundamental theorem of calculus and Cauchy–Schwarz, then changing variables using slope at least $r_-$, give

```math
 \int(g_i-g_l)^2\,dx\le \rho^2 B_g/r_-,
 \quad B_g=\int (g')^2=5\pi^2/4.
```

Each squared norm lies between $A_g/r_+$ and $A_g/r_-$, with $A_g=\int g^2=35/256$. The only charge rotation acting on this pair in the comparison is generated by $J$. Other pair rotations commute and the scalar links contribute only a phase along each characteristic. Thus the angle obeys

```math
 \lambda(A_g/r_+-\rho^2 B_g/(2r_-))\le
 \theta=\lambda\int g_i g_l\,dx\le\lambda A_g/r_- .
```

The interval crosses $\pi/2$. Let $b$ be the smaller sine of its endpoints. The norm in the $02,20$ sector is at least $b$ after averaging over initial positions. Angular translations and the carrier gates commute with this projector. The actual probability is at least $(b-E)^2>0.8625$ for each pair separately.

## 6. Speed, price and what remains

Let $X$ be position on the rail. With oriented hop norms bounded by $J_h$, $`\|i[H,X]\|\le2dJ_h`$ by the weighted shift norm. Our value $J_h=1/(2d)$ bounds the mean speed along the rail by one. Propagation can have exponentially small tails outside that speed. For $a_0>0$ the norm growth of $e^{a_0 X}\psi$ is bounded by $2J_h\sinh(a_0d)$ times its norm. This follows from the anti-Hermitian part of the conjugated hopping, since the diagonal terms commute with $X$. For initial support $X\le x_0$ this gives
$$
 \Pr(X\ge R)\le\exp[-2a_0(R-x_0)+4\tau J_h\sinh(a_0d)] .
$$
The outward rail spacing between cells is $z$. Unit rail speed corresponds to $1/z=32768$ cells per graph time along that section. This estimate controls propagation of the reader alone.

There is a necessary cost for this route. The root answer is blank at all positions before $`x_*`$ in the exact invariant subspace. With failure probability at most $\epsilon$, the final mean position is at least $`x_*(1-\epsilon)-\epsilon`$ since $X\ge-1$. The initial mean is $-3/8$ by reflection. Consequently

```math
 J_h\ge\frac{x_*+3/8-(1+x_*)\epsilon}{2d\tau}.
```

At $\tau=9.76$ this requires over 98.6% of the chosen hopping strength for this spacing, starting mean, route and deadline.

**Energy above the bottom of the spectrum.** Consider any positive Hamiltonian $H=D_0+T+T^\dagger$ with $D_0$ diagonal in rail position and $T$ a forward one-step shift of norm at most $J_h>0$. For a normalized state of finite energy let $Z=\langle T\rangle$ and $\mathcal E=\langle H\rangle$. Twisting the state by $e^{i\theta X/d}$ preserves the diagonal form domain and its expectation, while rotating $Z$ through an arbitrary phase. Positivity for every twist forces $\langle D_0\rangle\ge2|Z|$. Moreover $`v=d\langle X\rangle/d\tau=2d\,\mathrm{Im}\,Z`$, by the bounded commutator. Hence

```math
 \mathcal E\ \ge\ 2(|Z|+\mathrm{Re}\,Z)
 \ \ge\ 2J_h\left(1-\sqrt{1-(v/(2dJ_h))^2}\right).
```

For the second step, at fixed imaginary part $b$ the smallest allowed real part is $-\sqrt{|Z|^2-b^2}$ and $r-\sqrt{r^2-b^2}$ decreases as $r$ increases from $|b|$ to $J_h$. Apply this at a time when the speed reaches at least the required average. Energy is constant. The same argument applies after subtracting the spectral infimum because this preserves positivity and changes only $D_0$.

With the chosen $J_h=1/(2d)$, reaching the stated reliability by $9.76$ therefore requires energy **above the spectral infimum** exceeding $0.834/d$ or $1.613\times10^{25}$ in graph units. The construction uses over $2.32\times10^{26}$ positions. A coarser rail, a different route or other dynamics might cost much less. These bounds are specific to the route and signal constraints.

The result removes externally scheduled launch, copy, exchange, erase and decoding gates during the run. A common graph time, specific initial packets, engineered local couplings and a readout window remain. The phase is a property of a three-law matter experiment. Deriving its timing, momentum constraints and usable resource density from a local gravitational dynamics remains open.

## Reproduction

Run **python check.py** with python-flint (tested with 0.9.0). The script checks the discrete route and event placement, analytic constants, interval phase errors, transfer and loss bounds and the energy inequality at 192-bit precision. It uses no simulation of the full Hilbert space. Compile **lean Front.lean** in the project Mathlib environment. The nine formal statements cover the dressed hop, reciprocal cancellation, centered difference and its error, overlap, projection estimates and algebra for the route and energy costs. The operator analysis and propagation estimates above are written proofs.

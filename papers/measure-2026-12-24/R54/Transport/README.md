# Moving the shares on positive-mass trajectories

**R54 · An elastic exchange construction at probe order**  
[Exact checks](check.py) · [Travel and energy bounds](results.txt)

**Result.** In the stated background, carriers with conserved comoving momentum divided by rest mass $q=5/4$ can deliver every share and return the receiver's qubits coherently. A local equal-mass collision can transfer the full recoil while implementing SWAP on the two trajectory slots. With ideal forward contacts, degenerate internal states and trajectories independent of the signs, the transport leaves the predicted bit distribution unchanged. The sharp common momentum threshold for the two deadlines lies between 1.0485 and 1.0490.

This model treats motion by classical timelike trajectories and qubits by quantum mechanics. It grants exact contacts on private channels. A gravitating version with finite beam density needs additional matter equations. We show what its background costs and where the single-fluid calculation must stop.

## 1. Route a traveling state without discarding a copy

Each hub, A and B, has a station at each $\ell j$ relative to itself, $\ell=1/400$ and $`j\in\{-8,\ldots,8\}^3`$. The side of the periodic cube is $1/5$. Of 4913 shares at each hub, the central one stays home. The farthest distance is $R=\sqrt3/50<0.03465$.

On every noncentral route put a blank moving slot on a radial line through the two endpoints. It is already moving at launch. Choose its initial position by tracing the geodesic back from its first contact. Empty outgoing slots continue freely after their second contact. The carriers have positive rest mass $M$ in energy units $H_0$ and exactly degenerate labels. Give every slot, including resting ones, the same mass.

| Event | Operation |
|---|---|
| $z=1/4$ | Each hub swaps its distributed register wires into independent outbound moving slots. |
| Before $z=3/4$ | Each moving slot swaps with a blank site register and leaves blank. |
| $1\le z\le2$ | B's fixed sign acts through its resting sites. |
| $2\le z\le3$ | A's correlated receiver signs act through their resting sites. |
| $z=3$ | Each outer A site swaps into a fresh inbound blank crossing that site. |
| Before $z=19/4$ | Each returning slot swaps into its original, now blank hub register. The hub can decode after $z=5$. |

These are $3(4913-1)=14736$ moving slots and 29472 two-body contacts. In a basis state the two outward swaps implement $(a,0,0)\mapsto(0,0,a)$ in hub, moving, site order. The return implements the inverse with a fresh traveler. By linearity, the map holds with arbitrary entanglement with other sites and the wave. The traveling blanks carry no copy away. The final state on A's hub wires and their reference is exactly the one on the sites after sensing, including whatever decoherence the field already caused. A fixed common phase on the whole map is harmless.

### Local recoil

Use the local orthonormal frame at a meeting. If $p$ is the moving four-momentum and $r=(M,0,0,0)$ the resting one, postulate the elastic channel
$$
 (p,a),(r,b)\longmapsto (r,a),(p,b)
$$
for the two **bodies**, with internal labels unchanged on the bodies. Both outputs are on shell. Each impulse is the negative of the other and energy is conserved at the event. In the **moving and resting slots**, the labels have undergone SWAP. A launch transfers the incoming blank's kinetic energy to the body carrying the qubit. A stop gives that energy to a departing blank. There is no hidden momentum sink. The set of occupied four-momenta continues straight through. In the point trajectory description the endpoint terms in the divergence of the summed particle stress cancel. Kinetic evolution is proportional to the identity on the label space.

The channel is an ideal collinear, spin-independent elastic exchange. It must have unit probability and a label-independent phase, or an error bound must replace those assumptions. A track here means a private species or port with specified partners. Intersections with unrelated routes do nothing. The kinematics alone do not produce such selectivity, a microscopic scattering potential, a localized quantum wave packet, or thousands of independent simultaneous ports at a hub.

## 2. Why this speed works, including the repeated-contact test

Write $v=b^3$, $h=1+2/v$, $z=(v-1+2\log v)/3$. For a free massive geodesic the comoving momentum is conserved by translation invariance. Its spatial momentum in the material rest frame is $M q/b$, its energy is $M\gamma(b)$ with $\gamma=\sqrt{1+q^2/b^2}$, and its local speed is $q/\sqrt{b^2+q^2}<1$. Its radial comoving travel is

```math
 D_q(z_i,z_f)=\int_{b_i}^{b_f}\frac{b}{b^3+2}\frac{q}{\sqrt{b^2+q^2}}\,db .
```

The integrand strictly increases with $q$. The condition for a common ratio and straight paths, ignoring later repeat contacts, is

```math
 \min\{D_q(1/4,1),D_q(3,5)\}\ge R .
```

Equality permits a zero-slack arrival. The outward leg works at $q=1$, while the return reaches less than 0.033356. The return brackets in the [replay](results.txt) put the threshold in $(1.0485,1.0490)$.

At $q=5/4$, outward travel by $z=3/4$ exceeds 0.03862 and return travel by $z=19/4$ exceeds 0.03591. Even delaying the nominal inbound departures to $z=3+1/16$ would still give more than 0.03785 by 5. This last alternative supplies a possible guard interval, separate from the displayed schedule.

**A faster choice can cause a second swap.** The shortest nonzero period is 0.2. For either leg with first contact at $z_c$, each designated contact has no earlier or later repeat through $z=11/2$ if
$$
 D_q(0,z_c)+R<0.2,\qquad D_q(z_c,11/2)<0.2 .
$$
Indeed the first expression bounds the distance from launch to the later contact, the second the distance from the earlier contact to the end. For $z_c=1/4$ the bounds are below 0.056 and 0.189. For $z_c=3$ they are below 0.1982 and 0.0462. The claim stops at the finite readout horizon. Indefinite reuse would require separate ports or a contact disable mechanism.

The checks bracket the scale by $z=(b^3-1)/3+2\log b$ with the positive log series in $(b-1)/(b+1)$ and geometric remainder. Both factors of the travel integrand decrease for $b\ge1$. Inward right sums and outward left sums on 4096 intervals, rounded with integer square roots, give rational bounds. The code also traces each distinct register wire. No simulation of exponentially many amplitudes is required for the permutation identity.

## 3. What is paid for

As an example take $M=10^6$ and $\mathcal A=10^{44}$. Counting two resting slots per leg, including spare slots, the energy of the private hardware at any $b\ge1$ is at most

```math
 14736\,M(2+\sqrt{1+q^2}) < 5.4\times10^{10}.
```

The physical momentum decreases as $1/b$. Free travel exchanges work with the expanding background. There is no requirement that its proper-frame kinetic energy be constant. The estimate includes the moving blanks before and after the contacts. It excludes other control hardware and any mechanism realizing the elastic channel. The energy is sign-independent, yet a finite collection of point masses generally produces inhomogeneous and anisotropic stress. Its total energy alone cannot bound the local metric.

### A homogeneous stress comparator

To isolate the gravitational issue, replace the point stress of each moving slot by a tagged smooth density of integrated rest mass $M$ on a cold stream with the same velocity. A compact example is proportional to $(1-r^2/\sigma^2)^6_+$ with $\sigma=\ell/4$ and a $C^5$ join. Add untagged matter of the same velocity to fill the rest of a uniform stream. Both parts translate identically on this homogeneous background. The ratio of peak to spatial mean is
$$
 \frac{(1/5)^3}{4\pi\sigma^3(1024/45045)} < J=115000000 ,
$$
so the complement is nonnegative. Give the stream total rest mass $JM$ and add five streams of equal mass and speed to complete the directions $\pm e_i$ in an orthonormal triad containing the route. Treat both resting slots similarly with uniform dust. Zero net flux and isotropic pressure follow by summing the six momentum dyadics. This comparison regularizes the stress. It does **not** implement a common qubit interaction throughout a finite packet.

Put $`W=14736\,JM`$ and $t=q^2/b^2$. In the energy-density units where the unladen background is $\rho=h^2$, the added homogeneous matter has
$$
 E=W(6\gamma+2),\qquad
 \rho_c=\frac{E}{\mathcal A v},\qquad
 p_c=\frac{W}{\mathcal A v}\frac{2t}{\gamma}.
$$
Each moving stream contributes spatial stress equal to energy density times the velocity dyadic. Equivalently $p_c=-d(v\rho_c)/dv$. The positive pressure survives counterpropagation. Here $E<2\times10^{19}$.

* **Keep the old fluid.** The new background has $H^2=h^2+\rho_c$, with $\rho_c/h^2\le E_{\max}/(8\mathcal A)<2.5\times10^{-26}$ since $vh^2\ge8$. The travel budgets change by at most that fraction, well inside the margins above. For a fixed mean-one sign source $R=\pm\eta h^2 f/2$ in the spatial mean, with the original volume-dependent coefficients, the bare relative phase becomes $`-\mathcal A\eta\int f h/H\,dz`$. Using $\int f=0$, $\int|f|=1/8$ and $1-(1+x)^{-1/2}\le x/2$ gives $|\beta|\le|\eta| E_{\max}/128$. With $\eta_A=1/(6000\sqrt{\mathcal A})$ and $\eta_B=46/(3\sqrt{\mathcal A})$, the replay bounds these angles by $2.6\times10^{-9}$ and $2.4\times10^{-4}$ radians. B's sign is fixed in each run. Its own phase cannot by itself bias A. The estimates concern only the bare source term in this homogeneous comparator.
* **Keep the old background.** One can instead specify a different residual fluid $\rho_f=h^2-\rho_c$, $p_f=-1+4/v^2-p_c$. This pays exactly for the streams from the original background energy. It obeys the work law. To check its admissibility here put $w=4/v+8/v^2$, $w_c=\rho_c+p_c$ and $`L_c=-v\,dp_c/dv`$. Then $0\le L_c\le5p_c/3$, $w_c/w\le E_{\max}/(3\mathcal A)$ and $L_c/w\le5 E_{\max}/(36\mathcal A)$. For $1\le v<13$,
$$
 \frac{dp_f}{d\rho_f}
 =\frac{[2/(v+2)]w-L_c}{w-w_c}\in(0,1).
$$
Also $\rho_f+p_f>0$ and $\rho_f-p_f=2+4/v-\rho_c+p_c>0$. Thus the retuning is consistent at background level through the readout. The streams still have independent perturbations.

## 4. Where the conclusion stops

**Changing labels.** If material energy includes $R_0(Y)S$ and pressure is computed at fixed $S$, the local energy equation gains $R_0 D_\tau S$ when the label changes. The prescribed pulse and its first derivatives vanish at the contacts where a sign is deposited or removed. In the ideal schedule this added term is zero, even for the swap at $z=3$. During each active window the signs stay on their material sites. A contact inside a live window requires an explicit energy exchange. An exactly timed departure at the trailing edge has no margin against an early hit.

**Gravity.** A six-stream stress is isotropic only on the chosen homogeneous solution. In a perturbed geometry streaming matter can develop flux and shear. A finite gravitating version cannot simply use the single-fluid scalar wave equation unchanged. With fixed smooth masses, profiles, finite observation interval and $\eta=O(\mathcal A^{-1/2})$, the added normalized stress is $O(\mathcal A^{-1})$. It drops out of the first-order field equations in the small parameter $\mathcal A^{-1/2}$. A regular response then gives a mixed source–carrier action of order $E_{\max}/\sqrt{\mathcal A}$. This is perturbative order counting. It supplies no uniform constant for singular worldlines, shrinking packets or arbitrarily many carriers. A branch-dependent miss, delay, recoil or motional phase can leak information even with degenerate labels.

**Stopping rule.** Use the unchanged probe prediction only for sign-independent paths and verified contacts outside the active windows, with no extra branch record. For a finite implementation, require a bound on the change in the field and transport channels. If each local contact differs from its ideal channel by at most $\delta$ in half diamond norm, including arbitrary references, their total contribution to any decision probability is at most $29472\delta$ by telescoping. Add separately the error from motion, clocks, initial state and field dynamics. A uniform error of $3.39\times10^{-11}$ per contact would suffice for a budget of $10^{-6}$ for contacts alone. No such fidelity is derived here. In particular, the travel margins establish neither transverse capture nor conservation of coherence on a fluctuating metric. Those remain conditions on a physical implementation.

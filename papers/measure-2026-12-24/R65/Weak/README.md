# A weaker drive can still write the three labels

**R65 · Homogeneous evolution with a shrinking interaction**  
[Earlier return theorem](../../R64/Return.md) · [Revised material](../../R64/Sound/README.md) · [Quantum packet estimates](../../R64/Packet/README.md) · [Calculations](check.py) · [Results](results.txt) · [Lean](Weak.lean) · [Compiler log](Lean-log.txt)

A large apparatus can lose coherence if each of its waves remembers even a little about which level moved. One response is to let each level move less. Would that also destroy the wanted phase? In the nonlinear homogeneous model the phase can survive at the cost of a still larger apparatus.

There are two results. The first lets the drive amplitude in the R64 construction approach zero **at any rate**. It needs an estimate uniform in the amplitude. The second removes almost all of the engineered interaction if the amplitude decreases sufficiently fast. Both retain the R64 gravity and matter inputs, compactly continued Weyl prescription, coherent initial state and final Fourier measurement. Neither includes the stress of quantized spatial waves.

## 1. Set-up and resource scale

Use the notation of [Return §§1–5](../../R64/Return.md) with the revised material of [Sound §3](../../R64/Sound/README.md). The volume variable runs from 1 to 2. Set
$$
 s=V-1,\quad F=(1-s)^3,\quad L=1/16,\quad M=15/16,\quad \eta=1/256,
 \qquad U=M+LF+\eta s^2 .
$$
Define zero-strength time and the drive window by
$$
 d\tau=\frac{dV}{R_0},\qquad R_0=V\sqrt{3VU},\qquad
 H=s^4(1-s)^6,\qquad z=H(s-c),
$$

```math
 b=\tfrac32 VF s^2,\qquad g=V^{4/3}\tau^2,\qquad
 c=\frac{\int Hs b\,d\tau}{\int H b\,d\tau},\qquad
 R=\int z g\,d\tau,\qquad g_0=\frac{3R}{2\pi}.
```

Time starts at zero. All integrals cover the whole experiment unless indicated. Thus $`\int zb\,d\tau=0`$. The [enclosures](results.txt) give $c\simeq0.407443822537$, $`R\simeq6.445047232194\,10^{-7}`$ and $`g_0\simeq3.077283376393\,10^{-7}>0`$. The scale $R$ is a moment, distinct from the rate $R_0$.

Let $\epsilon>0$ be the known initial scalar momentum and winding strength. Take $K=-1,0,1$, $|\beta|\le1$ and the same bias $\beta\epsilon^4$ as in Return. The amplitude $a>0$ can now depend on $\epsilon$. In the equations below $O(\cdot)$ bounds hold independently of $K,\beta$ and the two sufficiently small positive parameters.

The calibrated scale in either construction is
$$
 h=\hbar_{\rm eff}/\mathcal V=\gamma(a)\epsilon^4,
 \qquad \gamma(a)=g_0 a+O(a^2).
$$
Here $\mathcal V$ is total initial coordinate volume, distinct from the relative volume $V$. Write $v_K=3^{-1/2}\sum_{j=-1}^1 e^{2\pi iKj/3}|j\rangle$. The conclusions concern the norm distance of the final joint state to $v_K\otimes\Phi$, for some normalized packet $\Phi$ that can include a common phase. **The packet is allowed to depend on the actual $K$ and $\beta$.** The apparatus and read basis do not. The probability of a wrong memory result is bounded by the square of this distance.

If an additional independent collection of $O(1/h)$ modes has individual branch overlap deficits at most $C a^2$, their product modulus loses at most $O(a^2/h)=O(a/\epsilon^4)$ by the product inequality. Choosing $a=o(\epsilon^4)$ makes this bound vanish, and requires $\mathcal V/\hbar_{\rm eff}\gg\epsilon^{-8}$ in the sense of a diverging ratio. This is a sufficient modulus estimate given its hypotheses. A sum of many small phases can remain important, and a bath that changes the background equations can change the signal itself.

## 2. The full designed interaction at every small amplitude

Keep the cyclic construction of Return with the revised $H,U$ above. In particular use the corrected isotropic Hessian $3V(LF+\eta)+2\epsilon^2 V^{4/3}$. For

```math
 G(l)=\tfrac12\int g(e^{-2lz}-1)\,d\tau
```

solve $G(-a)+G(a+t)=2G(-t)$ as before and set $\Delta=G(-a)-G(-t)$, $\gamma=3\Delta/(2\pi)$.

**Claim.** For all sufficiently small $a,\epsilon>0$ the norm distance is

```math
 O(\sqrt a\,\epsilon+\epsilon^2).
 \tag{1}
```

In particular the original bound with a term $\epsilon^3/\sqrt h$ can be replaced. That old term can be large because every packet moves compared with the flat reference. What matters for a memory read is the separation of the levels in the **same** trial.

### Regularity at zero drive

The slope is $G'(0)=-R<0$ and $G''(0)>0$. The tilt equation has derivative $3G'(0)$ in $t$ at the origin and zero derivative in $a$. The implicit function theorem gives a smooth $t(a)=O(a^2)$, positive for small positive $a$ by strict convexity and negative slope in $t$. Thus $\gamma'(0)=g_0$. The three cyclic drive vectors satisfy

```math
 n_j=a\,d_j+O(a^2),\quad
 d_{-1}=(1,0,-1),\quad d_0=(0,-1,1),\quad d_1=(-1,1,0).
```

The apparent singularity of $n_j/|n_j|$ is removable on the positive side by normalizing $n_j/a$ instead. The speed and acceleration in Return §5 can use $a|n_j/a|$ for a smooth extension across zero. The branch corrections and their phase-space derivatives vanish at $a=0$. All constructions have uniformly bounded derivatives of any fixed order for small parameters on a common compact tube. The positive root there follows by continuity from $VU>0$ at the undriven zero-strength path. Use fixed smooth cutoffs equal to one near these paths.

### A comparison of actual trajectories

Multiply the curvature and bias terms **inside the radicand** by a common $\lambda\in[0,1]$. Write $Z_j=(q_j,p_j)$ for the actual classical trajectory including both shape coordinates and the scalar pair, and $`Z_{j,*}`$ for that branch at $\lambda=0$. The star trajectory is exactly the prescribed flat unbiased one. At exit $`Z_{j,*}`$ and its action are common to all levels.

The perturbing radicand is
$$
 W=\tfrac12\epsilon^2 V^{4/3}e^{-2x_1}(f_K(\sigma)^2-1)
          +\beta\epsilon^4 b x_1.
$$
On the trajectories $\sigma=O(\epsilon)$ by smoothness and its zero value at $\epsilon=0$. This also gives $\partial_a\sigma=O(\epsilon)$ uniformly. There $W=O(\epsilon^4)$, its gradient is $O(\epsilon^3)$ and its Hessian $O(\epsilon^2)$. The gradient bound holds after one total $a$ derivative along these curves, since a derivative hitting $\sigma$ supplies the factor $\epsilon$. All these estimates survive multiplication by the smooth reciprocal root factor in $\partial_\lambda\mathcal H_j$.

The variational equation in $\lambda$ has bounded linear coefficients, forcing $O(\epsilon^3)$ and zero initial data. Differentiating that equation in $a$ gives the same forcing order since the differentiated coefficients are bounded and the forcing has the derivative estimate just proved. The finite-interval integral inequality therefore gives

```math
 \partial_\lambda Z_j=O_{C^1(a)}(\epsilon^3),\qquad
 Z_j-Z_{j,*}=O_{C^1(a)}(\epsilon^3).
```

The subscript includes one derivative in $a$ at fixed $\epsilon$. The trajectories coincide at $a=0$ for every $\lambda$. Since the star endpoints also coincide for every $a$, pair differences **at exit** are $O(a\epsilon^3)$, including their $\lambda$ derivatives.

### The endpoint term in the phase

Write $\delta$ for branch $j$ minus branch $l$ and an overbar for their arithmetic mean. Use the action and anchored carrier of [Packet §4](../../R64/Packet/README.md). The phase numerator when expressed in the same frame is
$$
 B_{jl}=\delta S-\bar p\cdot\delta q
$$
at exit. A prime here means differentiation in $\lambda$. Variation of the action with common initial data gives exactly

```math
 B_{jl}'=-\int_1^2 \delta[(\partial_\lambda\mathcal H)(V,Z)]\,dV
       +\delta p\cdot\bar q'-\bar p'\cdot\delta q .
 \tag{2}
```

This follows by expanding $\delta(p\cdot q')$. The endpoint terms are $O(a\epsilon^6)$ even though the common momentum itself is much larger. Comparing actions alone would lose that cancellation.

Evaluate the integrand first on $`Z_{j,*}`$. The replacement of $Z_j$ by $`Z_{j,*}`$ costs $O_{C^1(a)}(\epsilon^6)$ per branch by integrating the gradient of $\partial_\lambda\mathcal H_j$ along their connecting segment. On the segment both $\sigma$ and its $a$ derivative are still $O(\epsilon)$. At the star trajectory the reciprocal root before the perturbation is $1/R_\epsilon$ in the derivative of the Hamiltonian. Its change from the added $\lambda W$ contributes $O_{C^1(a)}(\epsilon^8)$ after multiplication by $W$. Expanding $f_K^2=1-K\sigma^2+O(\sigma^4)$ and replacing the flat rate and time by their zero-strength values costs $O_{C^1(a)}(\epsilon^6)$. Hence

```math
 \int_1^2 (\partial_\lambda\mathcal H_j)(V,Z_j)\,dV
 =\epsilon^4\int\!\left[-\tfrac K2\,g e^{-2l_j z}
                         +\beta b l_j z\right]d\tau
   +O_{C^1(a)}(\epsilon^6),
```

where $l_j$ is the first component of $n_j$. At $a=0$ the remainders coincide, so **their difference costs $O(a\epsilon^6)$**. Since $B_{jl}(0)=0$ at $\lambda=0$, integration of (2) gives
$$
 B_{jl}(1)=\epsilon^4 K(j-l)\Delta+O(a\epsilon^6),
 \qquad
 \frac{B_{jl}(1)}{h}=\frac{2\pi K(j-l)}3+O(\epsilon^2).
$$

### Quantum error

Apply the packet approximation of Packet §4 to each **actual** trajectory with the same launch Gaussian. Its error is $O(\sqrt h)$ uniformly. The terminal Gaussian envelopes, with their continuously transported scalar phases, coincide at $\epsilon=0$ by the focusing calculation in Return §5. They also coincide at $a=0$ for every $\epsilon$ because the Hamiltonians then agree. Bounded mixed derivatives give pair differences $O(a\epsilon)$ in norm. The displacement of the two carriers in scaled units is $`O(a\epsilon^3/\sqrt h)=O(\sqrt a\,\epsilon)`$. Expressing one packet in the other's frame uses the symmetric displacement operator of Packet §4, with exactly the phase $B_{jl}/h$ above. Its translation and modulation bound thus gives (1), taking the actual level zero packet as the common factor. This argument never compares quantum states across different candidate laws.

## 3. A simpler interaction when $a=o(\epsilon^4)$

In this regime no matching of the branch centers or focusing of their spreads is needed. Use just one fixed forcing function. Write dots for $d/d\tau$ and put

```math
 A=3V(LF+\eta),\qquad w=\ddot z+A z,\qquad
 C_j(V,x)=-a\,w(V)\,d_j\cdot x,\qquad \gamma(a)=g_0 a .
 \tag{3}
```

Here $C_j$ is the added term inside the radicand. It is smoothly cut off outside a fixed tube as above. It and its first volume derivative vanish at both endpoints. There is no dependence of $w$ on the launch strength, the unknown curvature or the bias. At $\epsilon=0$ this is precisely the first derivative in amplitude of the full interaction times $a$ near the origin. Indeed $C_j^0=O(a^2)$, $`C_j^1=-a\,w d_j+O(a^2)`$ and $C_j^2=O(a^2)$ there in the notation of Return §3.

**Claim.** The norm distance for (3) is
$$
 O\left(\sqrt h+\frac{a}{\sqrt h}+\epsilon^2+\frac{a^2}{h}\right)=o(1).
 \tag{4}
$$
For instance $a=\epsilon^6$ gives $O(\epsilon)$ at a cost of order $\epsilon^{-10}$ in volume per action unit. The error constants include inverse powers of the small $g_0$, so this says little about performance at a fixed launch strength.

Follow the actual trajectory **at zero drive**, retaining $K,\beta$. Its rate $R_{\rm act}=V\sqrt{3\mathcal D_{\rm act}}$ relative to $R_0$ is $1+O(\epsilon^2)$, and $\sigma=\epsilon\tau+O(\epsilon^3)$. To see this, smoothness and the symmetry $\epsilon\mapsto-\epsilon,(\sigma,P)\mapsto(-\sigma,-P)$ give even shape variables of order at most $\epsilon^2$, odd scalar variables of order $\epsilon$, and no linear change in the rate. The scalar force is $O(\epsilon^3)$. At zero shape the flat winding force cancels on the trace-free plane. The remaining shape forcing there is $O(\epsilon^4)$, hence $x,p_x=O(\epsilon^4)$ by the bounded variational coefficients over a finite interval. Expanding the force one order further gives

```math
 \ddot x+A x=-\epsilon^4(Kg+\beta b)\,T_1+O(\epsilon^6),
 \qquad T_1=(1,0,0)-(1,1,1)/3.
```

In fact the winding correction in the radicand is $-K\epsilon^4g e^{-2x_1}/2+O(\epsilon^6)$ on the path, so its negative shape gradient is $-K\epsilon^4g T_1+O(\epsilon^6)$. The flat winding Hessian times $x$ and the clock corrections to the shape equation are $O(\epsilon^6)$. Rate estimates hold also after a time derivative by smooth dependence.

Integrating by parts twice using $z=\dot z=0$ at both ends and $d_j\cdot T_1=-j$ gives

```math
 \int w\,d_j\cdot x\,d\tau
 =\int z\,d_j\cdot(\ddot x+A x)\,d\tau
 =\epsilon^4 j K R+O(\epsilon^6).
```

Thus the bias cancels at leading order. No motion of the apparatus needs to be prescribed to the actual solution.

Use a single quantum packet built on this undriven trajectory. Multiply it in branch $j$ by the phase from integrating the negative generator difference at its center divided by $h$. Taylor expansion in $a$ gives the terminal phase

```math
 \frac{a}{h}\int_1^2 w\,d_j\cdot x\,\frac{dV}{R_{\rm act}}+O(a^2/h)
 =\frac{2\pi K j}{3}+O(\epsilon^2+a^2/h).
```

After removing that scalar the Hamiltonian difference acts on the common packet with norm $O(a\sqrt h)$ by the degree-zero Taylor estimate of Packet §2, since the compact symbol difference is $O(a)$ with all needed derivatives. The unforced packet residual is $O(h^{3/2})$. Integration in the exact unitary frame and division by $h$ give (4).

### Local material check

For both constructions the material contribution tends smoothly to the unforced material as the amplitude tends to zero. At $a=\epsilon=0$ and zero shape, with polarizations and directions as in Sound, the stiffness for $d=v\cdot n$ is
$$
 \mathcal K=(6LV^2(2-V)+2\eta V^2)d^2+
       3(LF+\eta)(1/2+d^2/6).
$$
It lies between $3\eta/2$ and $0.62$ by $V^2(2-V)\le32/27$. The inertia $U-VU_V$ is at least $M-4\eta>0.92$. Compactness of the directions and the volume interval, plus continuous dependence, gives positive subluminal frozen speeds on the nearby actual diagonal histories for sufficiently small $a,\epsilon$. This is a local classical check. It does not control the coupled metric and elastic field evolution.

## 4. Integer winding without loss of accuracy

For fixed $\hbar_{\rm eff}>0$, period $2\pi m/\epsilon$ and nominal amplitude $a$, take the nearest positive integer $m$ to

```math
 m_*=\left(\frac{\hbar_{\rm eff}}{(2\pi)^3\epsilon\gamma(a)}\right)^{1/3}.
```

Then $`m_*\to\infty`$. Set $\gamma_m=\hbar_{\rm eff}/[(2\pi)^3\epsilon m^3]$ and choose $a_m$ by $\gamma(a_m)=\gamma_m$. Since $\gamma'(0)=g_0>0$, this is well defined near zero and $`a_m/a=1+O(1/m_*)`$. For (3) simply take $a_m=\gamma_m/g_0$. Rebuilding with $a_m$ preserves any proposed shrinking rate up to a factor tending to one. The calibrated volume formula is then exact. No single fixed apparatus realizes this limit.

The [script](check.py) encloses $c,R,g_0$ with interval Taylor integration as in the earlier moment check, using coefficients through 16 and a box enclosure for order 17. It repeats with 96 and 128 boxes. A separate floating-point calculation integrates the actual undriven nonlinear equations in variables $x_1/\epsilon^4,p_{x,1}/\epsilon^4,\sigma/\epsilon,P/\epsilon$ and the normalized first phase derivative for all three laws and three biases. The observed maximum error falls by about four on halving $\epsilon$. These tests concern the carrier and calibration. The [Lean file](Weak.lean) checks endpoint and integration-by-parts derivative identities, calibration algebra and scale reductions. The uniform trajectory estimates and quantum propagation argument are written mathematics.

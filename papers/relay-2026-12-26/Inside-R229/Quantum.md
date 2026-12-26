# When the record changes the wave

**Daniel John Murray · The Bounded Observer · R229 · Finite detector in a semiclassical gravity model**

[Guide](README.md) · [Interval and matrix calculations](quantum.py) · [Replay](quantum.txt)

A wave writes a phase into matter. The same coupling changes the wave's frequency. A tag can therefore lose its phase information to the wave it was measuring. Does enough information remain in the tags alone to distinguish two gravitational histories?

**Yes in a specified model, with an important limit on increasing the size of the detector.** We quantize eight wave amplitudes, prepare 45 active two-level tags in three groups, evolve them together and let their joint stress expectation drive the metric. The density of the material itself ends the write. On the specified initial data the tags discriminate two gravitational laws with probability above 99% under either law at a total material count of 3,072. At count 768 the bound is above 97%. The output correlations enter the result. Independent errors on the three groups would give a different calculation.

A second result concerns the cost of a larger coherent group. In this family the wave's ability to distinguish the tag branches sets a threshold proportional to the **square root** of the material count. Above it, enlarging the coherent groups can erase virtually all the information available in the tags even as their fractional disturbance to the mean geometry goes to zero.

The system uses the usual Schrödinger equation and Born rule for a finite set of oscillators and spins, with **one classical metric**. Geometry responds to the quantum expectation of stress, including correlations between the wave and the record. The calculation excludes branch-specific metrics, inhomogeneous fluctuations and quantized gravity. There are no laboratory data. Each oscillator has an infinite-dimensional Hilbert space. The homogeneous truncation and the coherent initial resources are physical assumptions.

## 1 · What is compared

Use the flat spatial torus, paired waves and diluting material of the six-direction R228 example. The two candidate metric actions have scalar curvature functions $f_E(R)=R$ and $f_F(R)=R-R^2/10$ in the dimensionless equations below. These are a separate test from the squared curvature **pseudoscalar** correction studied elsewhere in R229. Both models in this paper have vanishing curvature pseudoscalar on the chosen geometry.

Write the dimensionless metric as $dT^2-h_{ab}(T)dy^ady^b$ with coordinate periods $2\pi$. Use $+---$ signature, $K=\tfrac12 h^{-1}\dot h$, $`\Theta=\mathrm{tr}\,K`$, $V=\sqrt{\det h}=u^3$, $n=1/(2V)$. Dot means differentiation in $T$. Define $W(u)$ as one for $u\le23/16$, zero for $u\ge3/2$ and $1-3s^2+2s^3$ with $s=16u-23$ in between. This is a specified response to the density $n$, calibrated at the initial $n_0=1/2$. The variable $u$ is a convenient parameter along expanding solutions. No external signal switches the interaction during the run.

The wave modes are two real homogeneous amplitudes and six standing pairs, with each pair restricted to $A_j(\cos(k_j\cdot y),\sin(k_j\cdot y))$. The six covectors are the three coordinate vectors and their three pairwise sums, while $k_0=k_1=0$. Each pair contributes just one oscillator in this truncation. Its summed square is spatially constant, its net momentum vanishes, and its gradient stress contains $A_j^2 k_j k_j^T$. Write $\omega_j=k_j^T h^{-1} k_j$.

Use units with $\hbar=c=\kappa=1$. To realize count $N$ on the entire torus choose length scale $L$ with $L^2(2\pi)^3=2N=M$. Physical time and the spatial metric are $LT$ and $L^2 h$, the physical density is $n/L$, and the bare particle mass, wave mass and coupling are each $1/L$. The coefficient of the fluid's $n^{4/3}$ term is $0.3/L^{2/3}$ and that of the negative curvature-square term in $F$ is $L^2/10$. The oscillator kinetic action then has coefficient $M V/2$. This scaling compares a family of materially different systems in fixed gravitational units.

Use three groups of $m=15$ active tags. Each group starts in the coherent superposition of its two states with all spins up or all down, with equal real amplitudes. Denote their signs by $\sigma_i=\pm1$, $s=\sum_i\sigma_i$ and $x_s=ms/N$. The remaining $N-3m$ material carriers have only the common half-strength interaction. Treat the groups as homogeneous internal degrees of freedom. This does not model coupling to 45 distinguished point particles.

The dimensionless wave and interaction Hamiltonian in sector $s$ is

$$
 H_s=\sum_{j=0}^7\left[
 \frac{\hat\Pi_j^2}{2M V}+
 \frac{M V}{2}\left(1+\omega_j+n(1+x_s W)\right)\hat A_j^2
 \right].
$$

Here $[\hat A_i,\hat\Pi_j]=i\delta_{ij}$. The common material rest and compression energies contribute to gravity. They add the same phase to all sectors and are omitted from $H_s$. The interaction energy alone is $(N+msW)\sum_j\hat A_j^2/2$. Thus exactly the same operator that writes the relative phase changes the wave potential. The entire joint Hamiltonian is diagonal in the eight spin strings, with four different conditional wave evolutions. There is no projection onto a classical spin string during the write.

## 2 · The wave state and its gravity

Initially $h=I$ and $K$ is isotropic on the expanding constraint branch. The initial wave functions are normalized Gaussians

$$
 \psi_j(A)=(M/\pi)^{1/4}
   \exp[-M(A-a_j)^2/2+iM v_j(A-a_j)] .
$$

Set $a=(1,0.6,0.4,\ldots,0.4)$, $v_0=1/4$ and $v_2=v_3=v_4=0$. All three pair-sum velocities equal $v_z$. Let

```math
 (v_1,\sqrt3 v_z)^T =
 \begin{pmatrix}\cos\gamma&-\sin\gamma\\\sin\gamma&\cos\gamma\end{pmatrix}
 (-0.18,0.2\sqrt3)^T.
```

The rotation is unknown in $[-1/5,1/5]$ radians and may differ under the two laws. It preserves total initial kinetic energy. The packets have nonzero width and the calculation includes the energy of these widths.

For each oscillator and each spin sector solve

$$
 \dot F_s=D_s/V,\qquad
 \dot D_s=-V\left(1+\omega_j+n(1+x_sW)\right) F_s,\qquad
 F_s(0)=1,\quad D_s(0)=i .
$$

The mode index is implicit. The identity $\mathrm{Im}(\bar F_s D_s)=1$ ensures $F_s\ne0$. For $`\mathcal L_j(w)=a_j\mathrm{Re}\,w+v_j\mathrm{Im}\,w`$, the packet centre and its momentum divided by $M$ are $b_s=\mathcal L_j(F_s)$ and $p_s=\mathcal L_j(D_s)$. The two needed moments are

$$
 X_{sj}=b_s^2+\frac{|F_s|^2}{2M},\qquad
 Y_{sj}=\frac{p_s^2+|D_s|^2/(2M)}{V^2}.
$$

Average over $s=-3,-1,1,3$ with weights $(1,3,3,1)/8$, denoted by brackets. For operators diagonal in the spin strings these weights follow from orthogonality. Off-diagonal coherences will be essential for reading. Define

$$
 X=\sum_j\langle X_{sj}\rangle,\quad
 Y=\sum_j\langle Y_{sj}\rangle,\quad
 Z=\sum_j\langle x_s X_{sj}\rangle,\quad
 S=\sum_j\langle X_{sj}\rangle k_j k_j^T,\quad
 G=\mathrm{tr}(h^{-1}S),\quad B=0.3 n^{4/3}.
$$

The total density, material pressure and trace are

```math
 \begin{aligned}
 \rho &= n+B+\tfrac n2(X+W Z)+\tfrac12(Y+X+G),\\
 p_f &= B/3-\tfrac n6 u W' Z,\\
 \tau &= n+\tfrac n2[X+(W+u W')Z]-Y+G+2X .
 \end{aligned}
```

The pressure term follows by differentiating the material energy per particle at fixed quantum state, using $n\partial_n u=-u/3$. Although $\langle x_s\rangle=0$, generally $Z\ne0$. Replacing $Z$ by zero would discard a part of the feedback. To check conservation, differentiate the wave moments using the two oscillator equations. The contribution of the changing amplitudes to the derivative of the interaction cancels their extra force in the kinetic energy. The derivative of $W$ contributes the stated pressure. With $P=p_f I+(Y-X-G)I/2+h^{-1}S$, this gives $\dot\rho+\Theta\rho+\mathrm{tr}(KP)=0$.

The metric is now solved with this state. In the initial basis the permutation symmetry gives one eigenvalue along $(1,1,1)$ and a repeated one transverse to it. Use $i_\pm$ for the two eigenvalues of $h^{-1}$, $d=K_+-K_-$ and $S_\pm$ for those of $h^{-1}S$. Put $q=f_R$, $p=\dot q$. With $R=-2\dot\Theta-\Theta^2-\mathrm{tr}(K^2)$ the metric equations are

```math
 \begin{aligned}
 \dot i_+&=-2i_+(\Theta+2d)/3,&\dot i_-&=-2i_-(\Theta-d)/3,\\
 \dot\Theta&=-[R+(4\Theta^2+2d^2)/3]/2,&
 \dot d&=(S_+-S_--p d)/q-\Theta d,\\
 \dot u&=u\Theta/3,&
 q(\Theta^2-d^2)/3+\Theta p+(qR-f)/2&=\rho .
 \end{aligned}
```

In $E$ use $q=1,p=0,R=-\tau$. In $F$ use $R=5(1-q)$, $\dot q=p$, $\dot p=(\tau+R)/3-\Theta p$, with $q(0)=1,p(0)=0$. In both cases $\Theta(0)=\sqrt{3\rho(0)}$. Conservation and the trace and shear equations propagate the last constraint. The code checks it at every step boundary. The matter affects gravity and gravity affects the conditional quantum evolution throughout the write.

## 3 · Read the tags and ignore the waves

For two spin sectors $s,r$, let $C_{sr}=\langle\psi_r|\psi_s\rangle$ be the overlap of the full outgoing wave states. This is the off-diagonal multiplier in the spin density matrix. Once $u\ge3/2$, every branch sees the same wave Hamiltonian, so the full matrix of overlaps remains fixed while the gate stays off. The geometry may keep evolving. No measurement of an outgoing oscillator or external timing of the write is needed.

The following formula supplies both the phase and its loss of contrast. For one oscillator define

```math
 \begin{aligned}
 \delta b&=(b_s-b_r)/2,\qquad \delta p=(p_s-p_r)/2,\\
 \zeta_s&=D_s/F_s,\quad Z_1=\zeta_s-\bar\zeta_r,\quad Z_2=\zeta_s+\bar\zeta_r,\\
 \Gamma&=(\bar F_rD_s-\bar D_rF_s)/(2i),\\
 H&=\tfrac12\left[Z_1\delta b^2-
           (2\delta p-Z_2\delta b)^2/Z_1\right] .
 \end{aligned}
```

Then

```math
 C_{sr}=\exp\left[-\frac{i m(s-r)}{2}
        \int W\sum_j b_s b_r\,dT\right]
      \prod_j \left[\Gamma_j^{-1/2}\exp(i M H_j)\right].
```

Each factor has its own mode index. To verify the formula, the normalized Gaussian at time $T$ is

```math
 (M/\pi)^{1/4} F_s^{-1/2}
 \exp\left\{iM\left[
  (b_s p_s-a_jv_j)/2+p_s(A-b_s)+\zeta_s(A-b_s)^2/2
 \right]\right\}.
```

Substituting gives the Schrödinger equation because $\dot\zeta_s=-V(1+\omega_j+n(1+x_sW))-\zeta_s^2/V$. The square root is continued from one. Integrate the overlap by completing the square around $(b_s+b_r)/2$. Its centre term is $(b_r p_s-b_s p_r)/2$, whose derivative is $-V n (x_s-x_r)W b_s b_r/2$. Since $M V n=N$ this produces the displayed integral. The remaining exponential is the quadratic completion $i M H$. We verify $`\mathrm{Re}\,\Gamma>0`$ along all required paths to remove the square-root ambiguity.

### A majority of three correlated signs

Measure each group in its logical basis of equal superpositions of all up and all down. The sign observable has matrix element $`\langle -|X_i|+\rangle=\exp[i(m\,0.9745+\delta_i)]`$. Permit a separate unknown offset $|\delta_i|\le0.01$ radian per **logical group**. This is a total group analyzer error, not an allowance per constituent spin. Equivalently one can measure appropriate equatorial spin observables and multiply their signs to read each group. Choose $E$ on a positive majority.

The commuting majority observable is $(X_1+X_2+X_3-X_1X_2X_3)/2$. Define $`Q_{sr}=\exp[i m(s-r)\,0.9745/2]C_{sr}`$ and abbreviate $Q_{-1,-3},Q_{1,-1},Q_{3,1},Q_{3,-3}$ as $A,B_1,C,D$. Flipping one group connects adjacent sectors. Flipping all three connects a sector with its opposite. Summing the eight spin-string amplitudes gives the mean majority

$$
 J=\tfrac18\mathrm{Re}\left[
 (A+2B_1+C)\sum_i e^{i\delta_i}
 -D e^{i\delta_\Sigma}
 -B_1\sum_i e^{i(\delta_\Sigma-2\delta_i)}
 \right],\qquad \delta_\Sigma=\sum_i\delta_i .
$$

Hence the two conditional success probabilities are $(1+J_E)/2$ and $(1-J_F)/2$. This formula keeps the correlations from the shared waves. The calculation only needs the tags, with an analyzer convention, coherent preparation and access to those tags after the write. Transmission, storage beyond a possible recollapse and the cost of the reader are outside the model.

## 4 · Does the backreaction matter?

[The interval calculation](quantum.py) includes the packet widths, conditional wave recoil, quantum pressure correction and full overlap formula. The comparison below replaces all active couplings by their balanced value for a **passive** run with the same initial metric, matter, packet widths and total material count. The column $\Delta\Theta$ is active minus passive expansion at $u=3/2$. The middle columns are for $\gamma=\delta_i=0$.

| Total carriers | Law | Correct choice | $\lvert C_{3,-3}\rvert$ | $\Delta\Theta$ | Uniform success bound |
| ---: | :---: | ---: | ---: | ---: | ---: |
| 768 | E | 0.9933545 | 0.5950206 | $`+3.45\,10^{-6}`$ | $>0.97$ |
| 768 | F | 0.9871362 | 0.4604378 | $`-1.54\,10^{-7}`$ | $>0.97$ |
| 3072 | E | 0.9993923 | 0.8782111 | $`+2.16\,10^{-7}`$ | $>0.99$ |
| 3072 | F | 0.9990106 | 0.8236393 | $`-9.64\,10^{-9}`$ | $>0.99$ |

The last column covers **all** allowed rotations and analyzer offsets. The change in expansion is provably nonzero at the nominal points within the interval computation. It is tiny even when more than half the contrast of the most widely separated spin branches is lost. Using only the classical mean geometry to diagnose whether the measurement disturbed the wave would miss this.

The total count is for the whole reduced system. It is different from the sampled subvolume used for the independent-tag example of R228. This is a diagnostic experiment with two fixed gravitational functions and a single family of nuisance initial conditions. It gives no odds for either law in nature.

## 5 · A square-root threshold

There is a sharp scaling in this particular family. Keep the three groups, vary the number $m$ of aligned spins in each and let $N\to\infty$ with $\epsilon=m/N\to0$. Assume the limiting classical solution is regular through the switch with $u$ increasing and positive $q$. For each pair $s\ne r$,

$$
 -\log|C_{sr}|=
 \frac{2m^2}{N}\left(\frac{s-r}{2}\right)^2
        (\mathcal K+o(1)),\qquad \mathcal K>0 .
$$

Here the coefficient depends on the law and preparation. The criterion concerns coherence at the end of a fixed gate. It does not bound every possible detector.

**Proof.** In the $u$ parameter the piecewise smooth equations have smooth dependence on $\epsilon$ and $1/N$ on the regular interval. The two gate edges are fixed. The stress sums pair opposite sectors. Changing the sign of $\epsilon$ just exchanges their labels, so the common geometry differs from the passive solution at the same $N$ by $O(\epsilon^2)$. The limiting classical solution drops the packet corrections $O(1/N)$.

For a mode on the limiting geometry differentiate its trajectory with respect to the fractional loading $x$ at zero. Call the centre and momentum derivatives $b_x,p_x$. Then $(\delta b,\delta p)=\epsilon(s-r)(b_x,p_x)/2+o(\epsilon)$. The common geometric response has no first-order contribution to their difference. Write $\zeta=\xi+i\eta$ on that limiting mode, where $\eta=1/|F|^2>0$. The imaginary part of $H$ at the indicated order gives

```math
 \mathcal K=\sum_j\left[
 \eta\,b_x^2+\frac{(p_x-\xi b_x)^2}{\eta}\right].
```

It is strictly positive. The oscillator equations imply

$$
 \frac{d}{dT}(b p_x-p b_x)=-V n W b^2=-W b^2/2 .
$$
At least one wave begins with nonzero displacement and $W$ starts at one. The corresponding integral is strictly negative, so its two derivatives cannot both vanish at the end. Finally $|\Gamma|=1+O(\epsilon^2)$ by the Wronskian identity and smooth dependence. These prefactors contribute only $O(\epsilon^2)$ to the negative logarithm. The exponent uses $M=2N$, giving the claim.

Thus groups much smaller than $\sqrt N$ retain their visibility. Groups proportional to $\sqrt N$ lose a finite fraction. Groups much larger than $\sqrt N$ but still $o(N)$ lose every coherence **between distinct sectors**. Coherences between strings of the same sector survive, but those strings always have identical wave evolution. The limiting spin state in that regime is therefore the same under both laws. There are only eight logical strings. Entrywise convergence of their reduced matrices gives convergence in trace norm. No measurement of these tags alone can then perform better than a random guess in the limit at equal priors. Preserving visibility at a smaller group size is necessary for this strategy and does not guarantee that the two phases are distinct.

## 6 · Reproduction and limits

Run **python -B quantum.py** with python-flint 0.9.0, NumPy and SciPy. The [saved output](quantum.txt) gives the replay targets. The interval argument uses the following checks.

* Within each mode class, propagate $F,D$ as cubics in the branch variable $x$ modulo $(x^2-\epsilon^2)(x^2-9\epsilon^2)$. Evaluation gives exactly the four conditional evolutions. At the passive point only the value at zero is used. The polynomial representation allows subtraction of branches **before** evaluation, avoiding loss of their common leading term. For $(F_s,F_r)=(f+g,f-g)$ and $(D_s,D_r)=(l+h,l-h)$ the stable expression is $\Gamma=1-2\mathrm{Im}(\bar g h)-i\mathrm{Re}(\bar f h-\bar g l)$.
* The rotation interval is covered with eight boxes per law at 768 carriers and twenty at 3,072. Real-ball arithmetic uses 128 bits for the midpoint. The clock variable here is $u$. At each step of size $d$ a box $B$ is found strictly containing $Y_0+[0,d]F_{\rm rhs}([u,u+d],B)$. A first exit is then impossible by integration. Positivity of metric eigenvalues, expansion and $q$ is verified on this whole box. All steps end on or avoid the gate join.
* The Taylor polynomial takes coefficient $j+1$ from coefficient $j$ of the right side divided by $j+1$. Applying that recursion to the full time and state box gives a coefficient bound for the Lagrange remainder of order ten, with step $1/32$. The narrower nominal and passive runs use order thirteen at step $1/48$. The Wronskians, metric determinant relation and time constraint are checked for interval consistency at every step. In the readout, each single offset lies in the stated interval and any of the three-term signed sums lies in its triple. Each interval comparison uses the full enclosure.
* A second, floating-point calculation integrates the full spatial matrices in proper time, uses direct spin strings, and obtains the entire reduced density matrix from the Gaussian overlap integrals without the centre-phase identity. It checks success, outer coherence and expansion to $`2\,10^{-7}`$ at the four nominal points. This is a cross-check, separate from the interval proof.

The model projects onto a finite number of spatial modes at the Hamiltonian level. It does not establish that projection as an invariant quantum sector of the unrestricted field theory. A single shared metric sourced by an expectation is itself a physical hypothesis. The calculation tests a detector and two gravitational responses within that hypothesis. It does not show that a finite gravitating detector can be assembled from the starting assumptions alone or that quantum spacetime obeys this rule.

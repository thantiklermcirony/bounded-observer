# Will the bit outlast the journey?

**Daniel John Murray · The Bounded Observer · R239 · Analytical draft for review**

[Guide](README.md) · [Numerical checks](delay.py) · [Transcript](delay.txt)

## 1 · What has to survive?

There are three different questions about the R238 crossing.

* A classical wave can carry its sign past one point. We give the local observable and the resolution it needs.
* If information from the whole apparatus really is required, the fastest signals on the classical crossing backgrounds need comoving proper time of order $\sqrt{N\log N}$ to reach one reader. The coefficient, the finite crossover and the return time depend strongly on the apparatus.
* The autonomous two-pair comparator in the **reduced quantum theory** can finish its interference early. Its output can then be read as a classical bit any finite number of times, at arbitrarily late times. We give a failure bound independent of the wait and the number of reads. Keeping the pointer branches coherent until a signal arrives is unnecessary in this model.

The last claim goes beyond extending the fixed R238 reading window. It uses a freely escaping comparison packet with its small returning part removed. Neither the classical calculation nor the quantum calculation supplies a local field implementation of the collective exchange or a localized output port. We make no assignment of a classical light cone to a quantum superposition of geometries.

## 2 · The exact classical background and what a point can see

Use the R238 **Crossing** sector with $j=1$ or $2$ neutral pairs, one shared clock, one pointer and one circular reference per pair. The second choice is the classical matter sector underlying **Flag**, before the extra quantum exchanges. In area time,

$$
 ds^2=e^{2\sigma}((dt/b)^2-dz^2)-t(d\xi_1^2+d\xi_2^2),\qquad
 \sigma'=-\frac1{4t}+\frac{h_w+A/t}{b^2}.
$$

Set $\sigma(1)=0$, $0.95\le b\le1.05$, and take periods $2\pi,L,L$ with $L^2=\hbar N/(2\pi)$, fixed $\hbar>0$. The two arrays of each pair have the form $X=x(t)\otimes(\cos Nz,\sin Nz)$ and similarly for $Y$. The rotation $J$ acts on the first index. The pointer connection in a given copy is $`g_0(\chi)JX\,dR`$, with $g_0=(2\pi/3)\sin^4(\pi\chi)$ on $[0,1]$ and zero elsewhere. The conserved coefficient is

$$
 A=\tfrac12 p_\chi^2+\tfrac12\sum_{\ell=1}^j
 [(p_{R_\ell}-g_0 L_{x_\ell})^2+p_{S_\ell}^2],
 \qquad L_x=p_x\cdot Jx.
$$

Start before the pulse with $p_\chi=1$, $p_R=-p_S=\pm1$ in each pair. Then $A=j+1/2$. For $u=(\log t)/b$, $d\chi/du=p_\chi$. Within the pulse $p_\chi^2=1+2g_0\sum p_R L_x-g_0^2\sum L_x^2$. For $|L_x|=1/N$ this is uniformly $1+O(1/N)$, positive for $N\ge32$. Crossing the unit interval takes $1+O(1/N)$ in $u$. The clocks can finish a fixed pulse before a journey of growing duration.

Choose initial conditions per planar oscillator

$$
 x(1)=(a/N,0),\qquad p_x(1)=(0,m/a),\qquad
 a^2=2+\sqrt3,\quad m=\pm1
$$

and the opposite sign on its companion. Thus $L_x=m/N$ and the initial oscillator energy is $(a^2+a^{-2})/2=2$. These classical data match the initial charges and the wave energies **including vacuum** of the specified reduced quantum preparations. Matching two numbers does not identify states. With circular classical data $a=1$ the wave energy would be half as large.

The Noether current of the selected rotation has components $`j_\mu^{X}=\langle\partial_\mu X+g_0 JX\,\partial_\mu R,JX\rangle`$. Its spatial components vanish on this sector by orthogonality of the axial factors. For the unit comoving velocity $n=b e^{-\sigma}\partial_t$ the measured density is

$$
 n^\mu j_\mu^{X}=\frac{e^{-\sigma}}t L_x .
$$

Indeed $p_x=bt(x'+g_0JxR')$, and the axial factor has unit norm. If both fields are available at one event and their internal frames are aligned, the sign of $j^{X_1}\cdot j^{X_2}$ gives agreement. It survives a common reversal. There is **no full-volume causal lower bound for this ideal classical sign test**. Its density at launch is already only $1/N$. The reduced quantum charge is a collective mode operator. Its eigenvalue does not prescribe the fluctuations of a local current in a theory with the other modes restored.

## 3 · A uniform estimate through the journey

Rotate the first index to remove the temporal connection along each history. The components in these frames obey $(t x')'+t N^2x/b^2=0$ because the additional Hamiltonian motion is a common rotation of $x,p_x$ in each affected plane. In the following vector $`g=\sqrt t\,x`$ concatenate all $2j$ planes. With $E=4j$,

```math
 \begin{aligned}
 g''+\left(N^2/b^2+1/(4t^2)\right)g&=0,\\
 H=\tfrac12 b^2 |g'|^2+\tfrac12(N^2+b^2/(4t^2))|g|^2,\quad
 H'&=-b^2|g|^2/(4t^3),\\
 h_w=\tfrac12 b^2|g'-g/(2t)|^2+\tfrac12N^2|g|^2
 &=H-\frac{b^2}{4t}(|g|^2)' .
 \end{aligned}
```

Write $q^2=2ja^2/N^2$ and $H_1=E+b^2q^2/4$. Initial orthogonality gives $H(1)=H_1$. Then $|g|^2\le2H_1/N^2$ and $0\le H_1-H(t)\le b^2H_1/(4N^2)$. In the integral of $(|g|^2)'/t$ the final value with weight $1/t$ plus the interior values with weights $ds/s^2$ form a weighted average, from which the initial value is subtracted. Its absolute value is at most $2H_1/N^2$. Therefore with $k=E/b^2$, $p=A/b^2-3/4$,

```math
 \begin{aligned}
 \sigma_0(t)&=k(t-1)+(p+1/2)\log t,\\
 |\sigma(t)-\sigma_0(t)|&\le Q(t)
 =(t-1)\left(q^2/4+H_1/(4N^2)\right)+H_1/(2N^2).
 \end{aligned}
```

This is an estimate for the actual oscillating solution. The small integrated error uses the launch phase of the specified classical data. No average stress tensor replaces the equations.

## 4 · One event, with the pulse included

Suppose each site can supply a local signal on a common post-pulse slice $s$. A single comoving reader must be able to receive from every site. This is necessary, for instance, for a worst-case decision depending on every independently changeable input. It suffices for receiving any finite collection of such messages given ideal independent channels at light speed, arbitrary bandwidth and free processing. Take a fixed $s$, such as $s=e^{6b}$, and count the reader's time **from $t=1$**. Define

$$
 D=L/\sqrt2=\sqrt{\hbar N/(4\pi)},\qquad
 v(t)=\frac{e^{k(t-1)}t^p}{b},\qquad
 \tau(T)=\int_1^T e^{\sigma(t)}dt/b.
$$

The exact transverse speed limit is $e^\sigma/(b\sqrt t)$ at zero axial speed. It is multiplied by $\sqrt{1-b^2 z'^2}$ along a path with axial velocity $z'$. For the earliest area time $T_N$,

```math
 \begin{array}{ll}
 \text{Necessary at }T & T\ge s+b\pi,\qquad
 e^{Q(T)}\int_s^T v(t)\,dt\ge D,\\
 \text{Sufficient at }T & T\ge s+b\pi,\qquad
 e^{-Q(T)}\int_{s+b\pi}^T v(t)\,dt\ge D.
 \end{array}
```

The first line grants the transverse corner the full radial speed. For the second, each signal moves axially first, waits if needed, then travels across the square in shortest torus coordinates. The same proof allows a broadcast. Only an upper bound on what one point can learn follows from the size of its past cone without a hypothesis on the information carried there.

For fixed lower endpoint the integral of $v$ equals $(v(T)/k)(1+O(1/T))$. Substitute $x=k(T-t)$ and integrate $e^{-x}(1-x/(kT))^p$, expanding on the first half and bounding the exponential tail. Put $d=\log D$. At $T=O(\log N)$ the correction $Q(T)$ is $O((\log N)/N^2)$. Solving the two inequalities gives, uniformly over the indicated $b$ range,

```math
 \begin{aligned}
 T_N &= 1+\frac{d-p\log(d/k)+\log(bk)}{k}
       +O\left(\frac{\log d}d\right),\\
 \tau(T_N)&\sim D\sqrt{T_N}
 \sim b\sqrt{\frac{\hbar}{32\pi j}}\,\sqrt{N\log N},\\
 u(T_N)&=\frac{\log\log N-\log(2k)+o(1)}{b}.
 \end{aligned}
```

Substituting the proposed time into the log range leaves an error $O((\log d)/d)$, and its time derivative tends to $k>0$ for the leading range. Integrating the lapse amounts to using power $p+1/2$ in place of $p$. In particular, at this arrival the current density in Section 2 is asymptotic in magnitude to $1/(N b k D T_N^{3/2})$. Waiting makes an individual classical sample harder to resolve.

**The asymptotic regime can be far away.** Let $`a_*=s+b\pi`$ and $`\delta=D e^{Q(a_*+1)}/v(a_*)`$. If $\delta\le1$, monotonicity of $v$ yields $`a_*\le T_N\le a_*+\delta`$. With $j=2$, $b=\hbar=1$, $N=10^6$ and $s=e^4$, the extra area time is below $10^{-197}$, yet the leading elapsed proper time is about $10^{200.19}$ in these units. Here $u=4$ is the nominal Flag exit, with the finite R238 comparison error. Choosing $s=e^6$ to use the uniform memory estimate below raises that proper time to roughly $10^{1414.06}$. The lapse integral used for these numbers has multiplicative bounds $`e^{\pm Q(a_*)}`$ at $`a_*`$. An impressive coordinate speed can hide an enormous wait. These are model scales with the displayed normalization.

**A request and a reply.** As in the R237 cone argument, both the earliest possible arrival at the doubly opposite corner and the sufficient common turnaround time are $T_N+o(1)$. Over a bounded interval $r$ following either turnaround $a$, the exact transverse speed divided by $v(a)$ approaches $e^{kr}$ uniformly, with $v(a)/k\sim D$. At shortest axial separation $h$ the exponential comparison allows return distance

$$
 \frac{v(a)}k\sqrt{e^{2kr}+1-2e^{kr}\cosh(k b h)},\qquad r\ge b h.
$$

Indeed the map $(r,z)\mapsto e^{kr}(\cosh(kbz),\sinh(kbz))$ takes the comparison cone to a flat cone with transverse coordinates rescaled by $k/v(a)$. The straight causal segment lies in the future wedge and maximizes the allowed displacement. The hardest return has $h=\pi$ and distance $D$. Granting the corner the earliest return start bounds from below, and a common late start works for all sites. Thus with immediate replies allowed,

$$
 T_N^{(2)}-T_N\longrightarrow\log(2\cosh(kb\pi))/k,\qquad
 \frac{\tau(T_N^{(2)})}{\tau(T_N)}\longrightarrow2\cosh(kb\pi).
$$

For the two-pair normalization at $b=1$ the proper multiplier is about $8.22\times10^{10}$. These statements concern a comoving reader, fixed periods in the coordinates, and causal access. Accelerated clocks, dissipative storage and signal backreaction are separate questions.

## 5 · A memory estimate valid for every later read

Work now **only** in the R238 reduced quantum Flag model with $\epsilon=1/N$. In particular the two collective exchanges, the two-state memory and aligned initial pointer branches are supplied. They are not a derivation from the classical action. The projectors on the output bit are fixed and independent of $b$. Assume the zero free Hamiltonian of the memory and the same clock-dependent couplings as in Flag, with the last coupling ending at $\chi=2$.

**Claim.** For any finite list of read times with $u\ge6$, copy the flag in its record basis into fresh zero bits, without feedback. Include the flag and the condition $\chi>2$ at the final read. With the original R238 preparation the probability that any copy or the final bit is wrong, or the final clock has failed that condition, is at most

$$
 \min\left(1,\left[\frac{370}N+\frac{365}{N^2}\right]^2\right).
$$

There is no dependence on the last time or the number of reads. The statement includes a single read with an arbitrarily large delay. Tracing out a copy permits nonselective dephasing in the record basis. It does not allow an error that physically flips a recorded bit. These are ideal operations at a supplied port.

**Step 1. Finish the interference.** To exhibit the clock cost let $`0<w\le1`$ and take

$$
 f(y)=\sqrt{8/3}\sin^2(\pi y)\ \ (-1\le y\le0),\qquad
 F_w(\chi)=w^{-1/2}f((\chi+1)/w),
$$

with zero extension. The original choice is $w=1$. The incoming clock is $e^{i\chi/\epsilon}F_w(\chi)$. In the conjugated frame of Flag, after removing the rotor free energy, each sensing branch sees $P^2/2-\epsilon l g_0+\epsilon^2 g_0^2$, where $P=-i\epsilon\partial_\chi$ and $l=s_1m_1+s_2m_2$ is between $-2$ and $2$. Comparing with

```math
 e^{i(\chi-u/2)/\epsilon}\exp\left(il\int_{-\infty}^\chi g_0(v)\,dv\right)F_w(\chi-u)
```

leaves residual norm at most $\epsilon^2$ times

```math
 \tfrac12\|f''\|_2/w^2+2\|g_0\|_\infty\|f'\|_2/w
 +\|g_0'\|_\infty+3\|g_0\|_\infty^2 <49/w^2.
```

The bound follows by differentiation. Each term has the same estimate in every orthogonal branch. At $u=6$ the support is in $[4,5]$. The phase integral has reached $\pi/4$. For common initial alignment $a=\pm1$, each pair has become an exchange eigenstate of eigenvalue $-a m_j$ by the entrance quarter rotation and this phase. The last exchange-controlled operation flips the flag precisely when $m_1m_2=-1$. Undoing the frame change therefore gives norm error at most $294\epsilon/w^2$ relative to a factored vector with the correct flag and outgoing clock

$$
 \phi(y)=e^{i(y-3)/\epsilon}F_w(y-6).
$$

In the exterior $\chi>2$ the physical generator is just the free clock plus the common rotor energy on these branches. The wave and gravitational scalar phases can be evolved exactly and suppressed in this estimate. Applying the translating-packet estimate for the entire wait would produce an error growing with time.

**Step 2. Construct an exterior comparison for all future times.** Let $m(p)$ be one on $[3/4,5/4]$, zero outside $[1/2,3/2]$ and raised cosine ramps on the two remaining intervals. Here $m(p)$ denotes a cutoff, unrelated to the signs $m_j$. A rising ramp over width $h$ is $(1-\cos(\pi x/h))/2$ in its local coordinate $0\le x\le h$. Let $\alpha(\chi)$ rise the same way from zero to one over $[2,3]$. For elapsed clock time $r\ge0$ take

$$
 q_r=e^{-irP^2/(2\epsilon)}m(P)\phi,\qquad
 \Phi_r=\alpha q_r .
$$

This is an unnormalized comparison, with no physical filtering or postselection. Since $\alpha\phi=\phi$ and $|1-m(p)|\le16(p-1)^2$,

```math
 \|\Phi_0-\phi\|_2\le16\epsilon^2\|f''\|_2/w^2<365\epsilon^2/w^2.
```

In the transition strip $2\le\chi\le3$ and for $4\le y\le5$ the integral kernel for $P^a q_r$, $a=0,1$, acting on $\phi$ is

```math
 K_a=\frac1{2\pi\epsilon}\int p^a m(p)
 e^{i[(\chi-y)p-rp^2/2]/\epsilon}\,dp.
```

The phase derivative in brackets has magnitude $y-\chi+rp\ge1+r/2$. Integrate twice by parts. The ramps and their first derivatives join continuously, with both vanishing at the outer endpoints. Writing $M=p^a m(p)$, the three resulting terms have bounds from $|M''|$, $3r|M'|$ and $3r^2|M|$ divided by the second, third and fourth powers of that magnitude. Hence

```math
 |K_a|\le\epsilon B_a(1+r/2)^{-2},\qquad
 B_a\ge\frac{\|M''\|_1+6\|M'\|_1+12\|M\|_1}{2\pi}.
```

Take $B_0=(8\pi+21)/(2\pi)$ and $B_1=3B_0/2+8.5/(2\pi)$ using $`\|m''\|_1=8\pi`$, $`\|m'\|_1=2`$ and $`\|m\|_1=3/4`$. Since $`\|\phi\|_1\le1`$ and the strip has length one, the same upper bound works for the strip $L^2$ norm of $P^a q_r$.

**Step 3. Pay the entire future error once.** Multiplying by $\alpha$ keeps the comparison entirely outside the interaction. Its only new residual comes from the commutator with $P^2/2$. Divide the residual norm by $\epsilon$ for the unitary comparison estimate and integrate over the full half-line. The answer is bounded by

```math
 \int_0^\infty\left(\tfrac\pi2 B_1+\tfrac{\epsilon\pi^2}4 B_0\right)
 \frac{\epsilon\,dr}{(1+r/2)^2}
 \le\epsilon(\pi B_1+\pi^2B_0/2)<76\epsilon .
```

This uses $`\|\alpha'\|_\infty=\pi/2`$, $`\|\alpha''\|_\infty=\pi^2/2`$. The cutoff has continuous first derivative, so the kinetic operator introduces no singular boundary term. At any chosen read insert the same controlled copy unitary on the true and comparison states. The norm difference is preserved and the comparison simply gains another correct record. The residual integrals over the intervals between reads add to at most the same total. The comparison is in the joint success subspace at the last read. The squared norm error thus bounds the probability of its complement, even though the comparison need not be normalized.

Combining the three costs gives a norm bound $(370/N+365/N^2)/w^2$. This proves the claim for $w=1$. The argument is uniform over the initial classical alignment mixture and holds fiber by fiber in $b$. In a direct integral the same probability bound works at any common list of area times with $\log t\ge6\sup b$ on the packet. A copy once made can travel through an ideal classical channel. Neither continuous phase control during that journey nor a later exchange of the original rotors is required. The cost of making a copy accessible to a local messenger remains open.

## 6 · Seeing the deadline on the clock

Stable storage does not imply accurate timing. For a fixed $b$ the asymptotic deadline has $u=O(\log\log N)$, so even the elementary translating estimate is small there. But a fixed spread in $u$ means a fixed **fractional** spread in $t$. During rapid expansion that can change the elapsed proper time by a power of $N$. Also $T_N\sim b^2 d/E$ varies across a fixed-width packet of $b$.

A preparation with vanishing timing ambiguity is possible at the level of the two calculations. For $j=2$ put $w=d^{-2}$ and support the $b$ packet on $[1-w,1+w]$ for sufficiently large $d=\log D$. Choose common signal release $s=\exp(6(1+w))$. Let $T_0$ be the displayed one-way approximation at $b=1$, omitting its error term, and $\eta=d^{-1/2}$. For every classical background in this interval,

$$
 T_N=T_0+O((\log d)/d)=T_0+o(\eta).
$$

The $b$ variation contributes $O(wd)$ by differentiating the displayed approximation. The bounded variation of $s$ causes no loss of uniformity. At either area time $T_\pm=T_0\pm\eta$, the quantum translating comparison has all its clock positions in

$$
 [(\log T_\pm)/b-1-w,\ (\log T_\pm)/b-1].
$$

The two intervals lie on opposite sides of $`\chi_*=\log T_0-1`$, uniformly over the packet, since $w\log T_0=o(\eta/T_0)$. The respective **single-time** error probabilities for the clock side and the flag together are $O((d^4\log d/N)^2)$ by Step 1 at these times. The extra mean initial clock kinetic energy is $2\pi^2/(3N^2w^2)=o(1)$. On each classical background $\tau(T_+)/\tau(T_N)\to1$. This constructs a sharp clock indication for a prescribed family. It is neither a quantum first-passage law nor a model of a physical receiver triggering on $`\chi_*`$. An observer taking the arrival of a message itself as the trigger need not predict this deadline.

## 7 · Reproduction and remaining dependency

Run **python -B delay.py** with NumPy. The [transcript](delay.txt) checks the classical completed-energy and charge identities at two time steps, the finite deadline bound, log-domain quadrature for the leading comparisons, the kernel constants and sampled Fourier integrals. The large-$`D`$ rows work in $\log D$, so they test the limiting formulas without evolving an oscillator over an exponentially large number of periods. Floating-point tests are separate from the inequalities.

The classical sign at one point, causal access to a distributed record and stability of an abstract flag are distinct resources. The result removes **duration of coherent storage** as an obstruction in this reduced protocol. A local interaction that makes the collective output available at a spacetime event, with controlled errors, apparatus stress and a specified signal budget, is still required for a complete physical decision.

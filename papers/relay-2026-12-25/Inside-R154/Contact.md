# Would a stable pair have to move with its light pattern?

**R154 · Independent obstruction and a two-channel calculation**

[Exact accounts and numerical check](contact.py) · [Transcript](contact.txt)

There are three separate questions. Does a conversion leave energy available? Can a specified interaction transfer it? Can a cycle repeat the gain while restoring the material state? The answers can be **yes, yes and no** in the same kinematics.

## 1. Closing a material cycle cannot select the phase condition

Take a threshold energy $F(P)>|P|$ with $|F'(P)|<1$, in units with signal speed one. Set

$$
p=(F+P)/2,\quad q=(F-P)/2,\quad \beta=P/F,\quad
h=\sigma\varepsilon F,\qquad \sigma=\pm1.
$$

Converting a ray $\varepsilon p$ to $-\varepsilon q$ gives the pair momentum $h$ for $\sigma=+1$. Interchange the incident and outgoing rays for $\sigma=-1$. The energy available after putting the pair at its new minimum is

$$
W(P,h)=\beta(P)h-F(P+h)+F(P).
$$

Here each step uses rays scaled from the threshold at its **current** starting momentum. A negative budget must be paid by some other resource. Let $G'=\beta$. Since $\beta'=(F-PF')/F^2>0$, $G$ is strictly convex. With $H=F-G$,

```math
W(P,h)=H(P)-H(P+h)
-\underbrace{[G(P+h)-G(P)-G'(P)h]}_{\text{positive for nonzero }h}.
```

On **every** finite cycle returning the pair to its starting momentum, the total budget is strictly negative if any step moves. This holds equally for matched and mismatched speeds. For smooth branches on a compact interval the loss tends to zero along a fixed round trip subdivided ever more finely. Exact reversal with the original ray amounts instead gives zero, since that reversal uses the original slope $\beta(P)$.

Thus local absence of positive work from either orientation everywhere requires something much stronger than absence of gain on these cycles. It requires $H'=0$, equivalently $FF'=P$. Conversely the resulting positive square root is convex and has $W\le0$ for every step. The cycle argument covers the stated class of steps only.

**Who pays?** Suppose the pair could also be made from $p,-q$ and converted back to the two threshold rays at its final momentum. For the positive orientation the entire operation starts with right and left energy totals $p+\varepsilon p,q$. It ends with $(F(P+h)+P+h)/2$ and $(F(P+h)-P-h)/2+\varepsilon q$. Each beam has lost exactly $W/2$. A gain with the material absent at both ends is paid for by the radiation. This identity assumes access to both threshold conversions, which conservation cannot guarantee.

## 2. Stable matter with a genuinely accessible positive budget

Let $s=\sqrt{1+P^2}$ and $`0<a<1`$. Choose two distinguishable particles with $E_A(k)=E_B(k)=F(2k)/2$ where

$$
F=s+a/s,\qquad
F'=\frac{P}{s}(1-a/s^2),\qquad
F''=\frac{1-a+(1+2a)P^2}{s^5}>0.
$$

Strict convexity makes equal momentum sharing the unique free minimum at each $P$. The branch is even, timelike and strictly subluminal at every finite momentum. Emitting rays of total momentum $K$ cannot lower its energy, since $F(P-K)+|K|\ge F(P)$. This establishes stability against free emission within this particle sector. Yet

$$
\Delta=P-FF'=Pa^2/s^4,\qquad W(P,\sigma\varepsilon F)=\sigma\varepsilon\Delta+O(\varepsilon^2).
$$

At $a=25/32,\ P=3/4$ one obtains $F=15/8$, material velocity $3/10$, beat velocity $2/5$ and $\Delta=3/16$. For $\varepsilon=4/25$ the ray converts from $21/100$ to $-9/100$. It loses $3/25$ in energy. The pair gains $33/290$ and **$9/1450$ remains available**.

Here is a microscopic mode model of that transfer. Put the two particles on a periodic line with momentum spacing $1/200$, restrict the ray to the two stated modes $R,L$, and supply a zero-momentum two-level store with gap $\omega=W$. Add to the free Hamiltonian the bounded time-independent term

$$
V=g\left[e^{ih(X_A+X_B)/2}|L,1\rangle\langle R,0|+\text{adjoint}\right].
$$

The exponential shifts each particle by $h/2=3/20$ in momentum. All labels fit the lattice. The ray loses precisely the momentum the pair gains, so the interaction commutes with total momentum. It preserves a two-state block with equal free energies, containing the initial and final minimum-sharing states. On this block the Hamiltonian is $E_0 I+g\sigma_x$. The probability of a charged store at time $\tau$ is $\sin^2(g\tau)$ in units $\hbar=1$, reaching one. The inverse transfer discharges it. The interaction expectation is zero throughout this trajectory.

This is an engineered, spatially collective coupling. It does not describe a natural production rate or a device that resets itself. The block shows actual coherent access to the kinematic budget. One fixed nonzero gap cannot accept an arbitrarily small budget. Smaller tests need suitably tunable levels and mode spacings, or a continuum.

## 3. A continuum signature without a work meter

Instead let the available energy go into relative motion of the two particles. For fixed total momentum including the ray, two ray modes define two material momenta $P_1=P$ and $P_2=P+h$. At relative momentum $r$ the free pair energy in channel $j$ is

$$
\tfrac12[F(P_j+2r)+F(P_j-2r)]
=F(P_j)+2F''(P_j)r^2+O(r^4).
$$

Use the even relative channel. The two free continuum edges, including the respective ray energies, are $B_1,B_2$ with $B_1-B_2=W$. Incident energy $x$ above edge 1 leaves $y=x+W$ above edge 2. Negative $y$ closes that channel regardless of the coupling.

**One solvable interaction.** In each channel use the unitary energy coordinate $u>0$ measured up from its edge, with measure $du$. The free energy multiplies by $B_j+u$. Add the positive rank-one operator $|v\rangle\langle v|$ with both components $v_j(u)=u^{-1/4}$ on $`0<u<1`$ and zero elsewhere. Its norm is four. In the relative momentum representation the factor $\sqrt{|du/dr|}$ makes the small-$`r`$ form factor finite and nonzero. This is a model with a finite band and engineered generally nonlocal coupling. It conserves total momentum by construction in each fibre. The odd relative channel decouples.

For $`0<x,y<1`$ the transition probability is

```math
T=\frac{4\pi^2\rho(x)\rho(y)}
{[1-b(x)-b(y)]^2+\pi^2[\rho(x)+\rho(y)]^2},\qquad
\rho(z)=z^{-1/2},\quad b(z)=2\,\mathrm{atanh}(\sqrt z)/\sqrt z.
```

For clarity, solving the outgoing rank-one equation for the overlap with $v$ divides the incident overlap by $1-m(x)-m(y)$, where

```math
m(z)=\int_0^1\frac{du}{\sqrt u\,(z-u+i0)}
=b(z)-i\pi\rho(z).
```

Substitution $u=w^2$ evaluates the principal value and the pole supplies the imaginary part. In energy normalization the off-diagonal scattering amplitude is $-2\pi i v_2(y)v_1(x)/[1-m(x)-m(y)]$, as in the rank-one derivation in R151, Band.md. Squaring gives the displayed expression. The inequality $4\rho(x)\rho(y)\le[\rho(x)+\rho(y)]^2$ checks the probability bound.

**Order of limits matters.** At fixed $`0<W<1`$ the probability goes to zero as $x\downarrow0$, despite positive available energy. A dark threshold by itself cannot establish matching. Instead prepare $x=t\varepsilon$ with $t>0$ and shrink both scales together. Then $y/\varepsilon\to t+\sigma\Delta$ and $b$ stays bounded at the edge. Therefore

```math
T_\sigma\longrightarrow
\begin{cases}
\dfrac{4\sqrt{t(t+\sigma\Delta)}}{(\sqrt t+\sqrt{t+\sigma\Delta})^2}
 &t+\sigma\Delta>0,\\
0 &t+\sigma\Delta<0 .
\end{cases}
```

At equality strict convexity gives $W<\sigma\varepsilon\Delta$ for every nonzero step, so the channel is closed. In this example $t=1/16$ gives limits **$8/9$ and zero**. With $a=0$ both limits are **one**. The two orientations start from the same material momentum with different incident rays. They are not a transition and its exact time reverse.

The opening edge $x_{\min}=\max(0,-W)$ is kinematic. Its orientation difference divided by $\varepsilon$ tends to $\Delta$ when subtracting the positive-orientation edge from the negative-orientation edge. Observing those edges requires coupling to the open channels and adequate energy resolution. The numerical probabilities are specific to the interaction and incident parity chosen here. [The script](contact.py) verifies the energy accounts exactly and evaluates the probability formula numerically. No measured scattering data enter.

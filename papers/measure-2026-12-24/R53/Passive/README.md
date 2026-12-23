# Match any finite number of launch derivatives using positive energies

**R53 · Two passive probes under one homogeneous square root**  
[Controlled comparison with a finite meter](../Switch.md) · [Proof checks](check.py) · [Output](results.txt)

Two distant probes can have the same launch energy and pressure for either setting, then separate just because their components redshift at different rates. In the reduced model the choice at one probe changes a binary probability at the other by **more than 0.999939**. This example requires an ideal phase measurement. It isolates the effect without any intermediate switch.

## 1. Two states of each probe

Use $y=\log b$, $x=e^{-y}$, $b(0)=1$ and energies in units of $H_0$. Retain the expanding generator
$$
G(H,y)=2\mathcal A x^{-3}\sqrt{(1+x^3)^2 I+x^3 H/\mathcal A}.
$$
Use the horizon assumption of [the controlled test](../Switch.md). The initial gap is $3/(2H_0)$ and the expansion rate on every branch is at least $H_0$. Thus the maximum remaining comoving travel is at most $H_0^{-1}$. Here the matter energy consists of the two probes alone in addition to the displayed background. There is no auxiliary baseline energy.

Choose an integer $r\ge2$, $q=3/(r+1)$, $0<\lambda\le1$ and $c=\lambda/2^r$. Each probe has fixed orthogonal labels $+,-$ with diagonal energies $\mathcal A e_+(x),\mathcal A e_-(x)$, where
$$
e_+=c\sum_{j\ {\rm even}}\binom rj x^{q(j+1)},\qquad
e_-=c\sum_{j\ {\rm odd}}\binom rj x^{q(j+1)},\qquad 0\le j\le r .
$$
All coefficients are positive. Each summand has the volume dependence of integrated energy for a separately conserved constant-pressure-ratio species $p_j=w_j\rho_j$, with $w_j=(j+1)/(r+1)\in(0,1]$. Indeed $`dE_j=-p_j\,dV`$ gives $E_j\propto V^{-w_j}$ for $V\propto b^3$. The two labels specify different fixed compositions. The matter Hamiltonian is additive across the two probes.

Both energies start at $\mathcal A\lambda/2$. Their normalized difference is
$$
\Delta=e_+-e_-=c x^q(1-x^q)^r=c q^r y^r+O(y^{r+1}).
$$
Every launch derivative in $y$ through order $r-1$ agrees, as do the corresponding derivatives of the expansion rate on the energy branches. Pressure follows from $pV=-\partial_y E/3$, so pressure derivatives through order $r-2$ agree. Choosing larger $r$ hides the choice from any prescribed finite list of these launch derivatives. The local compositions at the sender are different throughout.

## 2. Sign and magnitude of the phase

Write $G_{ab}=G(\mathcal A(e_a+e_b),y)$ on the joint energy labels. The mixed difference

```math
D'(y)=2G_{+-}-G_{++}-G_{--}
=\frac{\mathcal A x^3\Delta^2}{2}
\int_0^1\int_0^1\frac{dt\,du}
{\left[(1+x^3)^2+x^3(2e_-+(t+u)\Delta)\right]^{3/2}}
```

follows by integrating minus the second derivative in normalized energy twice. It is positive for every finite $y>0$. The accumulated $`D(Y)=\int_0^Y D'(y)\,dy`$ has a finite positive limit. The common scalar part of the generator need not have a finite integral.

To quantify the cost, the expression in square brackets ranges between 1 and $4+\lambda$. Set

```math
I_r=\int_0^1 x^{2+2q}(1-x^q)^{2r}\,dx
=\frac{r+1}{3}\int_0^1 t^{r+2}(1-t)^{2r}\,dt
=\frac1{9\binom{3r+2}{r+2}} .
```

Then
$$
\frac{\mathcal A c^2 I_r}{2(4+\lambda)^{3/2}}
\le D(\infty)\le\frac{\mathcal A c^2 I_r}{2}.
$$
At fixed $\lambda$ the value of $\mathcal A$ giving $D(\infty)=\pi$ is between $`18\pi\,4^r\binom{3r+2}{r+2}/\lambda^2`$ and $(4+\lambda)^{3/2}$ times that quantity. It grows as $\Theta(27^r/\sqrt r)$ by Stirling's formula. At a fixed deadline $Y$ the price grows even faster, since $1-x^q\le qY$ gives $D(Y)\le \mathcal A c^2(qY)^{2r}/6$. These are costs within this normalized construction. They do not optimize over arbitrary spectra.

## 3. A finite reading with three redshift powers

Initialize the remote probe $B$ in the chosen label $t$ and the receiver $A$ in $(|-\rangle+|+\rangle)/\sqrt2$. No initial exchange between them is required by the prescription. Define $`\phi_t=\int_0^Y(G_{+t}-G_{-t})\,dy`$. The receiver's state in the order $(-,+)$ is $(1,e^{-i\phi_t})/\sqrt2$ up to a common phase. Thus $D=\phi_- -\phi_+$. The trace distance is $|\sin(D/2)|$. With $\mu=(\phi_-+\phi_+)/2$, an ordinary Pauli $Y$ measurement gives
$$
P(Y{+}\mid t)=\frac{1-\sin\phi_t}{2},\qquad
P(Y{+}\mid +)-P(Y{+}\mid -)=\cos\mu\sin(D/2).
$$
The mean phase matters. A large mixed phase alone need not put the contrast on this axis.

Choose $r=2$, $\lambda=1$, $\mathcal A=104264$, and observe at $b=4$. Here $e_+=(x+x^3)/4$ and $e_-=x^2/2$. This scale and loading were selected to align the phase with the readout. The [integer bounds](results.txt) give
$$
|\mu-1046\pi|<0.011,\qquad |D-\pi|<0.0004 .
$$
Using $\cos t\ge1-t^2/2$ gives the stated contrast. A causal model with identical receiver past data and no path from the choice must predict the same probability for both settings. Hence it must miss at least one prediction by **more than 0.4999695**. The argument is conditional on that causal premise. The states at $B$ are different preparations and could be correlated with other information in a more complete theory.

**How the interval was checked.** Label the three square roots $h_i$ by the number $i$ of plus signs. Rationalizing the gaps and integrating in $x$ from $1/4$ to 1 gives the two integrands
$$
f_i(x)=\frac{\mathcal A(1-x)^2}{2(h_i+h_{i+1})},\qquad i=0,1.
$$
Each $h_i^2$ is a positive-coefficient polynomial of degree at most six with value five at 1 and lower bound one. Its first two derivatives have magnitudes at most 30 and 150. Thus $|h_i'|\le15,\ |h_i''|\le300$ in $x$. The reciprocal of $h_i+h_{i+1}$ and its first two derivatives are bounded by $1/2,7.5,375$ in magnitude. The product rule gives $|f_i''|\le203\mathcal A$. The midpoint rule with $N=65536$ intervals costs at most $`(3/4)^3\,203\mathcal A/(24N^2)`$ in each phase. The script encloses every square root by integer arithmetic and uses alternating arctangent bounds for $\pi$. A separate Simpson calculation checks the results.

## 4. Limits

Passive refers to evolution after launch. Preparing a coherent superposition of different compositions and measuring their relative phase require physical operations. The common phase here is about 3,286 radians, so a small fractional mistuning can move the signal away from the chosen axis. No clock, phase reference or readout hardware has been paid for in this example. The [controlled experiment](../Switch.md) addresses a different design.

These positive terms reproduce redshift laws for integrated energies. They do not establish that separately conserved classical fluids support coherent composition changes, that different particle numbers can be mixed without a reference, or that localized regions obey the assumed homogeneous gravitational constraint. The result tests extending that constraint to separated probes. It provides no evidence of physical superluminal communication.

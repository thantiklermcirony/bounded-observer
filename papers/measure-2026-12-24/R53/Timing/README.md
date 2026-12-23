# Two independently timed pulses beyond a common light horizon

**R53 · A stability test for the shared scale generator**  
[Exact checks](check.py) · [Transcript](results.txt) · [Main experiment](../Switch.md) · [Volume work](../Stress.md)

In the model below the receiver reports a remote bit with **conditional error below 0.00032** even if the sender and receiver pulses each start up to 1% late and finish up to 1% early, independently. The error stays **below 0.009** when the overall coefficient also varies by 10% with calibrated preparation and readout. The two launch cubes have no common future event under the specific light cones used here. The gap is therefore a failure of a proposed spatial interpretation of one global square root. No communication device in a local theory of gravity is established.

## 1. The protocol and what varies

Let $b=1$ at launch, $y=\log b$, $v=b^3$, $`h_*=1+2/v`$ and $z=(v-1+2\log v)/3$. The postulated finite quantum dynamics, with energies measured in units of a positive reference rate $H_0$, is

```math
 i\partial_y\psi=2\mathcal A v\sqrt{(1+1/v)^2 I+H/(\mathcal A v)}\,\psi,
 \qquad dz/dy=v h_* .
```

The common matter energy is $\mathcal A(2+3/v)I$, making the unperturbed square root $`h_* I`$. The actual protocols add the terms below. The sender holds an independently chosen degenerate bit $t=\pm1$ and a qubit $B$ in the positive $Z$ state. The receiver holds a qubit $A$ in the positive $X$ state and a blank memory $M$ in the positive $Z$ state. These are Pauli axes with $Y_{01}=-i$. The factor $\mathcal A$ is a fixed design parameter, unrelated to the bit.

For $`0<z<1`$ use the local control $V(z)P_B$. For $`2<z<3`$ use $V(z-2)P_A$. The formulas are

```math
 \begin{aligned}
 q(s)&=140s^3(1-s)^3,\qquad
 V(s)=v h_*^2[\pi q(s)+\pi^2q(s)^2/(4\mathcal A)],\\
 P_B&=|-\rangle_Z\langle-|_{\rm bit}\otimes(I-X_B)/2,\qquad
 P_A=(I-Y_A)/2\otimes (I-X_M)/2 .
 \end{aligned}
```

The control projector shifts the root on its range by $`h_*\pi q/(2\mathcal A)`$. Its integrated generator gap is $`\pi\int_0^1q\,ds=\pi`$, giving the controlled flip $I-2P$. The first operation prepares $Z_B=t$. The last stores the negative $Y_A$ outcome as a one. After $z=3$ only the common energy remains. A later local read of $M$ is enough, with no clock comparison. These two controls retain their designed timing and use the actual $\mathcal A$.

In the middle window $s=z-1\in[0,1]$ add the two terms

```math
 \frac{\mathcal A v h_*^2\eta}{2}\left[Z_A f_A(s)+Z_B f_B(s)\right],
 \quad \eta=10^{-7},\quad
 \mathcal A=k\frac{2\pi}{m\eta^2},\qquad
 m=\int_0^1 f(s)^2\,ds=\frac{1024}{45045}.
```

Here $f(s)=(2s-1)[4s(1-s)]^3$ on $[0,1]$ and zero elsewhere. For $i=A,B$ choose independent margins
$$
 0\le a_i,b_i\le\tau=0.01,\qquad w_i=1-a_i-b_i,\qquad
 f_i(s)=f\left(\frac{s-a_i}{w_i}\right).
$$
The pulse occupies $[a_i,1-b_i]$ and is compressed to fit. Its amplitude is unchanged. Every pulse has zero integral, though their centers need not coincide. The combinations are deterministic bounds over all four margins. No distribution or statistical independence is required.

## 2. Overlap without a common reflection symmetry

Write $`\kappa=\int_0^1 f_A f_B\,ds/m`$. Polynomial integration gives

```math
 \int f=0,\qquad \int (f')^2=54m,\qquad \|f_i\|_2^2=w_i m .
```

Linearly interpolate the two pairs of margins with parameter $r\in[0,1]$. For the interpolated pulse $F_r(s)=f(u)$, $u=(s-a(r))/w(r)$, differentiation gives
$$
 \partial_r F_r(s)=f'(u)
 \frac{-(1-u)(a_B-a_A)+u(b_B-b_A)}{w(r)} .
$$
The derivative is zero off the active interval. The zero extension is twice continuously differentiable, so no moving-endpoint term occurs. The numerator in the fraction has magnitude at most $\tau$ on the support. Integrating in $s$ gives $`\|\partial_r F_r\|_2^2\le54m\tau^2/(1-2\tau)`$. Cauchy–Schwarz in $r$ gives the same bound for $`\|f_A-f_B\|_2^2`$. Therefore

```math
 \boxed{1-2\tau-\frac{27\tau^2}{1-2\tau}
 \le\kappa=\frac{w_A+w_B}{2}-\frac{\|f_A-f_B\|_2^2}{2m}\le1.}
```

The lower endpoint is $9577/9800$ at the specified tolerance. This proof covers the full continuum of allowed endpoints.

## 3. An output bound for the same fixed measurement

For $Z_A=a$, $Z_B=t$ put $u_{a,t}=\eta(a f_A+t f_B)/2$. After removing a common phase, the middle window supplies the exponent $i\phi_{a,t}$ with

```math
 \phi_{a,t}=-2\mathcal A\int_0^1(\sqrt{1+u_{a,t}}-1)\,ds .
```

For $|u|\le\eta$, set $R=\sqrt{1+u}$. The exact remainder is
$$
 R-1-u/2+u^2/8
   =\frac{(R-1)^3(R+3)}8
   =\frac{u^3(R+3)}{8(R+1)^3}.
$$
Since $`0.9<R<1.1`$ and $4.1<1.9^3$, its magnitude is at most $|u|^3/8$. Both pulses have absolute value at most one. Subtract the phases of the two receiver amplitudes. The linear term is $-\mathcal A\eta\int f_A=0$ and the quadratic difference uses $u_{+,t}^2-u_{-,t}^2=t\eta^2 f_A f_B$. Hence

```math
 d_t=\phi_{+,t}-\phi_{-,t}
     = t\,k\pi\kappa/2+e_t,\qquad
 |e_t|\le\mathcal A\eta^3/2=k\pi\eta/m .
```

No assumption of opposite errors for the two bit values enters. The stored one has probability $(1+\sin d_t)/2$. Report positive on a one and negative on a zero. For every input the error is $\sin^2((d_t-t\pi/2)/2)$. With $k_-\le k\le k_+$ enclosing one and $\kappa_-=9577/9800$ this gives
$$
 \Pr(\text{error}\mid t)\le
 \frac14\left[\frac\pi2\max(1-k_-\kappa_-,k_+-1)+k_+\pi\eta/m\right]^2 .
$$

| Coefficient range | Upper phase error in radians | Upper bit error |
|---|---:|---:|
| $k=1$ | 0.035772 | 0.000320 |
| $0.9\le k\le1.1$ | 0.189341 | 0.008963 |

The tolerance is for rescheduled **zero-area** pulse shapes. An uncompensated receiver area contributes a rotation multiplied by $\mathcal A\eta$, about $2.76\times10^9$ at $k=1$. Arbitrary pulse distortions, switching noise and changes of the volume clock can defeat the measurement.

## 4. Checking the scalar pressure under compression

Take each laboratory to occupy comoving fraction $\nu=1/512$. In units of $6K_gH_0^2$ the unperturbed matter density and pressure are $2/v+3/v^2$ and $3/v^2$. A local energy addition $E$ gives $\delta\rho=E/(\nu\mathcal A v)$ and $\delta p=-(v\delta\rho)'$ at fixed internal state, with prime denoting $d/dv$. On a pulse eigenbranch write $\delta\rho=B(v)U(z)$ with $`B=h_*^2`$. In the middle $U=\pm\eta f_i/(2\nu)$. During a control it is zero or $(\pi q/\mathcal A+\pi^2q^2/(4\mathcal A^2))/\nu$. Arguments are shifted to the corresponding unit windows.

Throughout the middle window $`2<v<5`$. With $u=2s-1$ the derivatives of $f$ are $2(1-u^2)^2(1-7u^2)$ and $-8u(1-u^2)(9-21u^2)$. Compression gives the bounds $14/0.98<15$ and $96/0.98^2<100$. The controls have $1\le v<7$ and bounds $(140,840,4200)$ for $q,q',q''$ in their own argument. The ranges in $v$ follow by evaluating the increasing $z(v)$ at $2,5,7$. For rational bounds integrate $2/(1-t^2)$ from zero to $(v-1)/(v+1)$ to enclose $\log v$.

The [check](check.py) differentiates $BU$ twice using absolute bounds on $B,B',B''$ of $(4,2,3)$ in the middle and $(9,12,32)$ on the controls. Use $`z'=h_*/3`$ and $z''=-2/(3v^2)$. For $R_i$ bounding $|\delta\rho^{(i)}|$ and $v\le V$, the pressure bounds are $P_0=R_0+V R_1$ and $P_1=2R_1+V R_2$. The middle gives $P_1<0.03169$. In each window
$$
 P_0<3/V^2,\quad P_0+R_0<2/V,\quad
 P_1<6/V^3,\quad P_1+R_1<2/V^2 .
$$
Thus the assigned matter obeys $\rho>p>0$ and $`\rho'<p'<0`$ on every such scalar curve, including the work of switching. These inequalities do not determine physical wave speeds, stresses at a cube boundary or solutions of local metric constraints.

## 5. A stronger geometric obstruction

Assume the flat expanding torus of initial side $4/H_0$. The two cubes have initial side $1/(2H_0)$ and centers half a period apart along one axis, giving nearest comoving gap $3/2$ in units of $H_0^{-1}$. Use the candidate cone $dy/d(H_0 t_{\rm proper})=h$, where $h$ is an eigenvalue of the positive square root in section 1. At every scale every eigenvalue satisfies
$$
 h\ge(1+2/v)\sqrt{1-\eta}.
$$
The controls have nonnegative energy. In the middle $|u_{a,t}|\le\eta$. Accordingly, even using the fastest allowed cone at every instant, the entire future comoving light radius from launch obeys
$$
 \mathcal D\le\frac{1}{\sqrt{1-\eta}}\int_0^1\frac{dx}{1+2x^3}
 \le\frac{1}{256(1-\eta)}
 \sum_{j=0}^{255}\frac{1}{1+2(j/256)^3}<0.74952 ,
 \qquad x=e^{-y}.
$$
The integrand decreases, so left endpoints give an upper sum. **Twice this radius is still below the gap.** No event can lie in both future cones of the launch cubes under this speed bound. A path from each cube to the same event would contradict the triangle inequality for the shortest torus distance. This also excludes later comparison by a third observer using only these cones.

The output probabilities compare alternative preparations differing only at the sender. A causal model with identical joint data in the receiver's causal past must give one receiver distribution for both inputs. The shared root gives two. The stronger claim about common futures uses its specific spectral lower bound. Assuming only $h\ge1$ still prohibits direct transport across this gap but does not suffice to exclude overlapping future cones.

Run **python -B check.py** with standard Python 3. The [transcript](results.txt) gives the continuous bounds and 81 supplementary checks by exact integration of shifted polynomials. All certificate arithmetic is rational, including the upper sums and comparisons using $3<\pi<22/7$.

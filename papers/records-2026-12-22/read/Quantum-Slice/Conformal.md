[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Slice/Conformal.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can two charges fix the phase of a quantum field?

**A massless scalar on a fixed flat cylinder · 21 December 2026**  
[Guide](README.md) · [Exact calculation](../../collection/Quantum-Slice/conformal.py) · [Results](../../collection/Quantum-Slice/conformal.txt)

Two forward schedules for the same slice give a relative phase of **$37/384$ radians** with one natural ordering of the field energy. Every measurement on the final field alone gives identical probabilities. The same term that produces this phase makes two proposed absolute charges drift. An embedding-dependent scalar correction cancels both effects.

**Conditional result.** Fix the usual current algebra and allow smooth, translation-invariant scalar corrections depending on up to four spatial derivatives of the clock profile. Exact conservation of the two absolute charges on all spacelike graphs then fixes the correction up to an endpoint phase. Section 4 gives a local proof. Conservation measured only by comparing different field states leaves the phase undetermined.

## 1. The two signs in the field algebra

Take $x$ of period $2\pi$, $`\langle h\rangle=\int h\,dx/(2\pi)`$, $D=\partial_x$, and a graph $t=T(x)$ with $u=T'$ and $|u|<1$. For $s=\pm1$ put $p_s=1+s u$, $q_s=1/p_s$. The restriction of a real field $\Phi$ is $\phi$, with momentum $\pi=\Phi_t+u\Phi_x$ in a normalization where $[\phi(x),\pi(y)]=2\pi i\delta(x-y)$. Thus $\pi+s\phi'=p_s(\Phi_t+s\Phi_x)$. The generator for vertical displacement $f$ in fixed canonical variables is

```math
H_f=\sum_s L_s(q_s f),\qquad
L_s(v)=\tfrac14\langle v\,{:}(\pi+s\phi')^2{:}\rangle.
```

This gives $\delta_f\phi=f(\pi-u\phi')/(1-u^2)$. See [Torre and Varadarajan, Eqs. 95–102](https://arxiv.org/pdf/hep-th/9707221#page=22) for the embedding Hamiltonian and ordering issue. Here the colons always refer to oscillators of the **fixed** canonical fields on the label circle.

Write $e_m=e^{imx}$ and $\alpha_{s,k}=\langle e_{s k}(\pi+s\phi')/\sqrt2\rangle$. Then $[\alpha_{s,k},\alpha_{r,l}]=\delta_{sr} k\delta_{k+l,0}$. Both sectors share the momentum zero mode. Work in momentum fibers and use the oscillator vacuum within each fiber. Positive indices annihilate. In one sector,
$$
L_k=L_s(e_{s k})=\tfrac12\sum_j {:}\alpha_{k-j}\alpha_j{:},
\qquad [L_k,\alpha_j]=-j\alpha_{k+j}.
$$
Consequently $[L_k,L_l]-(k-l)L_{k+l}$ commutes with every oscillator and vanishes by grade unless $l=-k$. For $k>0$ the vacuum matrix element after subtracting $2kL_0$ is $\tfrac12\sum_{j=1}^{k-1}j(k-j)=(k^3-k)/12$. The zero-mode term $k\alpha_0^2$ cancels in this subtraction. Changing back to a **common** spatial frequency gives
$$
[L_s(e_m),L_s(e_n)]=s(m-n)L_s(e_{m+n})
+\frac{s}{12}(m^3-m)\delta_{m+n,0}I.
$$
For example $i[L_s(\cos 2x),L_s(\sin 2x)]$ has scalar term $-s/4$. A different constant in $L_0$ moves the linear part of the central term.

These mode identities act on finite oscillator polynomials. For smooth smearings read the identities as matrix elements there. The Fourier coefficients decrease faster than every power and the fixed-grade mode norms grow at most polynomially by the commutator above. This suffices for the two-factor matrix elements. A separate issue is existence of unitary transport, discussed below.

## 2. Which part of the curvature survives?

Use $i\dot\psi=H_{\dot T}\psi$ and
$$
K(f,g)=\partial_f H_g-\partial_g H_f+i[H_f,H_g].
$$
In sector $s$ let $v=q_s f$, $w=q_s g$. Differentiating the coefficients gives $s L_s(vw'-v'w)$, exactly canceled by the operator part of $i[L_s(v),L_s(w)]$. The scalar residue is

```math
\boxed{K(f,g)=\frac I{12}\sum_s s\langle q_s f\,P(q_s g)\rangle,\qquad P=D^3+D.}\tag{1}
```

Equal chiral central charges cancel on every constant graph. On a general graph the coefficient of $g'''$ inside the average is $-u/[3(1-u^2)^2]$. Testing only the constant graph would miss this third derivative.

Uniform shifts have generator $D_t=0$ on the canonical variables. For $T(x)\mapsto T(x+\sigma)$ take $D_x=L_+(1)-L_-(1)$, since conjugation by $e^{-i\sigma D_x}$ multiplies $L_s(e_m)$ by $e^{im\sigma}$. The two compensating charges are $Q_t=H_1$ and $Q_x=H_u-D_x$. Their covariant rates $\partial_f Q+i[H_f,Q]$ are $K(f,1)$ and $K(f,u)$, respectively, by differentiating these covariances. Differentiating $Q_x$ includes the change of $u$ by $f'$.

**At a single graph**, if both rates vanish for all $f$, then $P q_+=P q_-=0$. Indeed $q_s u=s(1-q_s)$, so the two tests give the difference and the negative sum of $q_s Pq_s$. Each $q_s$ can now contain only a constant and the first harmonic. But $q_++q_-=2q_+q_-$, whose second harmonic forces one of the first harmonics to vanish. Both functions are then constant and periodicity forces $u=0$. Thus the bare field law fails the absolute conservation premise at every nonconstant graph. The rates are state independent, so all differences of charge expectations between states pass both tests. An absolute test would need a calibration that tracks the scalar offset across graphs.

## 3. A local correction with a direct sign check

Replace $H_f$ by $\widehat H_f=H_f+A_f I$, including this change in the charges. Choose
$$
A_f=\frac1{24}\sum_s \left\langle f\left[1+q_s\big(D^2\log p_s-1\big)\right]\right\rangle .\tag{2}
$$
The constant sets $A_f=0$ at a uniform graph. In one sector put $h=D\log p_s$. Since $q_s f'=v'+hv$, differentiation of that summand gives
$$
\partial_f A_g^{(s)}
=\frac{s}{24}\left\langle w\left[P+D(hD)+h''-hh'+h\right]v\right\rangle.
$$
Only $P$ is skew under integration by parts. Hence $(\partial_f A_g-\partial_g A_f) I=-K(f,g)$. Both corrected charges are conserved. The correction has nonzero curl and changes the connection. Rephasing states by an endpoint function alone could only add an exact differential with zero curl.

The need for such a correction in parametrized field theory is established work. [Torre and Varadarajan, Eqs. 122–125 and 137–140](https://arxiv.org/pdf/hep-th/9707221#page=27) use embedding-dependent normal ordering and track the finite change of ordering. Equation (2) combines the needed scalar terms in the fixed ordering on this graph family. [Torre, sections VI–VII](https://arxiv.org/pdf/0708.3115#page=11) describes how the anomaly potential cancels the phase around an embedding loop. The Virasoro central term in the stress commutator itself survives.

## 4. How much of (2) follows from the two charges?

Allow another scalar correction of the form $A_f+\langle f B\rangle$ with $B$ a smooth function of $`u=T',\,v=T'',\,w=T''',\,z=T''''`$ only. Here $v,w$ denote derivatives of the graph. Assume the corrected charges are conserved as operators, including their scalar parts, for every smooth graph with $|u|<1$ and every velocity. Differences of strictly positive velocities suffice.

The scalar differences in the two charges must be constant on this convex space. Thus $\langle B\rangle$ is constant and $\langle u B\rangle=0$ by evaluation at a constant graph. We show these two conditions force an **explicit local endpoint phase**.

1. A density $F(T',\dots,T^{(k)})$ with constant integral has zero Euler derivative $\sum_{j=1}^k(-D)^j F_{T^{(j)}}$. The coefficient of $T^{(2k)}$ makes $F$ affine in its last variable. For $k\ge2$ subtract a total derivative by integrating that affine coefficient in $T^{(k-1)}$. Repeat down to $k=1$. All finite jets with $|u|<1$ can be prescribed locally by a short smooth slope patch with mean compensated elsewhere. This proves $B=c_0+c_1u+D J(u,v,w)$.
2. The second condition gives $\langle c_1u^2-vJ\rangle=0$. The same highest-derivative argument makes $J=R(u,v)w+S(u,v)$, first at $v\ne0$ and then by continuity. Put $`M(u,v)=\int_0^v yR(u,y)\,dy`$. Removing the total derivative $-D M$ leaves $c_1u^2+v(M_u-S)$, affine in $v$. Thus $S=M_u+\beta(u)$. The remaining integral is $c_1\langle u^2\rangle$ so $c_1=0$.
3. Set $`F(u,v)=\int_0^v(v-y)R(u,y)\,dy-\int_0^u\beta(y)\,dy`$. Then $-F_u+D F_v=J$ and
$$
\langle f B\rangle=\partial_f\langle c_0T+F(T',T'')\rangle .
$$

This proves uniqueness up to a phase in the specified class. The proof constrains scalar additions to a given operator law. Nonlocal dependence, restricted graphs and extra operator terms require separate tests.

## 5. Two forward schedules

Take $T=t+a\sin(nx)/n$, $r=\sqrt{1-a^2}$, $n\ge1$. Integration by parts gives $\langle q_s D^2\log p_s\rangle=\langle(p_s')^2/p_s^3\rangle=n^2a^2/(2r^3)$ using $\langle q_s\rangle=1/r$ and $\langle q_s^2\rangle=1/r^3$. Thus
$$
A_1(a)=\frac1{12}\left(1-\frac1r+\frac{n^2a^2}{2r^3}\right),
\qquad K(\sin(nx)/n,1)=-A_1'(a) I .
$$
Start at zero. Ramp to $a=3/5$ with $dt=da$, $n=2$, and include one unit of uniform advance either before or after the ramp. The two velocities $1+\sin(2x)/2$ and $1$ are strictly positive. At the tilted endpoint the bare time rate for $\sin(2x)/2$ is $-1275 I/2048$. The bare spatial charge rate for $\sin(4x)/4$ is $-12725 I/18432$.

For differentiable unitary transport the flat corrected law has identical endpoints on this convex graph space. Since $`U_{\rm bare}=\exp(i\int A)\,U_{\rm corrected}`$ and the ramp contributions agree, the bare ramp-first result differs from the wait-first result by $`\exp(i\,37/384)`$. A common phase disappears in every field density matrix. Interference would require an additional coherent reference and a physical rule for its phase. These alternative embeddings in the corrected parametrized theory predict no relative phase.

## 6. A sharp limit on the charge test

One extra derivative allows a scalar term preserving both **absolute** charges while restoring a path phase. Adapt the fifth-order construction from *Record Law, Modes*, section 6. In the notation of section 4, add $\langle f B_5\rangle I$ to $\widehat H_f$, with
$$
B_5=-D V,\qquad V=2w^3+2v w z.
$$
Both charges are unchanged because $\langle B_5\rangle=0$ and $\langle u B_5\rangle=\langle v V\rangle=\langle D(v^2w^2)\rangle=0$. On $T=t+a\cos x+c\cos 2x$ the extra scalar one-form is

```math
\langle V\,dT'\rangle=(-a^3/2-64ac^2)\,da+(-512c^3-16a^2c)\,dc .
```

Its curl is $96ac$. Raise $a,c$ from zero to $1/4$ in opposite orders with $`dt=2\,da`$ or $`2\,dc`$ on the corresponding legs. Every velocity is positive and $|T'|\le3/4$. The integral for $a$ first exceeds that for $c$ first by $3/32$, so the relative phase factor is $\exp(-3i/32)$. This is an allowed deformation under the two charge tests alone. Requiring integrable quantum embedding constraints would exclude it. The example still has identical field probabilities on the two paths.

## Scope

The [unitary implementation in two spacetime dimensions](https://arxiv.org/abs/hep-th/9707221) supplies the physical setting. The calculation here checks the local algebra and takes differentiable transport as a hypothesis for the endpoint comparison. It supplies neither a quantum metric nor a proof of a common invariant operator domain. [Torre and Varadarajan's higher-dimensional obstruction](https://arxiv.org/abs/hep-th/9811222) limits extrapolation to a single Fock representation for generic slices.

## Exact replay

Run `python -B conformal.py` with Python 3.10 or later and assertions enabled. The [output](../../collection/Quantum-Slice/conformal.txt) checks 3,078 commutators on creation monomials through grade 5 at two values of the shared zero mode. Modes through 13 suffice because the tested pair can raise the grade by at most 8. A cutoff of 1 exhibits a boundary error. The graph calculation integrates rational expressions exactly by reducing powers of $\sin^2(nx)$ to powers of $p_s$ and using moments of $p_s$ from periodic integration by parts. It differentiates (2) independently and checks cancellation against (1) in each sector.

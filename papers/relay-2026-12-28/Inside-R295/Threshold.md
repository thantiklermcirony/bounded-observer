# The exact width needed for four missing returns

Daniel John Murray · Bounded Observer · R295 · 27 December 2026 UTC

[Guide](README.md) · [Noisy test](Return.md) · [Calculation](threshold.py)

Take a finite Hermitian generator $K$, a projector $P$ and a density matrix $\rho$ with $P\rho P=\rho$. Prepare the same state afresh at each delay and use the same generator throughout. Write

$$
P_t=\mathrm{Tr}(P e^{-itK}\rho e^{itK}),\qquad
B=\lambda_{\max}(K)-\lambda_{\min}(K).
$$

In radians per unit delay, the least width compatible with $P_1=P_{3/2}=P_2=P_3=0$ is

```math
B_* = 4\arccos\ell \simeq 2.1386176506\,\pi,
```

where $\ell$ is the unique root in $(-0.109,-0.108)$ of

$$
F(t)=64t^6+96t^5-32t^4-72t^3+10t+1.
$$

The polynomial changes from negative to positive across this interval and its derivative exceeds seven there. Five occupied energies attain the bound. Arbitrarily many hidden levels cannot lower it.

## Turning a zero into a moment

Each $P_t$ is the squared Hilbert–Schmidt norm of $P e^{-itK}\rho^{1/2}$. A zero thus gives $\mathrm{Tr}(\rho e^{-itK})=0$. Subtract the midpoint of the spectral interval from $K$. This changes the amplitude only by a phase. Let $E$ denote the centered energy with probabilities given by the spectral projections in $\rho$, and put $x=\cos(E/2)$. The real parts of the four zero amplitudes say that the Chebyshev polynomials $T_2,T_3,T_4,T_6$ have zero mean, since $T_j(\cos u)=\cos(ju)$. Equivalently,

$$
\mathbb E x^2=\tfrac12,\qquad
\mathbb E x^4=\tfrac38,\qquad
\mathbb E x^6=\tfrac5{16},\qquad
\mathbb E(4x^3-3x)=0.
$$

It suffices for the lower bound to consider $`B\le B_*<4\pi`$. Then $x\in[\cos(B/4),1]\subseteq[\ell,1]$.

## Constructing the three values of $x$

Seek a distribution at $\ell,b,1$ with $b>0$. Put $a=\ell^2$, $d=b^2$. The cubic $(x^2-a)(x^2-d)(x^2-1)$ must have zero expectation. The even moments above give

$$
8ad-2a-2d+1=0,\qquad d=\frac{1-2a}{2(1-4a)}.
$$

Thus $`0.715<b<0.717`$. On the three distinct squared nodes $a,d,1$, normalization and the first two moments of $x^2$ determine the weights uniquely. Integrating the three quadratic Lagrange interpolation polynomials gives, with $L=1-4a+8a^2$,

$$
w_\ell=\frac{1}{4(1-a)L},\qquad
w_b=\frac{(1-4a)^3}{2(1-6a)L},\qquad
w_1=\frac{1-8a+8a^2}{4(1-a)(1-6a)}.
$$

All are positive. The cubic identity supplies the remaining even moment. For the odd condition write

$$
A=(1-6a)\ell(4a-3)+(1-8a+8a^2)L,\qquad
C=2(1-a)(1-4a)^2(1-8a).
$$

The weighted mean of $T_3$ is $(A-Cb)/(4(1-a)(1-6a)L)$. Direct expansion gives

$$
A^2-C^2d=F(\ell)(1-6a)L(1-\ell)^2(4a+2\ell-1).
$$

Both $A$ and $C$ are positive on the isolating interval, so the root selects the required sign $A=Cb$.

For each node $x<1$, split its weight equally between $E=\pm2\arccos x$. Place $w_1$ at zero energy. The imaginary parts now vanish too. Take $K$ diagonal on these five energies, a unit vector with coordinates the square roots of their probabilities, and both $\rho$ and $P$ equal to its ray. Each return is the squared modulus of the corresponding amplitude, so all four vanish.

## Why a narrower spectrum fails

Build a nonnegative polynomial with the same three zeros. Write

$$
R(x)=(x-\ell)(1-x)(x-b)^2=-x^4+c_3 x^3+c_2 x^2+c_1x+c_0,
$$

$$
c_3=1+\ell+2b,\quad c_2=-d-2b(1+\ell)-\ell,\quad
c_1=d(1+\ell)+2b\ell,\quad c_0=-\ell d.
$$

Set $u=c_1+c_2c_3$, $D=u c_1-c_0 c_3^2$ and take

$$
g=\frac{-4c_1-3c_3}{D},\qquad h=c_3g,\qquad
j=\frac{3u+4c_0c_3}{D}.
$$

Then $Q(x)=R(x)(g x^2+h x+j)$ has odd coefficients $0,-4,3$ in degrees $5,3,1$. Indeed these equations are $h=c_3g$, $ug+c_3j=-4$ and $c_0c_3g+c_1j=3$.

The bounds on $\ell,b$ above give $`0.05<c_0<0.06`$, $`0.29<c_1<0.32`$, $`-1.70<c_2<-1.66`$ and $`2.31<c_3<2.33`$. Hence $u<-3.5$, $D<0$ and $g,h>0$. Also

$$
3u+4c_0c_3+0.11c_3(4c_1+3c_3)<0,
$$

so $j-0.11h>0$. The quadratic is strictly positive throughout $[\ell,1]$. Thus $Q$ is nonnegative there with zero set exactly $`\{\ell,b,1\}`$.

The even part of $Q$ has degree at most six and the odd part is $-T_3$. Every admissible distribution therefore gives $Q$ the same expectation as the constructed distribution, namely zero. It must be supported on the three zeros, with the unique positive weights already found. In particular the node $\ell$ cannot be dropped. If $`B<B_*`$ the allowed interval starts strictly above $\ell$, a contradiction.

## What equality fixes

At equality the two signs at each nonzero energy have equal probabilities even without imposing symmetry. Put $v=2\arccos\ell$ and $w=2\arccos b$. The imaginary parts at delays one and two give a homogeneous system for the two differences of sign weights. Its determinant $2\sin v\sin w(\cos w-\cos v)$ is nonzero.

The same argument applies to every unit vector in the support of $\rho$, since the zero-return operators annihilate that support. If its rank is $r$, the compression of each occupied spectral projector to the support equals its positive weight times the identity there, by polarization. Each of the five spectral spaces must therefore have at least $r$ dimensions. Five levels with multiplicity $r$ suffice by tensoring the construction with an idle $r$-dimensional register.

These statements use exact population zeros and one common static evolution. A finite batch with no observed returns requires a separate statistical argument. The bound need not survive a change of generator with delay, an intermediate reading, or a preparation outside the return subspace.

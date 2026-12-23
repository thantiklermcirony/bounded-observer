# Why the expanding recorder keeps the sign

**R52 · Uniform transfer bound for the semiclassical solution**  
[Guide](README.md) · [Recorder](Record.md) · [Rational checks](bounds.py) · [Results](bounds.txt) · [Interactive snapshots](index.html)

The head can undo a write. What keeps it from undoing almost all of them? As the scale grows, the upper energy eigenvector rotates from the launch mode toward storage. The finite gap limits departures from that rotating vector. The estimate below includes the effect of the recorder's own energy on the expansion.

For the blank launch in [Record](Record.md) and every load $0<\lambda\le1$, the following bounds hold without any intermediate measurement.

```math
 \boxed{0.2<p<0.3\ \text{at}\ x_*=\frac{\rho}{1-\epsilon^2-2\epsilon/\sqrt3},
 \qquad 1-p<0.0053\ \text{at every}\ x\le1/4 .}
```

Here $p=|S|^2$ sets the distribution of the head index $n$. Its mean is $128p$. The lower bound on late storage applies at any chosen late scale, even if the launch load is unknown.

## 1. Rotation through the gap

Use dimensionless proper time $\tau$, $x=1/b$, $y=\log b$ and

```math
 i\dot\psi=\Omega T(x)\psi,\quad
 T(x)=\begin{pmatrix}x&\epsilon x\\ \epsilon x&\rho+\epsilon^2 x\end{pmatrix},
 \quad\psi=(L,S)^T,\quad
 \epsilon=1/50,\quad \rho=1/2,\quad\Omega=10^6.
```

Start at $x=1$, $\psi=(1,0)^T$. The [work identity](Record.md) gives
$$
 \dot x=-xh,\quad h^2=(1+x^3)^2+\lambda x^3 e,\quad
 e=\rho p+x|L+\epsilon S|^2,\quad \dot e=\dot x|L+\epsilon S|^2 .
$$
Thus $0\le e\le1$, $1\le h\le\sqrt5<9/4$, and $xh$ decreases. Each positive target $x<1$ is reached once. These facts suffice for the feedback part of the proof.

Let $E_+>E_-$ be the two eigenvalues, $D=(1-\epsilon^2)x-\rho$ and $g=E_+-E_-$. Completing the square yields
$$
 g^2=D^2+4\epsilon^2 x^2
 =(1+\epsilon^2)^2\left(x-\frac{\rho(1-\epsilon^2)}{(1+\epsilon^2)^2}\right)^2
 +g_0^2,\qquad g_0=\frac{2\epsilon\rho}{1+\epsilon^2}.
$$
Take the eigenvectors $v_+=(\cos\theta,\sin\theta)^T$ and $v_-=(-\sin\theta,\cos\theta)^T$, with $0<\theta<\pi/2$. Then
$$
 \cos(2\theta)=D/g,\qquad \sin(2\theta)=2\epsilon x/g,\qquad
 \theta_x=-\frac{\epsilon\rho}{g^2},\qquad
 \theta_y=\frac{\epsilon\rho x}{g^2}.
$$
The last two identities follow by differentiating the polar angle of $(D,2\epsilon x)$. The angle increases as the scale grows.

## 2. A bound valid for the entire run

Remove the two dynamical phases. Write $`\phi_\pm=\Omega\int_0^\tau E_\pm\,dt`$, $u=\phi_+-\phi_-$ and
$$
 \psi=e^{-i\phi_+}\left(A v_+ + e^{iu}B v_-\right).
$$
The variable $u$ is an accumulated relative phase with $\dot u=\Omega g>0$. Differentiating the basis vectors gives
$$
 A_u=k e^{iu}B,\qquad B_u=-k e^{-iu}A,\qquad
 k=\theta_u=\frac{\epsilon\rho xh}{\Omega g^3},\qquad
 |A|^2+|B|^2=1 .
$$
At launch $A=\cos\theta$, $B=-\sin\theta$. The half-angle formula gives $|B(0)|\le\tan\theta(0)=2\epsilon/(g(1)+D(1))\le\epsilon/D(1)$.

On any $[0,U]$, write $k=f w$ with $f=\epsilon\rho xh/\Omega$ decreasing and $w=g^{-3}$ increasing then decreasing, allowing either part to be empty. The latter follows from the completed square and monotonicity of $x$. A product need not inherit unimodality. Instead bound its positive variation directly, with primes denoting $d/du$.

```math
\begin{aligned}
 k(0)+k(U)+\int_0^U|k'|\,du
 &=2k(0)+2\int_0^U(k')_+\,du\\
 &\le 2k(0)+2 f(0)(\max w-w(0))\\
 &\le 2C/\Omega,\qquad C=\frac{(9/4)\epsilon\rho}{g_0^3}.
\end{aligned}
```

Here $`(k')_+\le f(0)(w')_+`$ and $k\le C/\Omega$. Integrating $B_u$ by parts against $e^{-iu}$ therefore gives

```math
 |B(U)-B(0)|\le
 \frac{2C}{\Omega}+\int_0^U k|A_u|\,du
 \le\frac{C}{\Omega}\left(2+\frac\pi2\right).
```

Indeed $|A_u|=k|B|\le k$ and $`\int k\,du=\theta(U)-\theta(0)\le\pi/2`$. Thus
$$
 \boxed{|B(U)|\le\frac{\epsilon}{1-\epsilon^2-\rho}
       +\left(2+\frac{11}{7}\right)\frac C\Omega
       <0.050089<0.052 .}
$$
This bound uses the finite parameters as given. It needs no limit in $\Omega$ or averaging over an unknown phase.

## 3. What can be read

At $`x_*\simeq0.51202963`$ we have $`D=2\epsilon x_*/\sqrt3`$, hence $2\theta=\pi/3$ and $\sin\theta=1/2$. Set $\delta=0.052$. The two components of $S$ obey
$$
 \frac{1-\delta^2}{2}-0.87\delta
 \ \le |S|\le\ \frac12+0.87\delta ,
$$
using $|A|\ge1-\delta^2$ and $\cos\theta=\sqrt3/2<0.87$. Squaring gives the early interval. At every $x\le1/4$, $D<0$ and the complementary half-angle bound gives
$$
 |L|\le\cos\theta+\delta
 \le\frac{\epsilon x}{\rho-(1-\epsilon^2)x}+\delta
 \le\frac{\epsilon/4}{\rho-(1-\epsilon^2)/4}+\delta.
$$
Its square is below $0.0053$. In particular $e\ge\rho p>0.49735$ at $b=4$. With $h_{\rm rad}^2=(1+x^3)^2+\lambda x^4$ for a purely redshifting contribution of the same launch density, direct substitution gives $h/h_{\rm rad}-1>0.0018$ at full load and $>0.00045$ at quarter load, at **equal scale**.

The [history amplitudes](Record.md) give $n\sim{\rm Binomial}(128,p)$. For $`T_j(a)=\Pr\{{\rm Binomial}(128,a)\ge j\}`$, coupling all Bernoulli trials to the same uniform draws shows $T_j$ increases with $a$. Counting missing steps when convenient gives the following one-time bounds.

| Snapshot | Event | Upper bound | Less than |
|---|---|---|---:|
| Early | First sign blank, $n<10$ | $T_{119}(0.8)$ | $4.0164\times10^{-5}$ |
| Early | Second sign present, $n\ge60$ | $T_{60}(0.3)$ | $4.3431\times10^{-5}$ |
| Late | First return missing, $n<118$ | $T_{11}(0.0053)$ | $1.278\times10^{-10}$ |
| Late | Second return missing, $n<68$ | $T_{61}(0.0053)$ | $2.226\times10^{-102}$ |

Each row refers to the corresponding track. The [local measurement proof](Read/History.md) handles a first query followed by a later read, including the resulting change in feedback. The [tolerance analysis](Window/README.md) gives finite intervals for scale and parameters. The [quantized expanding branch](Branch/README.md) uses a different generator and needs separate probability bounds.

## 4. A control and a numerical check

Hold $x$ artificially fixed at resonance $x_r=\rho/(1-\epsilon^2)$. Then $T=x_r I+\epsilon x_r X$, where $X$ swaps the two coordinates. Starting in $L$ gives
$$
 p(\tau)=\sin^2(\Omega\epsilon x_r\tau).
$$
The head reaches $n=128$ with certainty at $\pi/(2\Omega\epsilon x_r)$ and is back at $n=0$ with every pointer blank at twice that time. This control removes the expanding solution and starts at resonance. It demonstrates why a large peak alone would give no retention guarantee.

For the coupled run, [solve.py](solve.py) uses fourth-order Runge–Kutta in $u$, reconstructing $(L,S)$ up to a common phase from $A,B,\theta,e^{iu}$. Alongside the rotating amplitudes it advances
$$
 \tau_u=1/(\Omega g),\quad y_u=h\tau_u,\quad
 W_u=x|L+\epsilon S|^2 y_u,\qquad W(0)=0.
$$
The work and norm checks are $e+W=1$ and $|A|^2+|B|^2=1$. At a requested scale it bisects the final fractional step for that reading and leaves the main integration grid unchanged. Run `python -B solve.py --fine` to compare phase steps of 1, 0.5 and 0.25 radians. The [saved run](fine.txt) gives early $p$ about 0.229 and 0.282 for quarter and full load respectively. These are numerical checks. Run `python -B bounds.py` for the [rational inequalities and tails](bounds.txt) used in the proof.

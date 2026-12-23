# A finite quantum recorder on the expanding branch

**R52 · One scale degree of freedom, quantum matter and a relational clock**  
[Guide](../README.md) · [Two output registers](Meter.md) · [Finite hardware](../Record.md) · [Local error bounds](Local.md) · [Checks](check.py) · [Results](results.txt)

A semiclassical metric follows the expectation of an energy. Here we instead solve the homogeneous constraint for the momentum of the scale, **before** quantizing the remaining finite system. Scale itself serves as a clock. The resulting square root couples all tracks. The product solution of the semiclassical problem is generally lost. We can still bound the writing and the error of the local memories. These results concern this expanding-branch quantization. They do not derive the branch choice, resolve a turning point, quantize spatial gravity or supply a causal relativistic field theory.

## 1. What the scale generates

Use the [reduced action](../Gravity/README.md) with the full positive finite track Hamiltonian $\widehat H=M+xR$ from [Record](../Record.md), $x=1/b$. Set $y=\log b$, $\mathcal A=6K_gH_0 V_i$ for total initial physical volume $V_i$. In a classical phase-space constraint write $H$ for the matter energy in units of $H_0$. The negative kinetic term gives $p_y=-2\mathcal A b^3h$. The constraint becomes
$$
 p_y^2=4\mathcal A^2 b^6\left[(1+x^3)^2+x^3 H/\mathcal A\right].
$$
Take the expanding sign $p_y<0$. Promote the matter Hamiltonian in $-p_y$ to the Hermitian matrix and take its positive spectral square root. Our postulated quantum evolution is

```math
 i\,\partial_y\Psi=\mathcal G(y)\Psi,\qquad
 \mathcal G(y)=2\mathcal A x^{-3}
 \sqrt{(1+x^3)^2 I+x^3 \widehat H/\mathcal A}.
```

This differs from taking a square root of an expectation. Squaring this time-dependent Schrödinger equation introduces a derivative of the generator. Equivalence to a second-order quantum constraint is not assumed.

Let $J=128$ times the number of active tracks and $\lambda=J\Omega/\mathcal A\le1$. Each track is represented on the symmetric subspace of 128 spins, the history index counting $S$ spins. Identical generators and the all-$`L`$ initial state preserve the globally symmetric subspace of all $J$ spins. Each message has the same generator in its own embedding. For the elementary matrix

```math
 T(x)=\begin{pmatrix}x&\epsilon x\\\epsilon x&\rho+\epsilon^2 x\end{pmatrix},
 \quad \epsilon=1/50,\quad \rho=1/2,\quad\Omega=10^6 ,
```

let $E_\pm$ be its ordered eigenvalues with gap $g>0$. The upper eigenvector is $(\cos\theta,\sin\theta)$. The [angle identity](../Bound.md) gives $\theta'=d\theta/dy=\epsilon\rho x/g^2>0$. In this basis let $K$ count lower spins. The generator is
$$
 D(K)-\theta'\sum_i Y_i,\quad
 D(k)=2\mathcal A x^{-3} h_k,\qquad
 h_k=\sqrt{(1+x^3)^2+\lambda x^3[(1-k/J)E_++(k/J)E_-]} .
$$
Here $Y_i$ is the Pauli matrix with upper off-diagonal entry $-i$ on spin $i$. The minus sign is the basis rotation. All $h_k$ decrease with $y$ since $T$ decreases in positive matrix order. The exact gaps are
$$
 D(k)-D(k+1)=\Omega g/\bar h_k,\qquad \bar h_k=(h_k+h_{k+1})/2 .
$$

## 2. A uniform estimate that does not require a product state

Write $A=K/J$, $K_{-i}=K-|-\rangle_i\langle-|$, $X_i$ for the spin flip, $f=\theta'/(\Omega g)$ and
$$
 B=\frac1J\sum_i Y_i f\bar h_{K_{-i}} .
$$
A dot below means Heisenberg differentiation, including explicit changes. Directly,
$$
 \dot A=-\theta'\sum_i X_i/J,\quad
 i[D,B]=\theta'\sum_i X_i/J,\qquad
 \dot{(A+B)}=\partial_y B-i\theta'[\sum_iY_i,B].
$$
To bound the last term, a single other flip changes $\bar h$ by at most $\lambda x^3 g/(2J)$ by rationalizing the square roots and using $h_k\ge1$. The flip on spin $i$ commutes with its own summand. Thus

```math
 \int_0^y\theta'\|[\sum_iY_i,B]\|\,dy
 \le\int_0^y\theta'f x^3g/2\,dy
 \le \frac{\pi\sup\theta'}{4\Omega}<0.000020 .
```

Here are bounds for both $B$ and its explicit derivative. On any finite interval from launch use

```math
 C=\max_k f(0)\bar h_k(0)+\max_k f(y)\bar h_k(y)
   +\int_0^y\max_k |(f\bar h_k)'|\,dy .
```

The function $f=\epsilon\rho x/(\Omega g^3)$ is unimodal. The derivative in $x$ has the sign of $\rho^2+\rho(1-\epsilon^2)x-2(1+\epsilon^2)^2x^2$. Also $0\le-h_k'\le9x^3$, by differentiating and using $E_+\le\rho+(1+\epsilon^2)x$, $|E_\pm'|\le(1+\epsilon^2)x$.

Split at $x=0.56$. On a piece with upper endpoint in $x$ equal to $a$, bounds $f\le F$ and $h_k\le H$ give a contribution at most $F(2H+3a^3)$, counting endpoints on each piece. Indeed the endpoints plus the total variation of $f$ cost at most $2F$ by unimodality. For the remaining term integrate $9x^3$. On the high piece take $H=2.35$, $F=0.000049$ from $g>0.059$. On the low piece take $H=1.26$, $F=0.000702$ from the global minimum gap. Thus $C<0.0026$.

Let $z$ be the supremum of $\sqrt{\langle A\rangle}$ up to the time of interest. An average of the form $\sum_i Y_i w(K_{-i})/J$ has expectation bounded in absolute value by $2z\max|w|$, by splitting each spin into its upper and lower parts. Initially $\sin\theta(0)<0.04$. Integrating the Heisenberg identity therefore yields
$$
 z^2\le0.04^2+2Cz+0.000020,\qquad z<0.044 .
$$
This holds for every $J$. It bounds the probability for any particular effective spin to occupy the instantaneous lower level.

For the norm acting on the actual state, the average with coefficient $w$ above connects symmetric number states $k\to k+1$ with absolute matrix element $|w(k)|\sqrt{(k+1)(J-k)}/J$. The raising and lowering parts thus give a combined bound of $(2z+1/\sqrt J)\max|w|$. Integrating the same identity in the initial state, with all operators pulled back by unitary evolution, gives

```math
 \|(A-0.0016)\Psi(y)\|
 \le |p_0-0.0016|+\sqrt{p_0(1-p_0)/J}
   +(2z+1/\sqrt J)C+0.000020<0.00028
```

for $J\ge10^8$. The initial lower fraction $p_0=\sin^2\theta(0)$ lies between $0.00158$ and $0.0016$, and its initial count is binomial. This is an estimate on the **state vector**, hence on a second moment. It gives information about fluctuations that a mean alone cannot provide.

## 3. Can the local record still be read?

[The local calculation](Local.md) transfers this collective estimate to the finite receiver without assuming that the 128 steps have independent occupations. The high-frequency solution [plotted in the demo](../index.html) uses the semiclassical law, so its more precise product probabilities cannot be substituted here.

All message sectors are related by unitaries independent of scale. Consequently even a gravity probe that couples only through the indicated matter energy and its scale derivatives has no sign signal in this model, provided its own dynamics and initial state respect the same symmetry. That includes higher moments. Sharing orbitals instead of using private routes can defeat that conclusion, as the [fermion example](../Noise/README.md) shows. This protection is a property of the chosen coupling. The reduced global generator gives no theorem of strict spatial causality.

# A clock made of counts

**Daniel John Murray · The Bounded Observer · R462 · Written theorem for review**

[Continuous score](Rule.md) · [Clock checks](clock.py) · [Transcript](clock.txt) · [Controlled comparisons](Trial.md)

Start with one repeatable step and an integer count. There is no duration between steps in this model. A rotating mode advances by $z=e^{i\theta}$ per step. Its phase is defined on the circle. A proposed advance is $v=e^{i\phi}$. The observer receives a bell after a nonnegative integer $K$ of steps without seeing the count. Its single-mode response is $h(z)=\mathbb E z^K$.

## 1. Classification

Require a real comparison score that is

* affine in the two quadratures of $h(z)$ for each proposed step $v$,
* affine in $\cos\phi,\sin\phi$ for each actual step $z$,
* nonnegative with equality exactly at $z=v$ for the whole circle.

The second condition uses just the first harmonic of the candidate step. It is the circle version of a quadratic error between two unit phases. These restrictions concern how a test is designed.

**Theorem.** Exactly the following waits work,
$$
 \Pr(K=0)=p,\qquad \Pr(K=k)=(1-p)(1-r)r^{k-1},\quad k\ge1,
 \qquad 0\le p<1,\quad 0\le r<1.
$$
Up to a positive constant the unique score is
$$
 s(z,v)=\frac{|z-v|^2}{|1-rz|^2}.
$$
The only finite-support possibility is one step with an optional idle event. Every admissible clock with a genuine choice between different positive counts has an infinite geometric tail. A finite-state randomized clock can implement this by a fresh stop/continue decision each tick. A finite closed supply of random decisions has no such automatic guarantee.

**Proof.** A nonconstant affine function on the circle has a unique minimum opposite its coefficient vector. The requirements force $w(\theta)(1-\cos(\theta-\phi))$ with $w>0$. Evaluate at $\phi=0,\pi,\pi/2$. The three independent functions $w,w\cos\theta,w\sin\theta$ span the same space as $`1,\mathrm{Re}\,h,\mathrm{Im}\,h`$. Thus $1/w=D=A+B\cos\theta+C\sin\theta$ is strictly positive. The span is invariant under reflection in $\theta$. Hence $D(\theta)/D(-\theta)$ and its reciprocal are first-harmonic trigonometric polynomials. Their product equals one. The only units in the Laurent polynomial ring are monomials, as the top and bottom degrees add under multiplication. A positive real monomial on the circle is constant. At zero its value is one. Thus $C=0$, $A>|B|$.

Now $D h$ has only modes $-1,0,1$. Write $p_k=\Pr(K=k)$. At modes $k\ge2$,
$$
 2 A p_k+B(p_{k-1}+p_{k+1})=0 .
$$
The series converges absolutely. If $B=0$, all these probabilities vanish. Otherwise the characteristic roots of $B u^2+2A u+B=0$ are distinct, real and reciprocal. Exactly one has magnitude below one. Summability excludes the growing root. Hence $p_k=p_1 r^{k-1}$ for $k\ge1$. The positive-count mass cannot vanish since the response must separate phases. This gives $p_1>0$, $r\ge0$, and normalization fixes $p_1$. The root equation says $D$ is proportional to $|1-rz|^2$, also true when $B=r=0$.

For the converse subtract any known idle part and divide by $1-p$. Then $h_0=(1-r)z/(1-rz)$. With $D_0=|1-rz|^2$,
$$
 \frac{1}{D_0}=\frac{1+2r\mathrm{Re}(h_0)/(1-r)}{1-r^2},\qquad
 \frac{z}{D_0}=\frac r{D_0}+\frac{h_0}{1-r}.
$$
Thus the claimed score $2/D_0-2\mathrm{Re}(\bar v z/D_0)$ uses only the permitted terms. Its denominator never vanishes.

## 2. Testing a law of steps

Use the stationary supported setting of [Bell](Bell.md). The true step $\Phi$ is any unital completely positive map preserving $\rho$. It need not embed into continuous time. The proposed step $\Psi$ is unitary conjugation preserving the state and exchange algebra. Apply the spectral argument in Bell at integer times. The positive definite sequence of correlations on $\mathbb Z$ has a probability measure on the circle by the Herglotz theorem. The same frame calculation gives a joint frequency weight for $(z,v)$, with mixed moments
$$
 \mathbb E z^k\bar v^j=\mathbb E_P \langle\Psi^j P,\Phi^k P\rangle_\rho,\qquad k\ge0 .
$$
The mean score $Q_r=\mathbb E s(z,v)$ is accessible from the formula for $D_0^{-1}$ above. Only $j=0,1,-1$ and either $k=0$ or one random count are needed. Implementing the candidate steps or expanding their action into permutation words is a resource. For a proposed permutation the predicted steps are simple relabellings.

For any integer $m\ge1$, $|z^m-v^m|\le m|z-v|$. The isometry estimate in Bell therefore yields

```math
 \sup_{A\in\mathcal A,\ \|A\|_{\rm op}\le1}
 \|\Phi^m(A)-\Psi^m(A)\|_\rho^2
 \le 2m^2(1+r)^2 Q_r .
```

Exact zero forces agreement at every step. Conversely equality of the two actions at the first step makes the expectation of $|z-v|^2$ zero, hence $Q_r=0$. A clock stopped forcibly after $L$ positive ticks changes the single-phase response by at most $2r^L$ by coupling. It is then an approximation.

## 3. When the continuous law follows

Assume positive counts and use a coarser tick containing $m$ fine ones. Record the first coarse tick by whose end the bell has rung. For $K'=\lceil K/m\rceil$,
$$
 \Pr(K'>j)=\Pr(K>mj)=r^{mj}.
$$
Thus coarse observers have the same family with continuation parameter $r^m$.

**Extra premise.** Suppose the same waiting event can be represented consistently at unit length and all rational subdivisions, without fixing any waiting rate in advance. Assume $`0<r_1<1`$ at unit length. At length $1/m$ consistency forces the unique positive root $r_{1/m}=r_1^{1/m}$, hence $r_h=e^{-\lambda h}$ on all positive rational lengths with $\lambda=-\log r_1$. The probability of surviving beyond any positive rational time $t$ is $e^{-\lambda t}$. Monotonicity fixes the distribution at all real thresholds by squeezing. Equivalently the rounded waiting durations converge in distribution to that exponential law. For any fixed signed frequencies $x,y$,
$$
 \lim_{h\downarrow0}
 \frac{|e^{ihx}-e^{ihy}|^2}{|1-e^{-\lambda h}e^{ihx}|^2}
 =\frac{(x-y)^2}{\lambda^2+x^2}.
$$
This is the same loss derived independently in [Rule](Rule.md). Both limits use compatibility across arbitrarily fine subdivisions. Neither is licensed by a single finite clock. The convergence is pointwise in frequencies. At any fixed tick, frequencies separated by $2\pi/h$ still have precisely identical steps.

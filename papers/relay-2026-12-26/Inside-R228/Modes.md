# Ten directions in a gravitating recorder

**Daniel John Murray · The Bounded Observer · R228 · Exact worked example**

[Guide](README.md) · [One-line inverse](Labels.md) · [Rational calculation](modes.py) · [Replay](modes.txt)

A clock stays at one material location. It has no map of its neighbours and no list of the directions the waves are travelling. Can it recover the angles between those directions as well as the changing duration of its own ticks?

**In the example below it can recover all 45 unoriented angles and the relative lapse.** The six-direction run in [Labels](Labels.md) admitted two arrangements with different angles. This new example changes the initial state and adds four standing pairs. It keeps the same pressure law, mutual coupling, counter, and Einstein dynamics. It realizes the temporal rank left open by the ten-direction calculation there.

This is an identifiability result under the mode assumptions. It uses ideal, smooth single-line histories. The matrix in this example is poorly conditioned in the raw Taylor coordinates.

## 1 · An exact initial state

Use a homogeneous metric $dT^2-h_{ab}(T)dy^ady^b$ on a three-torus of coordinate periods $2\pi$. Put $U=h^{-1}$, $H=h^{-1}\dot h/2$, $`\vartheta=\mathrm{tr}\,H`$, with a dot denoting proper time. Two homogeneous amplitudes $A_0,A_1$ have $k_0=k_1=0$. Each further amplitude multiplies the two real components $(\cos(k_j\cdot y+\phi_j),\sin(k_j\cdot y+\phi_j))$. The ten nonzero covectors in the forward experiment are

```math
 e_1,\ e_2,\ e_3,\ e_1+e_2,\ e_1+e_3,\ e_2+e_3,\ 
 (1,-1,-1),\ (1,-1,0),\ (1,-1,1),\ (1,1,-1).
```

These pairings give homogeneous total stress and zero total wave momentum. Take $\kappa=\mu^2=m=\lambda=1$, zero cosmological constant and $B=3n^{4/3}/10$. Write $W=\sum A_j^2$, $S=\sum A_j^2 k_j k_j^T$, $\rho=n+B+nW/2$, $p=B/3$. The recording matter has balanced mean populations, coupled to the waves by the same energy $nW/2$ that contributes to gravity. The evolution in this sector is

```math
 \begin{aligned}
 \dot U&=-2HU,&\dot H&=US-\vartheta H+\tfrac12(\rho-p+W)I,\\
 \dot n&=-\vartheta n,& \dot B&=-4\vartheta B/3,\\
 \ddot A_j&=-\vartheta\dot A_j-(1+n+k_j^TUk_j)A_j,&\dot t&=A_0^2 .
 \end{aligned}
```

Initialize $t=0$, $h=H=I$, $n=1$ and

```math
 A=(1,1/2,1/10,\ldots,1/10),\qquad
 \dot A=(1,-1,1,1,-1,1,-1,0,-1,0,0,0)/4 .
```

Then $W=27/20$, $\sum\dot A_j^2=1/2$, $\mathrm{tr}(US)=1/5$. The Hamiltonian constraint is exactly

```math
 \frac{\vartheta^2-\operatorname{tr}(H^2)}2
 =\rho+\frac{\sum\dot A_j^2+W+\operatorname{tr}(US)}2
 =\frac{79}{40}+\frac{41}{40}=3.
```

The momentum constraints hold by pairing. For example, writing $E$ for left minus right of the scalar constraint, substitution of the evolution gives $\dot E=-2\vartheta E$. Hence the constraint persists. The symmetric metric evolution is consistent since $HU$ is initially symmetric and $\partial_T(HU)=USU-\vartheta HU+(\rho-p+W)U/2-2H^2U$ preserves that property. Local analytic evolution exists near the positive initial state. No Euclidean angles are supplied to the inverse.

## 2 · The dynamics actually excite six independent histories

At the one material line add each pair's two phase rates per counter increment. The result is $(A_j/A_0)^2$. Take positive roots near the initial event, giving $f_j=A_j/A_0$ for $j=1,\ldots,11$. Distinguishing the channels and knowing which two form each pair are assumptions. The first homogeneous comparison satisfies $f_1'(0)=-3/8$, with primes denoting counter derivatives.

From the ratio equations of [Labels §1](Labels.md), the observable functions

```math
 r_j=-\frac{f_j''-f_1''f_j'/f_1'}{f_j}=k_j^T Q k_j,
 \quad Q=L^2 U,\quad L=dT/dt,\qquad j=2,\ldots,11
```

depend on the common scalar potential only through the realized history. The inverse need not know its form or impose the gravitational law. Let $y_j$ be the six Taylor coefficients of $r_j$ of orders $0,2,3,4,5,6$. Order one is omitted since isotropic initial expansion makes the first derivative proportional to the initial value. Ordinary Taylor coefficients include division by the factorial.

For the six rows $y_2,\ldots,y_7$ the determinant is

```math
 -\frac{381709}{972000000000000}\equiv516\pmod{1009}.
```

[The script](modes.py) computes this with rational numbers. It obtains each next Taylor coefficient by dividing the corresponding proper-time right side by $A_0^2$, taking the coefficient of order $j$ and dividing by $j+1$. The symmetric-matrix conditions and Hamiltonian constraint are checked at each step. Only the resulting ratio coefficients are handed to the inverse.

Since the determinant is nonzero, the six histories are linearly independent as functions on any sufficiently small interval. Six ordinary evaluation times giving rank six therefore exist. Otherwise all evaluation vectors would lie in a proper linear subspace, yielding a nontrivial constant relation. Here the coefficient functionals themselves replace those six evaluations. In particular six-dimensional temporal excitation and six-dimensional dyad span follow jointly from the data.

## 3 · Recover the determinant, then the angles

Change coordinates from $y_j$ to $x_j$ by making the first six rows coordinate vectors. There is an unknown linear isomorphism $x\mapsto P_x$ taking these data to spatial matrices, with $P_{x_j}=k_j k_j^T$. Thus $\det P_x$ is a nonzero cubic whose gradient vanishes at all ten rows. Vanishing gradient at every coordinate vector removes exactly the 36 monomials with a repeated index. The remaining 24 equations from the other four rows have rank 19 on the 20 squarefree monomials by exact row reduction. The unique line of solutions gives $\mathcal D(x)=c\det P_x$, $c\ne0$.

Let $`x_*=\sum_j x_j`$ and $`G=\nabla^2(-\log|\mathcal D|)(x_*)`$. The sum $`P_*`$ of the dyads is positive definite. For a functional $q$ represented by a symmetric matrix $Q_q$ via $q(x)=\mathrm{tr}(Q_qP_x)$, one has

```math
 G(x,y)=\operatorname{tr}(P_*^{-1}P_xP_*^{-1}P_y),\qquad
 P_{G^{-1}q}=P_* Q_q P_* .
```

The observable functional $q_t$ is fixed by $q_t(x_j)=r_j(t)$. Thus $Q_{q_t}=Q(t)$. Form the dual cubic $\mathcal E(q)=\mathcal D(G^{-1}q)$, a nonzero constant times $\det Q_q$. The relative clock history follows from

```math
 \left(\frac{L(t)}{L(0)}\right)^2=
 \left(\frac{f_1'(0)}{f_1'(t)}\right)^2
 \frac{\mathcal E(q_t)}{\mathcal E(q_0)} .
```

For angles, take a second Hessian $J_t=\nabla^2(-\log|\mathcal E|)(q_t)$ in the dual variables. Its bilinear form on dual variations $X,Y$ is $\mathrm{tr}(Q^{-1}XQ^{-1}Y)$ in symmetric-matrix coordinates. Its inverse on the original data space consequently gives

```math
 J_t^{-1}(x_i,x_j)=\operatorname{tr}(Q P_{x_i}Q P_{x_j})=(k_i^T Q k_j)^2,\qquad
 \cos^2\theta_{ij}(t)=\frac{J_t^{-1}(x_i,x_j)}{r_i(t)r_j(t)} .
```

This is the angle between covector lines in the spatial inverse metric. The factor $L^2$ cancels. Reversing the sign of any individual covector remains invisible to these data.

## 4 · What was checked

The script uses exact derivatives of the fitted cubics in both Hessians. The squared lapse agrees with the withheld forward solution through order nine, beginning with $1-t+51t^2/8-9167t^3/480$. All 45 initial squared cosines also agree as exact fractions. The functional identities give the local result, while these finite checks exercise the reconstruction.

The infinity-norm condition number of the raw six-row coefficient matrix exceeds **901 million** in the chosen units. This depends on the basis and scaling. It cautions against reading precision off the nonzero determinant. Inferring these quantities from finitely many noisy tag measurements, or establishing how often nature supplies suitable standing pairs, remains open.

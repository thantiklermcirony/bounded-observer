# What the observer has to pay

**R170 · An exact countermodel and a conserved comparison** · [Guide](README.md) · [Calculation](exchange.py) · [Results](exchange.txt) · [Spatial version](Compatible.md)

## 1. Two copies and a momentum account

Fix the other components and split two identical active loads $x,x$ into $x+h v,x-h v$. Every additive linear label is unchanged. With $j_n=Q/2$, the exact total change in momentum along $n$ is $h^2Q(v)$. For the scalar and gauge variables of [Fields](Fields.md) the change is entirely along $n$. The scalar gradient changes along $n$ and the cross product of two transverse increments also points along $n$.

Suppose a second subsystem can take the opposite momentum change while returning all other compared labels, costing at most $c h^2|Q(v)|+C h^4$. If there is no decrease in combined energy for this comparison, [Flow](Flow.md) applies. A smooth recoil energy stationary at rest gives a quadratic cost in the momentum change, hence order $h^4$. One realization within a scalar model uses two more cells with opposite nonzero gradients $\pm k n$ and momenta stationary for their own energy. Change their momenta by $\pm s$, where $s=-h^2Q(v)/(2k)$. The two changes cancel in the momentum label of the scalar, give spatial momentum $2ks n$, and cost $O(h^4)$. Other scalar and gauge variables are frozen. Availability of those states and freedom from extra charges or leading interface work are substantive assumptions.

A bound on the expense alone says nothing about whether the **combined** comparison can lower energy. The second premise is the difficult one. A body can carry energy that is available for extraction even when the complete laboratory has zero momentum.

## 2. A model that passes an isolated test everywhere

Take one scalar in three spatial dimensions, with momentum $q$ and gradient $k$,

$$
 F(q,k)=\sqrt{(1+q^2)(1+|k|^2)}-1,\qquad j=qk.
$$

This smooth energy is bounded below, has canonical quadratic behavior at zero, and satisfies $F_q F_k=qk$ exactly. At $(q,k)=(3/4,0)$ its speeds are $\pm4/5$ in the flux calibration. The [finite theorem](Reach.md) checks the derivatives.

Since $`F+1=\|(1,q,k,j)\|`$, convexity of this norm proves that no arrangement of copies of a common background with fixed total $q,k,j$ lowers their energy. This includes isolated homogeneous data at every load. For any split preserving the means of $q,k$ but changing total momentum, the same triangle inequality bounds the energy drop by the size of the total momentum change. Thus the price **one** in [Flow](Flow.md) would allow this model globally. Even a strictly smaller price at each point is possible. The supporting plane of the norm gives the bound $|qk|/\sqrt{(1+q^2)(1+|k|^2)}<1$. Its supremum is one.

For $q=k_n=d$ with no transverse gradient, split along $v=(1,-1)$. Then $Q(v)=-2$ and

$$
 \frac{-v^TF''v}{|Q(v)|}=\frac{d^2-1}{d^2+1}.
$$

Every fixed price below one is eventually defeated. At $c=0.99$ the first violating positive integer $d$ is 15. At $c=0.999999$ it is 1415. This explains why a local or low-load test can be reassuring even when the desired conclusion fails.

## 3. Put the apparatus inside the model

Use four equal cells of that same energy and take gradients along one axis. The first two cells begin at $(2,2)$, the others at $(0,1)$ and $(0,-1)$. End at

$$
 (2+h,2-h),\quad(2-h,2+h),\quad(h^2,1),\quad(-h^2,-1).
$$

Both configurations sum to $(\sum q,\sum k,\sum qk)=(4,4,8)$. The target momentum falls by $2h^2$ while the buffer absorbs exactly $2h^2$. Their combined energy change is

$$
 2\big(\sqrt{25-6h^2+h^4}-5\big)+2\sqrt2\big(\sqrt{1+h^4}-1\big).
$$

At $h=1/4$ the energy falls by **0.0689773470** in these dimensionless units. [The replay](exchange.py) encloses the answer by rational bounds and tests 256 amplitudes. Replacing the buffer by a reflected copy of the first pair also gives an energy drop, now at total momentum zero. A proper half turn implements the reflection of the chosen direction in three dimensions. The negative second variation also works with the smooth compatible sinusoid of [Compatible](Compatible.md).

This is a comparison of allowed initial states. Energy released would have to go somewhere. A work store, an accessible transfer operation, any dissipative cost and resetting the initial resources must all be accounted for in a dynamical experiment. No closed cycle extracting work is implied. The countermodel isolates the difference between holding momentum fixed in each part and permitting the parts to exchange it.

## 4. Relation to existing physics

The distinction has precedents. [Deser and Sarioglu](https://arxiv.org/abs/hep-th/9712067) discuss the Hamiltonian stress condition in interacting gauge models and related scalar constructions. [Kiessling, p. 6](https://arxiv.org/pdf/1107.2333#page=6) exhibits the distinction between separate convexity and joint nonconvexity in electromagnetic Born–Infeld energy. [Brenier](https://www.numdam.org/item/SEDP_2004-2005____A7_0.pdf) studies the enlarged Born–Infeld system. The scalar example above can be checked directly without identifying it with that full gauge system. Our question is which comparisons, with which budget, force a common principal cone. These references do not verify the proposed stability condition for nature. No priority claim is made.

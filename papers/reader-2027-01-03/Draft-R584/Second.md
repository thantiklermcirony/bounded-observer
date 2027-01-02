# How many interactions does a reserve controller need?

**Bounded Observer R584 · Written second-order theorem and numerical controls**  
[Apparatus, price theorem and first lifetime law](Pressure.md) · [Calculation](second.py) · [Transcript](second.txt)

At break-even, a fixed efficient interaction and the best feedback rule give the same leading lifetime, proportional to the square of capacity. Look one order closer. **Feedback can buy an additional capacity times log capacity in expected operating rounds.** A fixed number of available interactions cannot recover this gain, even if the controller remembers every past outcome and redesigns the entire menu for each capacity.

The mechanism is a trade between fluctuations and mean draw. Along the efficient frontier, a small change in transfer probability increases the mean draw after rebates only to second order near the break-even choice. Its effect on variance is first order unless the success probability is exactly one half. When the bank is nearly full, upward fluctuations are partly wasted. Reducing the variance there can pay for a small mean loss. Deeper into the deficit the same loss becomes more expensive. This selects a succession of different interactions as a function of **reserve already spent**.

## 1. Result and units

Use [Pressure, sections 1–5](Pressure.md) with the same eligibility, known fixed parameters, deterministic supplier bill, independent fresh interiors, overhead $h>0$, full initial reserve $M$, and critical rebate $b=e$. A policy may select an affordable design using the whole history and private randomness before the next outcome. One paid round costs $c=h+C$ and returns $b X$ with $X$ Bernoulli of probability $p$. A controller stops when it chooses to stop or cannot pay. We maximize expected paid rounds. The count includes failed attempts.

Measure energy in **rebates** for this note. Define

```math
 L=M/b,\qquad x=(M-R)/b,\qquad Y=c/b-X,\qquad x'=(x+Y)_+ .
```

Here $L$ is capacity in rebate units and $x$ is deficit. Every paid step has $x'\le L$. The logarithms below have dimensionless arguments. The symbol $s^2$ in this note is the variance in rebate units, equal to the variance in Pressure section 5 divided by $b^2$. Put

```math
 p_*= \Gamma'(b),\quad s^2=p_*(1-p_*),\quad
 k=1-2p_*,\quad G=b\Gamma''(b),\qquad
 A=\frac{G k^2}{2s^2}.
```

Here $A$ names the coefficient of the lifetime correction, separate from the copy count notation in Pressure. All of $L,x,s^2,G,A$ are dimensionless. The active branch there is smooth at $b$ and $G>0$, as shown below. In this note use $K$ and $f(y)$ from Pressure for the transfer ceiling and the factor $\sin^2(y/2)$.

Let $T_J(L)$ be the supremum of expected paid rounds if the menu contains at most $J$ distinct eligible designs, chosen before the run. The menu may depend on capacity. The controller can switch among its entries without an extra fee. It can randomize its choice among them. A new interpolated design counts as a new entry. For $J=\infty$ allow every eligible design. Then, uniformly over positive integer $J$ as $L$ grows,

```math
 \boxed{\displaystyle
 T_J(L)=\frac{L^2+A L\,H_J(\log L)}{s^2}+O(L),\qquad
 H_J(t)=2J\tanh\!\left(\frac{t}{2J}\right),\qquad H_\infty(t)=t .}
```

Constants may depend on the fixed model and its prices. The estimate is **not** an exact finite-capacity optimum. An explicit policy attaining the displayed precision is given in section 4.

For $`p_*\ne1/2`$ this has three distinct consequences.

* All bounded menus give $L^2/s^2+O(L)$. Unrestricted feedback eventually improves on the **best** fixed design by $(A/s^2)L\log L+O(L)$, even if that design is chosen afresh for each capacity.
* To obtain the full coefficient of $L\log L$ it is necessary and sufficient that $J/\log L$ tend to infinity. When $J$ is proportional to $\log L$, the ratio $H_J(\log L)/\log L$ specifies the fraction recovered.
* To match the optimum up to an additive $O(L)$, it is necessary and sufficient that $J$ be at least a constant times $(\log L)^{3/2}$ for all sufficiently large $L$. Indeed $t-H_J(t)\sim t^3/(12J^2)$ when $J/t\to\infty$, by Taylor expansion.

If $`p_*=1/2`$, $A=0$. No logarithmic advantage follows in that case. The number of menu entries counts distinct calibrated interactions. Maintaining, pricing and selecting them needs physical machinery whose additional cost is excluded by the apparatus model.

## 2. Local shape of the available actions

For each design put $`u=p-p_*`$, $\Delta=\mathbb E Y=c/b-p\ge0$. For a small relative change $z$ in the price define

```math
 \rho(z)=\frac{\Gamma(b(1+z))-h}{b}-p_*z
        =\sup_{\rm designs}\{zu-\Delta\}.
```

The price theorem in Pressure gives $\rho(z)=Gz^2/2+O(|z|^3)$. In particular $G$ is finite. To see strict positivity, keep the maximizing pair width $y$ fixed at price $b$ and vary only the tilt $a$ around its interior optimum. The second derivative in $a$ of the normalized objective there is negative, since the probability is a strictly concave quadratic and the bill is affine. The derivative of probability with respect to $a$ is strictly positive because $a<1/2$. Moving $a$ by a suitable nonzero multiple of $z$ raises the optimized value above the tangent by a positive constant times $z^2$. This gives $G>0$.

There are two useful bounds, uniform over all eligible designs,

$$
 \Delta\ge c_0 u^2,\qquad
 \Delta\ge\frac{u^2}{2G}-C_0|u|^3\quad\text{for small }|u|.
$$

For the first use $\Delta\ge zu-\rho(z)$ at $z$ a small positive multiple of $u$, using $|u|\le1$. For the second choose $z=u/G$. Conversely the maximizing ladder at price $b(1+z)$ obeys

$$
 u=Gz+O(z^2),\qquad \Delta=Gz^2/2+O(|z|^3)
    =u^2/(2G)+O(|u|^3).
$$

This is obtained by differentiation and by equality in the support formula. The proof needs the full support over eligible hidden systems for the upper bound. The lower bound uses only the explicit ladders of [Pressure, section 3](Pressure.md).

## 3. How a menu affects the drift

Choose $d=4+|k|/(1-\lambda_0/b)$, with $`\lambda_0<b`$ the onset price in Pressure. Put $t=x+d$, $q=\log t$, $\alpha=-Gk/2$. For any function $P$ taking values in $[0,1]$ with uniformly bounded Lipschitz constant, use

```math
 W_P(x)=x^2+A\int_0^x (x-v)\frac{P(\log(v+d))}{v+d}\,dv .
```

This function increases on $x\ge0$ and is convex. Its first derivative is $2x+O(\log t)$ and its second derivative is $2+AP(q)/t$. Let $D W_P$ denote its expected increment in one paid step, conditional on the history and the chosen action.

For large $x$ there is no clipping. If $\Delta>1$, convexity gives $D W_P\ge W_P'(x)\Delta$, already much larger than $s^2$. For $\Delta\le1$ we have $|Y|\le2$. On this increment range the second derivative differs from its value at $x$ by $O(t^{-2})$. Thus

$$
 D W_P=W_P'(x)\Delta+
   \left(1+\frac{A P(q)}{2t}\right)
   (s^2+ku-u^2+\Delta^2)+O(t^{-2}).
$$

For $|tu|$ bigger than a sufficiently large fixed constant this is at least $s^2-O(t^{-2})$. Indeed the positive $c_0 x u^2$ from the mean draw absorbs $|ku|+u^2$, and the second moment itself is nonnegative. In the remaining bounded range of $tu$, use the second inequality of section 2 to obtain

$$
 D W_P\ge s^2+
 \frac{(tu-\alpha)^2-\alpha^2[1-P(q)]}{Gt}
 -O(\log t/t^2).
$$

Here $A s^2/2=\alpha^2/G$. For the near-optimal ladders with $|z|=O(1/t)$ the expansion is an equality up to the stated error, by the matching estimate on $\Delta$.

Assume first $\alpha\ne0$. To each menu entry with $u_i/\alpha>0$ assign a center $q_i=\log(\alpha/u_i)$ and response

```math
 P_i(q)=\left[2e^{q-q_i}-e^{2(q-q_i)}\right]_+ .
```

Use $P=\max_i P_i$, or zero if there are no such entries. These functions have a common Lipschitz bound of four. For every entry, including those with the wrong sign,

$$
 (tu_i-\alpha)^2\ge\alpha^2[1-P(q)] .
$$

Therefore $D W_P\ge s^2-O(\log t/t^2)$ at large $x$, uniformly over the choices allowed by this menu. For unrestricted feedback use $P=1$. When $\alpha=0$ use $P=0$ since the square already has the required sign.

### Controlling the accumulated error

To pass from a local expansion to a lifetime bound, define for $x\ge-1$

$$
 F(x)=2x-\tfrac12\log^2(x+d)-\log(x+d).
$$

It is increasing and convex with $F''=\log t/t^2$, and $F(x)=O(1+x)$ for $x\ge0$. In every paid step $D F\ge c_1\log t/t^2$ for a fixed $c_1>0$. Indeed clipping increases $F$, the linear term has nonnegative mean, and with probability at least $1-K$ the step is a failure with $Y=c/b\ge h/b>0$. Integrate the second derivative just over the first half of that fixed minimum step to get the lower bound on the convex remainder.

Thus $W_P+C_1 F$ has drift at least $s^2$ for a fixed sufficiently large $C_1$. On a bounded interval of deficits any negative drift of $W_P$ is uniformly bounded by its initial value there, so increasing $C_1$ handles those states too. All paid actions are affordable, hence $0\le x'\le L$. Sum to stopping, justified by the geometric tail from consecutive failures in Pressure. With initial deficit zero, any policy using this menu satisfies

```math
 s^2\,\mathbb E N\le W_P(L)+O(L)
   =L^2+A L\int_{\log d}^{\log(L+d)} P(q)\,dq+O(L).
```

For the last equality replace $L-v$ in the integral by $L$. The discarded part has absolute value at most $AL$. No error term depends on the number of menu entries.

## 4. Optimal allocation on the log scale

Put $T=\log((L+d)/d)$. On any interval of length $T$ the greatest area under a maximum of $J$ translated profiles $`[2e^q-e^{2q}]_+`$ is $H_J(T)$. To see this, assign each point to an entry attaining the maximum, breaking ties in order. For a set of length $w$, the integral of one profile is greatest on its interval of highest values. This follows by exchanging points below the threshold for points above it, since the profile increases to one and then decreases to zero. Write $v_1,v_2$ for the exponentials of the two endpoints of this best interval relative to the center. They obey $v_2/v_1=e^w$ and $v_1+v_2=2$ by equal endpoint heights. Its area is

$$
 2(v_2-v_1)-(v_2^2-v_1^2)/2=v_2-v_1=2\tanh(w/2).
$$

Concavity and the total assigned length give an upper bound $2J\tanh(T/(2J))$. Partitioning into equal intervals and placing each best profile there attains it. Replacing $T$ by $\log L$ in this expression changes it by $O(1)$ uniformly in $J$, since its derivative in $T$ is bounded by one.

### Explicit controller

For $\alpha\ne0$ the following policy achieves the result of section 1.

1. Divide $[\log d,\log(L+d)]$ into $J$ intervals of equal length. For an interval $[l_i,r_i]$ choose $t_i=(e^{l_i}+e^{r_i})/2$.
2. Store the active ladder maximizing $\lambda_i p-C$ at price $\lambda_i=b(1-k/(2t_i))$. All prices are strictly above onset by the choice of $d$. This is a design parameter. The actual rebate paid for success remains $b$.
3. Before each payment use the entry for the interval containing $\log(x+d)$, with either choice at ties. Stop when this entry is unaffordable. For continuous feedback use $t_i=x+d$ on every attempt instead. If $\alpha=0$ take the one efficient design at all deficits.

Thus switching can be implemented by comparing the current reserve against a finite table of thresholds. No history beyond the current reserve is needed for this performance. The selected price is higher than $b$ for $`p_*>1/2`$, lower for $`p_*<1/2`$. The sign favors decreasing variance in both cases.

For the lower bound choose $P$ in $W_P$ to be the profile of the **planned** center $\log t_i$ on each assigned interval. These pieces join continuously because their heights at the endpoints agree. This function is uniformly Lipschitz. It may differ from the envelope of the actual probabilities used for the upper bound. In the selected interval $`0<t/t_i\le2`$. Therefore the price shift $z=-k/(2t_i)$ is $O(1/t)$ and section 2 gives $tu=\alpha t/t_i+O(1/t)$. Consequently

$$
 (tu-\alpha)^2=\alpha^2[1-P(q)]+O(1/t).
$$

The drift equality in section 3 gives $D W_P=s^2+O(\log t/t^2)$ for large deficits. The same computation works for unrestricted feedback with $P=1$, and for the efficient design with $\alpha=0$. All offered prices lie in a fixed compact interval above onset, so the bills of this policy are uniformly bounded. This bounds the drift from above also at small deficits. Subtract a sufficiently large constant times $F$ to make the drift at most $s^2$ everywhere. At stopping $x=L-O(1)$ since the next bill is bounded. Summation gives

```math
 s^2\,\mathbb E N\ge W_P(L)-O(L).
```

The assigned profiles have exactly the integrated area $H_J(T)$. This proves the matching lower bound and finishes the expansion.

## 5. What the theorem predicts and how to check it

For $r=1/2,D=3,m=2,h=1$ the [calculation](second.txt) gives $`p_*=0.75968012`$, $G=0.20288218$, $A=0.14987557$. At a log range of eight the fractions of the continuously adjustable correction represented by the area formula for one, four, sixteen and sixty-four entries are approximately $0.250$, $0.762$, $0.980$ and $0.999$. These fractions describe a term in the expansion. We have no measured lifetimes. The uncontrolled $O(L)$ may be important at any specified finite capacity.

To check $G$, write $w=(y,a)$ for the optimizing pair at price $b$ and $Q=\nabla^2(C-bp)$ there. Then $`G=b\,(\nabla p)^{\mathsf T}Q^{-1}\nabla p`$ by differentiating the stationary equations. The script checks the positive Hessian and compares this value with centered differences of probability. It tests the drift formula for two examples on opposite sides of $`p_*=1/2`$, at 403 deficits per menu size, and compares 2,000 random menu areas to the formula. At large deficits, direct subtraction of the bill and expected rebate loses precision. The calculation cancels the stationary linear terms first. The local drift checks use numerical quadrature to test the stated policy. The global optimality argument is on paper.

**One separate finite example.** Use the overhead in Pressure section 8 giving $`p_*=3/4`$, and express balances in quarters of a rebate. The standard interaction costs three of these units. Set capacity to $n+1/32$. Whenever completely full, replace the standard design by a premium option costing $3+1/32$ units and succeeding with probability $193/256$. Otherwise choose the standard design. This example uses a small fractional margin at the top and tests a bounded two-entry policy. It serves a different purpose from the equal-log-interval construction.

To check availability, keep the width fixed and write $P_0=K\sin^2(y/2)$. A tilt change raising the bill by $\delta$ **in rebate units** raises probability by $\delta-\beta\delta^2$, where $\beta=4P_0/[4P_0(1-2a)]^2$. This follows by the tilt stationarity equation and the exact quadratic formula for $p$. At the indicated optimum $\beta$ is about $11.34$. The following argument supplies the needed margin independently of numerical calibration.

For $r=1/2,D=3,m=2$ we have $K=6/7$. The onset satisfies $`2<y_0<2.4`$, by testing $\tan(y/2)=y$ at the endpoints. For instance $\sin(1)<1$, $\cos(1)>1/2$, $\sin(1.2)>0.912$ and $\cos(1.2)<0.3664$ by the alternating series. Hence $K f(y_0)=K y_0^2/(1+y_0^2)<3/4$. The continuous active branch tends to $K>3/4$. It reaches $`p_*=3/4`$ above onset, giving a strictly positive overhead $h=\Gamma(b)$.

Here $\beta=1/[4(P_0-3/4)]$. Suppose $P_0\le3/4+1/256$. Then $f(y)=P_0/K<0.88$, so $\tan(y/2)<3$. Width stationarity gives $`b=[1+(3/2)Ka]\tan(y/2)/p_*<7`$. Tilt stationarity therefore gives $1-2a=(3/2)y/[4b f(y)]>3/28$, implying $P_0-3/4=P_0(1-2a)^2>1/256$, a contradiction. Thus $\beta<64$. A bill increment $1/128$ remains on the increasing side of the tilt curve and raises probability by more than $1/256$. Choose the smaller tilt change giving exactly $1/256$ and put the remaining bill on a positive multiple of total count in $HT$. This preserves transfer probabilities, cutoff and work ordering as in Pressure. The following stopping calculation uses the two quoted probabilities and bills as exact inputs.

Let $T_i$ be expected rounds at integer balance $i\le n$ and $T_F$ the value at full capacity. For a fixed standard design the fractional residue can be ignored below the full state because all its transitions use whole units. For the feedback version a failure at full leaves exactly $n-3$. With $T_{n+1}=T_F$ we have

$$
 T_i=0\ \ (i<3),\qquad
 T_i=1+\tfrac34 T_{i+1}+\tfrac14 T_{i-3}\ \ (3\le i\le n),\qquad
 T_F=1/(1-p_F)+T_{n-3}.
$$

Use $p_F=3/4$ for the fixed ladder and $193/256$ for feedback. The [rational recursion](second.py) gives about $42.0193$ versus $42.2052$ expected rounds at $n=12$, and $196181.6667$ versus $196193.8519$ at $n=768$. This compares with a particular fixed design. The asymptotic upper bound against **all** fixed designs follows separately from sections 2–4.

The stochastic proof uses the support function and its smooth curvature. Any other eligible technology with the stated local support properties, failure bound and deterministic bill would have the same expansion with its own constants. The quantum part identifies the feasible support and supplies the interactions attaining it. Neither the financial terms nor free feedback are laws of nature. Design-dependent selection fees, inaccurate balances or persistent cartridges can change this result.

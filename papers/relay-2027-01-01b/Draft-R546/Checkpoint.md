# What is lost when three comparison rates become one?

**Daniel John Murray · Bounded Observer R546 · Exact checkpoints**

[Calculation](checkpoint.py) · [Replay](checkpoint.txt)

An observer runs three tests. Each takes at most five steps. Averaged across the tests, one in ten comparisons fails. What can happen at step eight?

If the three failure probabilities are $0.3,0,0$, the answer is **exactly 0.3**. If they are $0.1,0.1,0.1$, **every probability from zero to 0.676** is possible. Both sets of rates have the same mean. The distinction comes from keeping track of which test failed.

## 1. The experiment

Use one fixed unitary step $U$, one fixed unitary probe $S$ and fresh preparations of the same state $\psi$. A mixed state can be purified mathematically, with the operations extended by identity on the reference. Write
$$
 a_n=SU^n\psi,\qquad b_n=U^nS\psi,\qquad h=a_0=b_0 .
$$
In an equal coherent comparison of two paths $v,w$, the negative outcome has probability

```math
 P(v,w)=\tfrac14\|v-w\|^2=\tfrac12(1-\mathrm{Re}\,v^*w).
```

Use the real part of the inner product throughout. Fix integers $1\le j\le M$. The observed probabilities and the future question are
$$
 q_1=P(a_M,h),\quad q_2=P(a_j,b_j),\quad q_3=P(b_M,h),\quad
 p=P(a_{M+j},b_{M+j}).
$$
The opening example uses $M=5,j=3$. These are exact probabilities. Sampling error requires a separate analysis.

The dimension is finite with no imposed ceiling. No stationarity is assumed. The comparisons require common phases, coherent padding of unequal paths and erasure of route information. Access to an unknown operation alone need not supply coherent control, as explained by [Araújo and colleagues](https://arxiv.org/abs/1309.7976). A schedule label cannot change the actions of $U$ or $S$.

## 2. If only the mean survives

Let $q=(q_1+q_2+q_3)/3$ and define

```math
 F(q)=\begin{cases}
 q(3-4q)^2,&0\le q\le1/4,\\
 1,&1/4<q\le1 .
 \end{cases}
```

Then at **every** fixed schedule the exact range is
$$
 \boxed{1-F(1-q)\le p\le F(q).}
$$
For $M>j$ every $q$ in $[0,1]$ is possible. For $M=j$ the feasible range is $[0,3/4]$. Every point of the displayed interval can already occur with $q_1=q_2=q_3=q$ and an involutory probe $S^2=I$.

This sharpens the scope of the upper bound in R545, Validation §1, which exhibited equality for $M=2j$. The upper bound is sharp separately for every allowed schedule. At $1/4\le q\le3/4$ the mean leaves the whole unit interval open. Above $3/4$ a high mean **does** force failure away from zero. At $q=0.9$, for instance, $p\ge0.324$.

## 3. If each rate survives

Convert a failure probability $t$ to its full spherical angle $T(t)=2\arcsin\sqrt t$. Put
$$
 \alpha=T(q_1),\quad\beta=T(q_2),\quad\gamma=T(q_3),\quad\delta=T(p),
 \qquad I=[|\alpha-\beta|,\ \pi-|\pi-\alpha-\beta|].
$$
For $M>j$ there is no further restriction on the three rates. For $M=j$ require $\gamma\in I$. In either case the exact interval is
$$
 \boxed{\mathrm{dist}(\gamma,I)\le\delta
 \le\pi-\mathrm{dist}(\pi-\gamma,I).}
$$
Distance here is ordinary distance to an interval of real numbers. Convert either endpoint $t$ back to a probability by $\sin^2(t/2)$. In the opening example with rates $0.3,0,0$, the interval $I$ contains just $\alpha$, and both bounds equal $\alpha$.

**Proof of the angle constraints.** Put $x=a_{M+j}$, $a=a_j$, $b=b_j$, $y=b_{M+j}$. Within each family a common shift preserves comparisons, since the two families are orbits of $`SUS^*`$ and $U$ respectively. The consecutive angles of $x,a,b,y$ are therefore $\alpha,\beta,\gamma$. The endpoint angle is $\delta$.

For two spherical steps of lengths $u,v$, the cosine of the angle across both steps is
$$
 \cos u\cos v+\sin u\sin v\cos\phi
$$
where $\phi$ is the relative direction around the middle vector. In three real dimensions this gives every angle from $|u-v|$ through $\pi-|\pi-u-v|$, including the degenerate cases. Thus $z$, the angle between $x$ and $b$, ranges over $I$. At each $z$ the possible $\delta$ run from $|z-\gamma|$ to $\pi-|\pi-z-\gamma|$. Their union has no gaps because the two endpoints depend continuously on $z$ and are ordered. Taking the smallest lower endpoint and the largest upper endpoint gives the claimed interval.

When $M=j$, the starting vector $h$ must have angles $\alpha,\gamma$ with $a,b$. Such a vector exists precisely when $\gamma\in I$, by the same two-step argument. It can be added in the same three real dimensions, since its angles with $x,y$ are unspecified. The four-vector constraint is the geometry behind the arcsine inequalities of [Masanes, equation (5)](https://arxiv.org/pdf/quant-ph/0309137#page=2). Here the four vectors are paths of one device. There is no spatial separation assumption.

## 4. Why averaging gives exactly the first interval

The endpoint distance satisfies $\delta\le\alpha+\beta+\gamma$. Shorten the three angles proportionally until their sum is $\delta$, leaving them zero if their sum was zero. This can only decrease their failure probabilities. For any pair of shortened angles $u,v$, their sum is at most $\pi$. Replacing them by their mean cannot increase the sum of their failure probabilities, since
$$
 \sin^2(u/2)+\sin^2(v/2)-2\sin^2((u+v)/4)
 =\cos((u+v)/2)\big(1-\cos((u-v)/2)\big)\ge0 .
$$
Repeatedly average the largest and smallest. The range at least halves each time, so $q\ge\sin^2(\delta/6)$. Inverting on $[0,\pi]$ gives $p\le F(q)$. Replacing the chain by $x,-a,b,-y$ complements every link probability and the endpoint probability. Applying the same geometric bound gives $1-p\le F(1-q)$. This use of signs is a vector inequality and needs no change to the device.

For $M=j$ the three tests compare the three pairs among $h,a,b$, giving $`q=(9-\|h+a+b\|^2)/12\le3/4`$. To attain the bounds set all three angles equal to $t=T(q)$. Then $I=[0,2\min(t,\pi-t)]$, and $t\in I$ exactly when $q\le3/4$. Section 3 gives
$$
 \max(0,3t-2\pi)\le\delta\le\min(\pi,3t).
$$
Taking $\sin^2(\delta/2)$ gives precisely the interval in section 2 by the triple-angle identity.

## 5. One step and one probe attain every answer

It remains to realize the vectors rather than just their geometry. Use $M$ blocks of three real coordinates, numbered cyclically from zero. Start with $h$ in block zero. We construct orthogonal steps $A,B$ whose orbits pass through $a,b$ at count $j$ and $x,y$ at count $M+j$. All four vectors occupy the same block, numbered $j$ modulo $M$.

**If $`j<M`$**, choose any unit $h$. The step $A$ advances one block. On entering block $j$ apply a fixed orthogonal map $C$ taking $h$ to $a$. On entering block zero apply a fixed orthogonal map $D$ taking $a$ to $C^{-1}x$. All other transitions carry the coordinates unchanged. Consequently $A^j h=a$, $A^M h=Da$ and $A^{M+j}h=CDa=x$. The return comparison with $h$ has the desired angle since $\langle Da,h\rangle=\langle x,a\rangle$. Use the same construction for $B$ with $b,y$.

**If $j=M$**, use the vector $h$ found in section 3. The map $h\mapsto a,\ a\mapsto x$ preserves the two-vector Gram matrix since $\langle h,a\rangle=\langle a,x\rangle$. It extends to an orthogonal map even for dependent vectors. Apply that map on each return to block zero, leaving all other transitions unchanged. This realizes both required visits. Use $h\mapsto b,\ b\mapsto y$ for the other step.

Finally view these real matrices as complex unitaries. On a direct sum take
$$
 U=B\oplus A,\qquad S(v,w)=(w,v),\qquad \psi=(0,h).
$$
Then $a_n=(A^nh,0)$ and $b_n=(B^nh,0)$. The same $U,S,\psi$ give all three earlier probabilities and the chosen future one. The dimension is at most $6M$. This construction supplies an upper bound on required memory. A specific smaller device need not attain each endpoint.

**Reader note on R545.** In Validation §2, after combining repeated labels in a fitted row, omit a row with $L_i=0$ before normalizing or dividing by $L_i$. Its sampling weight and contribution are both zero. For example, taking both fitted coefficient vectors zero removes the middle row. The earlier program already returns zero for that case.

Run **python -B checkpoint.py** with Python 3.11 and NumPy, assertions enabled. The script checks 1,656 explicit finite devices across 27 schedules, including equal counts, unequal counts and unequal rates. It also tests 28 impossible histories. These are synthetic checks of the formulas and realizations. No experimental results or priority claim are implied.

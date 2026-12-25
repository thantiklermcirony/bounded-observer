# Two simultaneous launches remove the matched delay

**R150 · Finite order test · Conditional derivation [D]**

[Main study](README.md) · [Removing simultaneity too](Machine.md) · [Polynomial argument and launch comparison](Common.lean)

One laboratory launches both routes together at event $a$, and both again at $b>a$. The actual time between these events can be unknown. At each launch one pulse takes a fast outward route and one takes an intermediate outward route. Both return on the same left-going channel. Send each reply out again on its original route. Mark the fourth and fifth fast completions and the third intermediate completion for each launch.

**The test asks for two strict nestings.** The interval between third intermediate completions must contain both intervals between fast completions, fourth against fourth and fifth against fifth. The two descriptions share the same launch events. Within either chart there is just one initial spacing. This removes the comparison between separate delays at different times.

## The contradiction

First let the sender test its own stationary round-trip ratio $r_S$. This is the increase in intermediate duration divided by the increase in fast duration when switching from a near to a far target, both at rest relative to the sender. Run two races, each with three intermediate trips and $m$ fast trips. One sequence takes the far intermediate and near fast routes. The other takes the near intermediate and far fast routes. Identical counts cancel fixed delays matched across the two distances. If the first sequence finishes later for $m=4$ and earlier for $m=5$, then $`4/3<r_S<5/3`$. Both outcomes use strict order.

Now suppose the moving target's stationary ratio $r_T$ lies anywhere in the same closed bracket. In the target chart let $F(t)=At+c$ and $G(t)=Bt+e$ be the two moving-target return maps along the sender's worldline. Straight trajectories, three repeatable speeds and fixed route delays give

$$
B=1+r_T(A-1),\qquad A,B>0.
$$

This follows from the return-time calculation in the main study. For a target at rest, sender velocity $u$ and signal velocities $`L<0<C<R`$, the two stretches are $(-L)(j-u)/((u-L)j)$ for $j=R,C$. Subtracting one gives $u(L-j)/((u-L)j)$. The ratio of the coefficients of $u/(u-L)$ is exactly $r_T=(1/C-1/L)/(1/R-1/L)$. The relation also holds at $u=0$.

In this chart the common input spacing $d=b-a$ gives three output spacings $A^4d,A^5d,B^3d$. Strict nesting implies $B^3>A^4$ and $B^3>A^5$. Both cannot hold under the bracket.

* When $A\le1$, the lower end gives $3B\le4A-1$. Also

$$
27A^4-(4A-1)^3=(A-1)^2\frac{(27A-5)^2+2}{27}\ge0 .
$$

* When $A\ge1$, the upper end gives $3B\le5A-2$. Writing $h=A-1$ gives

$$
27A^5-(5A-2)^3=h^2(45+145h+135h^2+27h^3)\ge0 .
$$

Thus the target ratio lies **outside** the sender's bracket. No sign of relative motion was supplied. No common numerical rate between clocks was used. An increasing relabelling of timestamps leaves the strict comparisons intact. The result does not tell us on which side of the bracket the target lies without more evidence.

## An explicit schedule

In the sender chart take $L=-4/3,C=2/3,R=4/3$, sender velocity zero and target position $4+(4/9)t$. Immediate replies would give $2t+9$ and $4t+27$. Let the target wait $93/4$ units of this chart's time before each fast reply while continuing to move. This adds $(4/3)(93/4)=31$ to the fast intercept. Use immediate intermediate replies. Then

$$
F(t)=2t+40,\qquad G(t)=4t+27.
$$

| Sender event | First train | Second train |
|---|---:|---:|
| Both routes launched | 0 | 24 |
| Third intermediate completion | 567 | 2103 |
| Fourth fast completion | 600 | 984 |
| Fifth fast completion | 1240 | 2008 |

The narrowest of the four margins is 33. Errors smaller than $33/2$ per reported completion preserve the four inequalities in these coordinates. This bound concerns observation error only. The sender's stationary ratio is $3/2$. The target moving in this common chart has ratio 3. In the test itself the second number need not be known.

## What must still work

The schedule uses a deliberate fixed delay on one route. The **equality of two independent launch intervals** has disappeared. Stable return physics remains necessary. The target must handle overlapping requests without queuing, and a fourth fast completion must be marked without interfering with the fifth trip. Both laboratories must identify the same events, directions and routes, including any fixed relays. The stationary experiment must test the same families as the moving experiment. Time-varying drift in the route laws, mislabeled replies and route-dependent launch offsets can invalidate the inference.

In particular, with immediate replies the two affine maps share the fixed point where the two worldlines meet when extended. On one side of that point a larger stretch puts both return marks later, preventing this nesting. The unequal route delays in the example have an operational purpose. In a receding chart where $B^3>\max(A^4,A^5)$, increasing the fast intercept enough puts both fast completions later at the first launch. Moving the second launch sufficiently late then puts both earlier at that launch. This requires enough room and time. A failure to achieve the nested pattern gives no proof of agreement.

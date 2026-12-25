# How much can each trip vary?

[Main study](README.md) · [Verification scope](Checks.md)

**R151 · Conditional error bound [D]**

[Exact arithmetic](margin.py) · [Replay](margin.txt)

The R150 moving test can retain one extra comparison. Check that the later fourth fast return precedes the earlier fifth fast return. Together with the other marks this gives a bound valid even when neither echo stretch has a known upper limit.

**Result.** In the proposed target chart, let $h>0$ be a certified lower bound on every adjacent gap in each of the two lists below. If the target's stationary ratio belongs to $[4/3,5/3]$, at least one moving trip must depart from its affine prediction by at least $0.4104360505h$. This factor is within $10^{-9}$ of an explicit counterexample. The stationary check has a separate threshold of $1/8$ of its own certified spacing.

A rank alone supplies no numerical $h$. Both the bound on trip variation and the spacing must use the same candidate chart along the sender's worldline. A known recovery time on that line can supply a lower bound if it is valid in that chart. With calibrated timestamp errors bounded by $\eta$, subtract $2\eta$ from the measured minimum. An arbitrary monotone relabelling preserves the order and can destroy the spacing guarantee. Neither the spacing nor the allowed variation can simply be copied from the other laboratory.

## 1. Stationary races

Call the sender's minimum spacing $h_S$. Require this gap both between the two starts and between the two finishes in each race. Write $c,f>0$ for the ideal near-to-far increases in intermediate and fast durations. X takes three far intermediate trips and $m$ near fast trips. Y exchanges near and far. Let $e_S$ bound the absolute variation of each completed trip, including processing, from its fixed stationary duration. Y starts later and finishes earlier at $m=4$. X does so at $m=5$. Subtract durations to get

$$
3c-4f\ge2h_S-14e_S,\qquad 5f-3c\ge2h_S-16e_S .
$$

Hence $e_S\le h_S/8$ certifies the closed bracket for $c/f$. The factor is sharp for these inequalities. Set $h_S=1$, $f=10$ and $c=5f/3+(16e_S-2)/6$. Just above $e_S=1/8$ the ratio exceeds the bracket. With unit start gaps the four-trip test still works without errors. The five-trip test works if all eight X trips shorten by $e_S$ and all eight Y trips lengthen by $e_S$. Take positive near durations large enough to permit these shifts.

## 2. Moving marks

Write $F_i(t),G_i(t)$ for the actual $`i`$th fast and intermediate completions from launch $t$. Each completed trip from its **actual** starting event obeys $t'=At+c_F+\xi$ or $t'=Bt+c_G+\xi$. The offsets and positive stretches are fixed within this chart. Each occurrence may have a different error $|\xi|\le e$. No independence or unbiasedness is assumed. Impose $B=1+r(A-1)$ with $4/3\le r\le5/3$. Drift of this relation requires its own error allowance or a justification that the per-trip budget covers it.

Retain these two ordered lists, using a minimum gap $h$ within each.

```math
a<\alpha<\beta<b ,
```

```math
G_3(\alpha)<F_4(a)<F_4(b)<F_5(a)<F_5(b)<G_3(\beta).
```

The R150 machine has launch marks $0,0.5,25.5,26$ and completion marks $599,615,1031,1271,2103,2199$. Its nominal gaps have minima $0.5$ and $16$ in the simulator's time. These values illustrate the test. They do not calibrate a second chart.

Divide times by $h$, set $E=e/h$ and let $z\ge1$ be the normalized intermediate launch span. The fast launch span is at least $z+2$. Let $f_4,f_5,g_3$ be the normalized spans within each return pair. Use

$$
D=A^4,\quad J=A^5,\quad \Lambda=B^3,\quad S_n(w)=1+w+\cdots+w^{n-1},
\quad U=S_4(A),\quad V=S_5(A),\quad T=S_3(B).
$$

Subtracting the two train recurrences gives at most $2E$ new error each trip. Iteration yields

$$
f_4\ge D(z+2)-2EU,\quad f_5\ge J(z+2)-2EV,\quad
g_3\le\Lambda z+2ET.
$$

The ordered marks require $f_4,f_5\ge1$ and $g_3\ge f_4+f_5+3$. The last inequality uses the extra comparison. For upper bounds on $g_3$ we can always replace $B$ by its largest value at fixed $A$.

## 3. Eliminate both unknown stretches

**For $A\le1$** the R150 polynomial inequality gives $\Lambda\le D$. Comparing $g_3$ to $f_4+4$ gives $2E(U+T)\ge4+2D$. Convexity of $w^t$ in $t$ bounds $S_n(w)$ by $(n+1)/2+(n-1)w^n/2$. Thus $E\ge(4+2D)/(9+5D)\ge3/7$.

**For $A\ge1$** take $B=1+5(A-1)/3$ in the upper bound. Then $\Lambda\le J$. Using $z\ge1$ gives

$$
2E(T+U+V)\ge3+3(D+J)-\Lambda .
$$

For $A\ge5/4$ this forces $E>3/7$. The right side minus $6(T+U+V)/7$ has strictly positive coefficients in $A-5/4$. The [replay](margin.py) checks that polynomial identity by rational evaluation at nine distinct points, more than its degree.

**For $1\le A\le5/4$** set $x=A-1$. Then $\Lambda-D=x+7x^2/3+17x^3/27-x^4\ge0$. The weight $p=(\Lambda-D)/J$ lies in $[0,1]$. Use the propagated bound for $f_4$ and a mixture of the two lower bounds for $f_5$, with weight $p$ on its propagated bound. The coefficient of $z$ cancels because $D+pJ=\Lambda$. Thus

$$
E\ge H(x)=\frac{4-p+2\Lambda}{2(T+U+pV)}.
$$

Multiply numerator and denominator by $27J$ to obtain polynomials $N,Q$ with positive coefficients. In ascending powers, $N'Q-NQ'$ has two negative coefficients followed by thirteen positive ones. After division by $x^2$ it increases strictly on $x>0$. Its single positive zero lies between $0.1213$ and $0.1215$. Rational bisection and interval evaluation put the minimum of $H$ strictly between $0.4104360505$ and $0.4104360507$. The code checks all polynomial coefficients exactly.

## 4. Attaining the threshold

Set $E=H(x)$ at the minimizing argument, $r=5/3$, $b=(1+2EV)/J$, and launch at $0,1,b-1,b$. For every early fast trip use error $+E$, for every late fast trip $-E$. Reverse these signs on the intermediate trips. This gives $f_5=1$ and $f_4=Db-2EU$. Choose

$$
c_F=(1+f_4)/D-E,\qquad c_G=((c_F+E)U-1-\Lambda)/T+E.
$$

Then $F_5(0)=F_4(b)+1$, $G_3(1)=F_4(0)-1$ and the equality in the span bound gives $G_3(b-1)=F_5(b)+1$. The root interval bounds in the script ensure $b>3$, $f_4>1$ and both offsets exceed $E$. All trips run forward. The code also constructs the schedule at rational $x=0.1214$ with signed speeds $-1,3/7,1$, a resting target and positive perturbed waits. Its normalized disturbance is $0.410436050594$ to twelve decimal places.

Sharpness concerns these selected order and spacing inequalities with independently permitted trip errors. More retained event orders, exact times, correlated waits, a finite horizon, or restrictions on apparatus motion can strengthen the test. Neither threshold addresses a missing record or an incorrect route label.

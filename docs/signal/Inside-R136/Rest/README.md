[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R136/Rest/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Four moves from rest

**Daniel John Murray · Bounded Observer R136 · A finite criterion for reciprocal gains and one energy scale**

[Lean](../../../../papers/signal-2026-12-25/Inside-R136/Rest/Rest.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R136/Rest/Rest-log.txt) · [Exact checks](../../../../papers/signal-2026-12-25/Inside-R136/Rest/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R136/Rest/check.txt) · [Start with one signal](../Shared/README.md) · [Implement the moves](../Packets/README.md)

## 1. Two directions

Represent a change from rest by two signed transfer amounts $z=(r,l)$. Write $E=r+l$ and $p=r-l$. They can be inferred from energy and scaled momentum by $r=(E+p)/2$, $l=(E-p)/2$. A negative entry may describe an outgoing packet. For an active change of motion $A$ and its physical reflection $B$, assume for the tested transitions only

$$
A(r,l)=(ar+u,bl+v),\qquad B(r,l)=(br+v,al+u)
$$

with $a,b>0$ and launch cost $K=u+v>0$. This is the diagonal form. The [general calculation](../Shared/README.md) obtains it when a single calibrated transfer direction survives the tests there. In that case $a=T+X$, $b=T-X$, $u=(K+P)/2$, $v=(K-P)/2$. Alternatively test two independent diagonal responses directly, in which case the three-step equality there is automatic. We assume no gain product, common energy scale, reciprocity of kinetic cost or identification of reflection with inversion in this second route.

All costs below refer to the same stable body in a fixed internal condition. Require the rest energy to be a lower bound on the tested endpoints, including separately prepared inverse launches. For a word $F$, **Safe** means $E(F0)\ge0$ and there exists a physically admitted preimage $y$ of rest with $Fy=0$ and $E(y)\ge0$. It does not require that the rest label be the only label of its energy.

## 2. Why four steps matter

Apply $W=AB$ and $V=AABB$, reading right to left. Each has a scalar linear part, respectively $sI$ and $s^2 I$, where $s=ab>0$. The energies starting at rest are

$$
L=(1+b)u+(1+a)v,\qquad Q=(1+a)(1+b^2)u+(1+b)(1+a^2)v.
$$

The energies of the reverse words starting at rest are $-L/s$ and $-Q/s^2$. Hence the four lower bounds force $L=Q=0$. The key relation is

$$
Q=(s+a+b-1)L+2(1-s)K.
$$

Since $K>0$ this gives $s=1$. Substitution gives $u+av=v+bu=0$. Thus $B=A^{-1}$ on the affine extension. Also $a\ne1$, and $a+b-2=(a-1)^2/a>0$. Put $m=K/(a+b-2)>0$. Then

$$
u=m(a-1),\quad v=m(b-1),\quad M=2m,\quad (M+K)^2-(u-v)^2=M^2 .
$$

Conversely these gains and shifts give $W=V=I$, including their inverses. In fact in shifted coordinates $(r+m,l+m)$ every allowed word acts by positive factors $(g,1/g)$, so the cost from rest is $m(g+1/g-2)\ge0$. This is an exact characterization for the diagonal class with the specified inverse inputs.

**Sharp length in that class.** At $a=2,b=3/5,u=3,v=-8/5$ all 84 nonempty words of length at most three in $A,B,A^{-1},B^{-1}$ have nonnegative cost. But $AABB$ gives $-14/25$. At $b=2/5,v=-7/5$ the forward four-step test passes and its inverse gives $-1$. The exact enumeration is in [check.txt](../../../../papers/signal-2026-12-25/Inside-R136/Rest/check.txt). Thus three steps cannot suffice using only those scalar lower bounds. These examples have degenerate zero-energy labels. If zero energy forces the rest **label**, then already $W0=0$ gives $u+av=v+bu=0$, forcing $ab=1$ because $K>0$. Measuring momentum as well can shorten the experiment.

## 3. Why different launches agree

Let another launch $C$ have gains $c,d$ and inferred half scale $n$ after passing its own tests. Compare the two orders of operation. For any input the energy difference of $AC$ and $CA$ is the constant

```math
\delta=\big[(a-1)(c-1)+(b-1)(d-1)\big]\, (n-m)
=(a-1)(c-1)\left(1+\frac1{ac}\right)(n-m).
```

Launch $AC(CA)^{-1}$ and its inverse from rest. The two energies are $\delta,-\delta$, so both lower bounds force $\delta=0$. Nontrivial launches imply $n=m$. These mixed tests also take four operations. For a finite list, a connected set of comparisons suffices by equality along paths. The common scale concerns settings of one body. Different species need their own scales.

This is **Rest.twoSettings**. It also recovers the R135 cost symmetry from short sequences, *if* the moving reader converts differences by the same inverse linear action. Indeed the cost of $C$ relative to $A$ becomes

$$
D_{AC}=b(u_C-u_A)+a(v_C-v_A)=m(bc+ad-2)=D_{CA}.
$$

The scalar cost conclusion holds for this formula. Identifying it with an actual moving observer remains an independent physical requirement. The opposite setting costs $2(1+T)K$ for $T=(a+b)/2$, equal to the repeated-launch energy. With $T>1$ this exceeds $4K$, the triangle ceiling if all three costs were squared Euclidean distances. This rejects that interpretation of cost under the stated hypotheses. It leaves Euclidean rulers on an ordinary lab bench intact.

## 4. How much error can hide a failure?

Allow a lower bound $-\epsilon$ on each endpoint under exact affine transport. Then $-\epsilon\le L\le s\epsilon$ and $-\epsilon\le Q\le s^2\epsilon$. Write $h=s+a+b-1$. For $h\ge0$, **Rest.sensitivity** gives

$$
2(s-1)K\le(1+hs)\epsilon,\qquad
2(1-s)K\le(s^2+h)\epsilon.
$$

For fixed unequal gains and $K>0$ these bounds are sharp **for the four readings alone**. If $s>1$ take equality in the first and $L=s\epsilon$. For $s<1$ take equality in the second and $L=-\epsilon$. Solve $u=[L-(1+a)K]/(b-a)$ and $v=K-u$. For $h<0$ retain the four inequalities directly. Under exact individual fits the analogous mixed tolerance is $|M_A-M_C|\le2\epsilon/|(a-1)(c-1)(1+1/(ac))|$. Launches very close to rest give poor scale resolution.

A tolerance for calibration error is different. Errors in the maps, actual preimages and supports can be amplified. Use the [propagation bound](../Packets/README.md) or direct intervals before applying these formulas. A missing physical sequence is missing information. No negative kinetic energy or observational violation has been reported.

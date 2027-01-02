# One approximate frequency and a signed measurement

**R577 · A conservative finite-error extension**  
[Exact threshold](Threshold.md) · [Spectral model](Partner.md) · [Numerical tests](approx.py) · [Output](approx.txt)

Take the calibrated eight-mark family of the preceding papers. Keep exactly the original four zero-phase states at the origin including the independent record. Suppose just one eigenvalue of the untwisted three-site ring lies within **chord distance** $\epsilon\le0.01$ of $-1$. The chord between two unit complex numbers is their ordinary absolute difference. At another twist use the signed contact reading $b$ defined in [the threshold proof](Threshold.md), with its exact projection onto eigenvalue one.

**Result.** The following implication uses operator norm.

```math
 b<-13/16-15\epsilon
 \quad\Longrightarrow\quad
 \|D-I\|\le\epsilon,\qquad
 p\le\epsilon^2/4.
```

Here $p$ is the quarter-turn three-site return probability. The coefficient 15 is a sufficient error allowance. No optimality of that coefficient is claimed. At $\epsilon=0$ this argument needs one frequency and a strong signed reading, without matching the entire frequency list.

For a measured $\widehat b$ with absolute error at most $e$, use $\widehat b+e$ in the strict inequality. Use a simultaneous upper confidence bound for the true spectral distance. At $\epsilon=0.005$ a signed reading of $-0.95$ with error at most $0.05$ passes, since $-0.90<-0.8875$. The resulting upper bound on $p$ is $0.00000625$. These are example error budgets. The test presumes an actual zero-phase contact and calibrated access to its generators. It does not estimate the effect of leakage from other modes, a misidentified contact or a change of the underlying family.

## 1. A negative reading reduces the spectral uncertainty

The resonance at the origin or an equivalent copy has the positive sign. At another twist a negative reading requires two spin states before the independent record is restored. A one-dimensional compression has real scalar generators. By the Schur argument in [the spectral proof](Partner.md), two states imply $D\in SU(2)$ and $F=D^\dagger$. A spectator mixture can be reduced to any pure component with a reading at least as negative. The same applies if the contact is read as a direct sum over ring momenta.

The plus-branch eigenvalues on the untwisted ring are cube roots of unity, at distance at least one from $-1$. The observed near-$`-1`$ eigenvalue must therefore belong to a minus block $-e^{ix_jX}D$, where $x_j=0,2\pi/3,-2\pi/3$. The two eigenvalues of $e^{ix_jX}D$ are conjugate and equally close to one. Hence

```math
 \|D-e^{-ix_jX}\|\le\epsilon .
```

If $x_j=0$ this is the desired norm bound. It also gives $p\le\epsilon^2/4$ by averaging the two squared eigenvalue distances to one, divided by four. We now exclude the other two choices.

## 2. The transverse angles must be close to quarter turns

Suppose $x_j=\pm2\pi/3$. Then the scalar part of $F$ is within $\epsilon$ of $-1/2$ and its transverse coefficient vector has length at most $\epsilon$. These statements use the norm identity for a real quaternionic matrix $aI+i w\cdot\sigma$, whose squared norm is $a^2+|w|^2$.

At the contact write $s_j=\sin j$, $c_j=\cos j$ for coordinates $j=x,y,z$. Use $A,B,a,c$ from [the elimination formula](Threshold.md) and put

$$
 h=|I-A|^2,\quad u=(1-a)c_x,\quad v=c s_x,\quad
 q^2=s_y^2 c_z^2+c_y^2 s_z^2.
$$

The transverse length of $F$ is $`2\sqrt{u^2+v^2}\,q/h`$. First we bound its multiplier below by $1/4$.

* Since $h\le 2(1-a)$, the $u$ contribution alone suffices if $|c_x|\ge1/4$.
* Otherwise $|a|<1/4$. The scalar part $f_0$ of $F$ obeys $1+f_0=2((1-a)^2-c^2)/h$. Hence $c^2\ge(1-a)(-a-f_0)\ge0.75(0.49-0.25)=0.18$. Since $s_x^2>15/16$ and $h\le2.5$, the $v$ contribution suffices.

Consequently $q\le4\epsilon\le0.04$. Since $q^2$ is a convex combination of $s_y^2,c_y^2$ and also of $s_z^2,c_z^2$, either both sines or both cosines are small, bounded by $q$ in modulus. Mixed cases would give $q^2\ge(1-q^2)^2$, impossible here.

To exclude the small sines, let $g$ be the pure contact state with the specified negative bound. In the inner product defining $b$, each factor $T_z g,T_y g$ has norm at least $|b|$, since every generator is a contraction. Their uncompressed versions therefore lose at most $\sqrt{1-b^2}$ in norm of the discarded component. The imaginary part of the full triple $L_z L_x L_y$ is $\cos(2y)I$ by the two Pauli frames in section 4 of [the spectral proof](Partner.md). Comparing the two inner products gives

$$
 \cos(2y)\le b+2\sqrt{1-b^2}
 \le -13/16+2\sqrt{1-(13/16)^2}<0.36 .
$$

Small sines would give $\cos(2y)\ge1-2q^2>0.99$. Thus $|c_y|,|c_z|\le q$. Shift $x$ and either transverse angle by $\pi$ together when needed, leaving the symbol unchanged and both transverse angles near $\pi/2$.

Now $|a|\le q^2$, $|c|\ge(1-q^2)|s_x|$, and $|A|^2=c_y^2c_z^2+c_x^2q^2$. Hence

$$
 \frac{2\sqrt{u^2+v^2}}h
 \ge\frac{2(1-q^2)\sqrt{c_x^2+s_x^4}}{1+3q^2+q^4}
 \ge\frac{\sqrt3(1-q^2)}{1+3q^2+q^4}>1.7.
$$

This gives $q\le\epsilon/1.7$. Using $q^2\ge(1-q^2)(c_y^2+c_z^2)$ and the maximum derivative of the inverse sine on $[-q,q]$,

$$
 |y-\pi/2|+|z-\pi/2|\le\sqrt2 q/(1-q^2)\le0.84\epsilon=:d.
$$

## 3. Compare with the exact transverse contact

At $k_0=(x,\pi/2,\pi/2)$ use the exact comparison walk $D_0=e^{-2ixX}$ of [section 3](Partner.md). Quantities with subscript zero refer to this walk. In particular $A_0=0$, $F_0=e^{2ixX}$. Each exponential changes in operator norm by at most the change in angle. Therefore $`\|A\|\le d`$, $`\|B-B_0\|\le d`$, and $`\|L_j-L_{j,0}\|\le2d`$ from their conjugated Pauli formulas, which are independent of $D$.

The Schur expression gives $`\|F-F_0\|\le 3d+d/(1-d)`$. This follows by first replacing $(I-A)^{-1}$ by $I$, then replacing the two factors of $B$ and dropping $A$. Thus

$$
 |\cos(2x)+1/2|\le w:=\epsilon+3d+d/(1-d).
$$

To compare contact projections use the adjoint equation $V_D^\dagger g=g$. The upper spin is $R$ times the lower spin with $R=-(I-A^\dagger)^{-1}B^\dagger$. Both contacts have dimension two, so the graphs are the entire contact spaces. Their defining maps differ by at most $s=2d/(1-d)$. For each unit vector on either graph, using the same lower spin on the other graph incurs error at most $s$. This implies $`\|P-P_0\|\le s`$, since $(P-P_0)^2=P(I-P_0)P+(I-P)P_0(I-P)$ has orthogonal blocks each bounded by $s^2$. The normalized projection of $g$ on the other graph differs from $g$ by at most $\sqrt2 s$.

In the ordered reading there are two interior projections and three generators. The two endpoint states each cost at most $\sqrt2 s$. Expanding the difference one factor at a time gives

$$
 |b-b_0|\le(2+2\sqrt2)s+6d.
$$

The comparison value is $b_0=-3/4-\cos^2(2x)/4$. Therefore

$$
 -b\le\frac34+\frac{(1/2+w)^2}{4}+(2+2\sqrt2)s+6d
 \le\frac{13}{16}+15\epsilon.
$$

For the last step use $d=0.84\epsilon$, $s\le1.70\epsilon$, $w\le4.37\epsilon$ and $\epsilon\le0.01$. This contradicts the observed strict bound, leaving only the neighbourhood of $I$.

[The numerical checks](approx.txt) generate perturbed contacts by choosing nearby angles, solving for $D$ through $F$, and computing the signed operator directly on the resulting contact. They also check the exclusion near the axial contacts. The paper proof supplies the uniform constants.

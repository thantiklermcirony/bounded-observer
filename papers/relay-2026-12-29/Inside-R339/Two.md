# When can two readings certify balance?

**Daniel John Murray · Bounded Observer · R339 · Exact identification**

[Guide](README.md) · [Exact certificate](two.py) · [Output](two.txt)

**Three settings are necessary for a universal test already in dimension four.** For any two fixed settings there are two different spectra giving exactly the same readings. Even choosing the second setting from the first answer cannot guarantee success in any even dimension of at least four. The situation changes if a particular gap is named **before** the settings are chosen, or a bound on the energy range is available.

Choose two indices independently and uniformly, including equal indices. Write $Z=(E_i-E_j)^2$, $a=g_1^2$, $b=g_2^2$ for distinct positive settings and

$$
A_a=1-M(g_1)=\mathbb E\frac{Z}{a+Z}
$$

with $A_b$ defined alike. Balance means two different energies of equal multiplicity. For squared gap $D>0$ it gives $A_a=D/[2(a+D)]$. Constant spectra are immediately recognizable by $A_a=0$ and are excluded below.

## 1. A closed-form rival for every fixed pair

Take

$$
t=\frac{ab}{a+b+\sqrt{(a+b)^2+5ab}},\qquad
(E_1,E_2,E_3,E_4)=(-\sqrt t,0,0,\sqrt t).
$$

This spectrum gives $A_a=t(2a+5t)/[2(a+t)(a+4t)]$. The squared gap inferred under a balance assumption is

$$
D_a=\frac{2aA_a}{1-2A_a}
=\frac{at(2a+5t)}{a^2+3at-t^2}.
$$

Both denominators are positive since $t<\min(a,b)/2$. In $D_a-D_b$ the numerator after cross multiplication is $t^2(a-b)[ab-2(a+b)t-5t^2]$, zero by construction. Thus the two readings coincide with a balanced spectrum of squared gap $D_a$.

For example $a=1,b=13/8$ give $t=1/4,D_a=13/27$. The two readings are $67/80$ and $31/35$ in both worlds. A third setting $g^2=4$ separates them by exactly $57/82280$. This is an exact-data result. A small separation can be hard to resolve experimentally.

## 2. A sharp range threshold in dimension four

Let $W$ be a promised upper bound on the **squared** spectral diameter. Put $h=W/a,\ l=W/b$. Two readings distinguish every balanced four-entry spectrum from every rival under the bound **if and only if**

$$
\boxed{(2+h+l)(1+h)(1+l)\le4.}
$$

Above this threshold even four distinct energies can imitate balance. One reading never suffices uniformly for a positive bound. Indeed one can shrink the three-level family in Section 1 until both its diameter and its single inferred gap fit.

### A sign that detects agreement

Define $w(z)=1/[(a+z)(b+z)]$, $m_j=\mathbb E[Z^j w(Z)]$ and

$$
K=m_2-2A_a A_b.
$$

Two readings agree with some balanced spectrum exactly when $K=0$. To see this, put $D=m_2/m_1$. Then $A_a=(b+D)m_1$ and $A_b=(a+D)m_1$. Solving $K=0$ gives both balanced readings. Conversely a balanced pair of readings fixes $m_1$ and $m_2$ by these two linear identities $A_a=bm_1+m_2$, $A_b=am_1+m_2$ since $a\ne b$. The inferred $D$ never exceeds the actual squared diameter because it is a weighted mean of squared differences.

### Sufficiency

For now use the actual squared diameter in $h,l$. Sort the four energies and scale their middle spacing to one. Up to reflection the three successive spacings are $t(1+q),1,t(1-q)$ with $t\ge0$ and $0\le q\le1$. Here $t$ is a new shape variable. A zero middle spacing is covered by the limit $t\to\infty$. Put

$$
d=(1+2t)^2,\qquad s=h+l,\qquad p=hl .
$$

Let $z_i$ be the squares of the six numbers $1+2t,1,1+t+tq,1+t-tq,t+tq,t-tq$. The six unordered pairs of distinct indices give squared differences $z_i/d$ in units of the squared diameter, each with weight $1/8$ even when values coincide. Put $w_i=d^2+s d z_i+p z_i^2$. Clearing positive denominators gives

```math
\begin{aligned}
P&=32K\prod_i w_i/(hl)\\
 &=3\sum_i z_i^2\prod_{r\ne i}w_r
 -\sum_{i<j} z_i z_j[2d^2+s d(z_i+z_j)+2p z_i z_j]\prod_{r\ne i,j}w_r .
\end{aligned}
```

The following finite polynomial certificate proves the sign. The [checker](two.py) expands with integer coefficients and verifies each inequality by fractions. It uses no numerical grid.

1. Expand $P$ in $t^i q^{2k}(1-q^2)^{8-k}$ for $2\le i\le24$ and $0\le k\le8$. The direct expansion has only even powers of $q$ through 16. Multiply each $q^{2j}$ by $(q^2+1-q^2)^{8-j}$ to obtain this basis.
2. Each coefficient $C_{ik}(s,p)$ has positive constant term. After division by that term the nine coefficients at $i=2$ are all
   $B=(1+s+p)^2[4-(2+s)(1+s+p)]/2$.
3. For each of the other 198 normalized coefficients subtract $3B/4$. The constant left is $1/4$. Drop all positive nonconstant terms and evaluate the negative terms at $s=3/5,p=9/100$. The smallest lower bound is $45049/2800000>1/64$. This covers the entire required range since $(2+s)(1+s+p)\le4$ implies $s<3/5$ and $p\le s^2/4$.

Hence when $B\ge0$ all coefficients above order two are strictly positive. For $t>0$ this gives $K>0$. At a zero middle spacing the degree-24 term stays strictly positive after dividing by $\prod_i w_i$, also of degree 24. Only $t=0$ remains, exactly balance. Using a larger promised bound preserves the implication by monotonicity of the threshold expression.

### Necessity of the range condition

Fix $a,b$. As the actual squared diameter increases from zero the threshold expression increases strictly from two, crossing four once. If the promised bound is above that crossing, choose $q=0$. At the bound the leading $t^2$ coefficient is negative, so for sufficiently small fixed $t>0$ we get $K<0$. At the crossing the very same shape has $K>0$. Varying the scale continuously gives $K=0$ between them. All four entries are distinct and the inferred balanced gap fits the bound.

### Choosing the second setting after seeing the first

This obstruction holds in **every even dimension $n=2m\ge4$**, independently of the polynomial certificate. For any first setting $a$, answer $M=3/4$, the balanced reading for $D=a$. Whatever distinct $b$ comes next, take $m$ zeros, one entry $r$ and $m-1$ ones. Vary $r$ from zero towards one, rescaling continuously to keep $A_a=1/4$. The scale exists uniquely since the complement increases strictly from zero to at least $3/8$. At $r=0$ the nonzero squared difference has probability $1/2-2/n^2<1/2$, giving $K>0$.

Near $r=1$ write the upper group as $\sqrt W(1+\delta Y)$, where $\sqrt W$ here denotes its mean, $\delta$ is the upper group's spread divided by that mean and $Y$ is the centred list of the original upper entries divided by $1-r$. Thus $W\to a$, $\delta\to0$, and $Y$ has fixed variance $v>0$. Put $h=W/a,\ l=W/b$. For $f(z)=hz/(1+hz)$, cross-group pairs have argument $(1+\delta Y)^2$ and upper-group pairs have argument $\delta^2(Y-Y')^2$ for independent copies. Their weights $1/2$ and $1/4$ give

$$
2A_a=f(1)+v\delta^2[f'(1)+2f''(1)+f'(0)]+O(\delta^3).
$$

Consequently $D_a/W=1+v\delta^2[1-4h/(1+h)+(1+h)^2]+O(\delta^3)$. Subtracting the expression for $b$ gives

$$
\frac{2(a-b)K}{W(1-2A_a)(1-2A_b)}
=\frac{D_a-D_b}{W}
=v\delta^2(h-l)\left[2+h+l-\frac4{(1+h)(1+l)}\right]+O(\delta^3).
$$

The bracket stays positive since $h\to1$. The signs of $h-l$ and $a-b$ are opposite, so $K<0$ just before $r=1$. An interior three-level shape therefore reproduces both readings. Repeating the first setting would supply no additional information.

## 3. A named gap changes the question

In any known even dimension $n$, if the target squared gap $D$ is given first, two large settings suffice **without an external energy bound**. One simple choice is $a=30n^2D$ and $b=2a$. The constants in this paragraph are conservative.

Indeed if the first reading matches, the actual squared diameter $W$ occurs with probability at least $2/n^2$. Thus

$$
\frac{2W}{n^2(a+W)}\le\frac{D}{2(a+D)},\qquad W/a<1/100 .
$$

Here is a general sufficient condition for such small ranges. Let $S=\mathbb E Z$, $d_0=2S$ and $\gamma=\mathbb E Z^2-2S^2$. For independent centred energies $X,Y$ put $V_X=X^2-\mathbb E X^2$ and likewise $V_Y$. Expansion gives $\gamma=2\mathbb E V_X^2$, vanishing exactly at balance for a nonconstant spectrum. Also

$$
(X-Y)(Z-d_0)=(X-3Y)V_X+(3X-Y)V_Y .
$$

Since $|X|,|Y|\le\sqrt W$, squaring gives $\mathbb E[Z(Z-d_0)^2]\le32W\gamma$.

Write $T=\mathbb E[Zw(Z)(Z-d_0)]$ and $U=\mathbb E[Zw(Z)(Z-d_0)^2]$. Expanding with $1/w(Z)=(a+Z)(b+Z)$ gives $K=T+2(m_1 U-T^2)\ge T$ by Cauchy–Schwarz. Subtracting $w(d_0)$ inside $T$ gives

```math
T=w(d_0)\left[\gamma-\mathbb E\{Z(Z-d_0)^2(a+b+Z+d_0)w(Z)\}\right]
\ge w(d_0)\gamma\left[1-\frac{32W(a+b+3W)}{ab}\right].
```

For $a,b\ge100W$ the bracket is positive. Thus matching both readings forces balance and fixes its gap. One reading alone can always be imitated by continuously scaling a spectrum of $n\ge4$ distinct energies. Its limiting nonzero-pair probability is $1-1/n>1/2$.

All conclusions use independent uniform ordered pairs, exact readouts and known dimension where specified. Absolute energy origin and relabelling remain invisible.

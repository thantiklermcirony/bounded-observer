[All studies](../../ORDER.md) · [Original source](../../collection/Flow/Interpolate.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can a finite set of frequencies tell us about range?

[Guide](README.md) · [Earlier history](History.md) · [Lean source](../../collection/Flow/Interpolate.lean) · [Axiom report](../../collection/Flow/Interpolate-log.txt)

**Any finite list of real responses at distinct positive frequencies can be matched exactly using arbitrarily short travel distances, if the signed coefficients are unrestricted.** The price of this flexibility is measurable. Decreasing the range forces the sum of the absolute coefficients to grow for every fixed nonzero response. Two frequencies can force far faster growth than one.

This matters for the [six-distance representation](History.md). Agreement at a finite grid alone cannot establish the physical distance over which the initial conditions were prepared. A limit on gain, a specified dynamical mechanism, or independent frequencies can test a proposed preparation.

## 1. A grid chosen before the targets

Fix $N$ distinct positive real frequencies $b_i$ and any $R>0$. There is **one** $t>0$ with $`Nt<R`$ such that for **every** pair of real lists $v_i,w_i$ there are real coefficients $c_j,d_j$ with

```math
\begin{aligned}
v_i &= \sum_{j=1}^{N} c_j [\cos(b_i j t)-1],\\
w_i &= \sum_{j=1}^{N} d_j \sin(b_i j t).
\end{aligned}
```

This is `Interpolate.interpolate`. The Lean statement indexes coefficients starting at zero, so the first distance is $(0+1)t$. The same grid can be reused independently for any number of scalar and velocity components. A scalar component with prescribed baseline $v_0$ uses the first expansion for the differences $v_i-v_0$.

For the proof choose $t$ small enough that $`0<b_i t<\pi`$ and $`Nt<R`$. In fixed numerical units one explicit choice in the proof is $\min(R,\pi)/(1+N+\sum_i b_i)$. Set $\theta_i=b_i t$ and $x_i=\cos\theta_i$. The $x_i$ are distinct since cosine is strictly decreasing on this interval. Write $C_j=\cos(j\theta)-1$, $S_j=\sin(j\theta)$ at one node and $x=\cos\theta$. Both zeroth columns vanish. Their first columns are nonzero at every node. The addition formulas give

$$
x C_{j+1}=\frac{C_{j+2}+C_j}{2}-C_1,\qquad
x S_{j+1}=\frac{S_{j+2}+S_j}{2}.
$$

For either family $u=C,S$, multiplying a combination through column $m$ by $x-a$ therefore gives a combination through column $m+1$. Starting with $u_1$, one can represent each of the following columns using only $1,\ldots,N$.

$$
p_k(i)=u_1(\theta_i)\prod_{l\ne k}(x_i-x_l).
$$

At $i\ne k$ the factor $l=i$ kills the column. At $i=k$ all factors and $u_1(\theta_k)$ are nonzero. Thus $\sum_k v_k p_k(i)/p_k(k)=v_i$. This is the ordinary cardinal interpolation argument applied after the change of variable $x=\cos\theta$. It also explains why the construction can be poorly conditioned when the $x_i$ approach each other.

Zero frequency cannot enter as a free target because both responses vanish there. Repeated frequencies have to agree. Negative frequencies add the usual even or odd symmetry. The result applies to any finite subset of positive closed-space eigenfrequencies as well as the continuous frequency labels used in the numerical tests.

## 2. The cost of a short range

For this part allow any finite set of distances $|\tau_j|\le R$, with no spacing constraint. Write

$$
C(b)=\sum_j c_j[\cos(b\tau_j)-1],\qquad
S(b)=\sum_j d_j\sin(b\tau_j).
$$

Let $L_C=\sum_j |c_j|$, $L_S=\sum_j |d_j|$ and $z=|b|R$. The following four inequalities are checked by `point_cost` and `octave_cost`. Each theorem uses one arbitrary coefficient vector and can be applied separately to $c$ and $d$.

| Quantity | Upper bound |
|---|---:|
| $\lvert C(b)\rvert$ | $L_C z^2/2$ |
| $\lvert S(b)\rvert$ | $L_S z$ |
| $\lvert C(2b)-4C(b)\rvert$ | $L_C z^4/2$ |
| $\lvert S(2b)-2S(b)\rvert$ | $L_S z^3$ |

The first two follow from $|\sin a|\le |a|$ and $|\cos a-1|\le a^2/2$. The last two cancel the leading response exactly. For each term,

$$
(\cos 2a-1)-4(\cos a-1)=2(\cos a-1)^2,\qquad
\sin 2a-2\sin a=2\sin a(\cos a-1).
$$

The triangle inequality proves the bounds for all real coefficients. They require no small-angle approximation. The two-frequency bounds apply when both $b$ and $2b$ are available. On a discrete spectrum this pair need not exist.

For example, take $bR=0.1$ and demand a unit response at $b$ and zero at $2b$. The cosine coefficients must have absolute sum at least **80,000**. The sine coefficients must have absolute sum at least **2,000**. In either case the finite interpolation theorem still provides an exact solution. If the cosine targets have errors $\epsilon_1,\epsilon_2$, the lower bound on $L_C$ weakens to $2\max(0,|v_2-4v_1|-\epsilon_2-4\epsilon_1)/z^4$ for $z>0$. The corresponding sine expression is $\max(0,|w_2-2w_1|-\epsilon_2-2\epsilon_1)/z^3$.

## 3. Scope and verification

The gain measures the size of signed coefficients in a specified representation. A bound on this quantity needs physical justification. It does not by itself measure the energy of matter. The interpolation theorem concerns individual frequency responses. It does not produce arbitrary angular spectra, solve the gravitational constraints, or prove that a mechanism exists to synthesize a filter of the required gain. It makes no guarantee for untested frequencies or for a fixed number of distances smaller than the number of nodes.

With Lean 4.37.0-rc2 and compiled Mathlib revision `6ab08a033f29692d52a38863426c26b85ddbd89e` on the search path, run

    lean -j3 -DwarningAsError=true Interpolate.lean

The [saved report](../../collection/Flow/Interpolate-log.txt) records all 17 theorems. The formal claims include the common-grid interpolation theorem and the four cost inequalities. The numerical illustrations, measurement-error corollaries and interpretation are outside Lean.

[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R117/Menu/Energy.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# The least return error at any clock energy

[Setup and dimension bound](README.md) · [Sealed phase test](Witness.md) · [Allocation and rotations](../../../../papers/records-2026-12-25/Inside-R117/Menu/energy.py) · [Results](../../../../papers/records-2026-12-25/Inside-R117/Menu/energy.txt) · [Independent optimization](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.py) · [Solver output](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.txt)

A clock can have many levels but very little excitation. Instead of limiting their number, limit the **initial mean clock energy above its ground** to $U$. The spectrum and initial pure state may be designed for the specified pair of speeds. The setting is still unknown until after preparation. The clock can be consumed. We do not charge the signal or verification apparatus to this allowance.

Take the setup of the [dyadic menu](README.md) with gap $\Delta>0$ at the lowest wave number. The result also holds for other real positive port amplitudes with the same two-column normalization, provided they are independent of the setting and at least one flag distinguishes the two alternatives. With $a_z,q_z$ as there, put
$$
 G(b)=\frac12\sum_z q_z(1-\sqrt{1-a_z^2 b^2}).
$$

## 1. An equality over all finite clock designs

The **smallest possible mean infidelity** over independent clocks, under energy-preserving recovery with stationary auxiliaries and unrestricted waste, is

```math
 \boxed{\frac1m\min\limits_{\substack{0\le t_h\le1/2\\
 \sum_{h=0}^{m-1}2^h t_h\le U/\Delta}}
 \sum_{h=0}^{m-1}G(1-2t_h).}
```

Only $m$ real numbers have to be chosen. No assumption of a product clock enters the lower bound. A product of $m$ clock bits attains it.

**Lower bound.** Measure energies from the clock ground. Let $J=\lfloor E_{\rm clock}/\Delta\rfloor$, a nonnegative integer. Set $t_h=\Pr(\text{bit }h\text{ of }J=1)$. Since the weighted sum of the first $m$ bits is at most $J$, the budget constraint follows. In the bin calculation of the main proof the weighted mean of the biases $b_r$ is $1-2t_h$. Convexity of $G$ gives $e_h\ge G(1-2t_h)$ by Jensen. Indeed $G''(b)=\tfrac12\sum_z q_z a_z^2(1-a_z^2 b^2)^{-3/2}>0$ in the interior. Replacing any $t_h>1/2$ by $1-t_h$ decreases its cost at equal error. This proves the inequality.

**Attainment.** Use independent clock bits of gaps $2^h\Delta$ with initial states $\sqrt{1-t_h}|0\rangle+\sqrt{t_h}|1\rangle$. Touch only the matched bit at the announced setting. After the observed flag, write the normalized signal path amplitudes as $x,y\ge0$ with $x^2-y^2=a_z$. The signal and matched bit now have amplitudes
$$
 A=x\sqrt{1-t_h},\qquad B=x\sqrt{t_h},\qquad
 C=y\sqrt{1-t_h},\qquad D=y\sqrt{t_h}
$$
in order $00,01,10,11$. The middle pair has equal total energy. Rotate $(B,C)$ to a vector of the same norm in the direction $(D,A)$, using a real rotation in that two-dimensional sector. A zero vector needs no rotation. If the destination direction is zero the overlap contribution is zero and any direction works. The logical state is untouched, and the rotation commutes with total energy.

The final off-diagonal entry of the path density matrix is
$$
 A C'+B'D=\sqrt{(A^2+D^2)(B^2+C^2)}
 =\frac12\sqrt{1-a_z^2(1-2t_h)^2}.
$$
Consequently the error averaged over flags is exactly $G(1-2t_h)$ at every setting. Each clock bit represents a distinct energy gap. The operations do not measure a bit of the energy label first, which could destroy the coherence they need.

## 2. Where the optimum lies

If $U$ is zero, the error is $`G(1)=e_*`$. Exact return is possible precisely when
$$
 U\ge U_{\rm exact}=\frac{\Delta}{2}(2^m-1).
$$
Each bit must be balanced at that endpoint. The same clock attains both the minimum energy and the minimum number of distinct energies for exact return. The largest occupied energy at that endpoint is $(2^m-1)\Delta$. With the ground fixed, uniform weight on these $2^m$ successive levels is also necessary at the least mean energy. Exact equality in the menu forces uniform residues. The integer label must then take its lowest possible representative in every residue and the discarded fractional energy must be zero almost surely. This statement concerns populations. A diagonal mixture with these populations cannot stand in for the coherent clock.

For intermediate budgets, choose a single multiplier $\lambda>0$. At each setting choose $b_h=1-2t_h$ by

```math
 2G'(b_h)=\min\{\lambda\,2^h,2G'(1)\},\qquad 0\le b_h\le1 .
```

Choose $\lambda$ so the budget is used exactly. The left side increases strictly with $b_h$, and the energy varies continuously and strictly down to zero as the multiplier increases through the useful range. These conditions minimize the sum with a linear price on energy, so they also minimize at the indicated budget. Higher gaps receive less excitation. At small budgets some are left entirely uncorrected.

**The optimal energy populations are forced.** At any budget from zero through the threshold the optimum spends the full budget. Below threshold this follows from strict improvement on any unsaturated bit. At threshold every bit is balanced. Equality in the cost inequality excludes fractional energy, all higher bits and any preferred upper population above one half. Strict convexity at each split forces the conditional bias to be the same at every populated lower prefix. Thus the bits are independent and their populations are the unique optimizing allocation. If exactly $r$ populations are positive this takes exactly $2^r$ occupied energies. The converse construction supplies sufficient coherence. Uniqueness here refers only to energy probabilities.

For $v_0=\sqrt{3/4},v_1=1$, $\kappa=\pi/4$, $m=3$, a mean energy of one smallest gap gives populations approximately $(0.379334,0.259491,0.025421)$. The best mean error is 0.001094467. Perfect repair costs 3.5 smallest gaps. The [calculation](../../../../papers/records-2026-12-25/Inside-R117/Menu/energy.txt) checks actual rotations. A separate [convex solver](../../../../papers/records-2026-12-25/Inside-R117/Menu/optimize.txt) optimizes over level populations and recovery amplitudes without assuming this allocation.

## 3. A physical limit and its loophole

With $\hbar$ restored, $\Delta=\hbar p_0(v_1-v_0)$. Thus an independently established mean energy limit on the coherent clock and perfect return would imply
$$
 v_1-v_0\le\frac{2U}{\hbar p_0(2^m-1)}.
$$
The gap must vanish if the same finite bound holds for indefinitely growing highest wave number at a fixed low end. Extending the band downwards at a **fixed high end** does not give this conclusion. Then $U_{\rm exact}$ approaches $\hbar p_{\max}(v_1-v_0)$, while the required count of levels still grows. If the observer can afford a clock that scales with the highest signal energy, unequal speeds remain possible. Unlimited fresh time coherence, a protected phase label elsewhere or a change in the law at short wavelengths invalidates the extrapolation.

The cost is expressed as a mean excitation of a particular independent resource. It is not the dissipated heat of the reader, the cost of preparing the object under test or a universal lower bound on the energy of life.

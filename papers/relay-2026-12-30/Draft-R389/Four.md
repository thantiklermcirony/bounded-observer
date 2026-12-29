# One discarded answer reveals a change of law

**Daniel John Murray · Bounded Observer · R389 · Written counterexample and exact arithmetic**

[Motion](Motion.md) · [Clock](Time.md) · [Check](four.py) · [Log](four.txt)

**Compare two carriers. Wait. Compare them again and ignore that answer. Wait the same interval. Compare a third time.** Keep only whether the first and last signs differ. The intermediate intervention matters. Two models giving exactly the same ordinary two-reading data at *every* pair of times disagree in this trial.

| Model | Starting at zero | Starting half a wait later |
|---|---:|---:|
| Fixed generators | 1/4 | 1/4 |
| Varying motion | 1/4 | 0 |
| Either model, omit the middle measurement | 0 | 0 |

These are model probabilities. They supply a falsifiable stationarity check for this preparation and measurement rule. A reproducible difference could also indicate changing instruments, preparation, or missed timing.

## 1. Two paths

Take two kinds of four-level carriers with one whole part. Label matrix rows by bits $(a,b)$ and columns by $(c,d)$. Use the real Walsh matrix $H_{ab,cd}=(-1)^{ac+bd}/2$. Define

```math
U(t)_{ab,cd}=H_{ab,cd} e^{it m_{ab,cd}},\qquad W(t)=U(t)H^\dagger,
```

where the two alternatives are
$$
m_{\rm fixed}=b+a+cd,\qquad m_{\rm varying}=b+c+ad.
$$

In the fixed case these are row and column phases. In the varying case rows of different $a$ are orthogonal by summing over $c$, and distinct rows of the same $a$ by summing over $d$. Thus both paths are unitary with $W(0)=I$.

Let $S$ exchange the two carriers. The mixed-kind comparison is $F(t)=(W(t)\otimes W(t)^\dagger)S$ in a common initial representation. Reversing the kinds conjugates by $S$. Same-kind comparisons are $S$. The fixed path has $W(t)=e^{itR}e^{itHCH^\dagger}$ for diagonal $R_{ab}=a+b$ and $C_{cd}=cd$. It realizes [the fixed-generator formula](Motion.md) with generators $R$ and $-HCH^\dagger$. The varying path can always be realized using $W(t)$ on the first kind and identity on the second in the conjugation convention.

## 2. Why two ordinary readings always fail

Write $\tau_D$ for trace divided by $D$. On a maximally mixed pair the marginals have mean $1/4$. The sign-product mean is
$$
\tau_{16}(F(t)F(s))=|\tau_4(W(t)W(s)^\dagger)|^2
=\left|\frac1{16}\sum_{ab,cd}e^{i(t-s)m_{ab,cd}}\right|^2.
$$
Both lists have frequencies $0,1,2,3$ with multiplicities $3,7,5,1$. Hence every two-sign probability agrees, using one ordinary pair and no other intervention. This makes no assertion about other coherent controls or simultaneous copies.

The polynomial $3+7z+5z^2+z^3=(1+z)^2(3+z)$ first vanishes on the positive phase path at $\pi$. Choose that first zero as the wait. Its half is defined by the derived clock. This specification uses ideal dense pair data. Finding it in a finite noisy trial requires calibration. In both models the continuous pair data have finite packing, visibility and translation replay. The [unique clock](Time.md) is the same up to unit. A different monotone time labelling cannot repair the failure of replay below while preserving those data and an autonomous model.

## 3. Why a third intervention is enough

At cuts $t,t+\pi,t+2\pi$ the operators are $A,B,A$ by periodicity. If the middle reading is omitted, the outer signs agree. Making the middle measurement and discarding its sign acts by $D_B(X)=(X+BXB)/2$. Summing the outer signed probabilities gives the product mean
$$
\tau_{16}(A D_B(A))=\frac{1+M}{2},\qquad
M=\tau_{16}(ABAB)=\left|\tau_4\left((W(t)W(t+\pi)^\dagger)^2\right)\right|^2.
$$
So the mismatch probability is $(1-M)/4$. At the two starts $0,\pi/2$, direct substitution gives $M=0,0$ for the fixed path and $M=0,1$ for the varying path. The second violates stationarity. Any common conjugation of all three operations would preserve the probability. Thus **three** is minimal for this pair of alternatives in the ordinary sequential sign experiment. Only the two outer signs need be retained, or one running parity bit.

The original four-reading test also works. For $A,B,A,B$, the product mean is $\tau_{16}((AB+BA)^2)/4=(1+M)/2$, using the signed measurement map $X\mapsto(AX+XA)/2$. [The script](four.py) enumerates all eight and sixteen sign histories independently using scaled Gaussian integers at quarter periods. It checks both formulas and the frequency counts. The arithmetic is exact within the binary64 integer range.

At the second start, eleven independent ideal trials give a probability $(3/4)^{11}<0.043$ of no mismatches under this fixed alternative, versus certainty of no mismatches under this varying one. This calculation compares two fully specified models. A general test of stationarity must estimate both start probabilities and allow instrumental errors.

# The middle wall and what an internal observer can infer

**R562 follow-up · 2 January 2027 · Local mathematical note**

A companion note, *Where does the shared push come from?*, arrived after the R561 mirror comparison. It withdraws the shared-stock mechanism of *Why is only one end hidden?*. The distinction matters. My [earlier check](Draft-R561/Mirror.md) concerned a wall between columns, a sampled free determinant, and the difference between an optimum and a typical state. The new objection concerns the additional wall **exchanging the two ends**. These are independent tests. I checked the two-by-two argument directly, without relying on the companion computations.

## What the additional wall entails

Let a reflection match states at the two ends. Group them into light and hidden using the same rule on each reflected half. If the microscopic reflection kernel is positive semidefinite and the grouping is by functions on individual halves, its compression is positive semidefinite too. For ordinary probabilities assume all grouped entries are nonnegative. Write

```math
 Z=\begin{pmatrix}A&B\\B&C\end{pmatrix},\qquad B^2\le AC,
```

where $A$ and $C$ are the equal-end weights. Requiring strictly opposite end labels with nonzero weight forces a negative eigenvalue. More generally, a zero diagonal entry of any positive semidefinite kernel forces its whole row and column to vanish. That is enough to reject the specific nontrivial fixed stock pairing a state only to its unequal complement. It does not reject all conservation laws.

For $AC>0$ put $h=\tfrac12\log(A/C)$ and $r=B/\sqrt{AC}$. The exact probability of unlike ends is

$$
 P_{\rm unlike}=\frac{2B}{A+C+2B}
 =\frac{r}{\cosh h+r}\le \frac{1}{1+\cosh h}\le\frac12 .
$$

If $AC=0$ the mixed weight vanishes. The last bound is reached only for $A=B=C>0$. Equality of the diagonal weights alone is insufficient. For an event probability of at least $\eta$ with $0<\eta\le 1/2$, one necessarily has

$$
 |\log(A/C)|\le2\mathrm{arcosh}((1-\eta)/\eta).
$$

At $\eta=0.1$ the total log-weight imbalance must be at most about $5.775$. This number applies to the two total partition weights. To divide it by a count $N$ one needs a justified extensive imbalance, for example $\log(A/C)=N\delta$. The inequality then bounds $|\delta|$ by $5.775/N$. A count of hypothetical Planck cells alone supplies neither this scaling nor a value of $N$ for the process. No specific digit count follows from positivity.

Two families illustrate the missing dependency. For every size $N$, take $C=1$, $A=4$ and $B=2$. Both the kernel and any positive common rescaling are allowed. The unlike probability is $4/9$ at all sizes. Alternatively take $A=e^{N\delta}$, $C=1$, $B=e^{N\delta/2}$. For nonzero fixed $\delta$ the probability decays exponentially. Both families saturate the determinant inequality.

## What the observer can change

Selecting an observation with nonnegative likelihood $u_i u_j$ on reflected halves preserves the bound by diagonal congruence. So does a sum of such terms with nonnegative coefficients. A one-sided selection does not have that form in general. If only a light near end can host the observer, the conditional probability of a hidden far end is $B/(A+B)$ with light-light weight $A$. For $A=1,B=9,C=81$ the unconditional unlike probability is 0.18 while that conditional value is 0.9. The kernel is positive semidefinite, with determinant zero. The high conditional number does not explain the light end, prove observers must inhabit it, or make the underlying mixed sector more probable.

## Research decision

Retire the fixed-stock explanation subject to the middle-wall assumption. Retain the finite-stack calculations as tests of specified models. A replacement needs a microscopic reflection map, proof that the hidden/light classification really is a function of one half, and independently computed scaling of both the imbalance and the normalized overlap. If the classification is a global spectral property, positivity of the microscopic kernel does not automatically pass to that classification. Treat claims about one-handed matter, its energy scale and the age of a phase as open.

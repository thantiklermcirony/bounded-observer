# Six photons and a missing bit

[Overview](../README.md) · [Move the pairs](../Demo/index.html) · [Lean](Witness.lean) · [Log](Lean-log.txt) · [Enumeration](check.py) · [Results](results.txt)

Two sources can send out the same list of photon energies, leave the same list of massive recoils, and still disagree about **every single pairing**. One correctly tagged pair would distinguish them. A detector that stores only the two lists could never do so.

## Three decays are enough

Use a parent at rest of mass $M=1$, a daughter of mass $m=1/4$, and natural units. This value of $m/M$ is allowed by the [R93 upper transition at zero offset mass](../../R93/Pair/README.md). Use the [R93 two-photon channel](../../R93/Escape/README.md). We leave the distribution over allowed pairs free. This is a kinematic thought experiment. The names A, B and C below label **pairing laws** for one transition. They are independent of the two transition names used in R93.

Write the energy of each photon in units of $M/25$. In each column of the table, read one pair per row.

| Total in A and B | A | B | C, a control with different totals |
|---:|---|---|---|
| 14 | 6 and 8 | 7 and 7 | 6 and 7 |
| 15 | 7 and 8 | 6 and 9 | 7 and 8 |
| 16 | 7 and 9 | 8 and 8 | 8 and 9 |

All three have the list **6, 7, 7, 8, 8, 9**. Their row sums are the complete recoil record up to a one-to-one change of units. For photon energies $E,F$ write $S=E+F$ and $u=(1-m^2)/2=15/32$. The daughter energy and squared momentum in the parent frame are $1-S$ and $(1-S)^2-m^2$. Its direction balances the two photons, whose opening angle has

$$
\cos\theta=1-\frac{S-u}{EF}.
$$

The whole square $6/25\le E,F\le9/25$ is strictly inside the allowed region, as verified in Lean. With isotropic event orientations all directions of one isolated product have the same marginal distribution in A and B. Gravity here refers to **homogeneous mean stress** of many such draws. Three oriented events alone do not make an isotropic universe.

## What any such observer will miss

Whatever functions $f,g$ the observer chooses, A and B give equal sums of $f(E)+f(F)+g(S)$. This remains true for every scale factor in the [transport equations](../Transport/README.md). In particular a common history of resting emissions, with matched counts at each emission time, gives identical homogeneous energy, pressure and expansion with the same other sources and initial conditions. The [local stress calculation](../Stress/README.md) finds a difference once the direction of the stress is retained through the variance calculation.

For C the totals are 13, 15 and 17. It has the same mean total and a wider spread. In the [numerical comparison](results.txt) its pressure is initially lower. When the scale factor doubles, its mean energy is larger by 0.000738 of a parent rest energy and its pressure is now higher. The geometry can be sensitive to pairing information even without revealing all of it.

To distinguish A and B one could simply count pairs containing both extremes. Another observable is the mixed moment $E^2F^2$. For four equally spaced levels with spacing $h$, the B sum of this statistic exceeds the A sum by exactly $4h^4$. Lean verifies the identity for any starting point and spacing.

**Why three events?** With two, a different matching of the same list would look, after renaming, like $(x,y),(z,w)$ versus $(x,z),(y,w)$. Equality of the multisets of total energies forces equality of their products. Subtract to obtain $(x-w)(z-y)=0$. Either equality makes the two pair multisets identical. The replay also enumerates all 220 three-event multisets on these four levels. Exactly one pair of different multisets gives the same record.

## One hidden bit and a change of two thirds of a bit

Choose A or B with equal prior probabilities. Within the chosen law draw a row uniformly. A random individual photon says nothing about the choice. The total energy alone says nothing either. A paired observation identifies the law exactly, recovering **one bit**. In fact, even keeping one photon and the total for the *same event* suffices. Either record stored separately can discard the association. This is a statement about a particular reduction of the data. Fluctuations of histograms over many short windows can retain correlations.

There is also a difference in the amount of classical correlation **within** each source. Label the two photons by a fair random exchange. The individual histogram is $(1,2,2,1)/6$ in either law. In A the ordered pair has six equiprobable possibilities. In B it has two outcomes of probability $1/3$ and two of probability $1/6$. Therefore, in bits,

$$
H_A(E,F)=\log_2 6,\quad H_B(E,F)=\log_2 3+\tfrac13,\qquad
I_B(E;F)-I_A(E;F)=\tfrac23.
$$

Here $I$ is the relative entropy from the product of the two observed marginal distributions. This is a precise information quantity that changes while every homogeneous energy measurement stays fixed. Identifying it with thermodynamic free energy or quantum entanglement would require additional physics.

[Grid](../Grid/README.md) gives the general finite result. [Smooth](../Smooth/README.md) removes the discrete grid entirely. [Blank](../Blank/README.md) describes a detector that records just one yes or no per window.

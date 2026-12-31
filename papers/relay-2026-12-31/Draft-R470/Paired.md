# Two devices with identical one-pass records

[The return rule](Records.md) · [Matrix replay](compare.py) · [Output](compare.txt) · [Exact risks](bounds.txt)

## Build the two alternatives

Use eight input states in both devices. Take the return amplitude
$$
 A(k)=\frac{(-2+\sum_j\cos k_j)I+i\sum_j\sin k_j G_j}{5}.
$$
In device A take the three Pauli matrices on the first binary factor, leaving the other two factors alone. In device B take $Z$ separately on each of the three binary factors. All $G_j$ are Hermitian involutions. Either device uses the same four-way selector weights $(2,1,1,1)/5$ with the corresponding conditional shifts. Each full matrix has dimension 32.

Write $F=A^\dagger A$. At **every angle** the one-pass probability $\mathrm{tr}(F)/8$ on a freshly mixed input is identical because $\mathrm{tr}(G_iG_j)=0$ for $i\ne j$ in both designs. No number of independent shots of that binary observable, even with adaptive choice of setting, distinguishes them. The claim is limited to this input and observable. For instance spin tomography can distinguish them.

## One extra visit

Choose $k=(\pi/2,\pi/2,0)$. Measure both returns as specified in [Records](Records.md), including every failed first visit in the denominator. In the first machine $F=3I/25$. In the second it is $(3I+2G_1G_2)/25$ with equal multiplicities of $1/25$ and $5/25$. Therefore

| Statistic | Anticommuting | Commuting |
|---|---:|---:|
| First return | 12% | 12% |
| Both returns | 1.44% | 2.08% |
| Second given first | 12% | 17⅓% |

With a prior choice between these two alternatives, use 12,000 fresh independent double trials. Choose the commuting model at 211 or more double returns, the anticommuting model below 211. Allow absolute probability error of at most 0.0003 on the whole double-trial outcome. The false classification probabilities are below 0.583% and 0.981% respectively by [integer binomial sums](bounds.py) at the two adverse endpoints. A third type of device could imitate either number. This comparison alone does not validate the entire return theorem.

## A coherent alternative with a large contrast

On a single positive quarter turn of control $j$ the return amplitude is exactly $iG_j/5$. Use the [two matched triplings](Match.md) on that axis, stopping before the final output frame change by $-J$. The result on the entire input subspace is $U_j=e^{i\phi_j}iG_j$ with **no** amplitude left outside that subspace. This uses nine calls with forward and inverse access. Phases must remain coherent across the test.

Prepare a control in $(|0\rangle+|1\rangle)/\sqrt2$. In the first time slot choose setting 1 or 2 according to this bit. In the second choose the other setting. All operations follow a fixed clock, with coherent control of the settings. Read the bit in the plus/minus basis. The minus amplitude on input $\psi$ is $(U_2U_1-U_1U_2)\psi/2$. Both products accumulate the same global phase. The minus result is therefore certain in A and impossible in B, independent of the input spin. In general the plus probability on a mixed input is

```math
 \frac1{4d}\mathrm{tr}\big(\{G_1,G_2\}^\dagger\{G_1,G_2\}\big).
```

This reads directly the squared obstruction to anticommutation for the specified axis gates. The use of interference between gate orders has established precedents, including [Procopio et al.](https://arxiv.org/abs/1412.4006). The mechanism here uses selectable settings and a fixed sequence. It requires no assumption about indefinite causal order.

One ideal trial uses 18 setting-controlled calls or inverses. With independent whole-trial error at most 5%, the majority of three trials has error at most $3(0.05)^2-2(0.05)^3=0.00725$. This alternative spends coherent control, repeated inversions and an extra bit to save repetitions. One must separately verify that neither arm leaks information about the order before interference. The [replay](compare.txt) includes all 32 states of each device.

## Why the common baseline alone is insufficient

In another example take three listed controls and two orthogonal two-state sectors. The first uses only labels 1 and 2, the second only 2 and 3, each with the two-direction return law. Their common zero probability is $1/9$. The first pair of quarter turns gives $1/3$ in the first sector and $1/9$ in the other. Controls 2 and 3 reverse the two values. Pair 1 and 3 is inactive as a pair everywhere. The initial probability counts two directions in each sector but does not say *which* two. The mixed pair readings carry that information.

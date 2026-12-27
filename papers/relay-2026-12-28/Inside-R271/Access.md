# What can the observer actually distinguish?

**Daniel John Murray · The Bounded Observer · R271 · Conditional mathematical result**

[Guide](README.md) · [Finite memory](Memory.md) · [Entropy cost](Entropy.md) · [Three circuits](edge.py) · [Evidence](edge.txt)

A computation comparing a reduced quantum state with a maximally mixed state gives a number between zero and one. Can someone who only encounters the partners of the radiation actually see that difference? The answer depends on which operations survive the description of the interior.

## 1 · The precise comparison

Let a fixed isometry $U:L\to R\otimes Z$ describe emission after other inputs are fixed. Here $L$ has dimension $l$, the selected outgoing radiation $R$ has dimension $r$, and $Z$ contains everything else. This is a finite circuit. To describe the selected interior partners $P$, each paired with its exterior signal, form the linear map

```math
V:L\otimes P\to Z,\qquad V_{z,(i,j)}=\sqrt r\,U_{(j,z),i},\qquad d=lr.
```

Contracting each partner with its prescribed maximally entangled pair gives back $U$. Untouched pairs can be contracted first. Define

$$
G=V^\dagger V,\quad H=G-I,\quad
a=\lambda_{\min}(G),\quad b=\lambda_{\max}(G),\quad A=1-a,\quad B=b-1.
$$

The exterior circuit starts with $L$ maximally entangled with an inaccessible reference. Tracing the reference and the selected radiation in the interior description leaves $L\otimes P$ in state $I/d$. In the exterior description the reduced state of **reference plus selected radiation** has entries

$$
\rho_{ij,i'j'}=\frac1l\sum_z U_{(j,z),i}\overline{U_{(j',z),i'}}=\frac1d G_{i'j',ij}.
$$

Thus $`\mathrm{tr}\,G=d`$ and $G/d=\rho^\mathsf T$ in the paired basis. The transpose matters when choosing a projector. The spectra agree. The [calculation](edge.py) checks the complex orientation explicitly. The basic reshaping identity is in [Lean](Record.lean).

The local agent has access to the **logical input and the selected partner halves**. A measurement operation leaves subnormalized states $\sigma_j$ on this joint system, recording a classical result $j$ in a pointer that survives unchanged. With ordinary evolution the probabilities are $`p_j=\mathrm{tr}\,\sigma_j`$. With the final map their weights are $w_j=\mathrm{tr}(G\sigma_j)$. We first require $\sum_j w_j=1$. This is an explicit rule for comparing the two descriptions. Without the preserved record or the specified access the comparison need not describe any available experiment.

For normalized distributions total variation is the largest probability difference of an event, equivalently half the sum of absolute differences. Equal prior binary discrimination succeeds with probability $(1+\mathrm{TV})/2$. This assumes the apparatus knows the two candidate laws. A sensor that does not know the eigenspaces may do far worse.

## 2 · When the original calculation is exact

Suppose the operation is unital in aggregate, meaning $\sum_j\sigma_j=I/d$. In particular a projective measurement with its usual state update has this property. Then total weight is one. For any event its subnormalized state is $M/d$ with $0\le M\le I$. In an eigenbasis of $H$ the largest possible gain is

```math
D=\frac{\mathrm{tr}\,H_+}{d}=\frac1{2d}\sum_i |h_i|=\frac12\|\rho-I/d\|_1,
```

where $h_i$ are the eigenvalues of $H$. Each diagonal entry of $M$ lies between zero and one, and the projector on the positive eigenspaces attains the bound. A two-state pointer initially pure suffices, by coherently marking which of the two complementary projectors applies. This gives the operational interpretation of the distance in the earlier circuit, with no need to touch the exterior reference. [Memory](Memory.md) proves the same optimum even among arbitrary unit-total interventions with only two or three pure apparatus states.

## 3 · What changes when a record can control a reset?

If $G=I$ all discrepancies vanish. Otherwise $A,B>0$. For any event of probability $p$ whose gain is $t$, the complementary event loses $t$, so

$$
t\le pB,\qquad t\le (1-p)A,\qquad t\le\frac{AB}{A+B}.
$$

This is sharp. Draw a label with probability $p=A/(A+B)$ and prepare a top eigenstate on that branch, a bottom eigenstate otherwise. The total new weight is exactly one. Transferring the old state out of the measured system costs memory. Simply applying one common reset regardless of the label would leave all relative frequencies unchanged.

If instead the weights are divided by their sum **after** each choice of instrument, a different experiment results. For $a>0$ the event can gain at most

$$
\max_{0\le p\le1}\left(\frac{pb}{pb+(1-p)a}-p\right)=\frac{\sqrt b-\sqrt a}{\sqrt b+\sqrt a}.
$$

Here the maximization applies to the entire difference. Clearing denominators leaves a nonnegative square, with equality at $p=\sqrt a/(\sqrt a+\sqrt b)$. The corresponding total weight is $\sqrt{ab}$. If $a=0$ the supremum is one as $p$ tends to zero from above. At zero total weight there is no conditional distribution. The filter formula and its precedents are discussed in [Context](Context.md).

## 4 · Replaying the falling-observer example

The originating local draft *Someone falls in*, section 2, used a body of 14 two-level systems. Four emissions precede the arrival of one reference-paired input, making 15 outputs in all. The calculation orders later emissions before earlier ones. We reconstructed the circuit using the same three random seeds, with a separate arrangement of its wire order. [All 16 mean distances](edge.txt) match the reported values to printing precision. These are means of per-circuit optima. They allow knowledge of the seed.

| Selected outputs | Unital or one clean bit | Resets with unit total | Renormalized supremum | Minimum from rank |
|---:|---:|---:|---:|---:|
| 3 | 0.02644 | 0.05433 | 0.05475 | 0 |
| 5 | 0.10580 | 0.23491 | 0.23917 | 0 |
| 6 | 0.21171 | 0.45172 | 0.47829 | 0 |
| 7 | 0.41594 | 0.74585 | 0.99619 | 0 |
| 8 | 0.75000 | 0.88958 | 1.00000 | 0.75000 |
| 9 | 0.93750 | 0.96076 | 1.00000 | 0.93750 |

At seven selected outputs the mean weight at the conditional optimum is only 0.00751. It is a normalization factor. Realizing $V$ as a laboratory filter would require a further scale making its effect at most the identity.

**Why the jump occurs.** For $k$ selected outputs $d=2^{1+k}$ and the remaining dimension is $z=2^{15-k}$. The support projector of $\rho$ gives $D\ge\max(0,1-z/d)$. At $k=8$ this is $1-128/512=0.75$ for every such circuit. All three reach the bound there. The rank count supplies no small upper bound before this transition. A circuit routing the logical qubit straight into a selected output gives a pure entangled reference pair already at $k=1$, hence $D=3/4$.

## 5 · A second constraint that needs only one clean bit

If all possible interventions must preserve total weight, even a single fresh two-state system forces $G=I$. In an eigenbasis choose any two system labels $i,j$. Map $j$ to $i$ and mark the exception with the fresh bit, keeping every other label and its original pointer value. The images are orthogonal so this defines an isometry. The final weight changes by $(h_i-h_j)/d$. Requiring zero change for every pair makes all eigenvalues equal. Their mean is one for $G$. Conversely an isometry preserves every weight sum.

For an aggregate version, write $F(x)$ for the interpolated sum of the largest $x$ eigenvalues of $H$. With one clean bit the maximum positive total defect is $2F(d/2)/d$ and the minimum is its negative. Fill the top or bottom $d$ cells of two copies of $H$. Thus if $z\le d/2$ the entire state can be moved into the kernel and its weight driven to zero. Such a choice breaks the proposed unconditional rule. It is outside the unit-total discrimination problem in §§2–3.

This condition constrains a proposed map. It does not select an interior dynamics. Even an isometric map can be composed on its input with arbitrary unitaries and remain isometric. The rank obstruction and all these maxima are statements about dimension and interventions. Neither the availability of the partners nor the time and control needed to reach the eigenbasis follows. The circuit supplies no solar-mass threshold, no clock trajectory and no evidence of physical signalling into the past.

# Reading the clock coherently and returning the carrier

**Daniel John Murray · Bounded Observer · R315 · Finite circuit for review**

[Guide](README.md) · [One-message comparison](Gate.md) · [Passive clock](Passive.md) · [Circuit](active.py) · [Results](active.txt)

One unit of evolution can be implemented with **18 controlled clock reflections, 17 reflections using the preparation tree and three address qubits**. The joint error on the spin, the carrier, the address and any external reference is below $4.34\times10^{-8}$. The circuit always runs to completion. There is no measurement, postselection or intervening reset.

The resource responsible for this result is repeated coherent access to the original controls. We have to be able to undo them too.

## 1. What is supplied

In R314 the calibrated tree prepares a normalized site-and-flag vector $d$ from a root with blank flags. Let $C$ be the projection onto the clock-on subspace in the input frame, $G$ the spin's Hermitian involution and

$$
 \mu=\langle d|C|d\rangle=\sum_j w_j N_j .
$$

The weights $w_j$ are the site probabilities in $d$. The clock-on probabilities $N_j$ lie in $[0,1]$. In the three-site example the receiving and sending rules give $\mu=11/14$ and $5/8$. We want the spin operation $e^{-it\mu G}$ while restoring $d$ and the blank address approximately, for every input spin and $0\le t\le1$. The circuit does not need a numerical value of $\mu$.

Assume coherent, reversible access to the preparation tree and the site-controlled bank of clock rotations. Also supply phases on specified subspaces, a controlled $G$, the known spin rotation $e^{-itG/2}$ and coherent address operations. Write

$$
 R_d=2|d\rangle\langle d|-I,\qquad R_C=2C-I,\qquad W=R_dR_C.
$$

The tree, a root-and-blank phase and the inverse tree implement $R_d$ by conjugation. Rotating the clock flag at each site, applying the clock sign and undoing the bank implements $R_C$. Address controls can be placed on the sign alone. Except for the supplied spin operations, these transformations leave the spin untouched.

This is an application of the two-dimensional walk behind [Low and Chuang, equations (5)–(6)](https://arxiv.org/pdf/1610.06546#page=6) and the truncated-series, linear-combination and amplification methods of [Berry et al., equations (7)–(14)](https://arxiv.org/pdf/1412.4687#page=2). We give the construction and joint error directly.

## 2. Reducing the number of controls

Put $x=2\mu-1$. Then $(W+W^\dagger)d=2x d$, since $R_d d=d$ and $I+R_d=2|d\rangle\langle d|$. In particular $(2I+W+W^\dagger)d/4=\mu d$. More usefully, this relation gives the recurrence

$$
 \langle d|W^n|d\rangle=T_n(x),\quad
 T_0=1,\quad T_1=x,\quad T_{n+1}=2xT_n-T_{n-1}.
$$

Indeed multiply by $W^n$ and take the matrix element. For $x=\cos\theta$ the solution is $\cos(n\theta)$. Define $S_0=I$ and $S_n=R_C(R_dR_C)^{n-1}$ for $n\ge1$. Dropping the leftmost $R_d$ preserves the matrix element. Each $S_n$ is a Hermitian unitary. This removes one reflection from each nonempty word and avoids separate addresses for negative powers.

Factor the target into the known $e^{-itG/2}$ and the operation $e^{-it xG/2}$. For integers $1\le K\le L$ use

```math
 \begin{aligned}
 a_n&=(2-\mathbf1_{n=0})\sum_{j=0}^{\lfloor(L-n)/2\rfloor}
 \frac{(-1)^j(t/4)^{n+2j}}{j!(n+j)!},\\
 Z(x)&=\sum_{n=0}^K a_n(-iG)^n T_n(x).
 \end{aligned}
```

These are finite sums. To obtain them expand the exponential to Taylor degree $L$ and substitute $x=(e^{i\theta}+e^{-i\theta})/2$. Group opposite Fourier powers of the same magnitude $n$ and retain $n\le K$. The coefficient sums alternate with decreasing absolute terms, so every $a_n\ge0$. Their sum $s$ is bounded by the ungrouped absolute sum $e^{t/2}<2$. The error on either sign of $G$ is at most

$$
 \epsilon(t)=\frac{(t/2)^{L+1}}{(L+1)!}
             +2\sum_{n=K+1}^L\frac{(t/4)^n}{n!}.
$$

The first term is the integral Taylor remainder along the imaginary axis. The second bounds the omitted grouped coefficients by their first terms using $|T_n|\le1$.

## 3. The deterministic circuit

Add $(2-s)/2$ to the coefficient of $+I$ and give the same weight to one extra address implementing $-I$. This leaves $Z$ unchanged and makes the total weight two. For these adjusted weights $b_n$, prepare the address from zero using a unitary $B$ with first column entries $\sqrt{b_n/2}$. For address $n=0,\ldots,K$ apply $S_n\otimes(-iG)^n$. On the extra address apply $-I$, and on any unused addresses apply $I$. Denote this selection by $V$. Set

$$
 U=B^\dagger VB,\quad
 J\psi=|0\rangle\otimes d\otimes\psi,\quad
 P=JJ^\dagger,\quad D=I-2P .
$$

Then $J^\dagger UJ=Z/2$. Crucially, $D$ tests both the address and the prepared carrier reversibly. Use the full unitary

$$
 \mathcal A=-UDU^\dagger DU,
$$

then apply the known rotation $e^{-itG/2}$ to the spin. Expanding $D$ and cancelling unitary pairs gives

$$
 J^\dagger\mathcal A J=(3Z-ZZ^\dagger Z)/2.
$$

**Joint error.** On a spin eigenspace let $v$ be the desired scalar of $e^{-it xG/2}$ and write the corresponding eigenvalue of $Z$ as $z=v(1+\delta)$, $|\delta|\le\epsilon(t)$. Both the actual and the ideal complete outputs are unit vectors. Their squared distance, including every component outside the clean subspace, is

```math
 2-(3-|z|^2)\mathrm{Re}(\bar v z)
 =2(\mathrm{Re}\,\delta)^2+|\delta|^2(1+\mathrm{Re}\,\delta)
 \le(3+\epsilon(t))\epsilon(t)^2 .
```

All gates preserve the two spin eigenspaces. The square-root bound therefore holds in operator norm on inputs through $J$ and after tensoring with any reference. It bounds half the diamond distance for the induced spin channel by purification and contraction under partial trace. It also bounds the amplitude outside the clean subspace. A small error just on the projected block would have been insufficient to infer this last estimate at the same scale.

## 4. Exact counts in the stated gate model

For $K=6,L=10$ the [rational check](active.py) gives $\epsilon(1)<2.502\times10^{-8}$ and joint error below $4.34\times10^{-8}$. The Taylor order prices classical coefficient calculation. Only the retained orders need coherent addresses.

Use one controlled operation for a specified subset of address labels. In a selection, apply $R_C$ if $1\le n\le K$. For $j=2,\ldots,K$ apply $R_d$ then $R_C$ if $j\le n\le K$. Apply $G$ once controlled on the odd retained orders, and one diagonal address phase for the scalar factors and extra minus sign. The inverse reverses the schedule. The overall minus in $\mathcal A$ can be included in one diagonal phase.

| Operation | One interval, general $K$ | $K=6$ |
|---|---:|---:|
| Occupied address labels | $K+2$ | 8 |
| Selection or inverse | 3 | 3 |
| Controlled $R_C$ | $3K$ | 18 |
| Controlled $R_d$ inside words | $3(K-1)$ | 15 |
| Joint $D$ | 2 | 2 |
| Address preparation or inverse | 6 | 6 |
| Two-level rotations for these address preparations | $6(K+1)$ | 42 |
| Controlled $G$, diagonal phases, known spin pulse | $3,3,1$ | $3,3,1$ |

The two-level count uses a star of rotations from the root address, one per other occupied label. On an $m$-site preparation tree, the 17 tree-based reflections use 34 traversals, or $34(m-1)$ two-site rotations, and 17 controlled root signs. Initial preparation costs one more traversal. Add another to put the carrier back at the root if desired. The 18 clock reflections use 36 banks of $m$ site-conditioned rotations and 18 controlled clock signs. These are decompositions of the table entries. Control distribution, synthesis precision and elapsed physical time are not included. The three address qubits are additional to the site, flags and spin.

## 5. Repeated use and the access boundary

With the same prepared carrier and the same address, arbitrary intervening operations on the spin and an external system are allowed. Compare each interval with a unitary that leaves the private registers untouched and applies the ideal spin operation. In the telescoping difference the earlier ideal factors keep the input to the next difference in the clean subspace, and the later actual factors preserve norms. Thus joint errors add with no reset. Intervening channels can be dilated in the external system. Arbitrary interventions on the private registers would invalidate this argument.

For **1,000 unit intervals** use $K=8,L=12$ throughout. The total joint bound is below $3.74\times10^{-8}$ with four address qubits, 24,000 clock reflections and 23,000 tree-based reflections. Alternatively split any duration into pieces of length at most one and apply the displayed bound to each piece. Nonideal gates add at most the sum of their operator-norm errors by another telescoping argument. The counts assume accurate calibrated gates.

The [replay](active.txt) constructs the full unitaries on a two-sign spin, tests 101 projection overlaps and uses the actual three site probabilities and clock dials of R314. The unused spatial flags stay blank. It tests a thousand uses with a noncommuting spin rotation between uses. No output component is thrown away when computing the error.

**Why approximate?** Suppose an unknown one-site rotation by $\theta$ and its inverse are the only input-dependent gates, with $\mu=\sin^2\theta$. Every finite circuit of this kind has channel entries that are finite trigonometric polynomials in $\theta$. This follows by multiplying the gate entries and their conjugates and summing over private outputs. For a spin with both signs, the target off-diagonal multiplier at unit duration is $e^{-2i\sin^2\theta}=e^{-i}e^{i\cos(2\theta)}$. Its continuation in $z=e^{i\theta}$ has an essential singularity at zero, whereas a finite Laurent polynomial has at most a pole. Equality on even an open arc would imply equality throughout the punctured plane. Thus arbitrary accuracy and exact simulation are different requests under this access restriction.

For [the delayed one-message problem](Gate.md) a selector with prepared probability $q/(w+q)$ and one known extra spin rotation would give the requested $1+q/(w+q)$ clock. But preparing **and reflecting about** that selector after learning $q$ already requires access beyond a disposable message. This circuit assumes access to the calibrated controls of the joined system. If the full rate is already supplied classically, one can instead program the spin rotation directly. The construction is a controlled simulation of the average, without a claim that an autonomous carrier chooses this circuit or that it realizes a gravitational coupling.

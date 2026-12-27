# The least entropy deficit for a specified observation

**Daniel John Murray · R271 · Mathematical draft**

[Guide](README.md) · [Experiment](Access.md) · [Pure memory](Memory.md) · [Calculation](entropy.py) · [Numbers](entropy.txt)

A qubit in a pure state has one bit of entropy deficit relative to the uniform state. A large, nearly uniform memory can have the same deficit. Do the two devices provide equal ability to tell two candidate descriptions apart? In a single trial they can give strikingly different answers.

## 1 · Definition of the task

The input is $I/d$ and the initially independent memory has arbitrary state $\mu$ of dimension $m$. Its preparation resource in natural units is

$$
J=\log m-S(\mu),\qquad S(\mu)=-\mathrm{tr}(\mu\log\mu).
$$

Divide by $\log 2$ for bits. We count every register and allow arbitrary joint unitary control. The memory survives intact. The system is subsequently either left alone or subjected to the final linear map in [Access](Access.md). Require total weight one for the protocol under study. The desired score $t$ is trace distance between the two reduced memory states, equivalently the maximum probability difference of a binary readout. We seek the **infimum of the initial deficit over all dimensions, spectra, controls and readouts attaining that score**. Time, work, knowledge of the map and engineering costs are outside this optimization. This resource is neither a thermodynamic work measurement nor a postulated driving force.

Let $H=G-I$ have eigenvalues $h_i$, mean zero, minimum $-A$ and maximum $B$. The constant case permits only zero. Otherwise $A,B>0$ and $`0\le t\le t_*=AB/(A+B)`$. Define

$$
\Lambda(\lambda)=\log\left(\frac1d\sum_i e^{\lambda h_i}\right).
$$

For each $s>0$, let $\lambda_-<0<\lambda_+$ solve $\Lambda(\lambda_\pm)=s$. Extend both to zero at $s=0$.

## 2 · Sharp bound

The least cost is

```math
\boxed{J_*(t)=\sup_{s\ge0}\{(\lambda_+(s)-\lambda_-(s))t-s\}.}
```

For an interior target choose $s$ so that, with $u=\Lambda'(\lambda_+)>0$ and $v=\Lambda'(\lambda_-)<0$,

$$
t=\frac{1}{1/u-1/v},\qquad p=t/u.
$$

This uniquely selects $s$. The second derivative is the variance of $h$ under exponential weights and is strictly positive. As $s$ increases, $u$ increases from zero to $B$ and $-v$ increases from zero to $A$. Their displayed combination therefore increases continuously from zero to $`t_*`$. The formula leaves only one scalar search after computing the two inverse branches.

**Lower bound.** Choose the optimal positive memory projector with $k$ levels and its complement. In that memory basis and the eigenbasis of $H$, write $w_{ij}$ for the diagonal of the controlled joint density matrix. Dephasing cannot reduce entropy. In fact the diagonal is a doubly stochastic mixing of the eigenvalues by squared entries of a unitary, so concavity suffices. Hence

$$
J\ge\log(dm)+\sum_{ij}w_{ij}\log w_{ij}.
$$

The sum of $w_{ij}h_i$ over the event is $t$, and over its complement is $-t$ by the unit-total requirement. Assign $f_{ij}=\lambda_+h_i$ inside and $f_{ij}=\lambda_-h_i$ outside. The sum of $e^{f_{ij}}$ over all cells is $dm e^s$ since both branches have the same partition sum. Comparing $w$ with the distribution proportional to $e^f$ gives

$$
J\ge\sum_{ij}w_{ij} f_{ij}-s=(\lambda_+-\lambda_-)t-s.
$$

The finite probability inequality and its two-branch application are formalized in [Record.lean](Record.lean) as entropy_dual and entropy_pointer. Zero probabilities are allowed.

**Matching construction.** For the selected $s$, set $q_i^\pm=e^{\lambda_\pm h_i}/(d e^s)$. Choose $k,m-k$ positive multiples of $d$. Specify the desired final joint diagonal by

$$
w_{ij}=p q_i^+/k\quad(j\le k),\qquad
w_{ij}=(1-p)q_i^-/(m-k)\quad(j>k).
$$

The conditional means are $u,v$. Thus $pu=t$ and $(1-p)v=-t$, ensuring exactly unit total. The distribution on the full memory has positive gain on each event level and negative gain on every other level. Its trace distance is exactly $t$.

For each $i$, give the initial memory $k/d$ entries equal to $dpq_i^+/k$ and $(m-k)/d$ entries equal to $d(1-p)q_i^-/(m-k)$. Tensoring with $I/d$ replicates each value $d$ times and divides it by $d$. A basis permutation now realizes the specified joint diagonal. The actual resource is

$$
J=(\lambda_+-\lambda_-)t-s+
p\log\frac{p}{k/m}+(1-p)\log\frac{1-p}{1-k/m}.
$$

The last two terms are the relative entropy of two Bernoulli distributions. They approach zero as $k/m\to p$. This proves sharpness, including when no finite slot fraction equals the optimum. For interior targets exact equality requires $k/m=p$ by equality in the relative entropy bound. A rational $p$ permits a finite realization.

**Endpoints.** Zero deficit gives zero score. At $`t_*`$ take $p=A/(A+B)$ and let $q^+,q^-$ be uniform on the maximum and minimum eigenspaces of multiplicities $r_+,r_-$. The limiting cost is

$$
p\log(d/r_+)+(1-p)\log(d/r_-).
$$

Indeed the upper construction gives this limit. For the lower bound let $s\to\infty$ and use $\lambda_+ B=s+\log(d/r_+)+o(1)$ and $-\lambda_- A=s+\log(d/r_-)+o(1)$, obtained by factoring out the largest exponential in each sum.

## 3 · One bit in two different forms

Take $H$ with one eigenvalue $+1$, one $-1$ and the rest zero. A positive semidefinite effect with these shifts can arise in the reshaping experiment. For instance take $l=1,r=d$, and use a pure exterior vector with Schmidt weights $(2,0,1,\ldots,1)/d$. For $l=2$ and even $d\ge4$, put the two changes at different selected outputs of the same logical input. The marginal on $L$ remains uniform, which realizes the normalized state as a reduced Choi state of an isometry by purification.

Here $p=1/2$ and $\lambda_\pm=\pm\beta$. Writing $Z=d-2+2\cosh\beta$, the exact trade is

```math
t=\frac{\sinh\beta}{Z},\qquad J_*(t)=2\beta t-\log(Z/d).
```

A memory of $2d$ levels suffices for the interior optimum. By [the pure memory theorem](Memory.md) a single pure bit attains only $1/d$. Adding an initially uniform register of dimension $n$ to that bit cannot improve this bound. The joint state after the control is a rank-$`dn`$ projection divided by $dn$. For an event of rank $k$ the positive and negative contributions are at most $kD/n$ and $(2n-k)D/n$ respectively, so their common magnitude is at most $D$.

| System dimension | One clean bit | Best score at one bit of deficit | Deficit for score 0.25 in bits |
|---:|---:|---:|---:|
| 4 | 0.250000 | 0.389972 | 0.37744 |
| 16 | 0.062500 | 0.237672 | 1.09269 |
| 64 | 0.015625 | 0.155223 | 2.02271 |
| 1,024 | 0.000977 | 0.082094 | 4.00141 |
| 65,536 | 0.000015 | 0.044859 | 7.00002 |

The table compares **different initial spectra at equal entropy deficit**. One cannot turn the pure bit with free uniform padding into the optimized spectrum by the allowed unitary. The table therefore does not offer a method for obtaining a large sensitive detector from an ordinary bit. It gives a design criterion when preparation of the full spectrum is available. At score $1/2$ the least deficit is $\log_2 d$ bits. At fixed $`0<t<1/2`$ it grows as $2t\log_2 d+O(1)$ bits, since $\beta=\log d+O(1)$ from the expression for $t$.

## 4 · Implication for the programme

A statement about the number of signals an observer must collect is incomplete without a statement about the state in which its recording apparatus begins. Even dimension and entropy together need not specify a single-trial capability. This is a precise setting in which the availability and distribution of negentropy matters. The model supplies no law that creates the required memory, chooses $G$, or makes these interventions physically available near any horizon.

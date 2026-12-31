# When a perfect reading costs more than extrapolation predicts

**R489 · [Interactive curve](Readout.html) · [Definitions](Main.md) · [Test code](readout.py) · [Output](readout.txt)**

## A fixed history

In [the R488 internal machine](../Draft-R488/Inside.md), take a unit input $x$ in one energy shell and write $P_j$ for the accumulated gates at position $j$, including $P_0=I$. The isometry $V|j\rangle=|j\rangle P_jx$ obeys $HV=V(E_0 I+J A)$ for the path adjacency $A$ and hopping $J>0$. Its image is reducing. When the tags are the initial and final **stages of that same history**, compression and extension give the path curve multiplied by $J$. This problem grants access to the whole apparatus. R488's pointer question distinguished different answers and restricted the reader to the pointer. The two bounds answer different questions.

## Perfect contrast, every path length

Let $N\ge2$, $a=\lceil N/2\rceil$, $b=\lfloor N/2\rfloor$, $L=\sqrt{ab}$. At unit hopping the minimum for diagonal effects is $d/L$. At $d=1$ the minimum over **all** effects is $1/L$ too.

To see the lower bound use $e_j=\mathrm{Re}(i^j)$ and $o_j=\mathrm{Im}(i^j)$. Both $Ae$ and $Ao$ vanish away from the two ends. For diagonal $F$,
$$
 e^T[A,F]o=F_{N-1,N-1}-F_{00}=d,
$$
by the alternating signs. At perfect contrast positivity forces $F|0\rangle=0$ and $F|N-1\rangle=|N-1\rangle$, so the same endpoint computation holds for arbitrary effects. The product of vector norms is $L$.

For attainability start a diagonal at zero and use successive increments
$$
 w_{2j}=1/a-j(1/b-1/a),\qquad w_{2j+1}=(j+1)(1/b-1/a)
$$
for edge indices through $N-2$. They are nonnegative and sum to one. Multiplying the even-to-odd commutator block by the alternating signs makes it nonnegative with row sums $1/a$ and column sums $1/b$. Its norm is at most $1/L$ by the row and column norm inequality. Scale by $d$ for diagonal tests.

This diagonal result has established antecedents. See [Bimonte, Lizzi and Sparano](https://arxiv.org/abs/hep-lat/9404007), [Atzmon](https://arxiv.org/abs/hep-th/9507002) and [Clare, Li, Poon and Swartz](https://arxiv.org/abs/2409.04146) with their respective normalizations. Our comparison concerns changes in the allowed effects, the bounded interval and the identification of the stages by return readings. No priority claim is made.

## Imperfect contrast

Let $S$ be the [all-effects inverse initial slope](Spectrum.md). Then $S=L$ at $N=2,3$ and $S>L$ at every $N\ge4$. Indeed $S\ge L$ by the diagonal test. Equality forces its unit-normalized commutator to agree with the polar factor of $K=U-U^T$ on the support of $K$. In particular $[A,F]^\dagger K$ must be symmetric. Its entries $(0,2)$ and $(2,0)$ are $-w_0$ and $-w_1$, unequal at $N\ge4$. Thus the extra freedom strictly helps at small contrast and has no benefit at perfect contrast. The whole intermediate curve for $N\ge5$ is left as a finite optimization.

## Four sites, all contrasts

Set $a=(1-d)/2$ in this section only. Define

```math
 x=\min\{d/10,\ a+\sqrt{a^2+a/2}\},\quad w=d/2-x,\quad R=\sqrt{w^2+4x^2}.
```

Then $c_A(d)=R$. The initial line $d/\sqrt5$ ends at

```math
 d_*=(5\sqrt{53}-15)/22\ \simeq\ 0.97275225.
```

For the proof average an effect with its conjugate, with its reflected complement and with conjugation by the alternating sign diagonal. These symmetries of the optimization commute as maps on effects. The last sends $A$ to $-A$ and leaves its commutator norm unchanged. The averages preserve contrast and do not increase the objective. The general symmetrized form is

```math
 F=\begin{pmatrix}
 a&0&-y&0\\
 0&b&0&y\\
 -y&0&1-b&0\\
 0&y&0&1-a
 \end{pmatrix},\qquad b=1/2-2y+r.
```

Its even-to-odd commutator block has common diagonal $d/2-y+r$ and other entries $2y,2r-2y$. Taking the largest singular value gives
$$
 z+|r|,\qquad z=\sqrt{(d/2-y+r)^2+(r-2y)^2}.
$$
One necessary determinant inequality $y^2\le a(1-b)$ becomes $(y-a)^2+ar\le a^2+a/2$. At $y=x,r=0$ it holds, and the other $x^2\le b(1-a)$ holds since $x\le0.1$ and $b\ge0.3$. All diagonal entries are in range. This feasible effect gives $R$. The change of branch occurs at $11d^2+15d=25$.

For the lower bound take $d>0$. Cauchy–Schwarz gives
$$
 Rz\ge R^2-(w-4x)(y-x)+(w-2x)r.
$$
Here $w\ge4x$. On the first branch $w=4x$ and take $\beta=0$. On the other branch put $t=\sqrt{a^2+a/2}$. For $a>0$ the determinant inequality gives $2t(y-x)\le-ar$ by subtracting a nonnegative square, so $y-x\le-\beta r$ with $\beta=a/(2t)\le t\le x$. If $a=0$ then $y=x=0$ and take $\beta=0$. In every case $Rz\ge R^2+cr$ with $c=w-2x+(w-4x)\beta$. Since $0\le\beta\le x$ and $w\le1/2$, we have $0\le c\le w\le R$. Adding $R|r|$ proves optimality. At $d=0$ a constant suffices. [Lean scope](Kernels.md)

At 98% correct on equal priors the diagonal price is $0.48$ and the optimum is $0.96/\sqrt5\simeq0.429325$. At certainty both are $0.5$. These are maximum drift rates in units of $J/\hbar$ if the assumed dynamics holds.

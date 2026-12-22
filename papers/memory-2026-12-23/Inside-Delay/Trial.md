# Two tests of the three-qubit writer

**Daniel John Murray · Bounded Observer · 23 December 2026**

[Overview](README.md) · [General theory](Law.md) · [Calculation](delay.py) · [Output](delay.txt) · [Proof index](Checks.md)

## One reading was ambiguous

[R15](https://github.com/thantiklermcirony/bounded-observer/tree/45f7fcb7d82ac498b1d0f46e1cc5905a28d626a8/papers/window-2026-12-22) prepared three plus signs and read three minus signs at one third of a tick. Its direct writer and one stronger pair model both give $3/16$. Here the null class is **every time-independent sum of one- and two-qubit Hermitian terms on exactly these three closed qubits**, of arbitrary strength. The two new scores use different observations and have different units. Neither is a probability.

| Calculated model | R15 probability | Exponential timer score | Applied field score |
|---|---:|---:|---:|
| Direct writer | 0.187500 | 0.231042 | 0.092840 |
| Wider pair | 0.187500 | 0 | 0 |
| Any fixed pair law | varies | 0 | 0 |

A positive population score rules out that entire class given the stated apparatus. Time dependence, hidden coupling, calibration errors and a larger space could all cause rejection. A zero from a restricted menu can be inconclusive. All numbers are synthetic.

## Timer design

Let $\langle P,Q\rangle=\mathrm{Tr}(PQ)/8$ for Hermitian matrices. In the closed lab at the maximally mixed state take $X=XII$ and the fourteen Pauli words of weight at most two which anticommute with it. Call that ordered basis $P_0,\ldots,P_{14}$ with $P_0=X$. For an exponential clock at rate $\pi$ per tick measure $C_{ij}=\langle P_i,R P_j\rangle$ with $R$ from [the timer identity](Law.md). For each trial choose local eigenvalue signs uniformly, prepare the corresponding product eigenstates of the input factors, randomize all unused factors, and multiply the input parity by the measured output parity. This has mean $C_{ij}$. Repeat independently across ordered settings.

With $S=\mathrm{diag}(1,-1,\ldots,-1)$ define

$$
M=e_0e_0^\top-\mathrm{sym}(CS),\qquad \mathrm{sym}(A)=(A+A^\top)/2.
$$

In clock units write $Z=cX+D$ for a real combination of the basis, $D$ in the last fourteen directions. Since $B_K$ is skew-adjoint, $`R^*R=\mathrm{sym}\, R`$ follows by multiplying both sides by the inverse factors. Consequently the quadratic form on the coefficients of $Z$ is

```math
\|R(cX-D)-cX\|^2=c^2-\langle cX+D,R(cX-D)\rangle.
```

In the null class, $D=i[K/\pi,X]$ in tick notation belongs to the fourteen directions and gives zero at $c=1$. The calibrated timer replaces the energy cap. This single-probe separation requires no claim of complete identification from that probe.

For the direct writer use computational indices $0,\dots,7$. Its $K/\pi$ equals $(I-X_{\rm Pauli})/2$ on each of the blocks $(0,1)$ and $(4,7)$, and $2I$ elsewhere. The eigenvalues are $0,1,2$. Construct $R$ exactly by multiplying block $j,k$ by $(1+i(j-k))/(1+(j-k)^2)$. The function rational_writer in [delay.py](delay.py) uses rational arithmetic for the resulting real $M$. Every pivot of $M-0.230 I$ is strictly positive and $\det(M-0.232 I)<0$. Hence

$$
0.230<\lambda_{\min}(M)<0.232.
$$

**Timing control.** A one-body generator proportional to $ZII$ with waits equally split between phases $\pm\pi/3$ gives a false score of $0.5$ under this analysis. For high enough frequency the target waits can be shifted to either phase by less than a period. Small absolute clock rounding without a bandwidth limit therefore gives no uniform protection.

## Field design

Now use all 36 traceless Pauli strings of weight one or two and 12 settings $F=\pm X_j,\pm Y_j$. Use field strength one in tick units. In each setting measure the same type of correlations for $K+F$, denoted $C_F$. Within a setting use one common waiting law independent of preparation and probe. Write $f$ for the coefficient vector of $F$ and $B_F=(I\mid f)$. The exact score is the smallest eigenvalue of

```math
M_{\rm field}=\frac1{12}\sum_F B_F^\top(I-\mathrm{sym}\,C_F)B_F.
```

Its quadratic form on $(J,a)$ is the average half squared change of $J+aF$ in normalized trace. For every pair law the vector $(K,1)$ after removing the scalar origin gives zero at **all** waits. For the table use a common fixed wait $\pi/(2\sqrt2)$. The direct writer value in this column is numerical.

**An exactly soluble alternative.** Put $K=P=ZZZ$ with coefficient one. Each unsigned field $F$ anticommutes with $P$ and the two unitaries at this wait are $-i(P\pm F)/\sqrt2$. Average the two signs. The quadratic form is

```math
\frac14\left(\|[P,J]\|^2+\|[F,J-aP]\|^2\right).
```

For fixed Pauli multiplication different words remain orthogonal. In particular the nonzero terms from $[F,J]$ are orthogonal to $[F,P]$. The coefficient of $a^2$ is one. Each word $w$ receives the indicator of anticommutation with $P$ plus the fraction of the six unsigned fields anticommuting with $w$. [ThreeBits.lean](ThreeBits.lean) checks the count is at least two sixths, the weighted bound, and attainment by $ZII$. Thus the minimum is exactly $1/3$. For a common time $t$ the entire form scales by $\sin^2(\sqrt2 t)$, including vanishing at a full return. Timing still affects power.

## Fixed ideal shot plans

Only independent signed outcomes, exact preparation and measurement, stable settings and the stated laws are covered. Fix the menu, statistic and threshold before collection. Reject the specified null if the minimum eigenvalue of the sample matrix exceeds 0.05. These are **separate designs**, each with one decision. There is no joint multiple-testing guarantee.

| Design | Ordered settings | Shots each | Total | False rejection bound | Miss bound for named alternative |
|---|---:|---:|---:|---:|---:|
| Timer, direct writer | 225 | 3,800 | 855,000 | 0.008652 | 0.007649 |
| Fields, unit ZZZ | 15,552 | 380 | 5,909,760 | 0.007554 | 0.003709 |

**Null.** Test the quadratic form at a fixed true unit null vector $z$. Its value bounds the empirical minimum from above. With $N$ trials per ordered pair summed over fields, the squared scalar weights sum to $1/N$ for the timer. For fields their sum is $`\mathbb E_F\|B_F z\|^4/N\le(1+1/6)/N`$ since the signs cancel linear terms and $`4a^2\|J\|^2\le1`$. [Hoeffding’s inequality](https://userpages.cs.umbc.edu/lomonaco/f08/643/hwk643/Hoeffding.pdf) gives $`\exp(-N\,0.05^2/(2c))`$ using $c=1$ or $7/6$.

**Alternatives.** Use the one-sided [matrix Bernstein bound, Theorem 1.4](https://arxiv.org/abs/1004.4389) on the negative estimation error. For the timer the symmetric coordinate directions have sum of squares $8I$ in dimension 15, unchanged by signs. Each centered term has norm at most $2/N$ and total variance parameter at most $8/N$. With $t=0.230-0.05$ the bound is $15\exp(-Nt^2/(16+4t/3))$.

For fields write $G=B_F^\top B_F$. The sum of squared symmetric directions for one field is $(G^2+37G)/2$ by expansion, using $`\mathrm{Tr}\, G=37`$. The mean $G$ is identity and $G^2\preceq2G$. Each centered term has norm at most $4/N$, with total variance parameter at most $19.5/N$. At $t=1/3-0.05$ the bound is $37\exp(-Nt^2/(39+8t/3))$. This power calculation is for unit ZZZ only. It does not transfer to the smaller direct-writer field gap.

A laboratory decision would also require explicit systematic error bounds. The [numerical transcript](delay.txt) includes one seeded pair of timer decisions for illustration. No hardware trials have been performed.

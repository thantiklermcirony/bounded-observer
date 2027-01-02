# What can two neighbours tell about the size of their world?

**Daniel John Murray · Bounded Observer R556 · 1 January 2027 · AI-assisted research draft**  
[Formal statement](Horizon.lean) · [Exact calculations](boundary.py) · [Transcript](boundary.txt) · [Two observation protocols](Reading.md)

A pair starts side by side in a world where a meeting can add or remove a place. How much of the rest of the world can they distinguish? This note gives a sharp answer for one kind of record, a reconstruction of part of the dynamics and a way to test the answer without assuming a known interaction potential. A separate calculation shows how to distinguish two initial sizes with only a timed yes or no record.

## 1. The result

Two preparations use the same dynamics. Their initial integer circumferences are $`3\le L<M`$. The only difference is the initial state. Use units with $\hbar=1$. Let $\mu_n(L)$ be the moment of order $n$ of the energy distribution in the adjacent state at $L$. Write $a=2h>0$ for the weight of transferring a unit from one gap to the other. Set $k=L-2$. Then

```math
\mu_j(L)=\mu_j(M)\quad(0\le j<k),\qquad
\mu_k(L)-\mu_k(M)=a^k .
```

This holds for **every** real separation potential $U$ and any real creation amplitude $m$ in the model below. There is no energy charge for total circumference. The calculation works on the unbounded graph and with a common hard maximum $C\ge M+\lfloor k/2\rfloor$ that simply deletes outgoing links. It uses a discrete graph, exchange symmetry, a particular choice of moves and the spectral interpretation of a real symmetric generator. These assumptions carry physical content. Boundedness alone supplies none of them.

The conclusion is about the **order** of polynomial information. It gives neither an earliest time nor a speed limit. A full energy histogram can contain information absent from its first moments. The return probability alone also discards phase. For example changing $H$ to $-H$ preserves that probability but reverses the odd energy moments.

For $L=7,M=10,a=2,m=1,U(d)=3d$ the calculation gives

| Order | At 7 | At 10 | Difference |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 3 | 3 | 0 |
| 2 | 14 | 14 | 0 |
| 3 | 87 | 87 | 0 |
| 4 | 629 | 629 | 0 |
| 5 | 5018 | 4986 | 32 |
| 6 | 43561 | 42393 | 1168 |

## 2. Specify the graph before choosing coordinates

Use the two oriented gaps $x,y\ge1$ around the ring. The size is $V=x+y$ and the shorter distance is $d=\min(x,y)$. A hop transfers one unit between them if the donor remains positive. Each direction has weight $a$ because either endpoint of the donor gap can move. A gap equal to 1 can become 2 and vice versa, at weight $m$. Each gap may do this. The diagonal is $U(d)$. The motion is bounded because there are at most two hops and two size changes at any site. Adding it to real diagonal multiplication gives a self-adjoint operator on the diagonal domain. Finite-support states remain finite under each finite power, so all moments used here exist even for unbounded $U$.

Forget the order of the gaps by restricting to exchange-even states. The normalised vector of each orbit is the equal superposition of its one or two ordered sites. If orbit $i$ has size $s_i$ and each representative has $n_{ij}$ moves of a given type to $j$, then $s_i n_{ij}=s_j n_{ji}$. The matrix element is the move weight times $\sqrt{n_{ij}n_{ji}}$. This includes loops and coincident gaps. The directed count matrix with entry $n_{ij}$ in row $j$, column $i$ becomes this symmetric matrix under conjugation by $\mathrm{diag}(s_i^{-1/2})$. Both types use the same conjugation. Diagonal entries of powers therefore agree exactly.

Put $i=(1,L-1)$ and $i'=(L-1,1)$. Exchange symmetry gives

$$
\mu_n(L)=\langle i|H^n|i\rangle+\langle i'|H^n|i\rangle.
$$

These terms are sums over closed and exchanged walks, respectively. Real symmetry allows either orientation. This is the point at which the measurement convention enters. Keeping the particles distinguishable and reading only the ordered return drops the second term.

## 3. Why only one walk can give the first difference

For comparison let $x\ge1$, $y\in\mathbb Z$, remove all toggles of $y$, allow $y$ to donate freely and replace the diagonal by $U(x)$. The direct return $B_n$ on this cylinder is independent of the starting $y$. It is a calculation device. It supplies no assumption of an infinite physical laboratory.

Assign the integer height $b=y-x$ to each vertex. Each move changes it by at most two. **Every edge whose weight can differ between the two walks has endpoint height sum at most one.** A toggle of the second gap connects heights $1-x$ and $2-x$. A blocked transfer has donor $y\le1$. A changed diagonal requires $`y<x`$. Equivalently, the two weight tables agree whenever the endpoint sum reaches two.

The initial height is $k$. At edge number $r+1$ of a closed $n$-step walk, the start of that edge has height at least $k-2r$. Its end has height at least $k-2(n-r-1)$ because it must still get back. Their sum is at least $2k-2(n-1)\ge2$ when $n\le k$. Thus every direct return through order $k$ equals $B_n$.

An exchanged walk must drop from $k$ to $-k$. Before step $k$ this is impossible. At step $k$ it requires the unique repeated transfer $(x,y)\mapsto(x+1,y-1)$. This stays legal and gives weight $a^k$. The larger ring still has only the common direct term. This proves the formula. The same argument works for $L=3$, where the exchange becomes a loop upon folding.

Every contributing word begins and ends at its own size. Since a step changes size by at most one, the largest excursion in $n$ steps is $\lfloor n/2\rfloor$. This proves the cap statement.

**Lean boundary.** The [13 declarations](Horizon-log.txt) establish the weighted-word comparison, translation, unique arrival and first difference for arbitrary real weights and diagonal. The indices in the formal statement are $k=L-2$ and $l=M-2$. The spectral interpretation, orbit transformation, truncation argument, inverse calculation, concentration bounds and infinite-time transport remain mathematical arguments on paper.

## 4. Inverting the records

For two distinct unknown sizes under the same rule, the first unequal order identifies the smaller size as $k+2$. The larger reading at that order identifies which preparation was smaller, and the positive $`k`$th root gives $a$. If $k\ge2$, the larger ring supplies $B_1$ and $B_2$, giving

$$
U(1)=B_1,\qquad m^2=B_2-B_1^2-a^2 .
$$

Further entries follow triangularly. A diagonal at separation $d\ge2$ can first enter a cylinder return at order $2d-1$. It requires $d-1$ steps out, one stay and $d-1$ back. There are two possible first outward links with different total size. Thereafter all outward links are $a$. The squared norm on reaching that level at minimal order is $(a^2+m^2)a^{2d-4}$. Subtract the moment computed with $U$ set to zero from $d$ onward and divide by this coefficient to obtain $U(d)$. This identifies every entry with $2d-1\le k$. With $k=1$ the larger ring gives $U(1)$ but this prefix alone does not separate the remaining parameters. The sign of $m$ is invisible to diagonal energy laws since multiplication by $(-1)^V$ reverses it. The larger circumference and the infinite tail are not determined by the first disagreement in general.

**An independent reference.** Suppose instead we have the two contact moment lists of the regular half-line chains at pitches $0$ and $\pi$ through order $N$. Their first links are $a+m$ and $a-m$. This assumes access to reference chains or their calibration. Let $g_K(t)$ be the series of contact moments with coefficients $\mu_j(K)$, constant coefficient 1. The [first-link calculation](Transfer.md) or first-return expansion gives the formal identity

```math
g_K^{-1}=1-U(1)t-t^2(a^2+m^2+2am\cos K)\,g_{\rm tail}(t).
```

All series may be truncated modulo $t^{N+1}$. No analyticity is needed. With $A=1/g_0$, $B=1/g_\pi$ and $z=e^{iK}$, invert

$$
(A+B)/2+(A-B)(z+z^{-1})/4 .
$$

The coefficient of $t^n z^0$ in this inverse is $B_n$, since it retains exactly zero net change in circumference. The computation needs no fitted links or tail, even when $a=m$. It is conditional on a pitch-independent tail. [A rival](Transfer.md) agrees on two moments while violating that condition.

## 5. Where it fails and what connects to earlier work

- A price $eV$ changes the first moment by $e(L-M)$ for $L\ge4$. It also rules out the long-time growth mechanism for the bounded-below pulls at positive price. An unobserved price or a detector offset that depends on preparation could mimic an early difference.
- With a cap at the starting size $L\ge4$, the second moment loses $m^2$. At $a=0$ an adjacent pair for $L\ge4$ toggles only its first gap and cannot distinguish larger initial sizes. At $m=0$ the first-difference formula survives even though circumference is conserved. **Detecting size and explaining growth are separate questions.**
- R555 reconstructs finite trace records under additional rules. At a finite cap the energy moments here equal $\mathrm{ReTr}(P_L H^n)$, and a spectral event has probability $\mathrm{ReTr}(P_L P_E)$. The timed contact test similarly uses $\mathrm{ReTr}(P_{\rm adj}e^{-itH}P_L e^{itH})$. This places both protocols in that representation when the operations are available. It does not select the operator, prepare the state, establish a clock or prove that a pair can implement the measurement.

[Exact replay](boundary.txt) covers 455 cases across seven potentials and five pairs of weights, 910 caps, 420 inverse checks and 1,680 recovered diagonal entries. These are model calculations. The walk method, indirect inference and polynomial spectral methods have extensive precedents. Compare [Burgarth and Maruyama](https://arxiv.org/abs/0903.0612) on identification with a known coupling topology and [Weiße et al.](https://arxiv.org/abs/cond-mat/0504627) on spectral calculations. This draft makes no priority claim.

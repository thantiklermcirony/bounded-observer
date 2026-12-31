# Counting the clock by what the observer can compare

[R503 guide](README.md) · [Central theorem](Shared.md)

**R503 · Mathematical construction for review**

An observer can get every requested two-read average right without having selected two classical marks in advance. The smaller machine below has only quadratic clock cost in its number of slots. Asking it to compare two *different* schedules coherently raises the minimum to cubic. One phase comparison separates the two explicit machines almost perfectly.

[Construction and numerical checks](cursor.py) · [Transcript](cursor.txt)

## Scope

Replace the atomless times of R502 by $N$ ordered slots $1,\ldots,N$. Treat equal-slot reads as consecutive, first then second, with no intervening source step. For the two later reads let $p_{ij}>0$ for every $1\le i\le j\le N$, with sum one. These weights can be supplied directly, or as the distribution of the first two of two or three independent discrete marks. The construction requires these numerical weights. It **reproduces averages** for this distribution. A correct average does not certify physical independent timers or a continuum clock.

For a uniform list of $N$ slots, sorting two independent draws gives $p_{ij}=(2-\delta_{ij})/N^2$ on the triangle. For three, $p_{ij}=(6(N-j)+3)/N^3$ at $`i<j`$ and $p_{ii}=(3(N-i)+1)/N^3$. These follow by counting choices of the third draw, including ties. A deterministic first read at launch needs only the single later mark law, or a dummy first operation on a pair chosen so that its second marginal is the required later-mark law.

## Two comparison contracts

A clock starts in one fixed pure state. Its repeated unitary tick, with tags $z,w$ of modulus one, is
$$
V(z,w)=U(I-Q_y+wQ_y)(I-Q_x+zQ_x).
$$
The fixed orthogonal projections may fail to commute. They act in the indicated order. Let $\psi(x,y)$ denote the output after $N$ ticks with respective phase lists $x,y$, and let $\psi_0=\psi(\mathbf1,\mathbf1)$. Require a sharp finish projection false on every reachable state after $0,\ldots,N-1$ ticks, true after $N,\ldots,N+r-1$ ticks, with neutral tags in the $r-1$ extra ticks. No promise follows this finite read window. The cost counts all clock directions including the finish subspace. The phase suppliers and interferometer are separate resources.

* **Reference comparison.** Require the complex overlap $\langle\psi_0,\psi(x,y)\rangle=\sum_{ij}p_{ij} x_i y_j$ for all tags.
* **Full comparison.** Require $\langle\psi(x,y),\psi(s,t)\rangle=\sum_{ij}p_{ij}\overline{x_i y_j}s_i t_j$ for all pairs of tag lists.

A reference branch carries no tags. Complex overlap uses two quadratures of interference. The stronger test includes the first. The dimension claim does not follow from just four measured means or one shared phase.

**Theorem.** For $r\ge1$ the exact minimum clock dimensions in this repeated-tick model are
$$
\boxed{
D_{\rm ref}=N^2+r(2N-1),\qquad
D_{\rm full}=\binom{N+2}{3}+r\binom{N+1}{2}.
}
$$
For 32 slots with one finished tick the counts are 1,087 and 6,512. At two slots the sizes coincide although the contracts still differ.

## Why the sizes are necessary

First compare at slice $h$ by setting all later tags to one. Put the tick projections of any slot $i\le h$ in the neutral interaction picture, $P_i^x=U^{-(i-1)}Q_x U^{i-1}$, and likewise for $y$. Let the launch be $b$. The pulled-back reachable span contains $b$ and $P_i^x b,P_i^y b$ since one minus pulse subtracts twice the corresponding projected vector. The reference overlap fixes their entire Gram matrix. Single tag differences give $\langle b,P_i^x b\rangle$ and $\langle b,P_j^y b\rangle$. Two tag differences give the expectation of the temporally ordered product of the respective projections, including the fixed ordering at a tie. The reverse order is its conjugate. Repeated projections use $P^2=P$.

This is exactly the Gram matrix of $1$, the row indicators $`1_{\{I=i\}}`$ and column indicators $`1_{\{J=j\}}`$ for $i,j\le h$ on the weighted triangle $(I,J)\sim p$. For $`h<N`$ these functions are independent. A vanishing combination on $(N,N)$ kills its constant, on $(i,N)$ kills each row coefficient, and on $(j,j)$ kills each column coefficient. Hence the required rank is $2h+1$. At $h=N$ the last row and column indicators are already determined, so the rank stays $2N-1$.

For full comparisons the entire reachable Gram matrix at slice $h$ is specified. Its rank is the number of different pairs of labels already seen, including the possibility of an unseen second label or both unseen. Indeed the distinct monomials in the tags are orthogonal when the tags are independently averaged over signs. All the weights on the supported monomials are positive. Thus the rank at $`h<N`$ is $h(h+1)/2+h+1=\binom{h+2}{2}$ and at $h=N$ it is $\binom{N+1}{2}$. In both models the penultimate slice already has the required final rank.

Different pre-finish slices have orthogonal reachable spans. Advance two such outputs by the same neutral ticks until the later one finishes. The earlier one must still be unfinished. A finished slice is directly orthogonal to each unfinished one. For all $r$ finished slices keep only the states obtained by applying neutral ticks from the penultimate slice onward. This preserves the entire required rank. For two of these slices undo enough common neutral ticks to rewind the earlier to the penultimate slice. The later one is still within the finish window. Thus these retained subspaces are mutually orthogonal. Summing the ranks proves the lower bounds.

## One unitary attaining each price

Use $L^2(p)$ as a design space with unit vector $b=1$. The actual clock need only carry the indicated subspaces of this design space.

For the reference version take $B_h$ spanned by the constant, rows and columns through slot $h$. At step $i$ use the rank-one projections $P_i^x$ and $P_i^y$ onto the corresponding row and column indicators. These act on $B_i$ and contain their ranges in $B_i$. All different row projections annihilate each other. The same holds for different columns. A column projection at $`j<i`$ annihilates row projection $i$ because that intersection in the triangle is empty. Hence in the ordered product all row gates can be moved first, followed by the column gates. Within each group one has a sum of orthogonal subspaces and a remainder. The row projections sum to the projection onto all row functions, which fixes $b$, and similarly for the columns. The return against $b$ is precisely
$$
\sum_{ij} y_j x_i\langle P_j^y b,P_i^x b\rangle=\sum_{ij}p_{ij}x_i y_j .
$$

For the full version take $B_h$ to be the functions of the prefix labels already seen. Use multiplication by the row and column indicators as the projections at slot $i$ on $B_i$. The output in the design space is the function $(i,j)\mapsto x_i y_j$, proving the full comparison. The prefix dimensions in either construction are the ranks counted above. These spaces are nested. Use $B_N$ for the following padding slices.

Here is the finite unitary implementation that avoids paying for a separate full register on every slice. Make mutually orthogonal copies of the $B_h$, $h=0,\ldots,N+r-1$. Enlarge each input slice $h$ before the last by borrowing $\dim B_{h+1}-\dim B_h$ distinct basis directions from the last slice. This uses exactly $\dim B_N-1$ borrowed directions. Identify the enlarged input isometrically with $B_{h+1}$, identifying its original part with the nested $B_h$. Put the two required projections on this enlarged input, or zero on padding inputs. Take their direct sums for $Q_x,Q_y$. Let $U$ carry each enlarged input to the next slice by this identification and the one remaining terminal direction to the launch. This is a single unitary. After a tick the reachable outputs occupy only the next slice. The projection onto slices from $N$ onward gives the advertised finish window.

## Running the clock on a physical system

Take a finite source with one fixed unitary step $W$ and initial density $\rho$. In each tick apply $W$ and then replace the phase tags by fixed source signs $X,Y$ controlled by $Q_x,Q_y$. For example the first controlled gate is $(I-Q_x)\otimes I+Q_x\otimes X$. No scheduling instruction changes during the trial. In the frame of free source motion the two tagged signs at slots $i,j$ become $X_i=W^{-i}XW^i$ and $Y_j=W^{-j}YW^j$. The preceding reordering still works even if source gates do not commute. Every pair of gates that must cross has orthogonal control projections.

Compare the output to a coherent branch carrying only neutral clock ticks and the same free source motion. Its relative return is
$$
\sum_{ij}p_{ij}\mathrm{Tr}(\rho Y_j X_i).
$$
The real part is exactly the required average of sharp two-read mean products because $`\mathrm{Re}\,\mathrm{Tr}(\rho Y_jX_i)=\mathrm{Tr}(\rho\{X_i,Y_j\}/2)`$. A first sign at launch can be applied once at preparation instead, using a dummy gate in the clock. For a single later time one can use either marginal of any full-support triangle giving the desired law, or the one-tag construction. In particular setting the dummy first tag to identity makes the second marginal available. If a required linear combination is not itself a sign, combine separate trials for its sign components as in R502.

This implementation estimates signed means. The full machine can also use the two selectors to write actual outcomes on two initially blank bits via the respective Lüders recording unitaries. The orthogonal terminal pair labels separate the alternatives, so tracing out the clock gives the literal mixture. That last conclusion need not hold for the reference machine. Charging the clock alone leaves the work register, comparison qubit, controls and output registers uncharged.

A single **static Hamiltonian** can remove any need to choose an external tick number at inspection. Include the comparison branch in the tick, giving the direct-sum unitary $T$ of the neutral and active machines. Let $P$ exclude only the last clock slice, on both arms. Set
$$
H=J(TP+PT^\dagger),\qquad J>0 .
$$
On a launch vector the successive states $T^h b_{\rm in}$ occupy distinct slices through the last one. Forward action of $TP$ carries them to the next one, stopping on the last. Its adjoint carries them to the previous one and annihilates the launch because its neutral predecessor lies entirely in the last slice. Thus on the launch history the Hamiltonian is exactly the path adjacency times $J$. This works for arbitrary initial data, by linearity. At every ready slice the relative return is the same because any padding steps act identically on the two branches. At any time with nonzero readiness probability a joint observation of the finish flag and branch interference therefore gives exactly the required mean conditional on readiness. An independent distribution of inspection times works too when it has some chance of readiness. The readiness probability is independent of the source, the comparison arm and the gate choices.

The guarantee is conditional. For example the launch itself is never ready. Unitary motion can erase the record. This uses a supplied relative unitary $W$ wired into the couplings, including its adjoint in the Hamiltonian. It does not count steps of an arbitrary uncontrolled source Hamiltonian in laboratory seconds. The static construction inherits the repeated-tick size, without claiming a lower bound for arbitrary Hamiltonian devices.

## One decisive extra intervention

Apply the same alternating first tags $x_i=(-1)^{i-1}$ in both branches. All second tags in one branch are $+1$, in the other $-1$. This pattern can be built into the clock projections before launch. The full comparison requires overlap $-1$, so a minus output is certain. In the reference construction the row signs produce the unit vector $f(i,j)=x_i$. The second negative train reflects it across the orthogonal complement of the column space. The minus probability is therefore

```math
\|\mathrm{proj}_{\rm columns} f\|^2
=\sum_j\frac{|\sum_{i\le j}p_{ij} x_i|^2}{\sum_{i\le j}p_{ij}} .
```

For the sorted pair of independent uniform draws each column has weights $2,\ldots,2,1$ in units $1/N^2$. The alternating signed weight is exactly one in absolute value, the minimum for any choices of real signs. Thus the reference construction gives
$$
\Pr(-)=\frac1{N^2}\sum_{j=1}^N\frac1{2j-1}.
$$
At $N=32$ this is about 0.002651, against 1 for the full comparison. This separates the explicit constructions. A single successful diagnostic does not certify the entire full comparison. In particular it does not prove that marks were created independently by nature.

## Checks and context

The [code](cursor.py) checks both dimension formulas, gate unitarity, all flag positions and complex comparisons with random phase lists. It also checks a nonstationary spin with incompatible signs, first by summing the probabilities of two sharp reads and then through the full closed Hamiltonian at 29 inspection times per machine. All data are synthetic.

The one-mark precursor is [R417 Controller](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30b/Draft-R417/Controller.md). Here the reference response has strictly lower cost for $N\ge3$ because it only fixes the row and column Gram matrix. The projection construction also supplies a mechanism that can fool the one-arm audit on every tag list. [R488 Inside](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-31/Draft-R488/Inside.md) uses a static path and a specified lag. The path argument is related to established Hamiltonian computation, for example [Caha, Landau and Nagaj](https://arxiv.org/abs/1712.07395). No external priority claim or full formal verification is made.

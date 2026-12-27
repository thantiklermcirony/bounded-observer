# Does perfect concealment require entanglement?

Daniel John Murray · Bounded Observer · R293 · 27 December 2026 UTC · [Calculation](rank.py) · [Output](rank.txt)

[Guide](README.md) · [Counting the purifier](Pure.md) · [The cost of the records](Tape.md)

The compulsory-reader theorem in R292 leaves an exact ambiguity with balanced readings. Its hardest example keeps entangled references. Are those necessary? For one contact, yes if every basis is available and opposite certain answers are to be hidden. For two contacts, no. The statements have precise resource assumptions below.

## Model and result

Use the same private binary Lüders interface with an arbitrary hidden device. Every contact $i$ is a balanced rank-$`m_i/2`$ measurement on an even-dimensional register in any orientation. The observer may choose bases using private coins and earlier classical answers. The branch returns the register and nothing else. The terminal response is a single bit. Repeated runs are independent with a fixed process. We ask for its probability $p$ of yes with **all** contacts omitted.

Bound the Schmidt number between the visible register and all other device memory, at each slot on the trajectory with no readings, by $k_i\le m_i$. This means the joint state has a decomposition into pure states of Schmidt rank at most $k_i$. No cap on classical memory or total dimension is imposed. The state after actual readings can exceed this cap. The condition concerns the untouched process and may need separate justification.

Define

$$
 \beta(m,k)=\frac{m^2-2+m/k}{2(m^2-1)},\qquad
 a=\prod_i \beta(m_i,k_i).
$$

For any loss on $p$ the exact worst-case statistical experiment is a sequence of independent lamp bits of probability

$$
 y=a p+(1-a)q,\qquad 0\le q\le1
$$

with $q$ a fixed unknown nuisance probability. The worst possible gap in $p$ for devices giving identical data under **every** allowed policy is $\min(1,(1-a)/a)$. For the equal-prior decision between $p=0$ and $p=1$ the one-run optimal worst-case accuracy is $\max(1/2,a)$. If $a>1/2$, the least-favourable endpoint probabilities are $1-a$ and $a$ and majority is optimal for repeated runs. Otherwise even those two targets can be observationally identical.

## Upper procedure

Choose a fresh uniform random orientation and forget the answers. Put $\lambda=(m^2-2)/(2(m^2-1))$. Averaged balanced pinching of a joint state $X$ gives

$$
 \mathcal T(X)=\lambda X+(1-\lambda)(I/m)\otimes X_B .
$$

To check this identity, the average commutes with all changes of basis on the signal. On a rank-one projector its output is therefore scalar on the orthogonal complement and of the displayed depolarizing form by trace preservation. The same coefficients work for all rays, which span the matrices. Acting on a normalized maximally entangled state, pinching preserves overlap $2(1/2)^2=1/2$ with the initial ray since both projectors have half rank. Thus $\lambda+(1-\lambda)/m^2=1/2$. For Schmidt number at most $k$, $X\le k I\otimes X_B$. For a pure vector write its Schmidt decomposition, apply Cauchy–Schwarz to the at most $k$ contributions to its inner product with a test vector and bound by the diagonal form on the right. Then average over the decomposition. This is an instance of the Schmidt number reduction criterion. See [Terhal and Horodecki](https://arxiv.org/abs/quant-ph/9911117) for the positive-map framework.

Consequently $\mathcal T(X)\ge\beta(m,k)X$. Suppose the measured trajectory before a slot dominates $b$ times the untouched trajectory as positive operators. Applying the positive averaged map to both sides gives dominance by $b\beta$ on the untouched input. Carry that inequality forward by the intervening common channel. Induction gives domination by $a$ at the end. **Only the untouched trajectory** needed the Schmidt cap. Evaluating yes and no effects gives $ap\le y\le ap+1-a$, as required.

## Converse with no rank hidden in the choice of orientation

Present one half of a fresh uniform rank-$`k`$ entangled pair embedded in $m$ levels, with a privately randomized orientation on the signal. Keep its orientation as a classical label. For $k=1$ this is a product preparation. After its return test the pair against its initial ray, saving the pass bit. This can also be done at the end. For any fixed balanced projector $P$ the probability of its branch at a given orientation is $s=\mathrm{Tr}(P\rho)$, where $\rho$ is the randomly oriented rank-$`k`$ projector divided by $k$. The joint probability of the branch and a pass is $s^2$.

The second moment of $\rho$ is $`uI+v\,\mathrm{Swap}`$ with $m^2u+mv=1$ and $mu+m^2v=1/k$. Thus $\mathbb E s=1/2$ and

$$
 \frac{\mathbb E s^2}{\mathbb E s}
 =2\big(u(m/2)^2+v m/2\big)=\beta(m,k).
$$

The complementary answer gives the same result. A finite weighted orientation list suffices by convexity in the finite-dimensional second moments. Equivalently one may use a unitary two-design. A classical label is an incoherent mixture here. Requiring a globally pure state including every purification of the classical random generator would change the resource condition.

Even conditional on an adaptive transcript, the pass probability for every pair together is $a$. Each answer is a fair bit. Choose the terminal yes probability to be $p$ when all pairs pass and $q$ otherwise. With no readings they all pass. With readings, the full experiment can be simulated by fair branch records and one lamp bit with probability $y$. No policy gains extra information on this family. Combining with the upper procedure proves the simulation in both directions. Two possible values of $p$ have overlapping intervals for $y$ exactly when $a$ times their separation is at most $1-a$. For the two endpoints, when their intervals are disjoint, likelihood comparison at the closest pair is majority voting with fair ties. Its errors only decrease farther from the boundary.

## Smallest example

- One two-level contact without entanglement has $a=2/3$. At worst one can hide a probability gap of one half. The opposite certain targets remain distinguishable.
- One two-level contact allowing a maximally entangled pair has $a=1/2$. The worst gap reaches one.
- Two two-level contacts without entanglement have $a=4/9$. A device with $p=1,q=0$ and a device with $p=0,q=4/5$ both give observed probability $4/9$ independently of every intermediate answer. The unmeasured targets are opposite. Even the product devices require a private record of their preparations until the corresponding test.

For one qubit, drawing the six eigenstates of the three Pauli axes uniformly implements the product construction. Choosing uniformly among those three measurement axes implements the observing procedure. Neither construction requires a continuous random source.

If an independent omission run is possible, $p$ and the randomly measured $y$ give a conditional witness. For one qubit with no signal-memory entanglement, $y\ge2p/3$ and $1-y\ge2(1-p)/3$. A credible violation would challenge this cap with the instrument, privacy and stability assumptions jointly. Without the reference experiment or an independent constraint on $p$, the ambiguity alone is not an entanglement detector.

This is a paper argument with finite checks. No external evidence, full formalization or novelty claim. The cost of the private classical register, the relation between a mixed description and a closed purification, and the ability to implement the required orientations remain separate questions.

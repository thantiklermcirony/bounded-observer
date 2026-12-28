# When keeping a record hides the history

**Daniel John Murray · The Bounded Observer · R325 · Finite model for review**

[Calculation](memory.py) · [Verified examples](memory.txt)

A laboratory receives six apparently independent qubits. Every basis word occurs with probability $1/64$. Every collection of five is exactly maximally mixed. More strongly, **if even one passage leaves a perfect inaccessible copy of its basis label, no experiment on the remaining accessible systems can tell the device from fresh dephasing**, even with adaptive coherent control. Yet a single qubit kept coherent through all six contacts can tell them apart with 75% success, given equal priors. This is the largest possible success compatible with that blindness.

The device uses eight active hidden states, one fixed reversible gate, no reset and no new hidden supply. Its initial memory is maximally mixed. In the binary architecture below eight states are necessary for the stated maximal signal on the equal-input experiment. Ordinary output-rank counting gives only six. The additional constraint comes from a hidden operator forced to commute with the interaction histories.

## 1. Tests, resources and the upper bound

Let each call use a signal with $D\ge2$ basis labels. The reference operation is complete basis dephasing, independently at each call. A rival has one private space of dimension $d$ with initial state $\rho$ of rank $b$ independent of the tester. No uncontrolled hidden register enters later. An inert purification is counted separately. The tester can keep outputs, references and intervene between contacts. Timing and the tester's operations are supplied. The error or gap is the supremum of the absolute difference in a binary event probability. Equal-prior optimal success is half of one plus the gap.

A **marked call** means that an additional complete dephasing is applied on its input in the calibrated basis. This can be implemented reversibly by copying the label into a blank, then withholding that copy from the tester and the device for the rest of the experiment. The laboratory may retain its own other registers. Restoring coherent access to that extra copy changes the problem. A missing physical interaction is also a different experiment.

Suppose inserting the mark at one specified call in a $K$-call experiment puts the rival within gap $\epsilon$ of the fresh reference for every tester. Then the unrestricted gap obeys

$$
 \mathcal D_K\le\min(1,1-1/D+\epsilon).
$$

Complete dephasing is the average of $D$ diagonal phase rotations including identity. The marked probability of any event is therefore at least $1/D$ times its unmarked probability. The reference is unaffected by the mark. Compare probabilities and also compare the complementary event to obtain the bound. This argument needs just one qualifying position. Our examples work at every position.

There is also a size cost. Launch equal superpositions, keep all outputs and ignore the extra copy. The ideal state is $I/D^K$. The joint output of the marked rival has visible rank at most $Ddb$ by purification. Testing support gives

$$
 db\ge(1-\epsilon)D^{K-1}.
$$

In particular a pure hidden launch needs at least $D^{K-1}$ active dimensions for perfect agreement on the marked experiment. Exact **unmarked** fresh dephasing requires $db\ge D^K$ by the same argument without the mark. Requiring a perfect internal copy of the entire input word instead costs at least $D^K$ distinguishable active states, even on basis inputs.

## 2. What must be made invisible

We construct exactly basis-preserving contacts $|a\rangle v\mapsto|a\rangle U_a v$, where each $U_a$ acts unitarily on the private space. Use the same contact each time. Write $x=(x_0,\dots,x_{K-1})$ with the **last** contact indexed by zero, so the hidden evolution is $V_x=U_{x_0}\cdots U_{x_{K-1}}$. Define the history matrix

$$
 H_{xy}=\mathrm{tr}(V_x\rho V_y^\dagger).
$$

It has unit diagonal. For product equal-superposition inputs the complete visible output is $H/D^K$. Any adaptive coherent test can be expanded by inserting the basis projectors at the contacts. The term for a ket and bra pair of histories is multiplied by $H_{xy}$. This follows by taking the private trace after the tester's last operation. Classical feedback can be included by storing outcomes coherently or expanding the individual branches. Independent dephasing retains exactly the diagonal terms.

We arrange that

$$
 H_{xy}=0\quad\text{whenever }x-y\text{ is not constant modulo } D,\qquad
 |H_{xy}|=1\quad\text{otherwise}. \tag{1}
$$

One marked call sets $x_j=y_j$, so the only surviving terms are diagonal. Keeping any proper subset of the equal-input outputs also gives exactly the maximally mixed state there. Every classical basis history is uniform without imposing any mark. These claims do not forbid a tester from measuring each output in a different basis and keeping all $K$ results.

Each constant-difference class has $D$ histories with parallel purified private vectors. The $D^{K-1}$ classes are orthogonal. The visible state has entropy $(K-1)\log D$ and trace distance $1-1/D$ from $I/D^K$. A full distribution of individually uniform readings overstates this entropy by precisely one letter. An even smaller experiment achieves that gap. Send a single equal-superposition signal through all $K$ calls. All constant histories belong to the same class, so its output is a calibrated pure state. Project onto it. Fresh dephasing passes with probability $1/D$. For every shorter positive run the signal is fully dephased, as follows from padding with common later inputs. The extra coherence is a property of the whole sequence.

## 3. A pure launch for any alphabet and length

Use a ring of words $h$ with $\sum_jh_j=0\bmod D$, started in the uniform superposition over its $D^{K-1}$ basis states. On each call apply the phase $\exp(2\pi i h_0 a/D)$ for the signal label $a$, then rotate the ring. The character sum over $h$ is zero unless the difference of the two input words is constant. This proves (1) and saturates the pure-launch bound. A diagonal mixture on this ring has the same visible action. Its private state is independent of any definite input word. For the pure launch the private register instead distinguishes the entire constant-difference class. Thus even full access to the visible process does not specify what the apparatus itself can still read.

A simpler persistent alternative stores a single uniform phase label and never rotates it. For $K>2$ it fails the marked test. Its history matrix retains pairs with zero total difference, including some differing in only two positions. It already gives the one-contact distribution of the fresh reference.

## 4. Minimum mixed launch for odd lengths

For $K=2m+1$, $m\ge1$, use $d=D^m$ active dimensions initially maximally mixed. This meets the lower bound $d^2\ge D^{K-1}$ and needs another $d$ dimensions if one insists on a pure closed description.

On each of $m$ factors let $X$ shift a label by one and $Z$ multiply label $a$ by $\omega^a$ with $\omega=e^{2\pi i/D}$. Number the factors from zero. Take

```math
 P_{2j}=Z_j,\qquad P_{2j+1}=X_j X_{j+1}^{-1}\quad (0\le j<m),
```

omitting the second shift at $j=m-1$. Complete the list by $P_{2m}=c(P_0\cdots P_{2m-1})^{-1}$ with $c=\exp(i\pi(D-1)/D)$. The product of the first $2m$ generators is a power of $\omega$ times $(\prod_j Z_j)X_0$. Its $`D`$th power is $(-1)^{D-1}I$. Hence every generator has $`D`$th power identity. Around the cycle $P_j P_{j+1}=\omega P_{j+1}P_j$ with non-neighbours commuting. This includes the triangle at $m=1$.

Cyclic rotation of the generators is implemented by a unitary $G$ on this same space. Indeed the first $2m$ generators give all $D^{2m}$ trace-orthogonal shift and phase products up to phases, by recovering the shifts from the rightmost factor backward. Reordering products with the displayed relations and eliminating the last generator reduces all words to that basis. Rotation preserves those relations, including the scalar product around the cycle. It therefore induces an invertible adjoint-preserving algebra map of the full matrix algebra. Such a map is conjugation by a unitary, obtained by choosing a unit vector in the image of the first diagonal matrix unit and applying the images of the first-column units to it.

Set $U_a=P_0^aG$. Then $V_x=(\prod_j P_j^{x_j})G^K$ in the indicated order. The label of this matrix in the orthogonal product basis is determined by the exponents $x_j-x_{K-1}$ for $`0\le j<K-1`$. The maximally mixed private trace gives (1). No assumption that $D$ is prime was used.

## 5. All binary lengths and a local reading

Take $D=2$, $K\ge2$, $m=\lfloor K/2\rfloor$. On $m$ binary sites construct anticommuting Hermitian involutions

$$
 Q_{2j}=Z^{\otimes j}\otimes X\otimes I^{\otimes(m-1-j)},
 \qquad Q_{2j+1}=Z^{\otimes j}\otimes Y\otimes I^{\otimes(m-1-j)}.
$$

For odd $K$ append $Q_{2m}=Z^{\otimes m}$. Here $X,Y,Z$ are the usual Pauli operators. Cyclic rotation of the $Q$'s has a unitary implementer $G$. The first $2m$ generate all Pauli products and the permutation preserves their defining signs. When $K$ is odd the extra relation $Q_0\cdots Q_{K-1}=i^m I$ also survives, since moving the first factor to the end crosses an even number of others.

Use $P_j=iQ_jQ_{j+1}$ with indices cyclic, $U_0=G$, $U_1=P_0G$ and launch $I/2^m$. A product of any nonempty proper subset of $P$'s is a phase times a product of a nonzero even number of different $Q$'s. The surviving indices are the endpoints of the selected runs on the cycle. Conjugation by any surviving $Q$ reverses the sign and forces zero trace. The full ordered product is $i^K I$. This proves (1).

More specifically the equal-input output is

$$
 \sigma=2^{-K}(I+O),\qquad O=-X\otimes Y^{\otimes(K-2)}\otimes X . \tag{2}
$$

To see the sign, multiply the reversed selected $P$'s by the unselected ones in increasing order. Sorting those factors into the full product gives one minus for each selected interior index. Each such index crosses one anticommuting earlier neighbour. The last crosses two, and the first none. For $K=2$ the two generators are opposite and commute. Hence the complementary entry at row $\bar x$, column $x$ of $H$ equals $i^K(-1)^{x_1+\cdots+x_{K-2}}$, which gives (2). Measure $X$ at the two ends and $Y$ inside, then form the signed product. This needs local basis changes and the parity, without a joint output measurement. Recycling one coherent signal instead gives the phase $i^K$ on label one relative to label zero.

At $K=6$ both tests give a certain answer in the rival and a fair binary result in the fresh reference. They give 75% success at equal priors. No adaptive intervention can do better by section 1. **A fast count of six computational-basis outcomes gives no evidence whatsoever.**

[Dimension proof and noise bound](Signs.md) · [What accessible copies cost](Copies.md)

## 6. Scope and prior work

For each finite length the same gate is used throughout and the private input is independent. A Hermitian logarithm realizes the gate over a prescribed contact time. A static logarithm need not be local. The examples prescribe the clock, supply of inputs, contact timing and permitted measurements. The tester's memory, signals and any recording tags are extra physical systems. The binary ring is an ordering of matrix generators. It assumes no physical ring of spacetime sites.

The mixed-memory method and the distinction between channel service and readable records have precedents in [R299](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/papers/relay-2026-12-28/Inside-R299/Record.md), [Boes and collaborators](https://arxiv.org/abs/1804.03027) and [Douglas](https://arxiv.org/abs/2609.18267). Mixed states with all smaller marginals maximally mixed are studied by [Kłobus and collaborators](https://arxiv.org/abs/1906.01311). The present question is stricter than equality of marginals. A fixed device must hide the discrepancy from every coherent tester when any one passage has lost its coherence. It must also expose a specified full-sequence signal. The claims are mathematical and do not assert priority or experimental confirmation.

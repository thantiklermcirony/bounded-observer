# A joint record that operates a switch without consulting the clock

**Daniel John Murray · Bounded Observer R539 · Finite construction and limits**  
[Matrix replay](device.py) · [Computed checks](device.txt)

The R538 three-record experiment can be made in a finite closed system starting from a single basis state for each preparation. The system supplies the records, the comparison and a switch that responds to its result. It draws no random time. Every two-record state is the same under the two preparations, while an optimal joint detector fires with probability **1/2 or 5/8** when its output is ready. Exactly how long the output remains available costs a calculable number of distinguishable states.

## 1. A source with no time labels

Each record has energies $0,1,2$ with occupation probabilities $(1,2,1)/4$. For a word $x=(a,b,c)$ let $p_x$ be the product probability, $e(x)=a+b+c$ its energy and $k(x)=c-a$. The signal comprises three records. The sealed register has basis $|d\rangle$ indexed by the same words, with energy $6-e(d)$. The source accepts a mode bit $m$ selecting the preparation. Both modes start from $|000\rangle|000\rangle$, at total bare energy six.

Choose the first representative of each class of words with equal $(e,k)$. Let $d_0(x)=x$ and $d_1(x)$ be the representative. Prepare

$$
 |\Psi_m\rangle=\sum_x\sqrt{p_x}|x\rangle|d_m(x)\rangle .
$$

A real reflection about the hyperplane perpendicular to the starting vector minus $|\Psi_0\rangle$ prepares mode zero. In mode one follow it by the controlled transposition of sealed labels $x$ and $d_1(x)$ when the visible word is $x$. Every transposition acts within one energy. The apparent merger is reversible because the visible word is retained. Seal the label and the mode bit during comparison.

The reduced signal in mode zero is diagonal. In mode one its entries are

```math
 (\rho_1)_{xy}=\sqrt{p_xp_y}\,
 \mathbf 1[e(x)=e(y)]\mathbf 1[k(x)=k(y)] .
```

These matrices exactly reproduce the timing averages of R538. For the second one use angles $\phi+j\theta$ on records $j=1,2,3$. Averaging over $\phi$ retains equal energy. Averaging over $\theta$ then retains equal $2e+k$. A seven-point uniform grid on each angle suffices because the energy differences have magnitude at most six and the remaining differences of $k$ at most four. The independent model uses three independent angles. These decompositions serve to check the result. No such angles occur in the launch circuit.

**Resource cost.** Distinct sealed labels give mutually orthogonal groups of signal directions. The two preparations therefore have ranks 27 and 23 respectively. A pure preparation of each reduced state needs at least this many inaccessible dimensions, by the rank bound for the matrix of amplitudes. The construction attains both ranks in occupied labels. A common physical bank has 27 slots. The reduced entropies are 4.5 and about 4.2622 bits. The latter replaces the two pairs of weights $(1,4)/64$ by two weights $5/64$ and the two pairs $(2,2)/64$ by two weights $4/64$. The complete state stays pure. This is a cost of supplying mixed records from a pure input, without a claim about heat or reset.

## 2. The best test restricted to the three records

Equal $(e,k)$ implies a difference proportional to $(1,-2,1)$. The only nonsingleton classes have two members each,

| First word | Second word | Weights in units of 1/64 |
|---|---|---|
| 020 | 101 | 1 and 4 |
| 021 | 102 | 2 and 2 |
| 120 | 201 | 2 and 2 |
| 121 | 202 | 4 and 1 |

Each pair differs in all three positions. Tracing away any one position kills every off-diagonal difference. This proves equality for every two-record measurement, even with no energy restriction. It does not cover an apparatus that visits all three records sequentially while retaining information about them.

Let $X$ exchange the two directions of each displayed pair, vanishing elsewhere. Then $\rho_1-\rho_0=X/32$ and $X$ commutes with total signal energy. Its four positive and four negative eigenvalues are $+1$ and $-1$. For any effect $0\le F\le I$, the difference in yes probability is therefore at most $4/32=1/8$. The effect $F=(I+X)/2$ attains this bound and gives $1/2$ versus $5/8$. Its equal-prior success probability for identifying the preparation is $9/16$. Using just the first exchange gives the earlier $1/2$ versus $17/32$. The larger effect uses precisely the other three coherences that were present all along.

If rejection of mode one must never occur when it is true, the largest rejection effect is projection onto its kernel. In a paired class of weights $u,v$ this rejects mode zero with contribution $2uv/(u+v)$. Summing gives $9/80$. A single failure can then exclude the ideal mode-one model. Noise and leakage require a different test.

To implement the two-sided optimum, let $P_+,P_-,P_0$ be the eigenspaces' projections for $X$. On a blank meter bit use

$$
 J=P_+\otimes\mathrm{Flip}+P_-\otimes I+P_0\otimes\mathrm{Hadamard}.
$$

Measuring one on the meter implements $F$. The zero-eigenvalue directions get a fair amplitude split from a specified gate. The meter, output and action have degenerate bare energies. No meter measurement is needed for the switch to respond.

## 3. What operates the switch?

The recipient has three distinguishable states, blank, no and yes. A copy gate controlled by the meter swaps blank with the corresponding answer. A further gate controlled solely by the recipient's yes state flips a blank action bit. Call the combined operation $C$. The output is now usable inside the dynamics. The action receives no controller position, source label or mode bit.

For a positive integer $D$, use $n=D+5$ orthogonal delay positions on a ring. Along consecutive edges put the following gates in order,

```math
 L,\ J,\ C,\ \underbrace{I,\ldots,I}_{D-1},\
 C^\dagger,\ J^\dagger,\ L^\dagger .
```

Here $L$ is the launch controlled by the mode bit. Define $T=\sum_s|s+1\bmod n\rangle\langle s|\otimes G_s$ for this list. This is one fixed unitary on both modes. Its $n$-th power is the identity. All gates preserve bare energy $H_0$. The energy-six sector contains 141 word-label pairs before the other registers, since the multiplicities of energies zero through six are $(1,3,6,7,6,3,1)$ and their squared sum is 141. The two modes, two meter values, three output states, two action values and $n$ positions give $141\cdot24n$ dimensions in that implementation sector. Only $n$ orthogonal directions per fixed mode are visited from the chosen launch.

Write $v_0$ for the blank input in one mode and $v_{s+1}=G_s v_s$. Throughout the span of $|s\rangle v_s$, a normalized state $\sum_s c_s |s\rangle v_s$ satisfies

$$
 \Pr(\mathrm{ready})=\sum_{s=3}^{D+2}|c_s|^2,\qquad
 \Pr(\mathrm{action})=(1/2+m/8)\Pr(\mathrm{ready}).
$$

The position vectors are orthogonal, so a local read sums probabilities. The recipient itself indicates readiness. For the stationary pure vector $c_s=1/\sqrt n$ the action probabilities differ by $D/(8n)$. This eigenstate requires a particular preparation. The next construction starts at a single position.

## 4. Continuous operation from one bare input

Use the time-independent Hamiltonian

$$
 H=H_0+g(T+T^\dagger),\qquad g>0 .
$$

It conserves $H_0$. Restricted to the indicated span in each mode, the interaction is the adjacency matrix of the same unweighted cycle times $g$. Motion from a localized launch is bidirectional. At every time, readiness is the same in both modes and the preceding action formula holds. This uses a standard Hamiltonian computation construction with waiting positions, related to [Nagaj's autonomous quantum computer](https://arxiv.org/abs/0908.4219) and [work on idling in Hamiltonian clocks](https://arxiv.org/abs/1712.07395). The controller has neighbor couplings. Its workspace gates can be nonlocal. The continuous evolution need not equal the directed step at any time.

Starting at position zero, the long-time mean weight at $s$ is

```math
 \overline{w_s}=\frac{n-r+n\,\mathbf 1[2s=0\bmod n]}{n^2},
 \qquad r=\begin{cases}1&n\ \text{odd},\\2&n\ \text{even}.\end{cases}
```

Indeed the Fourier modes have energies $6+2g\cos(2\pi j/n)$. Only equal-frequency terms survive time averaging. The diagonal contributes $n$ before division by $n^2$. The pairs $j,-j$ contribute the sum of all $e^{4\pi i js/n}$ less the $r$ coincident indices. Thus mean readiness is at least $D(n-r)/n^2$. For $D=15$ the mean action probabilities differ by $29/320$. The clock rate sets how long one needs to approach the mean. The formula is an average of unobserved evolutions. It does not establish independent samples from repeated observation of one system.

**A finite time bound.** Any interval of length $W$ has mean readiness within $(n-1)/(2gW\sin^2(\pi/n))$ of the infinite-time value. In the Fourier basis of the ring every initial coefficient has magnitude $1/\sqrt n$. The absolute value of any readiness matrix entry is at most one. The cosine difference identity bounds every nonzero energy difference below in magnitude by $4g\sin^2(\pi/n)$. The mean of its exponential has magnitude at most two divided by the product of that difference and $W$. Summing over at most $n(n-1)$ ordered off-diagonal terms proves the bound. This is a guarantee on the fraction of readiness in expectation over time. It does not prescribe a free source of random interrogation times.

**Limit of the claim.** The action bit has changed through a physical gate. Its projector generally does not commute with $H$ or $T$. An observable commuting with the entire generator has constant expectation. If it also acts as identity on the mode bit, its initial expectation is the same in both launches and remains so. No fixed fully invariant external interrogation that is blind to that bit can recover a difference from the moving launches. The result supplies a dynamical internal response, without granting a timeless reader the power to detect a new event.

## 5. Paying for a lasting mark

The five blank positions and $D$ readable positions have a cost independent of the particular gates. Suppose a pure input follows any fixed unitary step. A fixed status effect reports blank with certainty at $b$ consecutive steps and ready with certainty at the next $D$ steps. Put $n=b+D$, with both runs nonempty. For every $`1\le h<n`$ there is a blank step $i$ and a ready step $i+h$. Those vectors are orthogonal because they have different certain statuses. Their overlap equals the autocorrelation at lag $h$, which is independent of $i$. Thus **all $n$ successive states are orthogonal**. At least $n$ dimensions in the orbit are necessary. The directed ring attains this with $b=5$ by starting the count at the first blank after the copy is undone. This bound concerns orbit dimension, distinct from the number of physical register slots. No finite unitary orbit can change a certainly blank mark into a permanently certain ready mark.

If each status error is at most $\epsilon\le1/2$, splitting overlaps with the square roots of the status effect and its complement bounds every off-diagonal overlap by $2\sqrt{\epsilon(1-\epsilon)}$. This is the maximum binary probability overlap for probabilities on opposite sides of $\epsilon$ and $1-\epsilon$. For the Gram matrix, squared trace divided by trace of the square bounds rank from below by Cauchy–Schwarz. The resulting necessary dimension is

$$
 \frac{n}{1+4(n-1)\epsilon(1-\epsilon)} .
$$

Keeping the answer past the undo requires changing the accessible system. For example, an additional orthogonal copy of the binary verdict left untouched by the inverse gates reduces the bare return probability to $p^2+(1-p)^2$, since the two return amplitudes of sizes $p$ and $1-p$ no longer interfere. For the joint test those probabilities are $1/2$ and $17/32$. For $N$ genuinely independent binary answers with nonzero probabilities, retaining every string perfectly takes at least $2^N$ orthogonal record directions and the classical record entropy is $N[-p\log_2 p-(1-p)\log_2(1-p)]$ bits. A recurrence that erases the answers supplies no such archive.

All finite matrices here can enter the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) with matrix products, adjoints and trace weights. The initial state can be inserted as a rank-one projection in a trace. Mode selection, pure launch, memory access, the energy table, gate controls and blank registers are supplied physical inputs. The construction establishes compatibility and bounds under those inputs. Selection of such a dynamics remains open. The argument is on paper with generated matrix checks and no experimental observations.

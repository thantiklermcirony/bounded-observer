# What can an observer use from the anonymous Langlands project?

**Daniel John Murray · Bounded Observer R483 · Research comparison · 31 December 2026, Melbourne**

[Mathematical test](Gap.lean) · [Finite calculations](phases.py) · [Results](phases.txt) · [Our six questions](Questions.in) · [Check record](Kernels.md) · [Main paper](Main.md)

## Identification and scope

The news item fits [constantterm/gln](https://github.com/constantterm/gln), an anonymous Lean library proposing results in the Langlands programme for general linear groups over number fields and several related subjects. Its [statement file](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37621-L37775) includes correspondences in both directions between arithmetic and automorphic descriptions. These are specific mathematical objects. In the author's notation, a place of a number field is not the position of a detector. An arithmetic representation does not automatically describe a particle.

The research connection between gauge theory and **geometric** Langlands is substantial. For example [Kapustin and Witten](https://arxiv.org/abs/hep-th/0604151) use electric–magnetic duality and related physical structures. That work starts with considerable gauge-theory structure. The anonymous arithmetic library supplies no identified deduction of a spacetime, a Hamiltonian, an observer, a particle spectrum or a physical constant from our return law. Conversely our results do not establish the arithmetic hypotheses of its theorems.

### What was checked

[Andrew V. Sutherland's verification record at MIT](https://math.mit.edu/~drew/gln/) dated 30 December 2026, 15:40 UTC lists 129,496 Lean files and 18,164,373 lines at the checked source commit. Six of eight procedures passed. The two uses of con-ron gave no verdict because of the size of the export. No procedure rejected the proof. The six include creation of the challenge export, two comparisons and three standalone kernel checks. Several use related software. There is no sensible percentage of mathematical truth attached to that fraction.

We retrieved the two text inputs at commit 2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474 from GitHub. Both SHA-256 hashes agree with Sutherland's record. [Static check](pinned.py) · [Output](pinned.txt)

* The 37,779-line challenge and configuration specify 3,858 targets, including 29 named Results statements. The others include auxiliary proofs required by the definitions. The placeholders are in the challenge. The solution must justify them.
* There is a useful difference in what needs reviewing. One [statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L37634-L37637) explicitly includes Mathlib's root RiemannHypothesis as a conjunct. The [solution](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L137) supplies a separate proof term there. Broader claims use many project-specific definitions. Faithfulness to the classical formulations must be examined at that level.
* This was a source and statement inspection. We did not rebuild 18 million lines, replay the 99.7 GB export, or establish the classical scope of every claim. We neither need nor assume the anonymous results in the following proofs.

To repeat the static check, obtain the [raw challenge](https://raw.githubusercontent.com/constantterm/gln/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean) and [configuration](https://raw.githubusercontent.com/constantterm/gln/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/comparator.json) unchanged and pass those two paths in that order to `python pinned.py`. This reads the files as data. No external sources are compiled.

## A direct test of the simplest possible bridge

Suppose one wanted to import a number-field calculation by identifying **every** reversible pair overlap with an algebraic number. Even a two-level observer rules out that deduction from the exchange law alone.

**Theorem.** There is a single two-dimensional model obeying the original law in which the score $`|W(1^*g)|^2`$ of a reversible trip can take every value in $[0,4]$.

Take all complex two-by-two matrices as histories with reversal by conjugate transpose and $W$ the ordinary trace. This is an allowed model by the reverse implication of the exchange reconstruction. For $0\le t\le4$ put
$$
 x=t/2-1,\quad z=x+i\sqrt{1-x^2},\quad
 g=\mathrm{diag}(1,z).
$$
Then $`g^*g=gg^*=I`$ and $|1+z|^2=2+2x=t$. In particular $t=\pi$ is transcendental. [Gap483.whole_interval and Gap483.outside](Gap.lean) check the construction, law, reversibility and transcendence in Lean. The exchange reader sees this as a pair score, so an invisible common scalar phase cannot account for the example.

The example uses the freedom to select the motion. It does not predict that nature selects $\pi$. It excludes one blanket identification with algebraic data. It makes no claim that Langlands generally requires every complex observable to be algebraic.

### Every finite experiment can still look arithmetic

Fix a finite list of generators in $U(D)$, freely composed with reversal. For any $\eta>0$ approximate each generator in operator norm within $\eta$ by a unitary with entries in $\mathbb Q(i)$. To see this, first perturb the generator by an arbitrarily small scalar phase to avoid eigenvalue $-1$. The matrix $A=(I-U)(I+U)^{-1}$ is then skew-Hermitian. Approximate the entries on and above the diagonal by rational real and imaginary parts, respecting this symmetry. The inverse transform $(I-A)(I+A)^{-1}$ stays unitary, has entries in the same field for rational input and varies continuously. This proves the density claim. Additional exact relations among generators need not be preserved.

A telescoping product gives an operator error at most $m\eta$ on a word of length $m$, including adjoints. Its unnormalized trace changes by at most $Dm\eta$, and the squared magnitude by at most $2D^2m\eta$. Every finite collection of fixed finite circuit probabilities built continuously from these matrices can be approximated too. A finite precision experiment cannot exclude **all** models of this kind without an additional restriction such as a height bound. Number-field entries alone are also far short of the conditions in reciprocity.

### The two quantifiers do different work

Approximating the entire future by one fixed rival is harder. In the preceding two-level example set $\alpha=\arccos(\pi/2-1)$. Repeating the same motion $n$ times gives
$$
                 s_\alpha(n)=2+2\cos(n\alpha).
$$
For any other fixed two-level unitary the power scores have the same form with its eigenphase difference $\beta\in[0,\pi]$. If $\beta\ne\alpha$, the long average squared difference is 4, or 6 for $\beta=0,\pi$. Expand the square and sum the cosines as geometric series. Every nonconstant frequency has vanishing mean. In particular some finite repetition separates any **specified** rival with different first score by more than one point on this scale. This holds even for an arbitrarily close rival. There is no uniform finite repetition limit for the whole class.

For example write $z=(1-q^2+2iq)/(1+q^2)$. Replace $q=\sqrt{4/\pi-1}$ by $522723/1000000$. The score at one use shifts by about $0.000000518$. At 9,956,336 uses the computed gap is about $3.96$ on a scale ending at 4. [Numerical example](phases.txt) · [Explore the phase drift](Echo.html)

This is an ideal repeated motion. It requires coherence and the same transformation on successive uses. A fresh independent draw on each use, as in the network classification, is a different experiment. The calculation does not recommend a ten-million-step laboratory sequence.

## Two things worth taking now

**Ask which local agreements force global agreement.** In [the specific multiplicity-one clause](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L23634), certain isobaric families agreeing up to local isomorphism at all but finitely many places must agree globally up to isomorphism. The underlying question already has a substantial [mathematical literature](https://arxiv.org/abs/math/0210235). Our [station theorem](Class.md) answers a different, operational version. It specifies precisely which joint products are knowable and which changes of local sign cannot affect any experiment. Its [triangle test](Triangles.md) counts how many incorrect or missing comparisons can be tolerated. These results follow from the allowed operations. No appeal to number fields is involved.

**Separate the claims from the solution.** We froze [six formal targets](Questions.in), exported their proofs separately and checked them with two additional kernels. A wrong threshold provided a deliberate mismatch. The [record](Kernels.md) includes the limitations. This is immediately useful even if the arithmetic results undergo revision.

The next physical question is what restricts the possible generator family before fitting any data. A useful answer would narrow the permitted phase responses or supply a measurable repetition or complexity bound. Choosing the restriction solely because a familiar arithmetic theory then applies would put the sought result into the premises.

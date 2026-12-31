# Can a reader keep the answer when the source returns?

**R525 · A finite source, a receiver that resets and an archive**  
[Independent calculations](reader.py) · [Transcript](reader.txt)

Consider a register of two bits. Prepare it coherently across all four strings. Let a receiver interact with it, leave an archive, and return its own display to blank. A later reader may be asked for either bit. How often can the source still pass a test for its initial superposition?

Write $F$ for the probability of passing and $\epsilon$ for the average probability of a wrong answer. Then **$15F-28\epsilon\le7$**. Equality is possible at $F=49/71$ and $\epsilon=17/142$. Even a reader allowed two incompatible quantum measurements needs room for all four strings to reach this point with a fair source. The bound concerns a coherent return. An ordinary classical label can be copied without changing that label.

## The general test

Use a finite abelian group $G$ of $N$ labels and a source with orthonormal basis $|x\rangle$. Its initial state is $|u\rangle=N^{-1/2}\sum_x |x\rangle$. Take the same final joint state of source and archive in both tests.

* **Return.** Test the source alone against $|u\rangle$, giving probability $F$.
* **Record.** Read the source in its label basis. Independently choose a question $q:G\to H_q$, a homomorphism to another finite abelian group, with weight $w_q>0$ from a finite list summing to one. Use only the archive to estimate $q(x)$, with a separate arbitrary POVM $M^q$ allowed for each question. The weighted error is $\epsilon$.

These are alternative tests of identically prepared specimens. The setting cannot leak to the writer. To infer that the answers refer to the **original** alternatives, require label-preserving writing, which can be tested separately with definite inputs. Otherwise the theorem concerns just the final state. No earlier measurement of an unknown classical string is assumed. Both source phase and the ability to test it are physical inputs.

Define

```math
h(e)=\sum_q w_q\,{\bf 1}\{q(e)\ne 0\},
\quad K=\bigcap_q\ker q,\qquad
B(\lambda)=\frac1N\sum_{e\in G}\frac{1}{\lambda+h(e)} .
```

**Theorem.** The greatest return at error at most $\epsilon$, allowing arbitrary archive dimension, is

$$
F_{\max}(\epsilon)=\inf_{\lambda>0}(\lambda+\epsilon) B(\lambda).
$$

This holds even if different questions need incompatible measurements. Above the blind error $\bar h=N^{-1}\sum_e h(e)$ the answer is one. At zero error the answer is $|K|/N$. Perfect records of a relationship require only the corresponding distinction. For two bits an exact parity record permits return probability $1/2$, while exact answers to either individual bit permit only $1/4$.

### Why incompatible questions cannot do better

Let $P=|u\rangle\langle u|\otimes I$ and $D$ be the operator for a correct reply, block diagonal in the source label, with blocks $D_x=\sum_q w_q M^q_{q(x)}$. Thus $0\le D\le I$ and the expectation of $L=I-D$ is $\epsilon$.

For each character $\chi$ of $H_q$ put $V_{q,\chi}=\sum_z\overline{\chi(z)}M^q_z$. This is a contraction. It is the compression of the diagonal unitary of phases along the isometry $`v\mapsto(\sqrt{M^q_z}v)_z`$. Fourier inversion gives

$$
D_x=\sum_{q,\chi}\frac{w_q}{|H_q|}\chi(q(x))V_{q,\chi}.
$$

Expand $D_x^j$ in ordered products and average over $x$. Only products whose characters on $G$ multiply to the trivial character survive. Each surviving operator product has norm at most one. Replacing every $V$ by identity therefore bounds the norm of the average by the sum of the surviving positive coefficients. That scalar replacement changes $D_x$ to $1-h(x)$. Hence

```math
\left\|\frac1N\sum_x D_x^j\right\|
\le \frac1N\sum_x (1-h(x))^j.
```

Expand $R=(\lambda I+L)^{-1}$ as the norm-convergent series in $D/(1+\lambda)$. Compressing by $P$ averages its blocks, so $`\|PRP\|\le B(\lambda)`$. Equivalently $P\le B(\lambda)(\lambda I+L)$, by taking the squared norm of $P R^{1/2}$. Taking expectations gives the bound for any joint state.

### A finite device attaining the bound

For $0<\epsilon<\bar h$ choose $\lambda>0$ and amplitudes

$$
a_e=\frac{c}{\lambda+h(e)},\qquad \sum_e a_e^2=1,\qquad
\sum_e h(e)a_e^2=\epsilon .
$$

The mean increases continuously from zero to $\bar h$ as $\lambda$ increases. Its derivative is the covariance of $h$ and $-2/(\lambda+h)$ under the weights $a_e^2$, strictly positive for nonconstant $h$. Use the limiting distributions at the endpoints. If all questions are trivial the source can stay untouched.

Prepare the source, a blank receiver, the archive in $\sum_e a_e|e\rangle$ and a blank witness. Use four $N$-level registers. One fixed permutation on their basis states does the following with arithmetic in $G$.

1. Add source $x$ into the receiver.
2. Replace the archive label by the receiver label minus its old value.
3. Add the new archive label into the witness.
4. Subtract $x$ from the receiver.

This defines one repeatable unitary with no new controls, random commands or blanks during evolution. From the specified launch the receiver is blank again. The two other registers both contain $z=x-e$ on each branch. The reader computes $q(z)$, and either copy can be checked separately. Thus the error is $\epsilon$, and

$$
F=\frac{1}{N}\left(\sum_e a_e\right)^2=(\lambda+\epsilon)B(\lambda).
$$

Additional blank witnesses can receive the same label. Agreement of copies alone cannot detect a shared error. In this construction the source, archive and witness can remain entangled. Copying basis labels does not clone arbitrary states.

The clock need only repeat this same step. Two steps restore the archive and add $x$ to the witness when the receiver starts blank. After twice the exponent of $G$ steps every register returns exactly if left undisturbed. For bits that means four steps. The temporary records then disappear. Keeping an extra copy through that return would change the dynamics. The model pays explicitly for the prepared archive and the witness, and its tests still require an inspection choice and a place to record the result. It gives no thermodynamic cost or derivation of a ticking clock.

### What equality forces

Suppose the source label is uniform and some question is nontrivial. At an interior optimal point the archive must have at least **$|G/K|$ dimensions**. This holds for a mixed state and arbitrary measurements. The witness can be ignored in this count if the reader only needs the archive.

Purify the state to a vector $\psi$, extending archive effects by identity on the hidden purifier. Equality in $P\le B(\lambda)R^{-1}$ gives $R P\psi=B(\lambda)\psi$. Write $P\psi=|u\rangle v$ with $v\ne0$. The average resolvent on $v$ saturates the bound. In the series proof every surviving product has a strictly positive scalar coefficient. Its real expectation on $v$ is at most $`\|v\|^2`$, so **every product with trivial total character fixes $v$**.

The alphabet includes adjoints, since $V_{q,\chi}^\dagger=V_{q,\bar\chi}$. If two words have the same total character their images of $v$ coincide. Indeed, applying the adjoint of one word after the other fixes $v$, so their inner product is $`\|v\|^2`$ and both norms are at most $`\|v\|`$. On the span of all these images the words act by translation of their total character. This is a unitary representation of the finite subgroup of characters generated by the pullbacks. That subgroup is the dual of $G/K$, since its annihilator is $K$.

Simultaneously diagonalize this representation. In sector $z\in G/K$ the generators have eigenvalues $\overline{\chi(q(z))}$. The inverse Fourier formula makes every question sharp there, with answer $q(z)$. Decompose $v=\sum_z v_z$ into these orthogonal sectors. By $\psi=R P\psi/B(\lambda)$, its component at $x$ is proportional to $\sum_z v_z/(\lambda+h(x-z))$. Uniformity of $x$ means that the convolution of the weights $`\|v_z\|^2`$ with $(\lambda+h)^{-2}$ is constant on $G/K$.

Every Fourier coefficient of this latter function on the quotient is strictly positive. Expand it in powers of $(1-h)/(1+\lambda)$ using the series for $(1-t)^{-2}$. All Fourier weights of $1-h$ are nonnegative and their support generates the whole dual, so every character appears in some power. Thus the weights $`\|v_z\|^2`$ are equal and nonzero. Different sectors are distinguished with certainty by at least one query. Since that measurement acts on the archive alone, the reduced supports there are mutually orthogonal. This proves the dimension claim. Using the construction on quotient labels for the archive and witness attains it. No corresponding robust dimension claim for approximate saturation is made here.

Uniformity is needed for this dimension conclusion. A one-state archive that always answers zero on a source with amplitudes proportional to $1/(\lambda+h(x))$ attains the same tangent line. The record has been replaced by a bias in the source. A label-preserving writer supplied with the uniform superposition excludes this shortcut.

## A small test and an important distinction

With two binary coordinates, ask for either coordinate equally often. The costs are $0,1/2,1/2,1$. At $\lambda=1/4$ we obtain $B=28/15$ and amplitudes proportional to $(15,5,5,3)$. The claimed line and equality point follow. Use a hidden independent setting. Choose the return test with probability $15/43$, otherwise ask either bit fairly. Give one point for passing the chosen test. The mean cannot exceed $35/43$. If the same null conditions hold conditionally each trial, allowing an extra 0.01 in the probability of scoring per complete trial, scoring on all 16 prespecified trials has probability below 0.04513. Every trial counts. This proposed test challenges the model together with the setting independence and calibration assumptions. It has not been run on hardware.

The state preparation can store correlations across the errors of many symbols. For $T$ binary coordinates at mean bit error $\epsilon<1/2$, an independent error-amplitude product gives $F=(1/2+\sqrt{\epsilon(1-\epsilon)})^T$. The optimal correlated construction has $F_{\max}\to 2\epsilon$ as $T$ grows. For the upper limit, $h$ concentrates at $1/2$ for a uniform string. Fix $\lambda>0$ in the bound, take $T$ large, then send $\lambda$ to zero. For the lower limit mix a perfect transcript with probability $1-2\epsilon$ and no transcript with probability $2\epsilon$. These cases share the same error average but differ in how the failures collect across a run. For 16 bits at 10% mean bit error, the product construction gives return 0.02815 while the optimum is 0.21906.

The distinction from an erased classical note is essential. If the source only needs to recover the histogram of its labels, it can do so perfectly with exact copies left everywhere. If the writer may replace the source and report an earlier label, swapping its state with a fresh register prepared in $|u\rangle$ also defeats that earlier-label interpretation. The tradeoff uses a specified coherence test and a specified relation between what returns and what the record describes.

For established links between path information and interference see [Coles, Kaniewski and Wehner](https://arxiv.org/abs/1403.4687) and [Coles on multiple paths](https://arxiv.org/abs/1512.09081). [Nayak](https://arxiv.org/abs/quant-ph/9904093) studies the size needed to retrieve individual bits. The calculation here holds the source return as a second observable and allows arbitrary weighted group questions. These are written arguments and synthetic checks, with no priority claim or inference that the underlying physics is forced.

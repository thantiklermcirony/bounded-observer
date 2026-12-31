# What has to survive a delay?

**Daniel John Murray · Bounded Observer R530 · Research draft for review**  
[Test design](Delay-test.md) · [Finite examples](delay.py) · [Proof inventory](README.md)

Three devices could have been delivered with identical records. Nothing they say later can distinguish that preparation from a history ending in exactly the same state. Make a different demand. Choose a word after the initial preparation. Let the devices interact with the writer. Remove the writer and wait. Ask three separate questions. How well can the devices do if **one of them has lost every trace** of the fresh choice?

For a uniform 16-bit choice the sharp answer in our experiment is **50.1953125% wins**, even if the other two devices know every bit. Above that population score every device has some information about the fresh word. Perfect performance requires all 65,536 alternatives to be perfectly distinguishable at each complete local stage. The test cannot determine where inside the stage a record sits.

## 1. The experiment

Use a finite quantum model. An independent uniform choice $U$ among $N=2^n$ binary words is made after the initial preparation. The writer can now prepare any joint state $\rho_u$ of the three laboratories. After writing, they have only local evolution through answer commitment. Include every available control, earlier correlation, clock and memory. Once the waiting interval has ended choose three independent uniform masks $s,t,r$, independent of $U$, previous history and state. Give one mask to each device. Each returns one sign. Retain every attempted round.

A win means the sign product equals $\chi_U(s+t+r)$, where $\chi_u(s)=(-1)^{u\cdot s}$ with binary addition and pairing. Write $w=2\Pr(\mathrm{win})-1$. No observer needs to see all three local states. Three readers that have retained the exact word can answer by the corresponding character, giving a perfect score.

**The essential change from agreement tests.** If $r=s+t$, the target is always plus. Three blank devices could pass perfectly. Independent masks leave the required answer sensitive to the fresh intervention. The experimental assumptions now include a source of fresh choices and a record against which the products can be scored. The three-bit study in the preceding edition used an internal reference instead and asked a different question.

## 2. A lower bound at every complete stage

Call a local stage complete if the later responses can be generated from the counted local state by a fixed channel followed by the chosen mask measurement. The channel is independent of the fresh word. There is no later access to a reference, log, correlated auxiliary input or other path around the stage. For a triple of stages we require the intervening maps to factor into local channels. This holds along three autonomous chains when all needed local inputs are counted. Time here is an ordering of operations. No continuous clock, distances or spacetime dimension enter the proof.

At the point just before the questions there are three fixed local word measurements. Let $P_A,P_B,P_C$ be their respective probabilities of returning the actual fresh word and $G$ the probability **all three return it on the same trial**. They obey

$$
\boxed{G\ge w^2,\qquad P_iP_j\ge w^2\ (i\ne j),\qquad G P_AP_BP_C\ge w^4.}
$$

The same statements hold at any complete triple of earlier stages. The decoders are alternative measurements that may require knowledge of the devices. The observations need not reveal which physical buttons would implement those decoders.

**Proof.** Let $A_s,B_t,C_r$ be the local binary observables. Their dependence on earlier information is represented by the states they act on. Put $a_u=N^{-1}\sum_s\chi_u(s)A_s$, and similarly $b_u,c_u$. Independence of the masks gives

$$
w=N^{-1}\sum_u \mathrm{Tr}[\rho_u(a_u\otimes b_u\otimes c_u)] .
$$

Each coefficient is a Hermitian contraction. Orthogonality gives $\sum_u a_u^2=N^{-1}\sum_s A_s^2\le I$. Take these squares as word effects, assigning any residual effect to an arbitrary fixed label. Each reader uses a single measurement for every possible word. Different words' effects need not commute.

Average over $u$ and the joint spectrum of the three commuting factors at that word. Write $a,b,c$ for the three real eigenvalues. Then $w=\mathbb E[abc]$, the individual success probabilities dominate $\mathbb E[a^2],\mathbb E[b^2],\mathbb E[c^2]$, and $G\ge\mathbb E[a^2b^2c^2]$. Variance positivity gives the first inequality. Cauchy–Schwarz and $c^2\le1$ give the second, with the other pairs by symmetry. For the third, apply Hölder with four equal exponents to the fourth roots of $a^2b^2c^2,a^2,b^2,c^2$. These arguments are included in [Delay.lean](Delay.lean) as finite real sums.

Pull the measurements back by the duals of the local channels. They remain measurements, and the entire joint output law is unchanged. For a system of dimension $d_i$, uniform guessing success using effects $M_u$ is at most $\sum_u\mathrm{Tr}(M_u)/N=d_i/N$. Consequently

$$
d_i\ge N w^2,\qquad d_i d_j\ge N^2 w^2,\qquad
d_A+d_B+d_C\ge3N|w|.
$$

The last inequality follows by summing the three arithmetic-geometric mean inequalities. If the three individual successes equal $|w|>0$, the fourth-power inequality forces $G=|w|$. In this case the three correctness indicators agree almost surely. They can still output different wrong words.

At perfection each local effect distinguishing a given word acts as identity on that word's support and annihilates all other supports. The supports are orthogonal. Thus on each chain the local label can be read without disturbing the conditional joint state. Copying a classical label attains all the dimension minima. No energy bound, spatial volume or irreversibility follows.

### Repeated readings during a single history

The preceding statement permits a choice of stage. Performing many readings can itself disturb the state. Suppose the chains really are a sequence of fixed local channels even when probes are inserted. At any $k$ preselected stages there are local readout instruments for which

$$
\Pr[\text{all three recover } U\text{ at every selected stage}]
\ \ge\ \max(0,1-4k(1-w^2)).
$$

To see this, dilate the channels to unitary evolution with fresh ancillas, keeping all discarded systems inaccessible. At each stage implement its local word measurement by a projective dilation with a fresh ancilla, using the projection update in that enlarged space. For fixed $u$ the joint success event at that stage is the product of three local success projections. Move these joint projections to the initial time by the unprobed evolution. Their sequential success probability is the norm squared of the ordered product acting on the initial purification. The [quantum union bound of Gao, Theorem 1(b)](https://arxiv.org/pdf/1410.5688#page=2) bounds failure by four times the sum of their failures on the unprobed trajectory. Average over $u$. Each stage contributes at most $1-w^2$. The measurements are fixed functions of the devices and stage, independent of $u$. Only the definition of a correct result uses $u$.

This is an existence guarantee for a specified sequence. It does not certify the actual hardware's response to arbitrary repeated probing, or let an experimenter interrupt the apparatus without changing it.

## 3. Exact limits and counterexamples

* **One reader has no information.** If one local state is independent of $U$, its success is exactly $1/N$, so $|w|\le1/\sqrt N$. For even $n$, split that reader's mask into equal halves $s=(x,y)$ and have it answer $(-1)^{x\cdot y}$. At $u=(i,j)$ its coefficient is $(-1)^{i\cdot j}/\sqrt N$, as summing over $x$ leaves just $y=i$. The other readers know $u$ and return the two character signs, one also correcting the coefficient sign. This meets the limit. Even optimal joint recovery is only $1/N=w^2$.
* **Odd length.** Use the same construction on the first $n-1$ positions. For the last position the uninformed reader measures $Z$ or $X$ according to its mask bit on half of a Bell pair shared with the second reader. The second reader measures $(Z+(-1)^{u_n}X)/\sqrt2$ on the other half and multiplies the outcome by its character and the preceding correction. On the standard real Bell state the correlation for this last factor is $(-1)^{s_n u_n}/\sqrt2$. This recovers the same limit with the first marginal independent of $U$.
* **Two readers have no information.** Now $|w|\le1/N$. Everyone always answering plus reaches $1/N$. More generally if any two local dimensions are at most $d\le N$, the ceiling $d/N$ is attained. Store one of $d$ representative labels at all three sites by a map fixing just those representatives. Answer the character of that stored label. A wrong label contributes zero bias over the independent masks. This realizes $G=P_i=w=d/N$ for these decoders.
* **A route around the stage.** A later lookup of the word gives perfect performance even if a particular device retained nothing through the delay. A more subtle construction splits the word into two individually uniform shares $K$ and $U+K$. Neither share alone knows $U$. Together they are a record. A local stage must include the complete accessible route, including side information supplied later, or have the stipulated channel factorization.
* **If quantum composition is dropped.** For every $u,s,t,r$ draw two independent fair signs and choose the third sign to give the target product. Every one-site and two-site output distribution is uniform and independent of the other settings. Treat these conditional tables as a primitive device whose only local operations are the displayed questions. It satisfies no signalling and wins perfectly yet gives no individual record. This is an abstract countermodel outside the finite quantum class. An ordinary central machine implementing that final sign by seeing the other inputs would violate isolation. No physical realization of the table is asserted.

## 4. How much must the referee remember?

In the basic experiment a verifier can keep the whole word. There is a variant that needs only **one stored answer bit about the word**, plus independent control information. Before the write, privately choose an independent uniform mask $v$. Hide it from the writer and readers. As the fresh word is produced, retain just the parity $u\cdot v$ in the verifier's answer register. After the delay choose $s,t$ independently and set $r=v+s+t$. The map $(s,t,v)\mapsto(s,t,r)$ is a bijection. The mask triple therefore has exactly the required independent uniform law relative to the word and devices. The product is scored from the saved bit.

This version changes when the randomness is generated. It requires protection of the hidden mask throughout the delay and complete isolation of the verifier until commitment. For a finite test the history conditioning must be taken before the private draw of $v$ on that attempt. No full word is needed by the verifier after writing. The mask still costs $n$ control bits unless separately supplied. Conditional on a nonzero mask, a single retained parity reduces $N$ equiprobable words to $N/2$. This is a statement about one trial. Accumulating different parities of a repeatedly reused word would be a different experiment.

**Failure control.** Let the writer see $v$ early. It can give only the verified answer bit to the first device. The other two say plus. This wins every trial without forcing full records. Even seeing a uniform distribution of the mask triples in the completed file would not reveal this leak.

## 5. What this contributes

The three-site construction uses the Fourier measurements of quantum linearity testing. See [Vidick's notes on work with Ito](https://people.csail.mit.edu/vidick/linearity_test.pdf#page=8). The conversion of inner-product performance into a squared probability of transmission has substantial prior work in [Cleve, van Dam, Nielsen and Tapp](https://arxiv.org/abs/quant-ph/9708019) and [Nayak and Salzman](https://arxiv.org/pdf/quant-ph/0206122#page=7). Our dimension bound counts complete local systems. Message size under entanglement assistance is a different quantity.

The focus here is the single joint decoding event, the individual and pair constraints, and the explicit distinction between a fresh write surviving in autonomous readers and a static shared label. No priority claim is made. Unlike a passive comparison, the trial deliberately creates the conditions for a causal inference. It supplies the fresh intervention, the ordering, the factorization, the finite quantum model, and trust in the scoring path. A universe selecting those conditions remains an open issue.

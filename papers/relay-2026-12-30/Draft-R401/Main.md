# What stays written when nobody tells you when to look?

**Daniel John Murray · Bounded Observer R401 · 30 December 2026 · Written theorem**

[Guide](README.md) · [Several readers](Copies.md) · [Answers without a blank](Answers.md) · [Calculation](inspection.py) · [Results](inspection.txt)

A machine with one clean bit can have an answer exactly on time. That does not tell us how often a stranger arriving later would find the answer waiting. Here we give the best possible chance in a finite closed model, counting the order present in the recorder before it learns the message.

Take a fair bit and require the source to keep its copy. Start the recorder in a recognizable blank. At an unannounced first look, an observer who wants the correct bit available half the time needs **at least $\log_2 3$ bits** of initial order. A recorder with three states achieves this and never gives a wrong answer. To reach 99% takes $\log_2 199$ bits. Let the device consume the original instead, and the corresponding costs fall to one bit and $\log_2 100$ bits. Even 100% reliability on an arbitrarily long finite list of scheduled visits can coexist with blanks on later visits.

## The experiment

* A source of dimension $m\ge2$ starts in one of $m$ orthogonal pure letters, uniformly selected. A recorder of dimension $D$ starts in a state $\rho$ independent of that choice. All its hidden registers, including any clock, count in $D$. The preparation cost in nats is $J=\log D-S(\rho)$. This counts information relative to the maximally mixed state. It is not a work or energy bill. The source and its alphabet are given.
* The two evolve under one finite time independent Hamiltonian $H$ from preparation to the first inspection. We allow arbitrary couplings, degeneracies and dimension. Take $\hbar=1$. The fixed recorder read has a blank subspace $B$ containing the support of $\rho$, and mutually orthogonal answers $Q_s$ orthogonal to $B$. Other outcomes count as misses. Projectors also denote their ranges. At the inspection we require $Q_s$ **and** the source in $R_s$, a subspace of dimension $\ell$ containing the initial letter $s$. The $R_s$ may overlap. With $\ell=1$ the original letter must still be there. With $\ell=m$ the source is disposable.
* Write $p_s(t)$ for the Born probability of this joint event and $p$ for the uniform letter average of its long time average. The visit is independent of the system, uniform on $[0,T]$ followed by $T\to\infty$. No uniform probability on the whole half line is used. No sequence of measurements, intervention, conditioning on success or estimate of elapsed time by the visitor is allowed.

## The sharp cost

Put $c=m/\ell$ and, for $0\le u<1$, define
$$
 g_c(u)=\log\left(1+\frac{cu}{1-u}\right).
$$
Let $G_c$ be its lower convex envelope. Then
$$
 \boxed{\qquad J\ \ge\ G_c(p).\qquad}
$$
This is the infimum cost for achieving **at least** a target $p$ when finite dimensions may vary. The same infimum applies if the target is required separately for every letter and if wrong answers are forbidden. In the attaining constructions every miss is a blank, and the source condition always holds. For intermediate $\ell$ the latter means the source stays in its allowed subspace, which need not identify the original.

For $1\le c\le2$, $G_c=g_c$. For $c>2$, draw the tangent from the origin to $g_c$ at the unique positive $`u_*`$ satisfying $`u_*g_c'(u_*)=g_c(u_*)`$. Use that straight segment up to $`u_*`$ and the original curve thereafter. Indeed,
$$
 g_c'(u)=\frac{c}{(1-u)(1+(c-1)u)}.
$$
The second derivative has the sign of $2-c+2(c-1)u$. Thus $u g_c'-g_c$ first falls then rises to infinity when $c>2$. This also proves the envelope prescription and its monotonicity. A nonuniform preparation can beat every uniform occupied subspace at the same entropy for some alphabets. The winning strategy then leaves part of the machine permanently idle.

## Proof from the two places occupied by a record

Write $A_s=|s\rangle\langle s|\otimes B$, $F_s=R_s\otimes Q_s$ and $\sigma_s=|s\rangle\langle s|\otimes\rho$. The average of the evolved $\sigma_s$ is
$$
 \mathcal P(\sigma_s)=\sum_E \Pi_E \sigma_s \Pi_E
$$
with one projector per **distinct** energy. Direct integration kills every nonzero frequency. Within a repeated energy diagonalize its compression of $\sigma_s$. This basis $i$ may depend on the letter. Put
$$
 v_i=\langle A_s\rangle_i,\quad w_i=\langle F_s\rangle_i,\quad
 a_i=\langle\sigma_s\rangle_i .
$$
Then $v_i+w_i\le1$ and the long time success for that letter is $\sum_i a_i w_i$. The sums of $v_i,w_i$ are $\dim B,\ell\dim Q_s$. A row with $a_i>0$ has $v_i>0$ and $w_i<1$.

Use a full eigenbasis $j$ of $\sigma_s$ **inside** $A_s$, with eigenvalues $r_j$ including zeros, and $h_{ij}=|\langle i|j\rangle|^2$. Thus $v_i=\sum_j h_{ij}$, $a_i=\sum_j h_{ij} r_j$. Write $z_i=1+c w_i/(1-w_i)$ on rows with $v_i>0$ and $z_i=1$ elsewhere. Two elementary facts suffice.

1. The total space available pays for the ratios. Indeed $v_i z_i\le v_i+c w_i$. Therefore
$$
 \frac1m\sum_{s,i}v_i z_i\le \dim B+\sum_s\dim Q_s\le D.
$$
2. The scalar inequality $x\log(x/y)\ge x-y$ for $x\ge0,y>0$ gives, on taking $x=D r_j$, $y=z_i$, multiplying by $h_{ij}$, summing and dividing by $mD$,
$$
 J-\frac1m\sum_{s,i}a_i\log z_i
 \ \ge\ 1-\frac1{mD}\sum_{s,i}v_i z_i\ \ge\ 0 .
$$
Zero weights are omitted, with $0\log0=0$. Apply Jensen's inequality to $G_c(w_i)$ with weights $a_i/m$. This proves the claim. In particular one cannot attain $p=1$ in a finite recorder.

For a state uniform on a rank $k$ support, take $B$ equal to that support in the proof, so $a_i=v_i/k$. The convex function $w/(1-w)$ has average at most $(D/k-1)/c$ in this distribution, which gives the stronger $J\ge g_c(p)$ even on the straight segment.

## Attainment by one free evolution

Split the recorder into $k$ blank dimensions and $m$ answers of $q$ dimensions each. Start uniformly on the blank. For each letter mix **only** $A_s\oplus F_s$, a block of size $k+\ell q$. Different letters' blocks are orthogonal even when their allowed source spaces overlap. Give the block the discrete Fourier basis of a concatenated basis of its two halves as eigenvectors, and distinct consecutive integer energies. Leave all remaining vectors fixed. Each occupied block averages to its uniform state over a period of $2\pi$. Hence
$$
 p_s=\frac{\ell q}{k+\ell q},\qquad
 J=\log\frac{k+mq}{k}=g_c(p_s).
$$
The construction works for arbitrary finite rational dimension ratios. Limits from above give the required infimum. On the straight segment take a direct sum of a near tangent machine and an always blank machine. Choose the probability of each sector proportional to its **whole recorder dimension**, with the idle sector initially uniform. The entropy deficit and success are then the same weighted averages of the sector values. Rational proportions approximate the segment from above. This proves sharpness, including zero success by an idle device.

## What near equality would force

The proof gives more than the optimum. Its unused part is exactly a sum of nonnegative quantities. In the next identity the average $\mathbb E$ uses weights $a_i/m$. Set $d(x,y)=x\log(x/y)-x+y$ and $L=D-\dim B-\sum_s\dim Q_s$. Then

```math
\begin{aligned}
 J-G_c(p)={}&\frac{\sum_{sij}h_{ij}d(D r_j,z_i)}{mD}
 +\frac{L}{D}
 +\frac{\sum_{si}(v_i+c w_i-v_i z_i)}{mD}\\
 &+\mathbb E[g_c(w)-G_c(w)]+\mathbb E G_c(w)-G_c(p).
\end{aligned}
```

Suppose $p>0$ is strictly inside the curved part. Equality forces $w_i=p$ on all occupied rows. Every blank eigenvector must have $D r_j=1+cp/(1-p)$ by the first term, hence preparation is uniform on the entire blank. Every row touching either the blank or the accepted answer lies wholly in their sum by the third term. In particular these sums are invariant under $H$, and all answers have the same rank. The last assertion follows by summing $v_i=1-p,w_i=p$ on the active rows for each letter. These conditions leave freedom in frequencies and phases. Even an exact optimum does not select one Hamiltonian.

For a quantitative test with $p$ strictly inside the curved region, let $\delta=J-G_c(p)$ and choose $\eta>0$. Wherever $|u-p|\ge\eta$, the tangent gap $G_c(u)-G_c(p)-G_c'(p)(u-p)$ has a strictly positive lower bound $b_\eta$ if this set is nonempty. At most $\delta/b_\eta$ of the occupied probability can lie there. This controls the energy rows of a specified physical model. A return trace alone need not identify those rows.

## What a finite experiment could test

For a known minimum distinct energy separation $\Delta>0$, the mean over any interval of length $T$ differs from the infinite time answer for letter $s$ by at most

```math
 \frac{2}{\Delta T}\sqrt{\ell\dim Q_s\ \mathrm{Tr}\,\rho^2}.
```

Each oscillatory block has an averaging multiplier of magnitude at most $2/(\Delta T)$. Orthogonality of the blocks in matrix inner product followed by Cauchy–Schwarz gives the formula. With a single energy the error is zero. Uniform sampling over a common period of all gaps is exact. A triggered read can violate the time averaged bound. A clock which is itself inside the machine and inspected at the same independent time is already counted. An external decision to look only upon a signal changes the experiment.

A direct test would fix the preparations and ranks, bound source leakage, compare uniform and triggered visits on separately prepared copies, count blanks in the denominator and randomize the letter. At $k=q=\ell=1,m=2$, the periodic design has $p_s(t)=\sin^2(t/2)$, reaches certainty at $\pi$ and averages one half. The rival claim that a perfect scheduled record is always available fails in this example. An excess above the sharp bound after timing, preparation and sampling errors would challenge the joint assumptions. Ordinary finite quantum theory also predicts the bound.

## Context and limits

Time averaging and energy blocks are established tools in [finite time equilibration](https://arxiv.org/abs/1110.5759) and [average mixing in quantum walks](https://arxiv.org/abs/1103.2578). [Guryanova, Friis and Huber](https://arxiv.org/abs/1805.11899) examine resource costs of ideal measurements under different operational requirements. Here a final projective inspection and a perfectly supported initial blank are granted. Our calculation concerns the order needed inside a recorder **before** an independent inspection. We make no priority claim.

[The earlier communication result](../Draft-R400/Main.md) fixed a sign channel, a silent baseline and a chosen read time. This question allows a different family of interactions and charges a recognizable blank. Neither theorem subsumes the other. We have assumed finite quantum motion, a source, a factorization, a time parameter and a preparation. No emergence of these inputs, conscious experience or empirical confirmation of the whole programme follows.

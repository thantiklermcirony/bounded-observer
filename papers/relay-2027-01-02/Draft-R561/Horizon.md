# How long must a full alphabet survive?

**R561 · Finite decision theorem · Written proof and Lean stopping argument**  
[Record criterion](Records.md) · [Finite induction](Horizon.lean) · [Compiler output](Horizon-log.txt) · [Five-door tests](horizon.py) · [Results](horizon.txt)

Imagine a device with eight perfectly distinguishable letters. Every test through seven steps can pass, yet the eighth step can destroy a distinction. Under precisely the same assumptions, **if all eight letters are perfectly distinguishable after eight steps, a full alphabet can last forever**. There is even a basis in which each step just permutes the letter projectors.

## 1. Statement and costs

Fix a completely positive trace-preserving map $\Phi$ on a single $q$ dimensional system, $q\ge2$. Each step is the same map, without temporal correlations, extra storage, feedback, or intermediate recovery. Composition is in series. The input and output have an identified common frame. The readout may use the elapsed step count. The following conditions are equivalent.

1. The [three-copy defect](Records.md) $\Delta(\Phi^q)$ vanishes.
2. One can perfectly recover $q$ different messages after $q$ steps, with one preparation per message and no outside assistance.
3. There is an orthonormal basis whose rank-one projectors are permuted by $\Phi$.
4. All powers of the channel admit a full zero-error alphabet.

Checking one power is a mathematical criterion. A finite set of noisy samples cannot certify exact zero. A triple measurement on that power uses three separate trajectories of $q$ steps each. The marginal correction for a nonunital map can also be measured on the same type of output. If the frame changes with position or an environment remembers earlier uses, the theorem need not apply.

## 2. Why the decision is finite

The [one-use result](Records.md) gives 1 iff 2. If 2 holds, the same code is recoverable after any prefix by including the remaining channel in the measurement. In particular $\Phi$ is unital. Use the basis supplied by 2 as input and write $P_a$ for its rank-one projectors. Each prefix maps them to an orthogonal family of rank-one projectors by the same support argument.

Define $`\mathcal L_n=\{Z:\|\Phi^n(Z)\|_F=\|Z\|_F\}`$ and $\mathcal L_0=M_q$. For a unital trace-preserving map, these are exactly the multiplicative domains of its powers. To see this, take a dilation $\Psi(Z)=V^\dagger(Z\otimes I)V$ with $V$ isometric for $\Psi=\Phi^n$. The positive Schwarz difference $\Psi(Z^\dagger Z)-\Psi(Z)^\dagger\Psi(Z)$ is the square of $(I-VV^\dagger)(Z\otimes I)V$ in the sense of adjoint times itself. Its trace is precisely the loss of squared Frobenius norm. Equality also holds for $Z^\dagger$ by the same norm. Thus $Z\otimes I$ commutes with $VV^\dagger$, a unital star-algebra condition, and $\Psi$ respects products with $Z$ on both sides. In particular each step is contractive.

The spaces decrease, with the same recursion every time,

$$
 \mathcal L_{n+1}=\mathcal L_1\cap\Phi^{-1}(\mathcal L_n).
$$

An equality at any step persists. Through step $q$ all these algebras contain every $P_a$. In their common input basis each such algebra is the full matrix algebra on each block of a partition, with zeros between blocks. Indeed a single nonzero entry in position $ab$ isolates a matrix unit by left and right multiplication by $P_a,P_b$. Adjoint and multiplication close the resulting relation under reversal and concatenation. At a strict decrease the partition must split. It starts with one block and has at most $q$ blocks, so **at least one of the first $q$ inclusions is equality**. [Horizon.lean](Horizon.lean) proves this counting and recursion step for arbitrary spaces given the block count hypotheses.

On the stable algebra $\Phi$ is a multiplicative norm-preserving injection into itself, hence an automorphism in finite dimension. It permutes equal-size full matrix blocks and acts between them by unitary conjugation. For clarity, a system of matrix units maps to a system of matrix units. A unit vector in the first minimal range transported by the first column of units gives the implementing orthonormal basis. Around each block cycle diagonalize the product of implementing unitaries once, and transport that eigenbasis around the cycle. The resulting rank-one projectors are permuted on every step. This proves 3. The original alphabet also stays distinguishable, although its readout basis can move. Now 3 implies 4 and 4 implies 2.

The multiplicative domain and its stabilization are established tools. See [Rahaman, Theorem 2.5](https://arxiv.org/abs/1701.06205) and [Jaques and Rahaman, Section 3](https://arxiv.org/pdf/1710.00427#page=16), including the general $2q-2$ index bound and examples using moving projections. The shorter argument above concerns the specific event that a **full rank-one alphabet** is still present. It does not bound the full stabilization index by $q$. No priority claim is made.

## 3. The last possible failure with five equal doors

Let $P=|0\rangle\langle0|$, $V=I-P$ and $\mathcal D(Z)=PZP+VZV$. Set

$$
 W|j\rangle=|j+1\rangle\quad(0\le j\le q-3),\qquad
 W|q-2\rangle=(|0\rangle+|q-1\rangle)/\sqrt2,\qquad
 W|q-1\rangle=(|0\rangle-|q-1\rangle)/\sqrt2.
$$

Take $`\Phi=\mathrm{Ad}_{W^\dagger}\circ\mathcal D`$. The five unitaries $W^\dagger(V+e^{2\pi i j/5}P)$ realize it with equal weights by root cancellation. In the rotating output frame $`\mathrm{Ad}_{W^n}\circ\Phi^n`$ is successive dephasing at the rays $W^j|0\rangle$ in order from $j=0$ to $n-1$. Up to $q-1$ steps these are different coordinate axes and the entire computational alphabet survives. After $q-1$ steps the channel in that frame is complete dephasing. The next ray is the balanced superposition of the first and last axes. Its dephasing maps both endpoint letters to the same equal mixture. No other alphabet can repair this since the preceding complete dephasing already requires one coordinate per letter for perfect transmission.

In this frame the final channel has $q-2$ intact letters and a classical two-letter block with all four entries $1/2$. Hence $q^3p_3=q-2+4(1/2)^3=q-3/2$ and $\Delta(\Phi^q)=3/2$ in **every** dimension here. The [matrix test](horizon.txt) reconstructs the composed channel and verifies the moments from $q=2$ through $12$.

## 4. Two limits essential for the physical model

**Return and repetition are different.** With independent uniformly sampled doors in each direction, the return channel is $\Phi^\dagger\Phi$, not $\Phi^2$. Whenever $\Delta(\Phi)=0$, the matched input and output projectors are mapped into one another. The adjoint sends each output projector back to its input projector by positivity, trace one and unit overlap. The return channel therefore fixes the whole input alphabet forever. Conversely a perfect full alphabet on a return must survive the outward leg. The example above loses information on forward repetition but retains the same letters on every return. Coherent histories of ports in the [walk](Walk.md) implement a different experiment again.

**Near-perfect survival has no such infinite guarantee.** A qubit depolarizing channel with Bloch gain $1-p$ has optimal binary error $[1-(1-p)^n]/2$ after $n$ steps. For $p=10^{-4}$ this is below $0.0001$ after two steps and above $0.316$ after ten thousand. An arbitrarily small positive defect at the decision time is compatible with eventual total loss. Any finite-precision physical conclusion must specify a horizon and an error budget.

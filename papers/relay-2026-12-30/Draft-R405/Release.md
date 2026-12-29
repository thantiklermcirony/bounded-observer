# When two completely mixed outputs must form a singlet

**Daniel John Murray · Bounded Observer R405 · 30 December 2026 · Conditional prediction and inverse result**

[Short paper](Return.pdf) · [Where the interaction comes from](Root.md) · [Several ports](Ports.md) · [Direct simulations](release.py) · [Log](release.txt) · [Full record comparison](exchange.py) · [Log](exchange.txt)

An isolated pulse can make every qubit look completely random. A second, independent qubit can do the same. Yet the two outgoing qubits can be a **pure singlet for every incoming pair**. The information originally on the inputs then has to go somewhere. Here it moves into a finite memory and comes back on subsequent calls.

This is a conditional result inside quantum mechanics. The singlet is a resource of the prepared device. The account below derives an operational consequence of the equality case of [Root](Root.md), gives a simpler reference-free comparison, and characterizes the smallest reversible device which could produce that response. There is no claim of discovering the SWAP witness, spin chirality, quantum shift registers or entanglement as a resource.

## 1. A measurement with no reference qubits

Use one launch of a device twice, with the same pulse duration and **no reset between inputs**. Supply independent maximally mixed $d$-level systems. Store the first output in isolation. Compare the two outputs with the projection $P_-=(I-W)/2$, where $W$ exchanges them. Call the minus probability $p_-(t)$. For qubits this is the singlet probability. No coherent superposition of pulse and idle, frequency-resolved preparation or quantum reference is needed for this reading.

On a product state $\rho\otimes\sigma$, the exchange expectation is $\mathrm{tr}(\rho\sigma)\ge0$, by inserting $\sqrt\rho$. Thus **$p_->1/2$ certifies entanglement of the outputs** for any dimension. This also excludes a separable state of first output and all continuing degrees after the first use under the stated isolation and fresh-input assumptions. Indeed a second local channel on those continuing degrees cannot entangle the two sides of a separable mixture. This inference fails if the stored output leaks back, if the inputs share prior entanglement, or if an uncalibrated joint operation acts before the trusted projection. Count loss as no minus event and include every launch. Local filtering with that convention cannot defeat the separable bound. The exact model rates below assume no loss.

Use the canonical interaction from [Ports](Ports.md), or a single stationary saturated launch. Let $M$ be the common wave matrix, $m=d^2-1$, and define at the chosen port
$$
 a(t)=\langle v,\cos^2(t\sqrt M)v\rangle,\qquad
 B(t)=5/4-a(t/2)-a(t)+a(3t/2)-a(2t)/4 .
$$
Here $B(t)$ is a scalar in this note only. The physical prediction is
$$
 \boxed{p_-(t)=\frac{d-1}{2d}+\frac{d(d^2-2)}{(d^2-1)^2}B(t).} \tag{1}
$$
The four calibration points use the ordinary reference-assisted one-pulse experiment. The two-output comparison itself needs no references. There is no free matrix, fitted speed, assumed edge or dimension of hidden space left in (1) once these four rates and $d$ are given. A violation beyond errors rejects this identified family for that preparation. Agreement alone does not imply it.

## 2. Direct calculation

First take a single mode $\theta=t\sqrt\lambda$, $c=\cos\theta$, $s=\sin\theta$. In the root and vector labels the pulse has visible blocks
$$
 U_{00}=cI,\qquad U_{0i}=U_{i0}=-is F_i/\sqrt m,\qquad
 U_{ji}=\delta_{ji}I+(c-1)F_jF_i/m .
$$
The two-pulse map from the two inputs to the two outputs, with final label $j$, has Kraus operator $K_j=\sum_i U_{i0}\otimes U_{ji}$ including $i=0$. Orthonormal completeness gives $\sum_{i>0} F_i\otimes F_i=dW-I$. It follows that

```math
 \begin{aligned}
 K_0 &= c^2 I-(s^2/m)(dW-I),\\
 K_j &= \frac{-is}{\sqrt m}
 \left[F_j\otimes I+(I\otimes F_j)\left(cI+\frac{c-1}{m}(dW-I)\right)\right]\quad(j>0).
 \end{aligned}
```

The first preserves exchange parity. Between opposite parities $\varepsilon$ and $-\varepsilon$ the first term inside square brackets is the negative of the unweighted second because $W(F_j\otimes I)W=I\otimes F_j$. Thus
$$
 P_{-\varepsilon} K_jP_\varepsilon
 =\frac{-is}{\sqrt m}(c-1)b_\varepsilon P_{-\varepsilon}(I\otimes F_j)P_\varepsilon,
 \quad b_+=\frac{d+2}{d+1},\qquad b_-=\frac{d-2}{d-1}.
$$
For the maximally mixed input the change in minus probability equals the flow from plus to minus less the reverse flow. Either unweighted sum of squared Hilbert–Schmidt norms of the last projected operators is $d^2m/4$. To see this, add identity to the basis, which contributes zero between opposite parities. Summing conjugations on the second system replaces $P_\varepsilon$ by $`d\mathrm{tr}_2(P_\varepsilon)\otimes I=d(d+\varepsilon)I/2`$. Trace against the opposite projector. The full change is therefore
$$
 \tfrac14 s^2(1-c)^2(b_+^2-b_-^2)
 =\frac{d(d^2-2)}{m^2}(1-c^2)(1-c)^2 .
$$
In the common-port realization, diagonalize $M$ and trace the unmeasured port at the end. The free spectator commutes and cancels. The result is a convex sum over modes with weights from the initial port. For every mode
$$
 (1-\cos^2\theta)(1-\cos\theta)^2
 =5/4-\cos^2(\theta/2)-\cos^2\theta+\cos^2(3\theta/2)-\cos^2(2\theta)/4 .
$$
The weights are the same ones measured by $a$. This proves (1).

If both input qubits or qudits have instead been prepared with independent references, swapping the two **complete pairs** gives a second minus probability
$$
 p_{\rm pairs}=\frac{m^2-m+2}{2m^2} B(t).
$$
For one mode use the Bell amplitudes of [Clocks](Clocks.md). Antisymmetrizing the $0i,i0$ histories gives $(m-1)^2 s^2(1-c)^2/(2m^2)$. For $ij$ with both indices nonzero the difference uses the coefficients of $[F_l,F_i]$ in the $F_j$ basis. The squared sum over $i,j,l$ equals $2d^2 m$ by $\sum_l F_l X F_l=d\mathrm{tr}(X)I-X$ and $\sum F_l^2=mI$. Multiplication by $s^2(1-c)^2/(4m^3)$ and addition give the claim. When $d=2$, $p_-=1/4+p_{\rm pairs}$. Discarding the references can make the comparison easier.

## 3. The exceptional case and a rival

For $-1\le c\le1$ we have
$$
 27/16-(1-c^2)(1-c)^2=(2c+1)^2(4c^2-12c+11)/16 .
$$
The last quadratic is $(2c-3)^2+2$. Hence the maximum occurs just at $c=-1/2$. For qubits this gives $p_-=1$. In a multimode qubit launch every populated frequency must have that same cosine to attain one. Since the input is full rank, this single exact result forces each Kraus operator to have range in the singlet line. The entire two-input channel is replacement by the pure singlet, even on inputs entangled with an external system. For $d>2$ a universal pure replacement is impossible in this family. Indeed $K_0$ has eigenvalue $c^2+s^2/(d-1)>0$ on the whole antisymmetric subspace of dimension $d(d-1)/2>1$. Its positive contribution for a full-rank input already has rank larger than one.

A qubit rival matches the complete channel on every uninterrupted experiment. Sample one of $\pm X,\pm Y,\pm Z$ uniformly once per launch and use it as a fixed Hamiltonian with the same scale. The sign average cancels cross terms. Both this model and the canonical root have channel
$$
 \rho\ \longmapsto\ c^2\rho+(s^2/3)\sum_i\sigma_i\rho\sigma_i .
$$
At $c=-1/2$ both erase the visible dependence on the input. The rival with two fresh maximally mixed inputs produces $I/4$ and $p_-=1/4$. With both references present it produces identical pure pairs conditional on the axis and sign, so $p_{\rm pairs}=0$. The canonical predictions are respectively one and $3/4$. A spectator storing a distribution of frequencies also reproduces a multimode qubit curve at a fixed launch.

## 4. Where the information goes

Use qubit $F_i=\sigma_i$ and $\theta=2\pi/3$. Let $|\psi\rangle=(|01\rangle-|10\rangle)/\sqrt2$ and define a hidden change of coordinates $W_0$ from two slots to the four old labels by rows
$$
 \langle0|W_0=\langle\psi|,\qquad
 \langle j|W_0=i\langle\psi|(I\otimes\sigma_j).
$$
They are orthonormal. In these coordinates the initial hidden root is a singlet, and the pulse is exactly
$$
 (I\otimes W_0^\dagger)U(I\otimes W_0)=C,\qquad
 C|a,b,c\rangle=|b,c,a\rangle .
$$
For a direct proof, the two-use Kraus operators above reduce to $K_0=P_-$ and $K_j=i P_-(I\otimes\sigma_j)$. This uses $\sigma_j\otimes I+I\otimes\sigma_j$ annihilating the singlet, with the rotations on the triplet kept. Thus the final hidden vector on inputs $a,b$ is $W_0|a,b\rangle$. After the first use on $a$, the state is $\sum_{s,t}\epsilon_{st}|s\rangle W_0|t,a\rangle/\sqrt2$ by inserting the rows, where $\epsilon_{01}=1$, $\epsilon_{10}=-1$ and the diagonal vanishes. Comparing the first-output coefficients before and after the second use shows $U(|b\rangle W_0|t,a\rangle)=|t\rangle W_0|a,b\rangle$ for each $t$. This proves the shift on a basis.

The dimensionless Hamiltonian in these coordinates is $i(C-C^\dagger)/\sqrt3$, since its original spectrum is $0,\pm1$ and $U-U^\dagger=-i\sqrt3 H$ at this duration. In particular the shift can be implemented by two swaps. With fresh inputs $a,b,c,d$, the first two outputs form the stored singlet, the third carries $a$ and the fourth $b$. No information has been destroyed. A successful realization engineered with swaps tests the algebra and the apparatus. It cannot by itself establish why nature would choose this interaction.

## 5. Converse for the smallest reversible memory

This part drops the canonical Hamiltonian. Let a fixed unitary on one qubit and a finite memory of dimension $D$ act twice. No environment enters between calls and the memory starts independently in a state of rank $r$. Suppose the two outputs for $I/4$ form a pure singlet.

**Capacity.** The input rank $4r$ is unchanged under both unitaries. The output factors into the pure singlet and the final memory, so $D\ge4r$. For $D=4$ there is one starting memory vector $x$.

**Form at minimum dimension.** For any basis inputs $a,b$ the joint output is the same singlet times mutually orthonormal memory vectors $w_{ab}$. Expand the first use as
$$
 U|a,x\rangle=2^{-1/2}\sum_s|s,e_{sa}\rangle .
$$
The $e_{sa}$ are orthonormal. Indeed the first marginal is maximally mixed for every pure input by the constant two-input channel, and polarization on $a$ gives the off-diagonal relations. Comparing first-output coefficients yields
$$
 U|b,e_{sa}\rangle=|r_s,w_{ab}\rangle,\qquad
 r_s=\sum_t\epsilon_{st}|t\rangle .
$$
Identify $w_{ab}$ with two slots $|a,b\rangle$. Expand $x=\sum_{s,a}x_{sa}e_{sa}$ in that orthonormal basis of $e$ vectors. The last equation with input $b$ and memory $x$ now gives
$$
 e_{tb}=\sqrt2\sum_{s,a}\langle t|r_s\rangle x_{sa}|a,b\rangle
       =|u_t,b\rangle .
$$
The $u_t$ are orthonormal. Let $R$ be the unitary sending $u_s$ to $r_s$. The complete one-step action and initial memory are therefore
$$
 U|b,u,v\rangle=|Ru,v,b\rangle,\qquad x=(R^\dagger\otimes R^\dagger)|\psi\rangle .
$$
The third and fourth outputs must contain the first two inputs up to the same fixed rotation. The singlet observation alone cannot fix that rotation. With more than four memory dimensions even the delay need not be two. A three-slot shift initialized with a singlet in its first two slots and a fixed third state passes the same test but returns the first input on use four. A noisy singlet fraction below one does not certify this exact structural conclusion.

## 6. What survives imperfect results

For any reversible device under the assumptions of section 5, the singlet projection tensored with identity on the final memory has rank $D$. The largest eigenvalue of the input with fresh maximally mixed qubits is $`\|\rho_{\rm mem}\|_{\rm op}/4`$, unchanged by unitarity. Consequently

```math
 p_-\le\min(1,D\|\rho_{\rm mem}\|_{\rm op}/4)\le\min(1,D/4).
```

More sharply one can sum the largest $D$ eigenvalues of $\rho_{\rm mem}\otimes I/4$ by diagonalizing the state and bounding the diagonal weights of any rank-$`D`$ projection. A rate above $3/4$ rules out $D\le3$ for this closed reversible device. With $D=4$ the initial largest population is at least $p_-$. The memory here includes **all** unseen degrees used by the two calls, including an environment if one is present. The effective retained classical register of an open, dissipative implementation is a different quantity.

**Illustrative decision rule.** Preselect one duration and conduct 128 independent identical launches, with two calls on each. Count a minus outcome only on successful detection. Assume external calibration bounds the total absolute probability error by 0.02, including source, readout, timing and any modeled deviations. For the separable null the observed probability is at most 0.52. For the $D\le3$ reversible null it is at most 0.77. Use the stronger threshold of 111 successes. The upper tail $\sum_{j=111}^{128}\binom{128}j p^j(1-p)^{128-j}$ is increasing in $p$ by coupling the Bernoulli trials. It is at most 0.004194 under the latter null and below $10^{-15}$ under the former. At a true observed probability 0.93 the chance of passing exceeds 0.996. These are conditional error rates. No calibration or launch data have been collected. The threshold cannot demonstrate a perfect singlet or exact return.

For an independent test of (1), estimate the four calibration rates in separate launch groups, then predict the two-output rate without changing duration or fitting a hidden spectrum to the result. If the individual calibration absolute errors are $e_1,\ldots,e_4$, add at most $d(d^2-2)(e_1+e_2+e_3+e_4/4)/m^2$ to the prediction error. Include the comparison error separately. Use simultaneous statistical coverage. The separate [full-record design](exchange.txt) with 81 of 128 for the pair comparison is a different experiment.

## 7. Prior work and boundaries

The exchange witness for entanglement is established. See [Pregnell, section on swap measurements](https://arxiv.org/pdf/quant-ph/0507076#page=2). Inferring quantum memory via entanglement in multi-time processes has an established literature, including [Giarmatzi and Costa](https://arxiv.org/abs/1811.03722). Chiral three-body dynamics has experimental precedents in superconducting circuits, including [Liu and colleagues](https://arxiv.org/abs/2002.01951). Their experiment is not evidence for the preparation, null tests or inferred interaction in this note.

The results to examine here are the four-rate relation, the product-to-shift calculation within the constrained family, the dimension restriction and the converse at minimum memory. No priority claim is made. Reproducing standard quantum mechanics in a circuit designed to implement it does not distinguish a fundamental theory. The harder empirical test is to infer parameters from different measurements on an independently selected device and then test its withheld intervention.

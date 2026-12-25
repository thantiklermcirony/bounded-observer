# How much must travel for the phase to be real?

**Daniel John Murray · Bounded Observer · R187 · Causal implementation**

[Guide](README.md) · [Original model](Prior.md) · [Checks](network.py) · [Transcript](network.txt)

Consider the actual **two middle windows** of the R186 density experiment. They commute, and all their nonlinear corrections can be kept. Can one assign their joint operation to freely addressable systems in separated regions? If so, how much information must cross a cut?

We assume an explicit extension to labelled systems for this test. R186 itself has one symmetric mode. Cutting its occupation number in two does not by itself provide separate interventions. The obstruction here says which additional interpretation is inconsistent.

## 1. A direct causal challenge

Let $Z_i$ have signs $\pm1$ and $m=\sum_i Z_i$. Define $b(t)=[4t(1-t)]^3$ on $[0,1]$, $\eta=1/256$, $\lambda=768768$. Use the diagonal unitary $e^{iF_N(m)}$ with

```math
 F_N(m)=N\lambda\int_0^1(2-\sqrt{1+\eta b m/N}-\sqrt{1-\eta b m/N})\,dt .
```

The phase is even. For $|m|\le N$,
$$
 \frac2N\le F_N''(m)\le\frac{2.012}N,\qquad F_N^{(4)}(m)>0 .
$$
The lower bound uses convexity of $z^{-3/2}$ around the two opposite perturbations. The upper uses $(1-\eta)^{-3/2}<1.006$. The coefficient uses $\lambda\eta^2\int b^2=4$. The fourth derivative follows by differentiating twice more. All external scalar phases drop out.

With $N=64$ put one receiver in an equal superposition. Give a remote sender 25 bits all set to the same sign by choice. Keep the other 38 fixed, half plus and half minus. The receiver's two possible output phases are opposite. Its trace distance between the two available states is
$$
 |\sin(F_{64}(26)-F_{64}(24))|>0.99995 .
$$
The [rational replay](network.py) encloses the argument using sixteen terms of the binomial expansion with a geometric remainder. This test needs no incoming entanglement. All input alternatives can have equal energy when the density dependent couplings are off.

Define causal access by a directed network of permitted influences. If no future path reaches the receiver from any of the choices before the read, its two output marginals must agree. This follows by pulling back the read effect through the local channels. Its support lies in the past network of the read. Preshared correlations cannot change the conclusion for unconditional, independently chosen local interventions. By the triangle inequality a causal implementation without such a path has worst-case trace distance error **greater than 0.499975**. If the maximum possible remote change before the read is instead $\delta$, subtract $\delta/2$ from this lower bound.

This is a consequence of the full input-output claim. It does not follow from observing the output on one preparation. A joint condition on a later geometry measurement or herald may yield different conditional states before the success record can be collected. Such a condition cannot send this bit early. A relabelling of only the homogeneous mode need not support the choices at all.

## 2. Exact memory of a clean returning message

Divide the $N$ labels across a cut with $a$ on one side and $b=N-a$ on the other, $1\le a\le b$. For a computational word with $k$ plus signs on the first side and $l$ on the second, write
$$
 H(k,l)=F_N(2(k+l)-N).
$$
No two different $k$ have rows identical up to a scalar phase. The change from $l=0$ to $l=1$ has strictly increasing real increment as a function of $k$. Between counts $`k<k'`$ its increase is the mixed difference of $F_N$, an integral of the second derivative over sides $2(k'-k)$ and 2. It lies between $8(k'-k)/N$ and $8.048(k'-k)/N\le4.024<2\pi$. Thus it remains distinct modulo a turn.

**Theorem.** Suppose the first side is initially uncorrelated with the second, including work registers. It sends one quantum message $P$, receives one return message, and restores all work to fixed local blank states. The channel must equal this diagonal unitary coherently on all inputs. The forward message needs dimension at least $a+1$. The same bound holds on return.

Choose one word per $k$. Purify local computations, requiring restoration of the purifying work as well. Write $|u_k\rangle_{LP}$ for the first side after encoding, where $L$ is everything it keeps. Write $|v_k\rangle_{LP'}$ for the inverse decoding of its required clean output on the same word. Local waiting operations on $L$ can be absorbed into the decoder. For any fixed input $l$ of the other side, the processing after transmission is an isometry on the complement of $L$. Before decoding, the output is $e^{iH(k,l)}|v_k\rangle$ times a second-side state depending only on $l$. Therefore

```math
 \mathrm{tr}_P |u_k\rangle\langle u_{k'}|
 =e^{i(H(k,l)-H(k',l))}
   \mathrm{tr}_{P'} |v_k\rangle\langle v_{k'}| .
```

Choose $l=0,1$. For $k\ne k'$ the phase ratios differ. Both partial traces must vanish. In a basis of $L$, every conditional packet vector for $k$ is then orthogonal to every such vector for $k'$. There are at least $a+1$ nonzero mutually orthogonal packet subspaces in each direction. Local entanglement between packet and retained work offers no loophole. Free initial entanglement across the cut and protocols with more rounds are outside this exact statement.

The argument is related to the orthogonality condition in [Nielsen and Chuang on programmable quantum gate arrays](https://arxiv.org/abs/quant-ph/9703032). Here the sender may retain work entangled with its message and must recover the input coherently.

**Sufficiency.** Reversibly accumulate the count $k$ on a blank register modulo $a+1$, transmit it, apply phase $H(k,l)$ using the locally available $l$, send the unchanged register back and subtract $k$. The count is uncomputed even when the input words are superposed. At $N=64$ with equal halves, 33 orthogonal possibilities in each direction are necessary and sufficient in this architecture. Local labels need never be disclosed beyond their count.

On a tree, choose a vertex with every branch size at most $N/2$. It exists by moving into the unique larger component until none remains. Accumulate counts from the leaves to this vertex. Apply the target phase there and reverse all steps. Every edge then uses exactly the dimension above in each direction. Each branch is initially blank apart from its inputs. The same construction realizes **any** phase function of the sum, including [the three-register table](Three.md). A tree can be chosen from available paths. There is no assumption of straight lines or spatial dimension in this construction.

If local permutation and phase operations cost one local tick and each link one transmission tick with independent ports, a root of height $R$ needs order $R+1$ ticks. With a fixed upper bound on the number of ports per vertex this estimate still holds on bounded-degree trees. Exact propagation between the two furthest leaves requires at least their causal separation because even one input can change a remote phase. A concrete bounded positive Hamiltonian for any finite local gate over a step $\tau$ is its spectral logarithm with energies in $[0,2\pi\hbar/\tau)$, choosing eigenvalues to give the requested phases. Link transfers can be local swaps. This counts gate strength per step. Preparing blanks, scheduling ticks, transporting hardware and including the resulting stress in a gravitational constraint remain separate costs. An exact circuit is a countermodel to uniqueness of the observed phase, not an autonomous theory of the clock.

## 3. Does finite precision remove the memory cost?

Keep a balanced cut, $a=b=N/2$, $N$ even. The receiver prepares a uniform superposition of one word for each $l=0,\ldots,b$. The sender uses counts
$$
 k=0,8,16,\ldots,8\lfloor N/32\rfloor .
$$
There are $M=1+\lfloor N/32\rfloor$ messages. The resulting receiver states have amplitudes $e^{iH(k,l)}/\sqrt{b+1}$. We show that their uniform-prior decoding success is greater than 0.866.

For $k'>k$ put $d=k'-k$, $D_l=H(k',l)-H(k,l)$ and $z_l=e^{iD_l}$. The increments $\Delta_l=D_{l+1}-D_l$ lie between $8d/N$ and $8.048d/N<\pi$. They form a convex sequence because they are integrals of $F_N''$ over translated rectangles and $F_N^{(4)}>0$. Define $c_l=(1-e^{i\Delta_l})^{-1}=1/2+(i/2)\cot(\Delta_l/2)$. Summation by parts gives
$$
 \sum_{l=0}^b z_l=c_0z_0+(1-c_{b-1})z_b+
       \sum_{l=1}^{b-1}(c_l-c_{l-1})z_l .
$$
The imaginary parts are positive, increasing and then decreasing, allowing an empty segment. Their total variation is at most twice their maximum. By $\sin t\ge2t/\pi$ on $[0,\pi/2]$ the two boundary terms together have magnitude at most $\pi/\min\Delta_l$, and the variation has that same bound. Dividing by $b+1$ gives overlap at most $\pi/(2d)$.

For the Gram matrix $G$, summing squared overlaps and using $\sum_{j\ge1}j^{-2}\le2$ gives $`\mathrm{tr}\,G^2\le M(1+\pi^2/64)`$. Write the matrix of state columns as $V\sqrt G$ by polar decomposition. Using the columns of $V$ as measurement vectors, with a complementary effect off their span of support, gives success

```math
 \frac1M\sum_j ((\sqrt G)_{jj})^2
 \ge\frac{(\mathrm{tr}\,\sqrt G)^2}{M^2}
 \ge\frac M{\mathrm{tr}\, G^2}
 \ge\frac1{1+\pi^2/64}>0.866 .
```

For the middle inequality apply Hölder to the eigenvalues in $\sum\lambda_i=\sum(\sqrt{\lambda_i})^{2/3}(\lambda_i^2)^{1/3}$. Measurement vectors need not be orthogonal if $G$ is singular. Their outer products sum to the range projection.

A uniform state error $\epsilon$ in trace distance therefore still transmits $M$ choices with success at least $0.866-\epsilon$. With only one forward packet of dimension $d_P$ and no prior shared resource, uniform decoding success cannot exceed $d_P/M$. Pull the measurement back to the packet and use $\rho_j\le I$. With arbitrary prior entanglement and one forward packet the bound becomes $d_P^2/M$. Indeed all pre-reception side marginals are the same $\sigma$, and each received state satisfies $\rho_{PR}\le d_P I_P\otimes\sigma$. To see this, split a test vector into its $d_P$ packet components and use Cauchy–Schwarz on their images under $\sqrt\rho$. Each diagonal block is bounded by $\sigma$. Summing the measurement probabilities proves the bound.

It follows that a fixed error smaller than 0.866 still needs order $\log N$ forward qubits in this task, even when the coefficient can be reduced by shared entanglement. This argument uses resolvable coherent superpositions of counts on the receiving side. It supplies no lower bound of that magnitude for one binary statistic on a single fixed input.

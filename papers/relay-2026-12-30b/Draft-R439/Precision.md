# The cost of hearing smaller differences

**Daniel John Murray · Bounded Observer R439 · Written theorem for review**

[Two paths](Exact.md) · [Laboratory capacity](Main.md) · [Calculations](precision.py) · [Output](precision.txt)

Keep the two paths, the qubit port and the definite starting clock position of [the Pauli path experiment](Exact.md). Use independent fair $I,Z$ events. Keep the entire family of ordered pairs of Pauli settings, arbitrary path and port input and arbitrary final measurement at any chosen tick. Improve only the required precision.

## Statement

For each horizon require actual distance at most $\epsilon_n>0$ at every setting, with $-\log_2\epsilon_n/n\to\alpha\ge0$. Let $s\ge0$ bound the upper rate of initial private entropy. The least upper rate of log private dimension is
$$
 T=\min(1,2\alpha),\qquad
 \boxed{\displaystyle a_{\rm path}=\max(T/2,T-s).}
$$
Use $T=1$ also for exact agreement at every horizon. Pure launches attain rate $T$. Completely mixed launches attain $T/2$ when that entropy is allowed. Clock dimensions are counted. The theorem assumes no free erasure or outside memory within a run. The observer can select a different setting on each new preparation.

Thus a pure device already needs one private qubit per tick in the limit once the probability tolerance is of order $2^{-n/2}$ or smaller. For example, at $2^{-n/4}$ the pure rate is one half, and a fully mixed start needs one quarter. These are costs of simulation under a specification. Reading ensemble probabilities that precisely has its own experimental cost.

## Lower bound from the Gram matrix

Use the $N=2^n$ corrected path vectors of [the packing argument](Exact.md). Their common purification reference has the spectrum of the private launch $\sigma$ and dimension equal to its rank. Call the private memory together with this reference $B$, and put $`\rho_x=\mathrm{Tr}_{\rm port}|\psi_x\rangle\langle\psi_x|`$. For distinct words the ideal off-diagonal path block vanishes. The device gives $C_{xy}/2$, where $`C_{xy}=\mathrm{Tr}_{B}|\psi_x\rangle\langle\psi_y|`$. The operation $F\mapsto(F-Z_{\rm path} F Z_{\rm path})/2$ removes the diagonal blocks and contracts trace norm. The remaining Hermitian block matrix has trace norm $`\|C_{xy}\|_1`$. Thus $`\|C_{xy}\|_1\le2\epsilon_n`$. Writing the two vectors as port-by-$`B`$ amplitude matrices gives

```math
 \mathrm{Tr}(\rho_x\rho_y)=\|C_{xy}\|_2^2\le4\epsilon_n^2 \quad(x\ne y).
```

For $A=N^{-1}\sum_x\rho_x$, the same averaging idea as in the [Welch bound](https://www.math.auckland.ac.nz/~waldron/Preprints/t-designs/t-designs.pdf#page=2) gives

```math
 \mathrm{Tr}\,A^2=N^{-2}\sum_{x,y}\mathrm{Tr}(\rho_x\rho_y)
 \le N^{-1}+(1-N^{-1})4\epsilon_n^2.
```

The diagonal terms are at most one. By convexity of the negative logarithm applied to the eigenvalues with their own weights, $`S(A)\ge-\log_2\mathrm{Tr}\,A^2`$. Conversely,
$$
 S(A)\le\log_2 m+S(\sigma).
$$
Indeed take the diagonal of $A$ in a product basis using the eigenbasis of the untouched reference. This only increases entropy, since squared moduli of entries of the change of basis form a doubly stochastic matrix. The classical reference marginal has entropy $S(\sigma)$ and the conditional entropy of the remaining private label is at most $\log_2 m$. Since $S(\sigma)\le\log_2 m$, both lower bounds follow. [Precision.lean](Precision.lean) checks finite scalar steps. Purification, the trace identity and the diagonal argument are written here.

## Matching construction

For $T<1$ use even dimension $m$ and a launch $\tau$ uniform on a subspace of rank $r\le m$, plus an $n$-cycle private clock. Independently at design time choose Haar unitaries $V_j$ and set $D_j=V_j D V_j^\dagger$, with $D$ diagonal with equal numbers of signs. At clock position $j$ leave the register alone on port zero and apply $D_j$ on port one. Always advance the clock. This is a fixed unitary.

For a computational history $x$ write $U_x$ for the ordered product of those reflections used at its one bits. For two different histories of equal length, the multiplier on the corresponding matrix entry, up to deterministic Pauli phases, is
$$
 f=\mathrm{Tr}(U_y^\dagger U_x\tau).
$$
Condition on all the draws except the last position where $x,y$ differ. Common later controls cancel. At the differing position the expression is linear in $V D V^\dagger$, with conditional mean zero since the two signs have equal multiplicity. The coefficient of the trace pairing is $\tau$ multiplied on either side by unitaries and has Hilbert–Schmidt norm $1/\sqrt r$. Each of the real and imaginary parts is $2/\sqrt r$-Lipschitz in $V$ in Hilbert–Schmidt distance.

Taking both tails of both parts at threshold $\epsilon_n/\sqrt2$ in [Meckes and Meckes, Corollary 17](https://arxiv.org/pdf/1210.2681#page=13) gives probability at most $4\exp(-mr\epsilon_n^2/96)$ of $|f|>\epsilon_n$. Extend shorter histories with common zeros. A union bound over $4^n$ ordered pairs and $n$ offsets succeeds whenever
$$
 mr\ge96\epsilon_n^{-2}\ln(8n4^n).
$$
For equal histories the multiplier is exactly one. The four-dimensional entrywise argument in [Exact](Exact.md) bounds the distance by $\epsilon_n$ for all inputs and all Pauli settings. The private clock can start in a definite position or uniformly mixed, with full private dimension $nm$.

Take $v=\min(T/2,s)$, $r=\lceil 2^{nv}\rceil$ and the least even $m\ge r$ meeting the product bound. This gives the required upper rate $T-v$. At the fully mixed endpoint take $m=r$ even large enough to meet that bound with the same asymptotic rate, and mix the clock. Setting $r=1$ with a definite clock gives the pure endpoint. For $T=0$ these rates are all zero, allowing subexponential costs.

## A finite equality with no clock

At zero error the finite lower bound is $\log_2 m+S(\sigma)\ge n$. Choose any integer $0\le k\le\lfloor n/2\rfloor$. Use $n-k$ cyclic private qubits. Start the first $k$ maximally mixed and the rest in $|+\rangle$, independently. At every tick use the front bit to control $Z$ on the port. Apply a Hadamard to that private bit and rotate it to the back. The first $k$ bits are used twice. The [two-use argument](Blocks.md) gives two independent fair choices from each. The other bits are used once. Final tracing gives a fair choice from each of those. This works for arbitrary interventions with no access to private memory. Hence
$$
 m=2^{n-k},\qquad S(\sigma)=k,\qquad \log_2 m+S(\sigma)=n .
$$
[The ring check](ring.py) verifies the identity including all cross terms through six visits in the [recorded cases](ring.txt). Taking $k=\lfloor n\min(s,1/2)\rfloor$ proves the $T=1$ upper bound. For a fully mixed launch and odd $n$ use the next even horizon and stop a tick early.

[The numerical check](precision.txt) tests the purity and entropy formulas on small simulated reflections, including unequal mixtures. The diagonal contribution is exactly one in that construction. The threshold above is sufficient by concentration and can be much larger than sizes useful in small examples.

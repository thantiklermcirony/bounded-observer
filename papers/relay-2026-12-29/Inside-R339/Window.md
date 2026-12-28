# A readable result during an interval

**Daniel John Murray · Bounded Observer · R339 · Finite register construction**

[Guide](README.md) · [Two-pointer rule](Clicks.md) · [Direct checks](window.py) · [Output](window.txt)

The short two-bit comparison can be very weak. Could one prepared set of carriers give a readable answer when the observer does not know the exact time? Yes, given a promised minimum mismatch, a bound on the largest frequency and enough blank memory. Here is a deterministic range of arrival times. The outcome still has quantum uncertainty.

## 1. A finite pointer with a long return time

Replace a Pauli flip by a Hermitian pointer matrix $J$ with $M$ equally spaced eigenvalues

$$
\lambda_k=(k-(M-1)/2)/M,\qquad k=0,\ldots,M-1.
$$

Its blank $|0\rangle$ has equal squared overlap $1/M$ with every eigenvector. Only blank versus nonblank is read. The matrix can be a nearest-neighbour chain on its own labels. Orthonormalize $1,x,\ldots,x^{M-1}$ on the uniform eigenvalue list. Multiplication by $x$ is tridiagonal because its matrix element between degrees $i,j$ vanishes if $`i+1<j`$, and it is symmetric. The constant polynomial is the first basis vector. This is a choice of permitted couplings, not a derivation of spatial locality.

Under $e^{-izJ}$ the blank probability is the geometric sum

$$
b_M(z)=\left|\frac1M\sum_{k=0}^{M-1}e^{-iz\lambda_k}\right|^2
=\frac{\sin^2(z/2)}{M^2\sin^2(z/(2M))}.
$$

Use the continuous value one at multiples of $2\pi M$. For $0<|z|\le\pi M$ the chord bound for sine gives $b_M(z)\le(\pi/|z|)^2$. At zero the register stays blank exactly.

## 2. A single read for the whole spectrum

Keep the alternating state of the $D$ copies. For every $j=2,\ldots,D$ compare slot one with slot $j$ using **two distinct blank registers**, attached to $H_1-H_j$ and $H_1+H_j-2S/D$ respectively. The total generator is $cS$ plus $g$ times the sum of these operators multiplied by their own $J$. Choose $c>2g(D-1)$ for strictly positive rates. The couplings commute and the registers are independent conditional on an energy permutation. The result is marked if at least one comparison has **both** registers nonblank. This is one fixed projection of the pointer bank. Only a single joint read is required.

Let $W$ bound $\max_i |x_i|$ and suppose the alternative has

$$
\max_i |x_i|-\min_i |x_i|\ge s>0.
$$

For every permutation, the first absolute level differs from some other absolute level by at least $s/2$. Both the absolute sum and the absolute difference in that comparison lie between $s/2$ and $2W$. The chance that either register there is blank is at most $2(2\pi/(gts))^2$ provided $2Wgt\le\pi M$. Averaging over the permutations preserves this bound. Thus for any single inspection with

$$
\frac{2\pi}{s}\sqrt{\frac{2}{\epsilon}}\le gt\le \frac{\pi M}{2W}
$$

the mark probability is at least $1-\epsilon$ on the alternative. When the centered square law holds, it is **zero at every time**. The promise interval is nonempty only with enough pointer levels. A common additive energy offset changes neither answer. A common rescaling of the complete generator just changes the time unit.

**Four-mode example.** For energies $\pm1,\pm1/2$ each branch has a partner with absolute-level difference $1/2$ itself, improving the generic $s/2$ to $s$. With $M=1024$, $32\pi\le gt\le512\pi$, the miss probability is at most $2/16^2=1/128$. Six registers of ten qubits each suffice as abstract spaces. This is one 60-qubit pointer bank with four four-level carriers, plus the cost of preparing, coupling and reading them. Its Hilbert-space size rules out ordinary direct state-vector simulation on this computer. [window.py](window.py) uses exact conditional decomposition for this case and compares it with explicit small-chain dynamics. At $gt=4\pi M$ every pointer of this particular example returns to blank. The guarantee ends.

## 3. Reading the same mark again

Repeated fine-grained measurements could disturb the very dynamics that create the mark. For a preselected list of $r$ inspections, ask only the same two-outcome question, preserving superpositions inside the accepted outcome. The probability of any wrong answer is bounded by four times the sum of the single-inspection errors by the sequential projection argument in [Timing](Timing.md). At balance the correct outcome is certain. This deals with the mark itself and makes no assumption that a memory of each reading is free.

## 4. Comparing unlike systems without superposing them

Place **two** systems, of dimensions $D_A,D_B$, in their separate full alternating states. Use centered slot generators $A_i-S_A/D_A$ and $B_j-S_B/D_B$. For any pair of slots couple two registers to the sum and difference of these operators as before. This requires a common rate calibration. There is no coherent superposition of species. The two carrier energy sums are separately conserved.

A single pair of slots has double-event probability zero for every time precisely when every squared centered level of A equals every squared centered level of B. To see this, each joint label appears with positive probability and the short-time product is the square of the difference of their squared centered energies. For efficient single inspections, use a connected graph of cross comparisons. If the combined absolute-level range is $s$ or larger, a path of length at most the graph diameter $d$ contains an edge with mismatch at least $s/d$. The same proof as above replaces $s/2$ by $s/d$. A tree with one hub in each species and each hub joined to all slots of the other species has diameter at most three and uses $D_A+D_B-1$ edges.

For two linear response families tested on the same physical controls this supplies an operational test of a shared metric. A difference of squared response forms is quadratic. Testing basis directions and their pairwise sums suffices when the dependence is homogeneous linear. With masses, comparing the full energies would also test equality of masses. To compare speeds alone one must have access to the directional parts of the generators separately, or reconstruct and subtract their constant and linear terms. The device does not justify those controls or enforce the result. [The limits of the inference](Scope.md) include a calibration counterexample.

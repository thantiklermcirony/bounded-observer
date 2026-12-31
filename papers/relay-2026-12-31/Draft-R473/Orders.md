# The cost of distinguishing order without seeing the sites

**R473 · [Guide](README.md) · [Checks](orders.py) · [Transcript](orders.txt)**

Here the hidden register is maximally mixed. The reader cannot address its sites. A single call chooses coherently among $I,X,X^\dagger,Z,Z^\dagger$. The reader may use arbitrary quantum memory and feedback, and at the end measures only its own systems. Compare two equally likely devices for $N\ge2$.

* In the first, $X$ shifts a cyclic register of size $N$ and $Z$ has diagonal entries $e^{2\pi i j/N}$. Hence $ZX=e^{2\pi i/N}XZ$.
* In the second, $X$ and $Z$ are commuting phases drawn independently and uniformly from the $`N`$th roots of unity. Both labels stay fixed for the entire run.

Identical scalar twists multiplying the respective calls in both devices have no effect since the phases can be put on the control. The two devices have identical traces on canonical monomials $X^aZ^b$ for all integers $a,b$. In particular either type of motion on its own has identical histories. A timeline of comparisons is more informative.

With $D=\lfloor q^2/4\rfloor$, the optimal advantage in the convention of [Local](Local.md) is exactly

```math
 \boxed{\Delta_q=\sin\!\left(\min\{\pi/2,\pi D/N\}\right).}
```

The first perfect test costs $\lceil\sqrt{4\lceil N/2\rceil}\rceil$ calls. In particular it takes 16 calls for a 128-position register. The order comparison below works against **any** commuting pair, regardless of the initial hidden state. The specified pair of hypotheses supplies the matching worst case. The size of the alternative memory is unrestricted. Its two independent static labels can take $N^2$ joint values.

## Upper bound including finite-size coincidences

In the Hilbert space of operators with normalized trace inner product the $N^2$ canonical monomials, with exponents taken modulo $N$, are orthonormal in both models. For the first this follows by taking the trace of a shift and summing the phases. For the second it is finite Fourier orthogonality. Start at the identity. Left multiplication by a word, followed by the operator inner product with a second word, gives exactly the hidden overlap needed for their cross term in the reader's density matrix.

On abstract basis states $|a,b\rangle$ with coordinates modulo $N$, interpolate using
$$
 X|a,b\rangle=|a+1,b\rangle,\qquad
 Z_t|a,b\rangle=e^{it\widetilde a}|a,b+1\rangle ,
$$
where $\widetilde a$ is a centred integer representative of $a$. Use actual adjoints on inverse calls. At $t=0,2\pi/N$ these are the two required left actions. At every other real $t$ they still define unitary calls. This interpolation is a proof device.

It suffices to consider $`2D<N`$. The case $q\le1$ gives identical outputs directly. For $q\ge2$, $N\ge2D+1\ge2q-1$. Before each call the unwrapped horizontal displacement has magnitude at most $`q-1<N/2`$. Thus the exponent along any path is the integer sum of its horizontal coordinate times signed vertical step, even across a final wrap.

Only endpoints equal modulo $N$ interfere. When the integer endpoints agree, concatenate the first path and the reversed second. There are $h$ horizontal steps in each direction and $v$ vertical steps in each direction, $h+v\le q$. The horizontal range is at most $h$. Subtract the minimum horizontal coordinate in the sum since the total vertical displacement vanishes. Both the upward and downward sums now lie in $[0,hv]$. Their difference has magnitude at most $hv\le D$. This counts signed area and allows self-intersections.

If the integer endpoints differ by a nonzero multiple of $N$ along an axis, the two paths together use at least $N$ steps on that axis. At most one step is left, and equality modulo $N$ on the other axis precludes even one step there. Both phases therefore vanish. These exceptional paths add no frequencies. The [probability inequality](Local.md) at degree $D$ proves the upper bound.

## Matching controls

Use $a=\lfloor q/2\rfloor$ shifts and $q-a$ clock calls. Permuting them realizes each number of shift-before-clock pairs from zero through $D$. The final hidden operator is common up to the corresponding phase. This holds before tracing, for every initial vector. All permutations agree exactly in the commuting model.

Below saturation superpose the two extremes with equal weights. The reader sees a phase difference $2\pi D/N$. At saturation for even $N$ use counts $0,N/2$. For odd $N$ choose counts $0,(N-1)/2,(N+1)/2$ and squared amplitudes proportional to $\cos(\pi/N),1/2,1/2$. The weighted phases sum to zero, giving orthogonal reader states. Coherent controls can be implemented in a fixed sequence of query slots. The strategy does not assume access to an indefinite causal order. Compare the earlier literature on [controlled ordering](https://arxiv.org/abs/1401.8127) and [unitary discrimination](https://arxiv.org/abs/quant-ph/0102064).

The normalized order cost of this pair in [R472](../Draft-R472/Loops.md) is $2\sin^2(\pi/N)$. The perfect query cost grows as the inverse fourth root of this small number. That scaling requires this specific phase law. Giving the observer direct access to the register or changing the permissible calls changes the inference problem.

In the [uniform field construction](Field.md) the third and fourth links are just such a pair. The first pair acts on a separate factor, common to both hypotheses and initially independent of the tested pair. It may be absorbed in the reader's memory for the upper bound. The commuting alternative here uses a distribution of static phases. It differs from the single calibrated passive clock in [Local](Local.md).

# How much clock does this comparison need?

**R476 · [Guide](README.md) · [Device](Main.md) · [Selected Lean statements](Schedule.lean)**

A rule for the next tick can include its own clock. This note gives an exact cost for carrying out a specified sequence on arbitrary inputs. A device that only needs the final answer could be cheaper.

## 1. A single fixed step

For the [two displays](Main.md) let each reader run for $t$ steps. Two calls before the writer and two after take $L=4t+16384$ steps in series. Within each pair the unprojected steps commute. They touch the same $a,b$ only through commuting flips and otherwise have separate registers. Allowing a product of the two simultaneous steps reduces the count to $L=2t+16384$. This presumes simultaneous access to the shared signs. At $t=36261$ the two counts are 161,428 and 88,906.

Let $U_0,\ldots,U_{L-1}$ be the actual steps including identity on all inactive registers. On clock times $0,\ldots,L-1$ set
$$
 V=\sum_{i=0}^{L-1}|i+1\bmod L\rangle\langle i|\otimes U_i.
$$
Orthogonality of the clock labels and unitarity of each step give $V^\dagger V=VV^\dagger=I$. Begin at clock zero. After $L$ applications the clock returns there, with the required product on the data. No decision depends on a measurement. To hold the displays for $H$ further ticks, include $H$ identity steps before wrapping, using $L+H$ labels. Repetition without reinitializing the other registers need not perform the same experiment.

## 2. A matching lower bound for this task

Let $n$ be the dimension of the **entire data space**, including every carrier and pointer. For a clock of dimension $d$, consider any fixed unitary $V$ on clock and data. Write $P_0=I$, $P_{j+1}=U_jP_j$ and
$$
 E_j=V^j(|0\rangle\otimes I_n).
$$
Each $E_j$ is an isometry. Suppose there are unit clock states $c_j$ independent of the input such that for **every** $0\le j\le L$,

```math
 \|E_j-|c_j\rangle\otimes P_j\|_{\rm op}\le\epsilon .
```

There is no assumption that the $c_j$ are distinct or orthogonal. Then for either schedule above, with $t\ge1$,
$$
 \boxed{d\ \ge\ \frac{L}{1+49(L-1)\epsilon^2}.}
$$
In particular the explicit cyclic clock is minimal at zero error for this requirement.

**Proof.** For lag $`1\le\ell<L`$ let $K_\ell=E_i^\dagger E_{i+\ell}$. Since the same $V$ is used every time, $K_\ell$ is independent of $i$. Take $i=\max(0,t-\ell)$. Then $`i<t\le i+\ell<L`$. At step $i$ the first private reader is active. At step $i+\ell$ that carrier is inactive.

Let $\alpha=\langle c_i,c_{i+\ell}\rangle$ and $\beta=\langle c_{i+1},c_{i+\ell+1}\rangle$. Replacing both isometries in a product by their approximations costs at most $2\epsilon$ in norm. Use this twice, at $i$ and at $i+1$, and cancel the outside prefix unitaries. It follows that

```math
 \|\alpha I-\beta U_i^\dagger U_{i+\ell}\|\le4\epsilon,\qquad
 \|\alpha U_i-\beta U_{i+\ell}\|\le4\epsilon.
```

Choose common positive flip eigenvalues on the shared signs and pointer, positive vertex flip and spin $\chi=+1$ on the first reader. In the [two-dimensional route subspace](Loop.md) at $m=0$, the first step has eigenvalues $e^{\pm i\pi/3}$. Use the two eigenvectors, keeping every other register fixed. For a simultaneous step choose a common eigenstate of the second reader in the same shared flip sector. Its eigenvalue multiplies both first eigenvalues by the same phase. Their distance is $\sqrt3$.

The later step has identical expectations on the two test vectors, since it acts as identity on the private route where the vectors differ. Subtracting the two expectations gives $\sqrt3|\alpha|\le8\epsilon$. Thus $`\|K_\ell\|\le|\alpha|+2\epsilon\le7\epsilon`$ for every nonzero lag. The test vectors need not be physical launches. The requirement here explicitly quantifies over arbitrary data.

Finally put $F=\sum_{j=0}^{L-1}E_jE_j^\dagger$. Its trace is $nL$. Each off-diagonal term in the trace of $F^2$ is a squared Hilbert–Schmidt norm of a $K_\ell$ or its adjoint, at most $49n\epsilon^2$. Consequently

```math
 (nL)^2\le dn\,\mathrm{tr}(F^2)
 \le dn^2L\big[1+49(L-1)\epsilon^2\big].
```

Dividing proves the claim. At zero error all $L$ images are orthogonal. The same argument covers added identity ticks by taking the new length.

## 3. Interpretation

The [programmable gate array argument of Nielsen and Chuang](https://arxiv.org/abs/quant-ph/9703032) is related. Here the allowed clock states are successive states reached from one launch. The first private register separates every nonzero lag even though many consecutive gates are identical. The shift identity, lag selection and scalar estimates are among the [checked pieces](Schedule-log.txt). The operator argument and spectral choice are written proofs.

Counting orthogonal states is different from counting bits. For example, a clock with 88,906 distinguishable states fits in 17 two-level systems with unused labels. This says nothing about the wiring needed to use them. A final-time test alone would allow one to package the full product as a single unitary. Deriving a simpler device requires a physical restriction on available steps and an investigation of the actually prepared states. That is the remaining question.

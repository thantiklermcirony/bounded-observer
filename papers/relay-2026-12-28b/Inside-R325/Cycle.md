# When does a count become a price?

**R325 · Daniel John Murray · Mathematical argument for review**

[Guide](README.md) · [Formal statements](Cycle.lean) · [Examples](cycle.txt)

Imagine a ticket with two possible colours. Keep one ticket for the entire journey and there are two histories. Issue a fresh ticket at each of eight stops and there are 256. Looking only at the first stop cannot tell them apart. We want a test that also works with quantum amplitudes and does not assume independence.

## Three lengths

Assume a finite positive semidefinite transfer $T$ on $N>0$ labels and periodic contraction $Z_j=\mathrm{tr}(T^j)$. We set $Z_1=N$ by calibration. This fixes the otherwise free scalar. No assumption of spatial distance enters. Positivity of this transfer, identical steps and access to absolute traces are **additional** hypotheses. The matrix representation of returns alone does not supply them.

For eigenvalues $t_i$ put $a=Z_2/N$, $b=Z_3/N$ and $e=b-a^2$. Then

$$
Ne=\sum_i t_i(t_i-a)^2.
$$

Thus $Z_2/Z_1=Z_3/Z_2$ holds exactly when $T=aP$ for an orthogonal projection $P$. Indeed each positive eigenvalue must equal $a$. Conversely if the rank is $r$, then $a=N/r$ and $Z_j=r a^j$ at every positive length. The two ticket rules have matrices $I_2$ and the two by two all-ones matrix. A finite Hermitian Hamiltonian giving $T=\exp(-\delta H)$ at positive step has full support. Under our calibration an exact common ratio then forces $T=I$. A nontrivial projection may instead encode redundant descriptions of the same physical states.

This variance is a rescaled instance of the spectral flatness diagnostic used in [Tirrito and colleagues](https://arxiv.org/abs/2304.01175). We use it here to distinguish a weight per step from a state count.

## Two tests with errors

If $0\le l<1$ is a known lower bound on the spectrum, substituting $c=(a-l)/(1-l)$ into $\sum_i(t_i-l)(t_i-c)^2\ge0$ gives

$$
(1-l)e\ge l(a-1)(a-l).
$$

Two occupied levels at $l,c$ attain equality when their multiplicities allow the calibration. An independent energy span bound $B>0$ gives the conservative floor $\exp(-\delta B)$ since the largest calibrated eigenvalue is at least one. Without a floor, almost absent modes can approximate missing modes arbitrarily well on a fixed finite list of lengths.

Let $`r_*`$ count the eigenvalues at least $a/3$. Then

```math
|r_*-N/a|\le 4Ne/a^3.
```

To see this write $y=t_i/a$. The quadratic $2y-y^2$ sums to $N/a$. Its error from the threshold indicator is at most $4y(y-1)^2$ term by term. Below threshold use $4y^2-7y+2\ge0$, above it the error is $(y-1)^2$. This bounds the threshold count. Arbitrarily small positive modes still count towards exact rank.

## Where the square comes from

Add a separate identification. Suppose the measured state on the cut is $\rho=T/N$, as on one side of the normalized vectorization of $\sqrt T$. In the exact case the reciprocal purity is $r$. Equating this cut count to the raw multiplier $a$ now gives

$$
a=r\quad\Longleftrightarrow\quad N=r^2.
$$

This is also the minimum number of outcomes for a single fixed measurement that identifies an arbitrary density matrix on $r$ levels. The trace-one interior has $r^2-1$ real directions. Outcome probabilities sum to one, so fewer outcomes have an invisible traceless perturbation about the maximally mixed state. A spanning set of effects suffices. See [Scott on informationally complete measurements](https://arxiv.org/abs/quant-ph/0604049).

Does numerical agreement force that interpretation? Take an $N$ by $r$ array $V$ with unit rows and $V^\dagger V=aI$. Its Gram matrix $G=VV^\dagger$ qualifies as $T$. For $r=2,N=4$ try the two bases below, where each row specifies a ray.

* Repeat each coordinate vector twice. The projectors span just two real directions.
* Use $(1,0)$ and the three vectors $(1/\sqrt3,\sqrt{2/3}\exp(2\pi i j/3))$ for $j=0,1,2$. The squared overlaps are $1/3$ off the diagonal. The four projectors have an invertible overlap matrix and span the Hermitian matrices.

Both give $Z_8=512$ and cut purity $1/2$. Only the second measures every direction. More strongly, the isometry $V/\sqrt a$ describes the very same rays as a normalized resolution of identity. Each insertion now has transfer $G/a$ and the periodic trace is $r$ at **every** length. If instead a ray is measured and prepared again, the transition probabilities are $|G_{ij}|^2/a$. These are three distinct operations.

An absolute multiplier could enter the physical action. Calling its logarithm an energy difference requires an independent normalization across alternatives, a time step and a physical coupling. [Actuate](Actuate.md) gives an operational separation. [Seam](Seam.md) tests a different way of giving a corner a weight. The [Lean file](Cycle.lean) handles the finite spectral identities, scalar estimates and normalization algebra. The matrix interpretation, summing the threshold errors and experimental applicability remain paper arguments.

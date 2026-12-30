# Two independent histories from one private register

**Daniel John Murray · Bounded Observer R439 · Written construction for review**

[Rate theorem](Main.md) · [Two uses and a partial third](Blocks.md) · [Circuit checks](blocks.py) · [Transcript](blocks.txt) · [Related work](Context.md)

The reference applies one independently drawn Pauli at each tick. A **script** is a word listing those choices. We first approximate the word distribution by a finite table, with one row selected uniformly. A Fourier transform then lets the same private register select a second independent row. Only two selections per register are needed.

Write $H=H(p)$ in bits. For $0\le v\le H/2$ the construction has private dimension $m_n$ and initial state uniform on a subspace of rank $r_n$, with
$$
\log_2 m_n=n(H-v)+o(n),\qquad \log_2 r_n=nv+o(n).
$$
The maximum error in event probabilities tends to zero even for arbitrary port interventions, memories and adaptive measurements between ticks, provided there is no access to the private space. The initial examiner and private register are independent. At $v=0$ the private launch is pure. At $v=H/2$ a separate construction makes the entire private launch maximally mixed. If $H=0$, just apply the unique Pauli every tick with private dimension one. Take $H>0$ below.

## 1 · Uniform tables

For a letter $i$ drawn from $p$ let $V$ be the variance of $-\log_2 p_i$, ignoring zero probabilities. For $k\ge1$ put
$$
M(k)=\left\lceil 2^{kH+2k^{3/4}}\right\rceil,\qquad
\delta_k=V/\sqrt{k}+2^{-k^{3/4}} .
$$
For any integer $M\ge M(k)$ there exists a table with $M$ rows of length $k$ whose uniform row law is within total variation $\delta_k$ of $p^{\otimes k}$. Rows may repeat. Use $M(0)=1$ and $\delta_0=0$ for the empty word.

Indeed let $P(w)$ be the ideal word probability. Keep words with $P(w)\ge2^{-kH-k^{3/4}}$. Their number is at most $2^{kH+k^{3/4}}$. By independence the variance of the information content is $kV$, so Chebyshev bounds the discarded probability by $V/\sqrt{k}$. Give each kept word $\lfloor MP(w)\rfloor$ rows and fill any remaining positions with a most probable word. Total variation is the sum of positive deficits relative to the ideal law. Rounding contributes at most $2^{kH+k^{3/4}}/M$ to that sum.

For each word the examiner's circuit produces a normalized state including all classical outcomes, or a probability for any chosen event. Changing the word weights therefore changes the final trace distance or event probability by at most their total variation. This also covers early stopping and truncated words. It provides no uniform bound on the normalized state after conditioning on an arbitrarily rare event.

## 2 · Two draws with a definite clock start

Choose
$$
k_1=\lfloor nv/H\rfloor,\qquad k_2=n-k_1,\qquad
r=M(k_1),\qquad m=M(k_2)\ge r .
$$
Use a private register of dimension $m$, uniform on its first $r$ basis vectors. A clock of dimension $n$ starts at zero. During the first $k_1$ ticks the register value $x$ controls consecutive letters of the first table, of size $r$. Specify arbitrary Pauli letters on the unused labels to define each gate everywhere. Immediately before the first letter of the second block apply the Fourier unitary

```math
F_{yx}=m^{-1/2}\exp(2\pi i yx/m),\qquad 0\le x,y<m .
```

The second table, of size $m$, then supplies $k_2$ letters. For an empty first block the Fourier operation occurs before the very first letter.

Each clock position $j$ specifies a unitary $W_j$ on the register and port, including the Fourier operation when due. The single repeated unitary is
$$
\sum_{j=0}^{n-1}|(j+1)\bmod n\rangle\langle j|\otimes W_j .
$$
Every column block is unitary and the destination clock positions are distinct.

To see independence, expand the joint density matrix in the private basis. The initial mixture fixes the same first label $x$ on both sides. The Fourier operation supplies coefficients $F_{yx}\overline{F_{y'x}}$. The remaining controls leave each second label unchanged. Tracing the private space forces $y=y'$, leaving weight
$$
\frac1r|F_{yx}|^2=\frac1{rm}.
$$
The examiner's maps act only on its own registers and the port, so the argument holds separately for every recorded branch, before any normalization. This is exactly a product of two uniform table draws. If the experiment ends before the second block, only the first draw is relevant.

The error is at most $\delta_{k_1}+\delta_{k_2}$ by the triangle inequality for product laws. Each nonempty block grows linearly for fixed $v>0$. At $v=0$ the first block is always empty. Since $\log_2 M(k)=kH+O(k^{3/4}+1)$, total private dimension $nm$ and initial rank $r$ have the stated rates.

## 3 · A fully mixed clock and register

The preceding clock has a definite phase. To remove even that preparation at the half-rate endpoint, take
$$
\ell=\lceil n^{3/4}\rceil,\qquad
B=\left\lceil\frac{1+\lceil(n-1)/\ell\rceil}{2}\right\rceil,\qquad
M=M(\ell).
$$
Use a clock with $\ell$ positions and $B$ registers of dimension $M$, all jointly maximally mixed. At position $j$ the front register controls letter $j$ of a common length-$`\ell`$ table. After its last letter apply the Fourier transform to that register and rotate it to the back. Advance the clock cyclically at every tick. The same block-shift formula defines one repeated unitary.

Condition on any initial clock position $`a\in\{0,\ldots,\ell-1\}`$. The first piece starts at letter $a$, and the final piece may end early. The number of pieces is
$$
\left\lceil\frac{a+n}{\ell}\right\rceil
\le 1+\left\lceil\frac{n-1}{\ell}\right\rceil\le 2B .
$$
No register is used for more than two pieces. The rotation just permutes register names. Any Fourier transform following a register's final use drops out of the private trace. The same two-draw calculation applies independently to each register, even when its visits are separated by other controls. Thus the visible law is exactly that of independently drawn rows, restricted to the pieces actually used. Within one row the letters may be correlated.

Restricting a row to a substring cannot increase total variation. For every offset the ideal substrings concatenate to the same independent law $p^{\otimes n}$. The error after averaging offsets is therefore at most
$$
2B\delta_\ell=O(n\ell^{-3/2}+\ell^{-1/2})=o(1).
$$
Finally $B\ell=n/2+O(\ell)$ and
$$
\log_2(\ell M^B)=\log_2\ell+B\bigl(\ell H+O(\ell^{3/4}+1)\bigr)
=nH/2+o(n).
$$
The rank equals the whole private dimension. No register is refreshed during the run. The [finite checks](blocks.txt) exercise the two-use rule and show why a third visit needs a separate argument. They concern small binary examples. The asymptotic estimate above uses the word-count bound.

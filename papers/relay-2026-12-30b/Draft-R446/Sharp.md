# Exact private dimensions at selected finite tolerances

**Daniel John Murray · Bounded Observer R446 · Written proof for review**

[Main result](Main.md) · [Upper construction](Device.md) · [Finite calculations](degree.py) · [Output](degree.txt)

Allow any finite closed laboratory, including one that can store $N$ Bell pairs. Require a pure independent private start and all joint terminal effects on the laboratory and flag. Put $p=p_N$, $q=q_N$, $r=1-p-q$ and
$$
 C_k=\sum_{j=1}^k\binom Nj,\qquad T_{N,k}=\Pr(E>k).
$$
The [upper construction](Device.md) reaches error at most $T_{N,k}$ with $1+3C_k$ private dimensions. Under the ordering condition below, every one of these dimensions is necessary.

## Spectrum from a single experiment

A finite clock schedules $N$ Bell pairs prepared at launch. Before each active visit swap the next input half into the port, storing its predecessor. A controlled permutation with a cyclic clock does this reversibly. At the horizon all returns and all partners are present, with unvisited pairs still at their initial values if a warning occurred.

On a quiet history, identity and flip return orthogonal Bell states. On a warning at tick $t$, the incoming half is lost, leaving its partner maximally mixed and the port zero. Earlier flips are still distinguishable and the visible flag separates times. The terminal state's positive eigenvalues therefore come from the following list with any zeros omitted.

| Flag | Prior flips | Event count | Eigenvalue | Multiplicity |
|---|---:|---:|---:|---:|
| Quiet | $j=0,\ldots,N$ | $j$ | $p^j r^{N-j}$ | $\binom Nj$ |
| Warning at $t=1,\ldots,N$ | $j=0,\ldots,t-1$ | $j+1$ | $q p^j r^{t-1-j}/2$ | $2\binom{t-1}{j}$ |

The sum is one. The quiet weight is $(1-q)^N$ and the warning weight at $t$ is $q(1-q)^{t-1}$. For the rows with $E\le k$, the quiet count is $1+C_k$ and the warning count is $2C_k$. The latter counts nonempty subsets of at most $k$ times, the last time being the warning.

## Sorting gives a sharp result

Suppose $p,q,r>0$ and the least eigenvalue for $E\le k$ is at least the largest for $E>k$, with empty maximum zero. Then the exact minimum private dimension at allowed uniform error $T_{N,k}$ is
$$
 \boxed{1+3C_k.}
$$
Indeed a pure simulator with dimension $m$ can have terminal visible rank at most $m$. Project away from its support. On the reference the probability captured by its support is at most the sum of the top $m$ eigenvalues, by expanding that projection in the eigenbasis. At $m<1+3C_k$ this sum is strictly less than $1-T_{N,k}$. The complementary event forces a larger error. The matching device works at every earlier time too.

For fixed $k$ and $Np\to\lambda>0$, $Nq\to\mu>0$, sorting as required holds for all sufficiently large $N$. Indeed $r^N$ stays bounded away from zero. Every retained weight is bounded below by a fixed positive multiple of $N^{-k}$ and every omitted weight is $O(N^{-k-1})$. The conclusion also holds for $k=N$ at any positive $p,q,r$, giving exact private dimension $3\cdot2^N-2$ at zero error.

For $q=0$ and $`0<p\le1/2`$, omit the warning rows. The same argument gives $1+C_k$ exactly at $T_{N,k}$ for every $k$. For $`1/2<p<1`$, exact simulation still needs $2^N$ by full rank. For $p=0$ and $`0<q<1`$ there are $1+2N$ positive eigenvalues, so the warning-only construction is optimal at zero error.

[The script](degree.py) checks the full finite tail, combinatorial counts and sorted boundary in small cases using rational arithmetic. This exact coefficient uses a larger laboratory than the [rotating witness](Witness.md). For arbitrary tolerances between these particular tails the degree proof does not determine the leading coefficient.

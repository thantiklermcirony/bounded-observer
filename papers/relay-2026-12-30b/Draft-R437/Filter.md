# Reading a sector without discarding the other outcome

**Daniel John Murray · Bounded Observer R437 · Written theorem for review**

[Guide](README.md) · [Sector](Main.md) · [Prior work on the construction](Filter-context.md) · [Circuit check](filter.py) · [Transcript](filter.txt)

An observer with coherent control of a verification circuit and its inverse can read the permanent quiet sector in a finite number of calls **if the relevant spectrum is supplied**. This consumes more physical resources than storing a sequence of bits.

## Reflections

Coherently implement $b$ comparisons by a unitary $V$ with clean work registers. Superpose the random choices with amplitudes $\sqrt{\pi_i}$ and keep distinct choice histories and all outcome flags in orthogonal registers. Compute whether any red occurred. There is no need to stop early. Denote the red projector by $E$, the initial clean projector by $Q$, and $F=V^\dagger E V$. On the clean space $QFQ$ has matrix $D_b$. Use the walk
$$
 U=(2Q-I)(I-2F).
$$
For a clean eigenvector $x$ of $QFQ$ with $0<\lambda<1$, the vector $(Fx-\lambda x)/\sqrt{\lambda(1-\lambda)}$ is a unit vector orthogonal to the clean space. In this plane $F$ has diagonal $\lambda,1-\lambda$ and off-diagonal $\sqrt{\lambda(1-\lambda)}$ by $F^2=F$. The two reflections rotate by $\theta=2\arcsin\sqrt\lambda$ up to orientation. Orthogonal clean eigenvectors give orthogonal planes by the same identities. For $\lambda=0,1$ the walk acts on the clean vector by $+1,-1$ respectively.

## A finite filter

For each distinct positive $\lambda$, let $k=\lceil\pi/\theta\rceil$. When $k\theta=\pi$, take equal weights on powers $0,k$. Otherwise use weights proportional to
$$
 \sin\theta,\quad -\sin(k\theta),\quad \sin((k-1)\theta)
$$
on powers $0,k-1,k$. These are positive. Normalize them to sum to one. Substitution cancels both phases $e^{\pm i\theta}$. This single-phase polynomial is the [Motzkin–Straus construction](https://msp.org/pjm/1969/29-3/pjm-v29-n3-p13-p.pdf#page=3). Multiply these polynomials, using the constant one for the empty product. The resulting coefficients $p_j$ are probabilities with degree $L\le\sum k$.

Prepare $\sum_j\sqrt{p_j}|j\rangle$, coherently apply $U^j$ and undo the preparation. The amplitude operator returning the power register to zero is $\sum_j p_j U^j$. On clean inputs it is exactly the projection onto $\ker D_b$. For stable $b$ this is the permanent sector. Copy the binary return flag to a new bit and undo the entire circuit, leaving the new bit alone. Each of the two input subspaces gave a definite flag, so linearity restores the input and work registers in each branch while retaining the binary record. Measuring the bit implements the corresponding projective measurement. The assignment preserves within-sector coherence, with no claim to preserve coherence between sectors after the bit is read.

A sequential controlled implementation uses at most $L$ walk steps before reversal and as many after it. One step uses $V,V^\dagger$ and two reflections. This count excludes synthesis of the real amplitudes, flag logic and other control costs. Exact knowledge of a finite spectrum and access to coherent powers and inverses are substantial assumptions. With a matched null $A=B$, all clean inputs have phase zero and the test always returns quiet. A filter tuned to one device generally fails on another unknown spectrum. [The small-angle calculation](filter.txt) shows the effect of a one percent phase drift.

## Why weak controls can be expensive

Hide a label with two possible values and a qubit initially in $|0\rangle$. Let $A=I,B=Z$ on the qubit. Use an idle and a second control with equal weights. The latter is idle on the first label and a real rotation by $\alpha\in(0,\pi/2)$ on the second. On the first label $D_1$ has eigenvalues zero and one. On the second it is the average of two one-dimensional projections with overlap $\cos\alpha$, hence has eigenvalues $(1\pm\cos\alpha)/2$. The kernel is already stable. The smallest angle is $\alpha$, and the filter costs $O(1/\alpha)$ walk steps. Ordinary quiet repetition on the second label retains probability $(1-\sin^2\alpha/2)^n$ starting at $|0\rangle$. Achieving a fixed nontrivial success probability this way costs order $1/\alpha^2$.

For the lower bound identify the inaccessible qubit spaces across the two labels. Apart from calls to the differing control or inverse, the operations are identical. The operator norm difference per such call, even controlled coherently, is at most $2\sin(\alpha/2)$. Purify any auxiliary measurements and compare the two final vectors by telescoping one call at a time. With $q$ calls their distance is at most $2q\sin(\alpha/2)$. A perfect readout requires orthogonal records, hence distance $\sqrt2$. This proves an order $1/\alpha$ lower bound for exact readout in this family with this access. It does not establish joint degree optimality for general spectra.

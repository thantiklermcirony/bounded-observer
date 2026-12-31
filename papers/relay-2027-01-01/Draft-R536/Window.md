# Can these readings come from a record that never turns back?

**Daniel John Murray · Bounded Observer R536 · Paper proof**  
[Finite whole and exact imitation](Period.md) · [What permanence costs](Spectra.md) · [Numerical examples](windows.py) · [Output](windows.txt)

Suppose a fixed readout is meant to mark passage from one side of an event to the other. An observer sees the chances rise on three consecutive launches. Could they still disprove the proposal? Yes, if two different delays can be combined coherently. Here is a complete finite test for a particular model of passage and a robust test against a broader class.

## What has been given

Take a chosen repeated step, a unit initial state, and a marked outcome. Let the delayed states be $\psi_i$, $0\le i\le N$. The inputs are two Hermitian matrices

$$
 G_{ij}=\langle\psi_i,\psi_j\rangle,\qquad K_{ij}=\langle\psi_i,X\psi_j\rangle .
$$

Inner products are conjugate linear on the left. A common unitary step requires $G$ Toeplitz with unit diagonal. A binary effect requires $0\le K\le G$ in matrix order. We assume both throughout. An incoherent time series gives only the diagonal. Access to the full matrices needs consistent phase references, interference of delays and reliable weights including lost launches. For example, measure each quadratic form on $e_i,e_j,e_i+e_j,e_i+\mathrm i e_j$, accounting for normalization and branch probability. Polarization recovers each entry. A record that permanently reveals the path can suppress precisely this interference.

Consider the model $S$ on $\ell^2(\mathbb Z;E)$ given by $(Sh)(j)=h(j-1)$, with $X$ the projection to $j\ge0$. The finite positive dimension of $E$ counts independent channels through the cut. The integer orders successive transfers. No physical distance, duration or spatial dimension is assigned to it. This is an added model, with an indefinitely long order and the same operation at every step. For each unit state, the marked weight tends to zero in the remote past and one in the remote future. Also $`S^*XS-X`$ projects onto site $-1$.

## The finite criterion

Set $`\Delta=(K_{i+1,j+1}-K_{ij})_{0\le i,j<N}`$. Choose spanning Gram vectors $u_i$ for $K$ and $v_i$ for $G-K$ in their separate finite spaces. The following are equivalent.

1. Some unit $h$ in the model has the specified matrices for $h_i=S^i h$.
2. $\Delta\ge0$ and both maps below, extended by zero on the orthogonal complement of their specified domains, have spectral radius strictly less than one.
   * $R_+ u_{i+1}=u_i$ for $`0\le i<N`$.
   * $R_- v_i=v_{i+1}$ for $`0\le i<N`$.

The smallest possible channel count is $`\max(1,\mathrm{rank}\,\Delta)`$. Empty domains and zero spaces are allowed, with spectral radius zero. The choices of minimal Gram factors change the maps by unitary conjugation.

**Proof of necessity.** For each proposed map the Gram matrix of the sources minus that of their images is $\Delta$. For the second map use Toeplitz invariance of $G$. Thus positivity guarantees well-defined linear contractions, including on dependent sources. In a true realization the two sets of Gram vectors are the positive halves $h_i(k)$ and the negative halves $h_i(-1-k)$ for $k\ge0$. Each prescribed map is restriction of the backward shift on its half. Each step loses the same crossing amplitudes, with Gram $\Delta$, so the channel count is at least the rank.

A unit-modulus eigenvector of a zero extension would attain norm equality and therefore lie in its prescribed domain. There it would be an eigenvector of the backward shift. Every square summable tail tends to zero in norm under iteration of that shift. This excludes the eigenvector. In finite dimensions this gives strict spectral stability.

**Construction.** First allow extra channels. Put $`C_\pm=(I-R_\pm^*R_\pm)^{1/2}`$. Embed the two output spaces isometrically into a common space so that

$$
 C_+u_{i+1}=C_-v_i .
$$

This is possible since the two lists have identical Gram matrix $\Delta$. Include the embeddings in the notation $C_\pm$. For $k\ge0$ set

$$
 h_i(k)=C_+R_+^k u_i,\qquad h_i(-1-k)=C_-R_-^k v_i .
$$

The first $m$ coordinates of each tail have inner product $\langle x,y\rangle-\langle R^m x,R^m y\rangle$, by telescoping. The remainder tends to zero. The halves have the required Grams. The recurrences on the two tails give $h_{i+1}(j+1)=h_i(j)$ away from $j=-1$, and the common crossing gives it there as well. This proves sufficiency.

The telescoping step is the usual observability construction for a stable contraction. See [Ball, Bolotnikov and Fang](https://arxiv.org/abs/math/0610634) for the wider operator theory. The two linked data matrices, channel minimum and decision problem are the particular questions here.

## Reaching the minimum

Fix a common $E$ of the claimed minimum size and choose one list of crossing vectors with Gram $\Delta$ in it. Work on either side separately. Let $D$ be the prescribed domain in its Gram space $H$, $R_0$ the stable zero extension. Sending each source to its prescribed image paired with the corresponding crossing defines an isometry $J:D\to H\oplus E$. The codimension of $D$ is at most one because only one vector was omitted.

If $D=H$ we are done. Otherwise take a unit $e\perp D$ and extend $J$ by sending $e$ to a unit $w\perp JD$. Call the two components of the extension $R,C$. We need to avoid a unit-circle eigenvalue $\lambda$ of $R$. Its eigenvector cannot be in $D$, by stability of $R_0$. Scale it to $x=e+d$ with $d\in D$. Norm equality forces $Cx=0$. Applying $`J^*`$ to $(\lambda x,0)$ gives $`d=\lambda R_0^*x`$, hence

```math
 x=(I-\lambda R_0^*)^{-1}e,\qquad
 w=(\lambda x,0)-J(x-e).
```

The inverse exists all around the circle. Bad choices lie on a smooth curve, which has zero surface measure on the sphere in $(JD)^\perp$ of real dimension $2\dim E+1\ge3$. For example, cover the parameter circle by arcs of length $\epsilon$ and use bounded derivative to cover the image by $O(1/\epsilon)$ balls of radius $O(\epsilon)$. Choose any remaining unit vector. Each side now has a stable extension with the prescribed crossing. Use these $R,C$ in the preceding construction. The numerical script uses the simpler, possibly larger, channel space.

## What survives measurement error

The closure of the union over finite channel counts is given just by the original Gram conditions and $\Delta\ge0$. Mix the pair with a fraction $\epsilon>0$ of $G'=I$, $`K'_{ii}=(i+1)/(N+2)`$ with zero off-diagonal entries. Both new Gram factors have full rank and the crossing difference is strictly positive on nonempty index sets. On the prescribed domains each nontrivial map strictly decreases every nonzero norm. The zero extensions are stable. Let $\epsilon$ decrease to zero. Conversely the inequalities are closed.

For example, $G=I_3$ and $K$ with every entry $1/4$ pass the inequalities. The common nonzero $u_i$ would have to persist forever, so the pair fails exactly. The [numerics](windows.txt) illustrate how a fixed tail cutoff can miss most of the weight near this pair.

Every nondecreasing sequence of probabilities $p_0,\ldots,p_N$ fits if only marginals are specified. Place initial masses $p_0$ at zero, $p_i-p_{i-1}$ at $-i$ for $1\le i\le N$, and $1-p_N$ at $-N-1$, using distinct channels for the nonzero masses. The translates are orthogonal. This realizes $G=I$, $`K=\mathrm{diag}\,p`$.

## A direct experimental challenge

Keep $G=I_3$ and the same three diagonal readings $1/4,1/2,3/4$. Change the off-diagonal entries to give

```math
 K=\begin{pmatrix}1/4&-1/5&0\\-1/5&1/2&1/5\\0&1/5&3/4\end{pmatrix}.
```

Both $K$ and $I-K$ are positive definite by the leading minor test. Take vectors $u_i\oplus v_i$, project onto the first summand and cyclically permute the three orthonormal vectors by a unitary extended by identity. These data are possible even with a sharp measurement.

Compare the marked weight on $(\psi_0-\psi_1)/\sqrt2$ and the same state after one step. It goes **from $23/40$ to $17/40$**. Equivalently $\Delta$ has eigenvalue $-3/20$. This rules out even the broader hypothesis $`U^*XU\ge X`$ on the tested span. It leaves open a rule applying only to ordinary launches. An absolute error allowance strictly below $3/40$ on each probability preserves the contradiction.

A prospective test would preselect the coherent preparation, interleave the two conditions at random and count every prepared trial. Use simultaneous confidence bounds, reserving part of the margin for state, calibration and loss errors. For independent Bernoulli trials with fixed probabilities and $m$ trials per condition, the Hoeffding bound gives simultaneous statistical half-width $\sqrt{\log(4/\alpha)/(2m)}$ with coverage at least $1-\alpha$. At 95% and 1,000 trials per condition this is about 0.04681. Under those assumptions an observed difference of 0.15 leaves about 0.028 per arm for other errors. Drift or uncounted selection breaks that calculation. The matrix here is a designed example. No hardware data are claimed.

[Pieces.lean](Pieces.lean) checks finite telescoping in real inner product spaces, loss of a flat orbit, the crossing step and the error arithmetic. The complex matrix characterization, channel minimum and experimental design are paper arguments.

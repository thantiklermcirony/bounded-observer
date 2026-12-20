# Can a second meter read the command?

[Face tests](FACES.md) · [Exact checker](Quantum.py) · [Recorded checks](Quantum.txt)

Two programs can send different traffic through a room yet give the same totals on every face. There are two separate questions. Does a second meter tell the programs apart? Can it also see a relative phase between them? A perfect surviving copy of the program settles only the second question.

The quantum argument assumes finite-dimensional quantum mechanics and accessible preparations. It concerns readings of a fixed apparatus. Geometry enters only if an independent instrument measures the proposed geometric observable. The appendix also applies to classical records.

## 1. An exact criterion with the controls included

Pull the measured quantities back to the space of initial preparations, including any variable control records. Write $T_1,\ldots,T_r$ for the Hermitian operators giving the material means and $G$ for one other mean. The dynamics and readout for each question are fixed independently of preparation. They may use separate copies. The means need not come from commuting measurements. Put $`L=\mathrm{span}_{\mathbb R}(I,T_1,\ldots,T_r)`$.

**[P]** Over all density matrices in this space the largest hidden difference is

```math
\max_{\mathrm{Tr}(T_i(\rho-\sigma))=0\ \forall i}
|\mathrm{Tr}(G(\rho-\sigma))|
=2\min_{A\in L}\|G-A\|_{\mathrm{op}} .
```

Indeed the permissible differences are exactly the Hermitian matrices orthogonal to $L$ of trace norm at most two. For the converse, the positive and negative parts have equal trace at most one. Add the same missing probability mass to both. The right side now follows by finite-dimensional norm duality. Explicitly, in the operator-norm quotient by $L$, support the unit ball at the normalized class of $G$ if nonzero. Pulling that functional back gives a Hermitian trace pairing annihilating $L$. Its trace norm is one, since maximizing over Hermitian contractions takes the sign of the pairing matrix. Multiplying by two attains the upper bound.

Thus equality of the second mean on every matched pair is equivalent to an affine function of the recorded means. This need not yet be a common multiplier, and the statement concerns only the measured mean. Test every outcome indicator to compare whole distributions.

**A single reference.** Suppose only states matching the reference means are available. Choose a maximum-rank state $`\rho_*`$ among those states and compress the operators to its support. Every matching state lives there, since mixing in any state reaching beyond it would raise rank. Every Hermitian direction orthogonal to the compressed $L$ can be added to $`\rho_*`$ with a sufficiently small coefficient of either sign. Therefore constant response on this one set forces membership in the compressed $L$. The result need not extend outside that support.

On support dimension $d$, with $\ell$ the dimension of that compressed span, $`\rho_*`$ and one small perturbation along each of $d^2-\ell$ independent directions suffice. Fewer than $1+d^2-\ell$ matching preparations cannot universally certify constancy of an unknown binary effect by comparing its probabilities. Their differences miss a direction. Add a small multiple of it to $I/2$ to obtain an undetected valid effect.

## 2. Two programs and six preparations

Let $|0\rangle,|1\rangle$ denote orthogonal commands of equal measured charge. For example a single excitation can occupy either of two modes if only their sum is charged. Assume the material record is diagonal in the program basis and its face totals agree on both branches. Form coherent superpositions in this same charge sector. The two opposite phases on any equator give identical probabilities for **every diagonal history question**, even when the detailed branch histories differ. The individual branch preparations need agree only in their face totals.

Take a binary outcome with effect $A$. Prepare the two eigenstates of each of $X,Y,Z$ on this program qubit. Write $p_{P\pm}$ for the corresponding probabilities, $d_P=p_{P+}-p_{P-}$ and $S=p_{Z+}+p_{Z-}$. Then

$$
A=(S I+d_X X+d_Y Y+d_Z Z)/2,\qquad
V=\sqrt{d_X^2+d_Y^2},\qquad
R=\sqrt{V^2+d_Z^2}.
$$

The largest difference on the phase circle is $V$. The largest difference on the entire sector is $R$, the eigenvalue gap. Four preparations suffice in principle. The six give redundant checks that all three pair sums equal $S$.

**[P] A sharp check on surviving records.** After recording the binary outcome, try to identify which basis command was sent on equally likely $Z$ trials. Set $D=2\Pr(\mathrm{correct})-1$. The guess may use the outcome and everything that survives. For the same fixed meter,

$$
2|D|\le\sqrt{S^2-V^2}+\sqrt{(2-S)^2-V^2}
\le 2\sqrt{1-V^2}.
$$

For each outcome effect $B=A,I-A$, the two joint effects for the subsequent guess sum to $B$. Their difference is $\sqrt B K\sqrt B$ for a Hermitian contraction $K$ on the support, by dividing on both sides by $\sqrt B$. Its contribution to $2D$ is the trace pairing with $Z$. Optimizing $K$ gives $`\|\sqrt B Z\sqrt B\|_1`$. The latter matrix has determinant $-\det B$ and trace $\mathrm{Tr}(BZ)$. Its trace norm is $\sqrt{(\mathrm{Tr}B)^2-V^2}$ by the two eigenvalues. Both optima can be attained by applying $\sqrt B$ for the observed outcome and then measuring the sign of $\sqrt B Z\sqrt B$. Concavity in $\mathrm{Tr}B$ gives the last inequality.

| Binary meter effect | Branch gap | Phase gap | Best probability of recovering the branch |
| --- | ---: | ---: | ---: |
| $I/2$ | 0 | 0 | 1 |
| $(I+Z)/2$ | 1 | 0 | 1 |
| $(I+3X/5)/2$ | 0 | 3/5 | 9/10 |
| $(13I+12X)/28$ | 0 | 6/7 | 3/4 |

The third meter passes every classical mixture test on the two programs. It gives $4/5$ and $1/5$ on the two $X$ states. A perfect readable copy anywhere after the measurement would force $V=0$. This leaves $d_Z$ free. A controlled permutation that preserves the program therefore cannot by itself exclude a branch-dependent response. A phase-sensitive experiment requires coherent access to the whole encoded alternative, including any records that could distinguish the branches.

**Finite samples.** Preassign $N$ independent repetitions per setting, one fixed binary readout and a fixed subsequent guess on the basis trials. Include the two conditional frequencies of correct guesses alongside the six meter frequencies. With probability at least $1-\alpha$ all eight errors are at most $u=\sqrt{\log(16/\alpha)/(2N)}$. The log moment generating function of a centered Bernoulli trial starts at zero with zero slope and has second derivative at most $1/4$, the variance of a tilted Bernoulli. Exponentiating the sum and optimizing the tail bound gives $2e^{-2Nu^2}$ for each two-sided error. A union bound suffices. Inflate the errors on $R,V,D$ by $2\sqrt3 u,2\sqrt2 u,2u$ respectively. Drift, imperfect preparation and losses require separate bounds. No experimental counts are used here.

## Appendix. Recovering hidden changes that can persist forever

Let $H$ be one output entry in row $i$ of the difference between two runs, or a matrix element of the difference operator. The two runs must have equal material readings for every scan being compared. A single-grid null preparation does not ensure this. The following statements require observations at the indicated **translated** starts. They use sums before normalization.

**[P] Eight rectangles give the sharp bound.** Write $S_m(E)=1+E+\cdots+E^{m-1}$ for a forward sum. For each of the three tangential axes choose the interval of length $q+1$ starting at the site, or the interval of length $q$ starting one place later. Since

$$
\prod_{j\ne i}\big(S_{q+1}(E_j)-E_j S_q(E_j)\big)=1,
$$

the eight rectangular sums recover $H$ exactly, with no decay assumption. If each has magnitude at most $\delta$, then $|H|\le8\delta$. For $q\ge2$ this is optimal even for symmetric conserved fields and all translated rectangles of side lengths at least two. Take only $H_{00}=\delta f(x_1)f(x_2)f(x_3)$, independent of time, where $f(0)=2$, $f(\pm1)=-1$ and $f$ vanishes elsewhere. Every allowed interval has absolute sum at most one. The central value is $8\delta$.

**[P] Cubes alone.** For any nonempty finite list of widths at least two, the translated cubic sums determine every field exactly if and only if no set of at most three primes hits all the widths, meaning that every width has a divisor in that set. In particular three widths always fail, and four suffice precisely when pairwise coprime.

To prove sufficiency, for each subset of the list with gcd one, the sum polynomials $S_m$ in that subset have no common root. Their roots are precisely the nonidentity $`m`$th roots of unity. The polynomial Euclidean algorithm therefore expresses one as a linear combination of those sums with polynomial coefficients. Multiply these identities over all such subsets and independently over all three axes. In any expanded term, the widths whose sum factor is missing from a given axis have gcd greater than one if nonempty. Otherwise their own identity provided a factor. Choose one common prime for each nonempty missing set. As the three primes cannot hit the list, some width occurs on all axes in the term. That term is a polynomial in shifts times a measured cube. This argument uses finitely many shifts and works on nonperiodic histories too.

For necessity, take one spatial axis per covering prime $p_j$ with $z_j=\exp(2\pi i/p_j)$ and set unused $z_j=1$. Put $\phi=\prod_{j=1}^3 z_j^{x_j}$. Take only $`H_{00}=\mathrm{Re}\,\phi`$. This symmetric conserved field gives zero on every tested cube at every start. It also comes from **bounded periodic geometric steps**. Set $w=\sum_{j=1}^3(z_j-1)^2$. Each prime greater than two contributes negative imaginary part, while prime two contributes four, so $w\ne0$. Substitution in [the first-order geometric formula](FaceGeometry.md) gives exactly this field from $h=\mathrm{Re}(-\phi I/(2w))$, where $I$ is the ordinary four-by-four identity. The construction requires no constant source.

The appendix recovers entries of the difference under the specified observations. It does not require the two meters to agree, supply a calibrated physical charge degeneracy or establish which conditions hold in nature.

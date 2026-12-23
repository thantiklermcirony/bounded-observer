# What a detector can learn without reading either flavor

**R52 · Exchange, pressure fluctuations and a sharp parity test**  
[Independent calculation](check.py) · [Results](results.txt)

Two preparations of a finite fermionic lattice can have the same mean energy and mean pressure at every scale. They can even agree on the initial variance. **A difference in the fourth moment at launch can then reappear in the variance of the pressure.** Section 3 gives the coefficient, including a case in which the common expansion law drops out of it. Section 5 gives a separate operational result. With two perfectly delivered inputs and independent fair signs, a detector that cannot resolve flavor can tell whether the signs agree with optimal single-run success $3/4$. It cannot tell the absolute sign of either one.

All results here concern a finite model and specified measurement classes. No measured gravitational fluctuation is assumed.

## 1. Exchange changes the noise

Let $L_1,\ldots,L_N$ be orthonormal input orbitals in a $d$-dimensional one-body space, with projector $P$ onto their span. Each is occupied once with an orthogonal flavor $`s_j\in\{+,-\}`$. All other modes, including memories, start empty. The state is the normalized antisymmetric product of $L_j\otimes |s_j\rangle$. Evolution is the fermionic lift of a common one-body unitary $U\otimes I_2$. The Hamiltonian and propagator are independent of the string.

A Hermitian matrix $B$ on the orbital space gives a number-conserving observable

```math
 \widehat B=\sum_{a,b,f} B_{ab}\,c^\dagger_{af}c_{bf}.
```

Work in the input picture. For a physical probe $B_{\rm out}$ use $B=U^\dagger B_{\rm out}U$. Different probes may be pulled back from different times along the same evolution. Write $B_{ij}=\langle L_i|B|L_j\rangle$ for input matrix elements and $\sum_\times$ for the sum over $i$ with $s_i=+$ and $j$ with $s_j=-$, **once** per opposite pair. Let $\Delta$ denote the value for the chosen string minus the value when every flavor is $+$.

For Hermitian $B,C$ the mean and ordered connected covariance are

```math
 \begin{aligned}
 \langle\widehat B\rangle_s&=\mathrm{Tr}(P B),\\
 \langle\widehat B\widehat C\rangle_s-
 \langle\widehat B\rangle_s\langle\widehat C\rangle_s
 &=\mathrm{Tr}\big(P B(I-P) C\big)
   +2\mathrm{Re}\,\sum_\times B_{ij}\overline{C_{ij}} .
 \end{aligned}
```

In particular
$$
 \boxed{\Delta\mathrm{Var}(\widehat B)=2\sum_\times |B_{ij}|^2.} \tag{1}
$$

**Proof.** Acting on a Slater determinant, a quadratic operator produces its expectation times the original state and a sum of orthogonal single replacements into unoccupied modes. Take the inner product of the replacements produced by $B$ and $C$. Each particle can enter the initially empty orbital space. It can also enter another occupied orbital in its own flavor precisely when the other particle has the opposite flavor. Pairing the two orders of each such replacement gives the displayed real term. This also proves the generalization to arbitrary unit flavor vectors $f_i$. In the ordered sum over all $i,j$, the factor multiplying $B_{ij}C_{ji}$ is then $1-|\langle f_i,f_j\rangle|^2$.

Consequently the **commutator expectation is unchanged**. The difference of the symmetrized covariance matrices is positive semidefinite for any list of probes, by applying (1) to real linear combinations. A given cross-covariance may have either sign. This distinction applies to a specified collection of quadratic stress probes as well as to particle numbers. It requires no joint probability law for incompatible measurements.

A ring illustrates the size of the effect. On the filled input block take $R=3I+(T+T^\dagger)/2$, with $T$ the cyclic shift on $N\ge3$ cells and no coupling outside this block. Then $\langle\widehat R\rangle=3N$ and $\mathrm{Var}(\widehat R)$ is **half the number of bonds with unequal neighbors**. The alternating eight-site string has variance 4 and the uniform string has zero. The variance of the spatial average $\widehat R/N$ divides these values by $N^2$.

## 2. The first moment that can distinguish a string

For a fixed $B$ let $r$ be the least positive integer such that some $`(B^r)_{ij}\ne0`$ across the opposite-sign cut. Use powers of the **full matrix before compression**, so that empty orbitals can mediate the connection. If no such power occurs through $d-1$, Cayley–Hamilton gives $r=\infty$.

* At $r=\infty$ the full probability distribution of $\widehat B$ agrees with the uniform preparation.
* At finite $r$ every moment of order below $2r$ agrees. At order $2r$ the raw moment and cumulant gaps coincide and are strictly positive,

```math
 \boxed{\Delta\kappa_{2r}(\widehat B)
 =\Delta\langle\widehat B^{2r}\rangle
 =\binom{2r}{r}\sum_\times |(B^r)_{ij}|^2.} \tag{2}
```

**Proof.** For real $x$, compress $e^{xB}$ to the inputs, ordered by flavor, and write it as

```math
 K(x)=\begin{pmatrix} A & C\\ C^\dagger & D\end{pmatrix}>0.
```

The exponential of the quadratic sum applies $e^{xB}$ to every particle. The overlap of two antisymmetric products is the determinant of their overlap matrix, by expanding the permutations. Thus the moment generating functions for the uniform and split preparations are $\det K$ and $`\det A\,\det D`$ respectively. This is the finite pure-state version of a standard determinant method in fermionic counting statistics. See [Klich, *Full Counting Statistics*](https://arxiv.org/abs/cond-mat/0209642).

The difference of their logarithms, split minus uniform, is
$$
 -\log\det(I-D^{-1/2} C^\dagger A^{-1} C D^{-1/2}).
$$
Both diagonal blocks start at the identity. The first nonzero term in $C$ is $`x^r(B^r)_{+-}/r!`$. The log difference therefore begins with $`x^{2r}\|(B^r)_{+-}\|_{\rm HS}^2/(r!)^2`$. This proves (2). If $C$ vanishes identically the generating functions agree, which fixes the distribution in finite dimension. A string with an empty sign class is covered trivially.

For a single projector $B$, $B^2=B$, so variance agreement with the uniform input already implies equality of its full count distribution. For a hopping operator on a path with only the two endpoints occupied and $r$ unit links, the first gap is at order $2r$. On three orbitals with the middle one empty, **both variances agree and the fourth moment differs by 6**.

## 3. From a hidden high moment to pressure noise

Assume dimensionless proper time $\sigma$, a common smooth positive scale $b(\sigma)$ with $b(0)=b_0$, and
$$
 i U_\sigma=(M+R/b)U,\qquad U(0)=I.
$$
Here $M,R$ are fixed positive semidefinite Hermitian matrices. In a homogeneous volume $Nv_i b^3$, with energy unit $H_0$, variation of this energy with volume at fixed state gives the isotropic pressure operator

```math
 \widehat p(\sigma)=\frac{H_0}{3Nv_i b(\sigma)^4}\,\widehat{R_\sigma},
 \qquad R_\sigma=U^\dagger R U .
```

The subscript on $R_\sigma$ denotes the evolved observable. It is not a derivative. This scale variation supplies only the spatial trace of stress. Define the scaled pressure variance gap
$$
 V(\sigma)=\left(\frac{3Nv_i b(\sigma)^4}{H_0}\right)^2
                 \Delta\mathrm{Var}(\widehat p(\sigma)).
$$

**First nontrivial case.** Suppose $MP=0$ and $R_{ij}=0$ across the chosen cut. Then

```math
 V(\sigma)=\frac{2\sigma^4}{b_0^2}\sum_\times |(RMR)_{ij}|^2+O(\sigma^5). \tag{3}
```

Indeed, $\partial_\sigma R_\sigma=iU^\dagger[M,R]U$. The first derivative compresses to zero at launch. The second compresses to $-2 P R M R P/b_0$ by expanding the double commutator. Apply (1).

If every empty mode has the same rest coefficient $m>0$, so $M=m(I-P)$, the cross block of $RMR$ equals $`m(R^2)_{+-}`$ since $PRP$ is block diagonal in the input signs. Equations (2) and (3) give
$$
 \boxed{ V(\sigma)=\frac{m^2\sigma^4}{3b_0^2}
                   \Delta\kappa_4(\widehat R)+O(\sigma^5).} \tag{4}
$$
An initial fourth cumulant difference fixes the leading pressure variance difference even when the expansion is self-consistent. Only the initial scale enters this coefficient. It vanishes when the two preparations have the same fourth cumulant under these hypotheses.

**Higher orders.** Keep $M=m(I-P)$ and take $r\ge2$ from section 2 with $B=R$. For even finite $r$,

```math
 \boxed{
 V(\sigma)=\frac{8m^2\,\sigma^{2r}}{(2r)!\,b_0^{2r-2}}\,
               \Delta\kappa_{2r}(\widehat R)+O(\sigma^{2r+1}).
 } \tag{5}
```

For odd $r\ge3$ the coefficient at $2r$ cancels and $V(\sigma)=O(\sigma^{2r+2})$. For $r=\infty$ the gap stays zero at every time.

**Proof.** Write $`\mathrm{ad}_A B=[A,B]`$. The first differentiation gives $im U^\dagger [R,P] U$. At derivative order $k$ each term has at most $k$ factors $R$. In the compressed cross block, any product with fewer than $r$ such factors vanishes. Inserting the intervening projectors $P$ splits it into factors $P R^\ell P$ with $`\ell<r`$, each block diagonal. The identity part of $M$ drops out of commutators.

At order $r$, every remaining differentiation must supply another $R$ from the Hamiltonian. Differentiating a scale coefficient instead would give too few factors. The surviving expression at launch is the cross block of

```math
 i^r m b_0^{1-r} P\,\mathrm{ad}_R^r(P)\,P .
```

The binomial expansion has only the two endpoint terms left across the cut, with combined multiplier $1+(-1)^r$ on $`(R^r)_{+-}`$. Square the Taylor coefficient using (1) and substitute (2). For $r=\infty$ the spans of the $R$ powers of the two input classes are orthogonal by taking inner products. They are invariant under $R$ and $P$, hence under the entire evolution. This last argument does not require analytic time dependence.

**Scope for gravity.** On any prescribed history, every quadratic mean is the same for all strings. A unique coupled expansion driven only by these means with common initial data therefore gives the same history. An additional law sensitive to stress covariances could encounter different input statistics. Whether any metric measurement resolves these differences requires a specified response, smearing, noise and backreaction law. For the distinction between mean sourcing and a stress noise kernel see [Hu and Verdaguer, *Stochastic Gravity*](https://arxiv.org/abs/gr-qc/0307032). The finite lattice does not derive that theory or a quantization of gravity.

## 4. A six-orbital example

On sites $0,\ldots,5$ let $J$ have only adjacent hoppings $J_{\ell-1,\ell}=J_{\ell,\ell-1}=\sqrt{\ell(6-\ell)}$, $1\le\ell\le5$. Occupy $0,2,4$. A positive radiation matrix is $R=aI+gJ$ with $a\ge5|g|$. To see the norm bound, restrict five binary systems to their permutation-symmetric subspace. In the basis of normalized sums at fixed numbers of ones, the sum of the five bit flips has exactly these matrix elements by counting neighbors. Its norm is 5. The scalar shift adds a constant on the fixed-particle sector.

For $\widehat J$ every launch variance is 35. The two adjacent input pairs couple through one vacant orbital apiece, with squared amplitudes of $J^2$ equal to 40 and 72. The nonadjacent pair has zero amplitude at this order. Thus the **fourth cumulant alone** separates all eight preparations up to the unavoidable simultaneous flip.

| Representative | Fourth cumulant gap of $\widehat J$ | Leading coefficient of $V(\sigma)$ in units $m^2g^4\sigma^4/b_0^2$ |
|---|---:|---:|
| $+++$ | 0 | 0 |
| $++-$ | 432 | 144 |
| $+-+$ | 672 | 224 |
| $+--$ | 240 | 80 |

The final column uses $M=m(I-P)$ and (4). These are population statistics that would require repeated preparations to estimate. The finite open chain is an algebraic example. A periodic homogeneous instance instead uses one $L_j$ and one $S_j$ per cell on a ring of at least three cells, equal hoppings $g$ from $S_j$ to both $L_j$ and $L_{j+1}$ and a scalar diagonal $a\ge2|g|$. Then $\Delta\kappa_4(\widehat R)$ is $6g^4$ times the number of unequal neighboring pairs. Individual positions need not be recoverable.

## 5. A sharp two-output test without a flavor reference

Let $u_k=U L_k$ and $w$ be a normalized mode available to the receiver. The flavor-summed occupation $N_w$ takes values $0,1,2$. Define
$$
 q_k=|\langle w|u_k\rangle|^2,\qquad
 p_\pm=\sum_{k:s_k=\pm}q_k,\qquad p=p_++p_-\le1 .
$$
Its law in order $0,1,2$ is
$$
 (1-p+p_+p_-,\quad p-2p_+p_-,\quad p_+p_-).
$$
Indeed the occupied blocks in the two flavors give independent Bernoulli counts with parameters $p_+,p_-$. This follows by putting $e^{x|w\rangle\langle w|}=I+(e^x-1)|w\rangle\langle w|$ into their two determinants.

Let all input signs be independent and fair. Guess **equal** for the pair $i,j$ on one count and **different** otherwise. Since $`p_+p_-=\sum_{k<l}q_kq_l\,1_{s_k\ne s_l}`$, conditioning on the pair parity changes only its own term in the mean of this expression. The exact success is
$$
 P_{\rm ok}=\tfrac12+q_i q_j .
$$

Suppose two orthonormal output ports $a,b$ receive their intended inputs with probabilities $\eta_i=|\langle a|u_i\rangle|^2$ and $\eta_j=|\langle b|u_j\rangle|^2$. Choose $w=(a+\zeta b)/\sqrt2$ with $\zeta$ uniformly among $1,i,-1,-i$. No input phase calibration is needed. Then
$$
 \boxed{\tfrac12+\frac{\eta_i\eta_j}{4}\ \le\
           \mathbb E_\zeta P_{\rm ok}\ \le\ \tfrac34 .} \tag{6}
$$
To prove the lower bound write the amplitudes in the two ports as $(A,B)$ for input $i$ and $(C,D)$ for input $j$. Four-phase averaging gives
$$
 4\mathbb E_\zeta q_iq_j
 =|AC|^2+|AD+BC|^2+|BD|^2
 \ \ge\ |AD|^2+|BC|^2+(|AC|-|BD|)^2 .
$$
The first inequality in (6) is tight for independent losses into inaccessible empty modes without cross-talk. The upper bound follows already from $q_i+q_j\le1$.

**Optimality even with all outputs.** Allow any single-preparation measurement invariant under common flavor rotations, including many-body effects. Pull its effect for guessing equal back through $U$ and compress onto the one-particle-per-input subspace. In a fixed orbital order this subspace is a tensor product of flavor doublets. Averaging over all spectator signs gives their maximally mixed state. The resulting two-input effect still commutes with common rotations. It is scalar on each of the symmetric triplet and antisymmetric singlet. For example, commuting with the collective diagonal and raising and lowering spin operators forces the three triplet coefficients to coincide and leaves the invariant singlet unmixed.

Call these two probabilities of guessing equal $t$ and $s$. Equal inputs are entirely triplet, while opposite inputs have weight $1/2$ in each sector. The average success is $1/2+(t-s)/4\le3/4$. Perfect delivery attains it via (6). The bound assumes independent fair spectators, no supplied flavor reference and a single preparation. A known reference sign changes the information available. Simultaneously reversing every sign leaves the statistics of every invariant measurement unchanged.

In a separate transfer example, $U=\exp(-i\theta J)$ from section 4 mirrors all orbitals at $\theta=\pi/2$ since the five commuting bit flips then reverse every bit up to a phase. The two ports 5 and 3 receive the inputs at 0 and 2. The test attains $3/4$. This choice is pure hopping, separate from the massive evolution used for (4).

## 6. When even higher correlations cannot reveal a sign pattern

Fix a family $\mathcal B$ of Hermitian one-body probes in the input picture. Consider the algebra generated by their many-body sums, including ordered products and their adjoints. A string agrees with the all-equal preparation on **every** expectation in this algebra if and only if
$$
 \langle L_i| B_1\cdots B_k |L_j\rangle=0
 \quad\text{for every opposite pair and every word in }\mathcal B . \tag{7}
$$
This algebraic statement does not assume that arbitrary ordered products can be realized by a given apparatus.

**Sufficiency.** The spans of all words applied to the two input classes are orthogonal by (7), since adjoints reverse words. Each is invariant under every Hermitian generator and therefore reducing. Swapping the flavors only on the minus span commutes with the probes and converts the uniform state into the chosen one. Independent disconnected cells with strictly cell-preserving probes hide every string in this sense.

**Necessity.** For complex parameters let $G=\prod_\ell e^{z_\ell B_\ell}$. The positive probe obtained by taking the corresponding product of many-body exponentials and multiplying on the left by its adjoint belongs to the finite-dimensional algebra. It acts on Slater products by applying $G^\dagger G$ to each orbital. Equality of expectations gives equality of the two determinants of section 2 for the compression of $G^\dagger G$. The Schur complement of a positive definite matrix gives equality only for zero cross block. Differentiate this block at zero with respect to each $z_\ell$, using $`\partial_z=(\partial_{\mathrm{Re}\,z}-i\partial_{\mathrm{Im}\,z})/2`$ to kill the conjugate factors. This extracts exactly the ordered word in (7).

A pair of bond probes on the three-orbital path illustrates why testing them one at a time can miss information. Each separate bond has identical counting statistics for the two endpoint preparations. With $X,Y$ the left and right hopping sums, $\langle Y X^2 Y\rangle$ is 0 for equal signs and 2 for opposite signs. The two-step word links the endpoints.

For all one-body probes supported inside a region at one time, every string is hidden exactly when at most one input packet has nonzero projection there. If two reach the region, a mode $w$ there can have nonzero overlap with both, since the union of two proper orthogonal hyperplanes cannot fill the region. Equation (1) then distinguishes a split pair from the uniform string. A tiny nonzero tail may give arbitrarily little practical information. Access to a coherent superposition of two ports also requires physically combining them. The criterion provides no instantaneous communication channel.

## 7. Reproduction

Run **python -B check.py** with NumPy and assertions enabled. The [transcript](results.txt) uses signed occupation-bit operations to construct states and many-body operators independently of the compression formulas. It checks complex ordered covariances and determinant moments, endpoint paths through moment order ten, and the Taylor coefficients of the pressure numerator by evolving the full Fock state with $1/b=1-\sigma/3$ near zero. The test drops scalar energy shifts where they produce only a common phase or a constant offset. It also enumerates every six-orbital input, the four detector phases and all 256 ring strings. Numerical tests support the algebra on these examples. They supply no empirical test of the gravitational model.

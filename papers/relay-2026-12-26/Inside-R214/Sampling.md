# Counting and reconstructing fields from one end of a chain

**Daniel John Murray · The Bounded Observer · R214 · Analytical draft for review**

[Guide](README.md) · [Geometry from four powers](Chain.md) · [Numerical experiment](chain.py) · [Two sampling intervals](alias.py) · [Formal lemmas](Sampling.lean)

Take a finite chain of real scalar waves. Excite the first field. Listen only to that field at one position, after preparing a known spatial pattern. In the exact experiment below this tells us the chain length, all the propagation matrices, the diagonal mass terms and the strengths of all links up to signs of field coordinates. **No upper bound on the number of fields has to be supplied.**

What makes the count possible is positivity. A particular difference of time samples converts the signal into a sum with positive weights. A missing mode cannot cancel another one in the resulting rank test.

The assumptions carry real weight. Each field has a constant normalized principal matrix from [Chain](Chain.md). The coupling is a constant positive definite tridiagonal mass-squared matrix $M$ with every adjacent entry $g_i\ne0$. The first field is at the end. Prepare zero displacements everywhere, a velocity pattern in that field alone and zero velocities elsewhere. There are no further interactions. A linearized theory around a stable constant background can furnish this system if its kinetic and Hessian matrices have exactly this form. Finite-amplitude departures from that linearization require new error estimates.

## 1 · What reaches the microphone?

At a spatial label $k$ use real cosine and sine velocity patterns to synthesize $e^{ik\cdot x}$. In two reproducible trials the complex endpoint reading at $x=0$ is $y(t)$. For any finite time interval the plane preparation can be cut off beyond the dependence domain, given a large enough region. An ideal full plane evolution is convenient for analysis. A lab with no upper speed bound needs an additional way to check its aperture.

Put $a_i(k)=-2 A_i^{0j}k_j$, $b_i(k)=-A_i^{jl} k_j k_l$ with spatial indices. Write $D=\mathrm{diag}(a_i)$, $L=M+\mathrm{diag}(b_i)>0$. The complex vector of displacements satisfies

$$
 U''-iD U'+L U=0,\qquad U(0)=0,\qquad U'(0)=e_1,\qquad y=e_1^T U .
$$

Use the quadratic matrix polynomial and endpoint rational function

$$
 C(r)=r^2I-rD-L,\qquad H(r)=e_1^T C(r)^{-1}e_1 .
$$

There are exactly $2n$ distinct real nonzero roots of $\det C$. For a complex kernel vector $z$ the scalar equation is $Nr^2-dr-l=0$ with $`N=z^*z>0`$, $`d=z^*Dz`$ real and $`l=z^*Lz>0`$. Its roots are real, opposite in sign. At each root, tridiagonal recursion determines all components from the first, which cannot vanish. The kernel is one-dimensional. The derivative restricted to that kernel is $2Nr-d$ with the sign of $r$ since $r(2Nr-d)=Nr^2+l>0$. In a basis beginning with a unit kernel vector the determinant derivative is this nonzero derivative times the nonsingular complementary determinant. This also shows that the residue is

$$
 R_r=\frac{|z_1|^2}{2Nr-d},\qquad rR_r>0 .
$$

All modes are visible. Resolving the full matrix inverse into its simple poles, its expansion $I/r^2+O(r^{-3})$ shows the sum of the residue matrices is zero and their first moment is $I$. Each residue has range in the corresponding kernel. Hence the mode sum solves the initial problem and

$$
 H(r)=\sum_\omega\frac{R_\omega}{r-\omega},\qquad
 y(t)=\frac1i\sum_\omega R_\omega e^{i\omega t}.
$$

In particular $y(-t)=-\overline{y(t)}$. The signs in these formulas use $e^{i\omega t}$ and both real preparations. A single power spectrum without phase can discard essential information.

## 2 · Count without an assumed chain length

First assume a common upper frequency bound so $|\omega h|<\pi$ for every admissible mode at this input. With $y_j=y(jh)$ set

$$
 m_j=(y_{j+1}-y_{j-1})/2
 =\sum_\omega W_\omega z_\omega^j,\quad
 W_\omega=R_\omega\sin(\omega h)>0,\quad z_\omega=e^{i\omega h}.
$$

Here $m_0=\Re y_1$ and $m_{-j}=\overline{m_j}$. Form $`T_s=(m_{j-i})_{0\le i,j<s}`$. For any coefficient vector $c$,

```math
 c^*T_s c=\sum_\omega W_\omega\,|p(z_\omega)|^2,\qquad
 p(z)=\sum_{j<s}c_j z^j.
```

A nonzero polynomial of degree below $2n$ cannot vanish at all $2n$ distinct phases. Thus $T_s$ is positive definite through size $2n$. Its first singular size is $2n+1$, and its null polynomial is the monic product of the linear factors up to normalization. The largest needed lag is $2n$, so the test uses $y_0,\ldots,y_{2n+1}$. Solve the Vandermonde system for the weights, unwrap the phases on $(-\pi,\pi)$ and divide by $\sin(\omega h)$ to recover the residues. This is the positive Toeplitz moment argument. See [Yang and Xie](https://arxiv.org/abs/1605.02431) for general Vandermonde decomposition.

This proves a stopping rule in exact arithmetic. It also excludes a longer chain in this class with the same samples and the same frequency ceiling. An optional independent check uses the ordinary exponential recurrence with $4n$ samples and known $n$, as in [the classical Prony construction](https://num.math.uni-goettingen.de/~gplonka/pdfs/general-Prony-revised-sw.pdf#page=4).

## 3 · Recover the ordered dynamics

For the tail beginning at field $i$ let $H_i$ be its analogous endpoint function. By eliminating the rest of the tridiagonal system,

$$
 1/H_i=r^2-a_i r-(M_{ii}+b_i)-g_i^2 H_{i+1}.
$$

At the last site the tail term is absent. Since $H_{i+1}=r^{-2}+O(r^{-3})$, polynomial division gives $a_i$ and $M_{ii}+b_i$ directly. The negative remainder has leading coefficient $g_i^2$ at order $r^{-2}$. Divide by that coefficient to obtain the next rational function. The signs of the links can be changed by reflecting individual hidden fields, so take positive signs. This is a quadratic version of recursive endpoint spectral inversion. For the standard Jacobi problem see [Gesztesy and Simon](https://authors.library.caltech.edu/records/zvw7k-jcq35).

Repeat at $k=0$ and the six labels of [Chain §4](Chain.md). The zero label gives the diagonal of $M$, three basis labels give linear and diagonal spatial terms, and three sums give the off-diagonal terms. The link magnitudes must be identical across all labels. These seven experiments reconstruct the ordered normalized dynamics. They use the known launch condition. The passive swap ambiguity in [Interaction §3](Interaction.md) allowed the initial hidden field to change between models.

## 4 · A second route using frequencies alone

For a test of shared geometry without extracting residues or ordering the fields, take the spectra for $k,2k,3k$. At scale $s$ divide the measured frequencies by $s$. Their polynomial is

```math
 \det\!\left(r^2 I-rD(k)-\mathrm{diag}(b_i(k))-xM\right),
 \qquad x=s^{-2}.
```

In the coefficient at depth $j$ below the leading power a term with $x^l$ consumes at least $2l$ powers of $r$. Its degree in $x$ is at most $\lfloor j/2\rfloor$. Newton's recurrence gives the same bound for the $`j`$th sum of powers $T_j(x)$ of the scaled frequencies. In particular the first four sums have degree at most two. **Finite scales give the exact principal moments** by

$$
 S_j=T_j(0)=\tfrac1{24}T_j(1)-\tfrac{16}{15}T_j(1/4)+\tfrac{81}{40}T_j(1/9).
$$

At $x=0$ the polynomial factors into the independent principal quadratics. This removes the entire mass matrix without knowing any of its entries. For errors in the three moment sums bounded by $\epsilon$ the extrapolation adds at most $47\epsilon/15$. Apply [the residual test](Chain.md) to the six labels. This needs all modes with multiplicity. Frequencies of selected bright peaks alone do not meet that premise.

The limiting factors can coincide while the finite-frequency modes are all distinct. Thus simply counting resolved frequencies or comparing finite phase velocities can give the wrong answer about a shared front.

## 5 · Removing the frequency ceiling at an idealized cost

Instead of point samples take exact integrals $`J(t)=\int_0^t y(s)\,ds`$ at a finite set of times. Use intervals $h,l>0$ with irrational ratio. Negative-time values follow from $J(-t)=\overline{J(t)}$. Define

```math
 m(t)=\tfrac12\sum_{\tau\in\{h,l\}}\big[J(t+\tau)+J(t-\tau)-2J(t)\big].
```

Then

$$
 m(t)=\sum_\omega W_\omega e^{i\omega t},\qquad
 W_\omega=\frac{R_\omega}{\omega}[2-\cos(h\omega)-\cos(l\omega)]>0 .
$$

The bracket cannot vanish for a nonzero frequency. Apply the positive rank test separately to $m(jh)$ and $m(kl)$ using exact integrals. Coincident phases on a grid add positive weights. This determines the two distinct phase lists $z_a,w_b$ of lengths $d_1,d_2$. Obtain the mixed values

```math
 m(jh+kl)=\sum_{a,b} z_a^j W_{ab} w_b^k,\qquad
 0\le j<d_1,\quad 0\le k<d_2 .
```

The two Vandermonde matrices are invertible. A positive entry is an occupied pair. No two distinct real frequencies share the pair because their difference would be a common integer multiple of $2\pi/h$ and $2\pi/l$. Hence each pair identifies a unique real frequency. Under exact consistency one can enumerate the integer lifts of the first phase until the second agrees. We then know each residue and count the occupied pairs to obtain $2n$.

The price is exact clock ratios, exact integration, exact support decisions and no uniform bound on the search for a lift. This is injectivity for an ideal measurement. Arbitrarily high frequencies can come arbitrarily close on both grids. Already a single oscillator at frequency $L$ gives $|y|\le1/L$ and $|J|\le2/L^2$. There is no uniformly stable removal of the ceiling by this argument.

## 6 · What remains valid at finite precision?

If measured lag errors have modulus at most $\epsilon$, then $`|c^*(\widehat T_s-T_s)c|\le\epsilon\|c\|_1^2`$. Thus a least eigenvalue of $\widehat T_s$ greater than $s\epsilon$ proves at least $s$ distinct occupied phases. For any chosen polynomial the total true weight on phases satisfying $|p(z)|\ge\delta>0$ is bounded by

```math
 \frac{c^*\widehat T_s c+\epsilon\|c\|_1^2}{\delta^2}.
```

The measured matrix here uses conjugate lags so that the numerator is real. This bounds spectral weight, with no count inferred for arbitrarily weak modes. At a fixed finite set of observations one can append a new field with a sufficiently small nonzero link and leave all readings arbitrarily close, by continuity of the matrix exponential as the link goes to zero. Choose a positive tail mass and slack in any frequency ceiling. The positive-definite condition persists. A precision-independent finite exclusion of all longer chains therefore fails. [Sampling.lean](Sampling.lean) verifies the projected pole signs, support inequalities and three-scale algebra. The spectral argument and rank proof are on paper.

## 7 · Replays

* [chain.py](chain.py) computes the forward signal by matrix exponentials in 70-digit arithmetic. It tests three fields, $M_{ii}=2,3,4$, $g_1=0.8,g_2=0.7$, $a_i(k)=(0.12,-0.08,0.10)\cdot k$, and the two spatial examples of [Chain §4](Chain.md). At the largest label used, $|a_i|\le0.66$ and the maximum row sum of $L$ is at most $29$. The projected root equation gives $|\omega|<6$, safely below $\pi/0.4$. The simulation uses an initial velocity pattern in field one alone.
* Eight complex samples beginning at zero suffice for the algorithm to infer three fields. The next ten samples are held out from this solve. The independent recurrence uses twelve samples. Seven patterns determine the ordered model. The reconstructed solution predicts a separate direction $(-1,1,2)$ to better than $10^{-30}$ in this synthetic high-precision example. Eighteen nonzero patterns give the independent moments test. [Recorded results](chain.txt)
* With additive deterministic perturbations of order $10^{-7}$ at $k=(0,3,3)$ the short recurrence gives maximum frequency error 4.51. A 512-sample least-squares recurrence still has error 0.0831. A rank-six shifted Hankel fit on the same long series gets below $10^{-5}$. It uses the true rank. For the method see [Hua and Sarkar](https://intra.ece.ucr.edu/~yhua/MPM.pdf). This one example supplies no general noise tolerance.
* [alias.py](alias.py) builds a tridiagonal positive matrix by orthonormalizing $1,x,x^2$ over three equally weighted squared frequencies. At zero spatial label they are the squares of $1,\sqrt2,1+\sqrt2$. The intervals are $2\pi$ and $2\pi/\sqrt2$. Each grid sees only three distinct phases. Mixed integral readings recover all six signed frequencies and residues in the numerical example. [Recorded results](alias.txt)

The numerical routines use small thresholds in place of exact zero tests. They illustrate the algebra. They give no general guarantee of exact field counting on experimental data.

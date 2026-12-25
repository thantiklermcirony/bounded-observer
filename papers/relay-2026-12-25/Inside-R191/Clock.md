# From an admissible origin to motion and a spectral instrument

**Daniel John Murray · The Bounded Observer · R191**

[Guide](README.md) · [Finite theorem](Main.md) · [Computation](origins.py) · [Independent wave calculation](Field.md)

## 1. The clock premise

We assume a family of coherent advances $a(t)$ for nonnegative real elapsed labels, with $a(0)=1$ and concatenation $a(s+t)=a(s)a(t)$. It is enough that concatenation holds in the reconstructed matrices. For $u=a(s+t),v=a(s)a(t)$, this has a return-only test

```math
 W(u^*u)+W(v^*v)-2\Re W(u^*v)=0 .
```

The left side is the squared Hilbert–Schmidt distance. Assume only $`W(a(t)a(t)^*)\to n`$ and $\Re W(a(t))\to n$ as $t\downarrow0$. The same distance test to the identity gives continuity at zero. We have assumed an additive, stationary clock parameter. This leaves open the physical construction and synchronization of clocks.

**Theorem.** For a nonempty finite record satisfying the exchange law under these conditions, the following are equivalent.

1. The normalized new starting weights obey the exchange law at a sequence of positive durations tending to zero.
2. Every duration has zero defect.
3. For some real $d$ and Hermitian $X$, the represented advances are $A(t)=e^{dt}e^{-itX}$.
4. After normalization, every starting weight is unchanged on all subsequent tests.

**Proof.** The matrices tend to $I$, hence are invertible for short steps. Every longer step is a power of a short one, hence invertible too. Extend by inverses to negative labels. This gives continuity everywhere by multiplication. The defect tends to zero. By the [gap](Main.md), along the sequence all sufficiently short advances have zero defect, so they are proportional to unitaries. For each $t$ approximate it by an integer multiple of each of these steps, with rounding error at most one step. Products and invertible limits preserve the property. This proves 1 implies 2.

To see the generator explicitly, $`J_h=\int_0^h A(u)\,du`$ is invertible for small $h>0$ since $J_h/h\to I$. The identity $`A(t)J_h=\int_t^{t+h}A(u)\,du`$ implies differentiability. Differentiating composition at zero gives $A'(t)=A(t)G$ and hence $A(t)=e^{tG}$. With $A(t)A(t)^\dagger=c(t)I$, differentiation at zero gives $G+G^\dagger=2dI$ for a real scalar $d$. Put $X=i(G-dI)$. This proves 3. Cyclicity proves 4, which gives 1. No inverse physical journey, negative elapsed time or differentiability of a dial was assumed.

This finite-dimensional derivation starts with the programme's particular exchange law. Other reconstructions have different premises, for instance [Chiribella, D'Ariano and Perinotti](https://arxiv.org/abs/1011.6451) use an operational framework with purification. We make no claim of priority or minimality.

### What two durations really buy

Two exact zero defects at durations of irrational ratio suffice. The subgroup of their integer sums and differences has arbitrarily small positive members by placing fractional parts into arbitrarily fine bins and subtracting two in one bin. Apply the same approximation proof. Admissibility and the strict gap test at those two durations imply the required zeros.

Commensurate samples can fail. With $`S=\begin{pmatrix}1&b\\0&1\end{pmatrix}`$, $b\ne0$, take

$$
 A(t)=S\ \mathrm{diag}(1,e^{2\pi i f t})\ S^{-1}.
$$

For integer $f$ the samples at 1 and 2 are identities. At $1/(2f)$ the off-diagonal entry is $-2b$ and the defect is positive. Even the pair $1,\sqrt2$ has no uniform finite-precision guarantee for unbounded $f$. There are integers $f$ with $f\sqrt2$ arbitrarily close to an integer by the same bin argument. Exact admissibility or independently bounded dynamics matter.

## 2. An alternative using only return strength

Continuity and composition alone already gave $G$, without admissibility. Write $G=B-iX$ with $B,X$ Hermitian, $d=\mathrm{tr}(B)/n$, $c(t)=\mathrm{tr}(A(t)A(t)^\dagger)/n$. Differentiate twice under the finite trace, using cyclicity to cancel the commutator. This gives $c'(0)=2d$, $c''(0)=4\mathrm{tr}(B^2)/n$ and

$$
 \kappa=(\log c)''(0)=\frac4n\mathrm{tr}[(B-dI)^2]
    =\lim_{t\downarrow0} D(t)/t^2 .
$$

The last equality follows by expanding $A(t)A(t)^\dagger/c(t)-I=2t(B-dI)+O(t^2)$ before squaring. Thus zero curvature is equivalent to the conclusions of the theorem. This is an alternative diagnostic with an exact derivative, independent of the new-origin premise.

For $n>1$ the largest absolute eigenvalue of $B-dI$ is at most $\delta=\sqrt{(n-1)\kappa}/2$. The other $n-1$ eigenvalues have to sum to its negative, so their squared sum is at least its square divided by $n-1$. In the frame rotating with $e^{-itX}$ the remaining generator is a unitary conjugate of $B-dI$. Iterating the integral equation bounds the operator norm error by the exponential series without its constant term,

```math
 \|e^{-dt}A(t)-e^{-itX}\|\le e^{t\delta}-1 .
```

This is attained with $X=0$ and the diagonal deviations $\delta,-\delta/(n-1),\ldots,-\delta/(n-1)$. For $n=1$ the error is zero. Data at finitely many small times need a bound on the derivative remainder to certify any upper bound on $\kappa$.

## 3. Where the spectrum in R190 comes from

Assume a reusable preparation $`e=e^*=e^2`$ with $W(e)=1$. Then $Q(e)$ projects onto a unit vector $u$. Use journeys $b_j$ to make columns $v_j=Q(b_j)u$ of $V$. The normalized two-path return table is

```math
 K_{ij}(t)=W(e b_i^* a(t)b_j e)/\sqrt{c(t)}
           =v_i^\dagger e^{-itX}v_j .
```

At zero, $K(0)=V^\dagger V$ measures the input metric. Relative phases require a coherent reference. Without a rank-one launch the trace still makes a matrix of amplitudes in operator space, with left multiplication by $X$. The frequencies are unchanged but the state multiplicities, purity and available preparations can differ.

Here is one explicit instrument. Give each return of duration $t$ the scalar tag $e^{ist}$, discount at a fixed positive rate $\eta$ and add coherently. The phase is the continuous unit-modulus character of concatenated durations with angular frequency $s$ in the chosen units. Locally unwrap its phase around zero, where additivity and continuity give a linear function, then subdivide for long durations. How a physical dial realizes this frequency remains an instrument condition. For $z=s+i\eta$,

```math
 F(z)=i\int_0^\infty e^{izt}K(t)\,dt
     =V^\dagger(X-zI)^{-1}V .
```

Diagonalize $X$ and integrate each scalar exponential to obtain the equality. A finite recording time $T$ costs at most $`\|V\|^2e^{-\eta T}/\eta`$ in operator norm. A uniform amplitude error $\epsilon$ on the retained interval costs at most $\epsilon(1-e^{-\eta T})/\eta$. For $s$ a distance $g>0$ from every visible level, replacing $F(s+i\eta)$ with $F(s)$ costs at most $`\|V\|^2\eta/g^2`$. The undamped integral need not converge on the real axis. Small damping and long recordings compete.

An equivalent randomized calculation uses an exponential waiting time of rate $\eta$ and averages $i e^{ist}K(t)/\eta$ for each fixed $s$. This assumes access to complex amplitudes and independently sampled durations. For unit input columns and exact complex data its root mean square sampling error per entry after $M$ independent samples is at most $1/(\eta\sqrt M)$. Detector noise requires a separate estimate.

**A check shared by two experiments.** With $Y(z)=(X-zI)^{-1}V$,

$$
 \frac{F(z)-F(w)^\dagger}{z-\bar w}=Y(w)^\dagger Y(z).
$$

The assembled Gram matrix is positive with rank at most $n$. Its rank over all frequencies equals the dimension of the span of all spectral projections applied to the columns, by partial fractions. Distinct poles have positive semidefinite weights in the convention $1/(\lambda-z)$. Conversely any such finite sum is realized by factoring the weights as $V_\lambda^\dagger V_\lambda$ and stacking those columns under the block diagonal generator $\oplus_\lambda\lambda I$. Minimum dimension equals the sum of the ranks of the weights. Zero weights are invisible.

For the scalar convention of R190, untwisted evolution uses $X$ with phase $e^{-itX}$. If the laboratory advances with $h=E I-X$ instead, the complex conjugate of the scalar return with the known reference phase removed gives the required sign. In matrix data take the adjoint. Fix the sign externally before interpreting an energy floor. A common fixed fractional-linear distortion of a scalar reading still needs separate calibration or its own invariant test.

A Fourier sum of true time returns and a stationary experiment with a load are distinct physical procedures. They share the displayed formula if the stationary load acts by the same scalar shift on the accessible generator and the ports match. A varying load profile generally gives the more general identity in [Field.md](Field.md). At fixed positive linewidth a frequency chart is shifted by $i\eta$, with poles at $\lambda-i\eta$ as functions of the real scan variable continued to complex values. Applying a real-gap sign argument directly to those complex samples would be unjustified.

## 4. The failure that matters for an observer inside the system

If a step is a collection of unrecorded alternatives rather than a single coherent journey, all origin tests can pass and the observed state can lose phase information. For the two-state example $Z=\mathrm{diag}(1,-1)$ take $\gamma>0$ and

$$
 p_t=(1+e^{-\gamma t})/2,\qquad
 \Phi_t(\rho)=p_t\rho+(1-p_t)Z\rho Z .
$$

Populations stay fixed and off-diagonal entries multiply by $e^{-\gamma t}$, so these channels compose. The sum of the two weighted origin traces is exactly $W$ for every test. The aggregated origin density is $I$. Yet the equal superposition has purity $(1+e^{-2\gamma t})/2<1$ at every positive time. A single unitary cannot do that. The two-state system does not supply a single coherent word for this action. Purity checks require phase-sensitive preparations or two-copy exchange. A tag that records the alternative may belong to a larger system.

This is why defining the system boundary matters. An observer can lose information even if the larger record moves unitarily. Equally, a laboratory channel that fits these data does not prove that there is a unique larger clock.

## 5. What has actually been selected?

For any finite Hermitian $X$, use the ordinary trace of the matrix monoid and $a(t)=e^{-itX}$. The converse of the original theorem supplies the law. Every origin passes, for every spectrum and every interaction matrix. This example rules out inferring a unique physical generator, particle content or gravitational action from these premises alone.

A more informative next requirement is that two physically distinct constructions of the **same applied change** have to agree on their *joint* records. Time tagging supplies an internal frequency coordinate. A local source supplies a spatial perturbation. Whether those two can actually be matched, with a common input map and a known sign, is a falsifiable compatibility question. [Dial.md](Dial.md) and [Calibration.md](Calibration.md) show why matching separate scalar curves is insufficient.

[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R106/Leak/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Does the wave tell anyone which path?

[R106](../README.md) · [Integer certificate](../../../../papers/observation-2026-12-24/Inside-R106/Leak/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R106/Leak/results.txt) · [Finite dynamics](../Finite/README.md) · [Scope](../Checks.md)

A clock can disturb another system in exactly the same way in both branches. Then the disturbance says nothing about the branch. R105 put a test wave through a **classical** coupling calculated from equal populations. R106 asks a different question. Evolve the vacuum separately under each conditional coupling and compare its final states. The difference is large enough to overturn the use of the isolated two-bit calculation in one natural extension.

## 1. Keep the original phase experiment

Use the expanding Einstein member of R105. The geometry variable $x$ gives $L=e^x/2$, volume $V=L W$ and the free positive scalar relation $s=x+u$ with finite packet offset $|u|\le0.006$. The nominal positive charge is $q$. In the translation comparison used for the finite proof, $W=q$ for the geometric trajectory and $q^{1/3}d\eta=\tfrac12 L^{2/3} dx$ for conformal time. The [finite construction](../Finite/README.md) controls the error of this step for its specified field cutoff.

The electric probe has two computational states. Path zero receives the outer pulses. Path one receives the middle pulse. Put $a=2/3$, $h=\log2$, $w=0.05$, $r=e^{ah}$, $A=2\pi/[(r+r^{-1})\cosh^a h-2]$, and
$$
 f(t)=\frac4{3w}\cos^4(\pi t/(2w))\quad (|t|\le w)
$$
with zero outside. Both gains use $|\zeta|,|d|\le0.01$. The positive inverse kinetic coefficients of a Maxwell field are
$$
 b_0=1+Ae^{\zeta+ds}[r f(s+h)+f(s-h)/r],\qquad
 b_1=1+2Ae^{\zeta+ds} f(s).
$$

The Hamiltonian in a real standing mode is $k(b_j p^2+Q^2/b_j)/2$ in conformal time, with normalized conjugate quadratures $(Q,p)$. This is the Maxwell kinetic law $Z_j=1/b_j$, controlling the electric and magnetic energies reciprocally. The Maxwell principal speed stays one. The alternative of coupling to the mean of the selector in a classical solution has no such pair of conditional Hamiltonians. Replacing the two arms by their mean would drop the very correlations we seek.

Let $\kappa=k/q^{1/3}$, $c(s)=e^{a(s-u)}/(2r)$. The real symplectic transfer matrices start at identity and obey

```math
S_j'=\kappa c(s)
\begin{pmatrix}0&b_j(s)\\-1/b_j(s)&0\end{pmatrix} S_j
```

with prime denoting $s$ derivative. A common free propagation before or after the three pulses does not change the quantities below. The covariance of an initially empty standing mode becomes $S_j S_j^\top/2$.

## 2. Relative mixing determines the visibility

For a real symplectic two by two matrix $S$ with entries $(A,B;C,D)$ define
$$
N(S)=\frac{(A-D)^2+(B+C)^2}{4}
     =\frac{\mathrm{tr}(S^\top S)-2}{4}.
$$
Writing the annihilator as $(Q+ip)/\sqrt2$ gives this squared modulus for the coefficient of the creation operator. Apply the inverse of arm one's unitary to both outputs. The overlap is then the vacuum amplitude of the relative transformation. Thus the number that matters is
$$
n_{01}=N(S_1^{-1}S_0).
$$

A travelling pair of opposite momenta of one polarization is equivalent to two real modes, cosine and sine, with the same $S$. Combine the annihilators with relative phase $i$. Each momentum annihilator then mixes with the opposite momentum's creator. The output satisfying both transformed vacuum conditions has coefficients proportional to $\lambda^m$ on $|m,m\rangle$, with $|\lambda|^2=N/(1+N)$ by the ladder recurrence and preservation of commutators. Normalization gives

$$
\Pr_j(m)=\frac{N(S_j)^m}{(1+N(S_j))^{m+1}},\qquad
|\langle E_1|E_0\rangle|=(1+n_{01})^{-1/2}
$$
for one travelling pair. The overlap of a *single real* oscillator has exponent $-1/4$. Counting both signs of momentum as two pairs would double the exponent incorrectly.

A balanced probe with phase $\varphi$ has reduced off-diagonal entry $e^{i\varphi}\langle E_1|E_0\rangle/2$ up to conjugation. Measuring it in the $X$ basis after any phase adjustment succeeds for the intended coherent output with probability at most $(1+|\langle E_1|E_0\rangle|)/2$. This is a bound for that interference measurement. It does not exclude an observer who controls the field from reversing the coupling or changing the task. For two pure conditional states of equal prior the best path guess has success $(1+\sqrt{1-|\langle E_1|E_0\rangle|^2})/2$, obtained by diagonalizing their density-matrix difference on their span. The next experiment needs only a fixed count rule. Its guarantee survives mixing over offsets.

## 3. Three different observations

The [certificate](../../../../papers/observation-2026-12-24/Inside-R106/Leak/results.txt) uses the unit coordinate torus, $k=2\pi|\mathbf n|$. Values below are bounds for the comparison evolution. For the short wavelengths choose $q^{1/3}$ divisible by 512. Larger charge at fixed $\kappa$ keeps the same physical wavelength at a given free geometric mark.

| Mode | Assumptions | Relative occupation $n_{01}$ | What it means |
|---|---|---:|---|
| $q=2^{36}$, $k=6\pi$ | Nominal, $u=d=\zeta=0$ | Between $2$ and $9$ times $10^{-9}$ | Each arm produces an amplitude about 0.016. Their difference in outgoing vacuum is tiny. |
| $\kappa=\pi/2$ | All permitted offsets and gains | Between 800 and 1300 | One pair leaves visibility below 0.036 despite similar particle counts in the two arms. |
| $\kappa=91\pi/256$ | All permitted offsets and gains | Greater than 10 | In this band a plain occupation measurement works. |

**Six pairs.** Use axis wave numbers $|\mathbf n|=91q^{1/3}/512$ along each of three axes, two transverse polarizations each. In this subset of one field the six pairs are independent given the path and offset. Their product visibility is less than $11^{-3}$. The clock's electric $X$ result is within $1/(2\cdot11^3)$ of a fair coin. Conditioning on any offset, or integrating over the squared packet amplitude, preserves this bound. The rest probe need not fail too.

Read only the occupation in **one direction** of each pair. The interval calculation gives $N(S_0)<0.04$ and $N(S_1)>14$. Hence in arm zero the chance that one selected mode is occupied is below $1/25$. In arm one the probability of an empty mode is below $1/15$. Guess path one if at least three of six modes are occupied. A union bound on triples and quadruples bounds the equal-prior error by
$$
\tfrac12\left[20(1/25)^3+15(1/15)^4\right]=133/168750 <0.000789.
$$
The count rule is the same for every offset and allowed gain. Conditional independence is used before averaging. The six plane waves are **global modes**. This does not give a detector confined to one small region access to them.

The path here is the computational state that controls **when** the energy is present. It is not the bit written later in the interference basis. With the balanced input the path score is the prediction of a computational-basis check on the probe, made before the copy gate. The phase-bit score is for the original readout, in separate runs without that check. The field has no information about an arbitrary relative input phase if the probe itself is discarded before recombination. This follows because tracing out the orthogonal labels leaves the same equal mixture for every phase. Confusing these two questions would give a false account of what escaped.

## 4. How to audit the enclosures

[check.py](../../../../papers/observation-2026-12-24/Inside-R106/Leak/check.py) uses integer interval endpoints in units of $10^{-24}$. Products and quotients round outwards. Bisection encloses the cube roots. Machin's arctangent identity with the alternating series encloses $\pi$. Exponentials for $|x|\le0.1$ use degree 19 and sine and cosine for $|x|\le2$ use degrees 35 and 34. The respective omitted tails are below one unit of the working scale by Taylor bounds. Grid sines and exponentials use interval recurrences. Each half pulse is monotone before gain weighting, so adjacent node ranges cover the whole step. The gain is enclosed separately by $e^{\pm0.018}$.

Split each active pulse into 4096 intervals. Over a step let $b$ and $d$ enclose the integrals of the two nonnegative off-diagonal magnitudes. The diagonal terms of even order $2m$ in the ordered series have magnitude at most $(bd)^m$ by integrating on the full cube. Odd terms have the additional factor $b$ or $d$. For $bd<1$ enclose the diagonal by $1\pm bd/(1-bd)$ and multiply the same interval by $b,-d$ for the off-diagonals, using outward endpoints. For an arbitrary prefix of one step the leading integrals may shrink to zero. Taking the hull with the identity covers that case. Inactive intervals are exact rotations through $\kappa\Delta c/a$. Frobenius norm is constant during a left rotation. The script checks norm bounds also between nodes and encloses the determinant one of each final transfer. No sampled convergence assumption enters the reported inequalities.

This is an interval proof with a small arithmetic implementation. The program and the operator interpretation have not been verified by Lean.

# How soon can a detector recover a damaged record?

**R46 · Main result · Exact finite model**  
[Replay](../index.html) · [Arithmetic](check.py) · [Output](results.txt) · [Lean](Free.lean) · [Axiom report](Lean-log.txt)

Two identical detectors face different constant signals. Each takes one reading. Someone replaces each record with the one it would have held under the other signal. The sources stay where they are. When can we recover what happened?

After one more wait, even a reader allowed to inspect the **entire detector** can have exactly even odds. After a further wait, a four-mode detector can identify both the signal and the record after the intervention. The damaged histories pass through the same detector state in the middle. Their sources remain different.

## 1. A sharp limit

Let $U_0,U_1$ be the evolution operators over one interval for two possible values of a stationary source. They act on the entire admitted detector including any private auxiliary memory. Assume they commute. This follows, for instance, when both are functions of a common Hermitian operator. Write $\psi$ for the same normalized initial detector state.

After the first interval a record is $U_x\psi$. A complete replacement means that the detector now holds $U_y\psi$ up to a global phase, with $y=x$ for an undamaged record and $y=1-x$ for the swap. No other copy of the first value is available to the reader. A flip of a reported bit in the presence of a hidden backup need not meet this condition.

At the second reading the two damaged histories give
$$
 U_0 U_1\psi=U_1 U_0\psi .
$$
All measurements confined to the detector have the same distribution. With equal prior probabilities no decision rule can beat one half. It may still be possible to tell **that** a fault happened.

The conclusion is stable. For pure states the trace distance is at most the norm of their vector difference after phase alignment. If each replacement has trace distance at most $\eta$ from its stated target and $`\|[U_0,U_1]\psi\|\le\delta`$, the triangle inequality and unitary invariance bound equal-prior success by $\min(1,(1+2\eta+\delta)/2)$. Mixed replacements of the pure targets obey the same bound.

### The earliest full recovery on this grid

Set $W=U_0^\dagger U_1$. At integer reading $t\ge1$ the detector state up to phase is

```math
 U_x^{t-1}U_y\psi = U_0^t W^{\,y+(t-1)x}\psi.
```

At $t=3$ the exponent $z=y+2x$ takes all four distinct values. Perfect recovery of the pair is possible **if and only if**
$$
 \langle\psi,W^j\psi\rangle=0\quad(j=1,2,3).
$$
The six pairwise overlaps reduce to these three numbers and their conjugates. Orthogonality of the four states is necessary and sufficient for perfect single-shot discrimination. The dimension must be at least four. For four equally likely histories in dimension $d$ each weighted contribution to the success probability is bounded by one quarter of the trace of its measurement effect. Summing gives success at most $d/4$.

**Rigidity at dimension four.** The only possible relative phases on the occupied space are four equally spaced points on the unit circle with equal weights, up to a common rotation. Indeed $\psi,W\psi,W^2\psi,W^3\psi$ form an orthonormal basis. Unitarity makes $W^4\psi$ orthogonal to the last three, so $W^4\psi=e^{i\gamma}\psi$. This makes $W$ a cyclic shift with one closing phase. Its normalized Fourier eigenvectors have first coordinate of modulus $1/2$. Conversely these weights and phases annihilate the three required moments. At higher dimension the moment criterion remains valid without forcing this spectrum.

The three readings and four modes are sharp for **joint exact recovery in this class**. Changing the interval, adding interventions, observing the source directly or keeping a second record changes the task. The lower bound concerns equal waits, leaving arbitrary intermediate times open.

## 2. Exact realization in the free field

Use the homogeneous expanding solution in [Geometry](../Gravity/Geometry.md) with four relative rotors. Three carry one of the source momentum vectors $(0,0,0)$ and $(4,5,8)$ with squared lengths $0$ and $105$. One is the detector. In units $\Omega=\sqrt{768K/\kappa}$ the frequency is $\sqrt{105x+m^2}$. The interval is $T=\pi/4$ in $\Omega\Delta\log(a/a_0)$, so the ratio of volumes per interval is $\exp(3\pi/(4\Omega))$.

| Mode $j$ | Momentum $m_j$ | Frequency for $x=0$ | Frequency for $x=1$ | Difference |
|---:|---:|---:|---:|---:|
| 0 | 52 | 52 | 53 | 1 |
| 1 | 16 | 16 | 19 | 3 |
| 2 | 8 | 8 | 13 | 5 |
| 3 | 4 | 4 | 11 | 7 |

The table comes from factoring $105=(n-m)(n+m)$. Its four small odd divisors give the four desired differences. Relative phases over one interval are $e^{-i\pi/4}(1,-i,-1,i)$. The equal superposition of the four momenta meets the rigidity condition.

Prepare that superposition. Define the orthonormal basis
$$
 |z;t\rangle=\frac12\sum_{j=0}^3 e^{-i\pi(t m_j+2jz)/4}|m_j\rangle .
$$
One free step sends it to $e^{-i\pi x/4}|z+x;t+1\rangle$, with addition modulo four. The first and third bases coincide exactly because every $m_j$ is divisible by four. The second is the ordinary four-mode Fourier basis.

At the first reading allow the identity or a fixed unitary swapping labels 0 and 1 in that first basis and fixing 2 and 3. It needs no knowledge of $x$. It preserves the whole momentum probability distribution for these two records. It is an imposed fault. It need not commute with energy on arbitrary inputs. The table describes alternative inspection times. No intermediate measurement is necessary.

| Source $x$ | Fault | First | After possible fault $y$ | Second | Third $z$ |
|---:|---|---:|---:|---:|---:|
| 0 | No | 0 | 0 | 0 | 0 |
| 0 | Yes | 0 | 1 | **1** | 1 |
| 1 | Yes | 1 | 0 | **1** | 2 |
| 1 | No | 1 | 1 | 2 | 3 |

At the second reading, parity detects the fault perfectly. At the third the high bit is the source and the low bit is the record after the intervention. Their exclusive OR detects the fault. The two source choices themselves have different expansion statistics. The [matched-moment experiment](../Gravity/Moments.md) answers a separate question.

### Which information came from where?

The last two waits take any $a|0;1\rangle+b|1;1\rangle$ to $a|2x;1\rangle+b|2x+1;1\rangle$ up to a phase. Even a fresh blank in place of the damaged memory would yield the correct source. It would discard the earlier record and prevent fault diagnosis for arbitrary unknown faults. If the two possible records are replaced by a common blank regardless of damage, both fault histories for each fixed source are forever indistinguishable. If the source is removed at the middle reading and both detectors then evolve by the same channel, no later test can tell the two damaged histories apart.

A persistent external condition can supply the truth again. Only a surviving record can tell us whether an earlier prediction agreed with it once every other trace of the intervention is inaccessible. The two recovered bits are logical variables of one rotor. The [free model cannot send this phase to a separate actuator](../Gravity/Geometry.md). The [active experiment](../Body/README.md) adds that coupling explicitly.

## 3. More modes and the original four signals

For any $d\ge2$ choose an odd common multiple $Q$ of $1,3,\ldots,2d-1$ with $Q\ge(2d-1)^2$. Use sources of squared lengths 0 and $Q$ and the $d$ momenta
$$
 g_j=2j+1,\qquad m_j=(Q/g_j-g_j)/2,\qquad n_j=m_j+g_j .
$$
All momenta are distinct and nonnegative, and $n_j^2-m_j^2=Q$. The four-square theorem allows a source with at most four rotor coordinates. At interval $\pi/d$ the relative phases form a regular $d$-gon. A uniform detector counts exposures to source 1 modulo $d$. Since the steps commute, the order of exposures is lost even if their count is known perfectly. The momenta and required timing precision can grow very large. The factorization supplies neither a source switch nor a clock.

There is an approximation for the **unchanged four squared source loads** $k=0,105,33,273$ of [the matched experiment](../Gravity/Moments.md). Their class $x$ satisfies $2k\equiv x\pmod 5$. Take $N$ a positive multiple of 24, $h=(5,2,4,1,3)$ and five detector momenta $m_j=5N/(2h_j)$. At interval $2\pi N$ the integer part contributes no phase. The linear term $Nk/(2m_j)=kh_j/5$ gives exactly the desired shift since $h_j\equiv2j\pmod5$.

The neglected phase has one sign. Its size is

```math
 2\pi N\left(m+\frac{k}{2m}-\sqrt{m^2+k}\right)
 =\frac{\pi N k^2}{m(\sqrt{m^2+k}+m)^2}
 \le D=\frac{\pi N\,273^2}{4m_{\min}^3}.
```

After subtracting a common phase the one-step norm error is at most $D/2$. Use the reflection $z\mapsto1-z$ modulo five for the fault. Telescoping the three steps bounds the probability of a wrong full label by $(3D/2)^2$. At $N=4800$ this is less than $0.000930$ and the largest calculated error is $0.000495$ rounded up. The exact pair collision theorem applies to exact record replacement. With finite $N$ the reflected phase record only approximates the replacement.

Changing the detector changes the expansion moments. The five-mode construction retains the source values and priors. Equality of the two initial mean expansions has not been imposed on this detector.

## 4. Scope of verification

The [Lean source](Free.lean) checks the integer table, evolution of phase exponents, common first and last basis, the finite sum of fourth roots, the obstruction for commuting functions and the two-bit decoding. The spectral argument, mapping to the constrained model and robustness bounds are written mathematics. [The script](check.py) verifies the exact integer conditions and uses floating arithmetic for independent amplitude checks. It checks a family through dimension 40. No physical observation or general emergence of a detector follows from the calculation.

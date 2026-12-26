# A finite clock can write while it recoils

**The Bounded Observer · Daniel John Murray · R228 · Driven quantum detector**

[Guide](README.md) · [Independent calculation](recoil.py) · [Saved results](recoil.txt)

A sensor that exerts exactly the same local source in every branch cannot learn a signal coupled only through that source. A sensor whose **total occupation** is fixed can do considerably more. Its branches can move the same occupation between windows and record how a signal changed.

Here is a test where the clock itself is quantum. With 512 carriers, a 41-state clock and a joint measurement on the stored tags, the probability of correctly telling two specified wave histories apart exceeds **98.31% under either history**. The clock takes the reaction from the switching gates. The histories driving it are prescribed. The calculation does not feed the branches back into the waves or Einstein's equation.

## 1 · The cost of keeping the source quiet

Work in units $\hbar=1$. In the reciprocal model of R227 a component contributes $\lambda\Phi_i^2 Q_i$ to the interaction energy of a material cell. Here $Q_i$ counts active excitations, weighted by gates. At fixed internal coordinates the derivative of this energy with respect to $\Phi_i$ is $2\lambda\Phi_i Q_i$. The same operator sets both the phase and the local contribution to the wave equation. R227 used its **mean**. We examine its spread as well.

Parameterize evolution along a material line by reference fluence $`du=\lambda\Phi_0^2\,dT`$ for proper time $T$. This is a parameter of the calculation. The internal clock coordinate can fluctuate around it. Compare two drives on the same interval with the same detector preparation and no other way for the drive label to enter. Write

```math
 H_b(u)=H_c(u)+\sum_i s_{bi}(u)Q_i(u),\qquad
 s_{bi}=\Phi_{bi}^2/\Phi_{b0}^2,\qquad b\in\{0,1\}.
```

The common Hamiltonian can include controls and ancillas. The $Q_i$ can act on the clock as well as the tags. With equal prior odds let $D=2P_{\rm best}-1$ where $P_{\rm best}$ is the best average success probability using the accessible outputs. For either $b$, letting $\sigma_b$ denote standard deviation in the actual evolving state under $H_b$,

```math
 \boxed{\displaystyle
 \arcsin D\ \le\ \int \sigma_b\!\left(\sum_i(s_{1i}-s_{0i})Q_i\right)du
 \ \le\ \sum_i\int |s_{1i}-s_{0i}|\,\sigma_b(Q_i)\,du .} \tag{1}
```

**Proof.** Purify the common input if needed and allow access to every output to upper-bound performance. For two unit vectors at the end, the difference of their projectors has trace zero and nonzero eigenvalues, if any, equal to $\pm\sqrt{1-c^2}$ where $c$ is their absolute overlap. Diagonalizing this difference gives $D\le\sqrt{1-c^2}$ for any two-outcome measurement. In the frame of the other propagator the state $V_{1-b}^\dagger V_b\psi$ starts at $\psi$ and has generator $V_{1-b}^\dagger(H_b-H_{1-b})V_{1-b}$. The speed after subtracting the parallel phase is the standard deviation of this generator, equal to $\sigma_b(H_b-H_{1-b})$. To see why it bounds the final angle, differentiate the absolute overlap with the initial vector. Its derivative has magnitude at most this speed times $\sqrt{1-c^2}$ by projection orthogonal to the moving vector. Integrate the bound for $\arccos c$, extending at endpoints by continuity. The second inequality is the triangle inequality on centred operator vectors. This proof allows entanglement and noncommuting gates.

If the driven local operators all have zero spread at all relevant times even under just one candidate, the other drive leaves the same output up to a global phase. Zero mean force and a fixed sum of occupations are both weaker. Nor does (1) equate source spread with gravitational radiation or impose a universal measurement cost. Any unmodelled direct effect of the drive on the clock or readout must also enter the Hamiltonian difference.

## 2 · How a fixed total can still write

Take one channel and first prescribe the clock position $q=u$ on $[-1/2,3/2]$. Use two banks A and B and one spare S. For $N$ even, each bank has one two-level tag per carrier, and $Q_A,Q_B,Q_S$ count the excitations. Let $B_c(q)$ equal $\cos^2(\pi(q-c))$ for $|q-c|\le1/2$ and zero elsewhere. Set

```math
 W_A=B_0+B_1,\quad W_B=B_{1/2},\quad W_S=1-W_A-W_B,\qquad
 \chi=W_A-W_B .
```

All three weights are nonnegative. Bank A is used twice. On $[0,1]$ we have $\chi(q)=\cos(2\pi q)$. On the two outer half intervals $\chi(q)=\cos^2(\pi q)$. The spare takes over beyond both ends.

Use two orthogonal logical branches $z=\pm1$ with occupations

```math
 (Q_A,Q_B,Q_S)=(N/2+zr,\ N/2-zr,\ N/2),\qquad
 r\in\{1,\ldots,N/2\}.
```

Each count can use the normalized symmetric superposition of bit strings with that count. Prepare the equal coherent superposition of the two branches. Every tag then has mean population $1/2$. The sum of the three counts is exactly $3N/2$ in either branch. With $Z$ the logical sign, the active source is

```math
 Q(q)=W_A Q_A+W_B Q_B+W_S Q_S=N/2+r\chi(q) Z .
```

The peak spread is $r$. The active source is never more than $2r/N$ away from the balanced value **as a fraction of that value**.

Consider the following positive squared ratios, labelled by $h=\pm1$,

```math
 s_h(u)=1+4ha\cos(2\pi u)\sin^2(2\pi u)
 \quad (0\le u\le1),\qquad s_h=1\ \text{elsewhere},
 \qquad 0<a<3\sqrt{3}/8 .
```

Both have the same integral 2. An ungated phase misses the distinction. By direct integration,

```math
 \varphi_h=\int s_h\chi\,du=(1+ha)/2,\qquad
 \int s_h\chi'\,du=0 .
```

The two outer intervals each supply $1/4$ to the first expression. In the middle $`\int_0^1\cos^2(2\pi u)\sin^2(2\pi u)\,du=1/8`$. The second integral vanishes because the nonconstant term is proportional to the integral of the derivative of $\sin^4(2\pi u)$, and $\chi$ vanishes at the ends.

The final logical vectors, ignoring a common phase, are

```math
 v_h=2^{-1/2}(e^{-ir\varphi_h}, e^{ir\varphi_h}).
```

Their overlap is $\cos(ar)$, so the best average success is $(1+|\sin(ar)|)/2$. For $0\le ar\le\pi/2$ this attains (1). Indeed $`\int |s_+-s_-|\,r|\chi|\,du=ar`$. There is also a bound for **all** input states using these commuting gates at prescribed position. The generator of the relative phase is

```math
 G=\int(s_+-s_-)Q\,du=(a/2)(Q_A-Q_B).
```

If each active bank at its peak has spread at most $r$, then $\sigma(G)\le ar$. Applying the proof of (1) to the interpolation $\exp(-ivG)$, $0\le v\le1$, gives the same upper limit. Hence the code is optimal under this particular constraint. It need not optimize other clocks or gate shapes.

**The force during a write matters.** The force conjugate to the clock position in fluence units is $-s_h Q'(q)$. On the prescribed path its net impulse is zero in both branches. Yet put $`I(u)=\int_{-1/2}^u(s_+-s_-)\,dv`$. It vanishes outside $[0,1]$ and equals $4a\sin^3(2\pi u)/(3\pi)$ inside. Integration by parts gives

```math
 \arcsin D\le \sigma(G)\le \int |I(u)|\,\sigma(Q'(u))\,du
 = ar
```

for this code, with equality before the first maximum. Thus a zero final impulse can hide all the transient force that was necessary to write. This calculation uses the prescribed path only. We now let the clock move.

## 3 · A finite counter with a dynamical momentum

Give all $N$ carriers a shared clock coordinate, with total momentum $P$ and individual momentum $P/N$. Summing the quadratic counter energy of R227 gives $P^2/N+N/4$ in fluence units. Choose a finite realization on the $2K+1$ Fourier states of a circle of length $2\pi$ with integer momenta $N/2+j$, $-K\le j\le K$. Use $`K<N/2`$ and periodically extend the three gates from $[-\pi,\pi]$. For a function $f$ write $[f]=\Pi f\Pi$ for the matrix of multiplication compressed to this band. Equivalently the matrices are all that is needed to specify the clock. Compression preserves positivity and the partition of unity. It need not preserve products.

On the logical subspace take the full finite Hamiltonian

```math
 H_h(u)=P^2/N+N/4+s_h(u)(N/2+r[\chi]Z). \tag{2}
```

In particular $dP/du=-s_h r[\chi']Z$ in the Heisenberg equation, with the force operator evolved to that time. This follows entrywise from $i[P,[\chi]]=[\chi']$ where the outer brackets on the left denote a commutator. The gate is an operator and the two branches can leave different clock states. The source deviation bound $2r/N$ still holds spectrally. The exact balanced *mean* at all times need no longer hold. The operator impulse norm is bounded by $4\pi r$ because $|\chi'|\le2\pi$ and $\int s_h=2$. This alone does not say the final impulse vanishes.

Choose the initial clock so that its **free** evolution focuses at $u=1/2$. In the original circle basis the free amplitude of index $j$ at time $u$, up to common phase, is

```math
 c_j(u)=\frac{\cos(\gamma j)}{\sqrt{K+1}}
 e^{-ij/2-i(j+j^2/N)(u-1/2)},\qquad
 \gamma=\frac{\pi}{2K+2}.
```

At $u=-1/2$ prepare this clock times the balanced logical superposition. Evolve by (2) to $u=3/2$. Measure only the tags in the basis $v_+,v_-$ for $ar=\pi/2$. This is a collective phase-sensitive measurement within one sector of total particle excitation. It requires the ability to prepare and recombine the two occupations. Merely counting their populations cannot read the phase.

The drive parameter fixes the preparation and inspection surfaces in this test. There is no switching signal imposed by hand in the middle of the experiment. A finite band has tails on the whole circle. No permanent halt or guarantee of arbitrarily delayed reading follows. The shared counter, laboratory phase convention, many-body preparation, collective measurement and prescribed histories are inputs. A purely internal trigger, control costs, preparation of a bounded reference field and fully dynamical gravity are additional problems.

## 4 · A size bound without simulating the interaction

A direct comparison with the same free clock tensored with the ideal logical write gives a bound for any $N,K$ in this family. Define

```math
 d^2=\gamma^2+((2K-1)/N)^2,\qquad
 \epsilon=2\pi^2r\,d .
```

The final joint vector differs from the ideal one by at most $\epsilon$. For $ar=\pi/2$ the wrong-tag projection annihilates the ideal vector. The probability of a wrong answer is therefore at most $\epsilon^2$ under **each** drive.

To prove this, let $b_j=\cos(\gamma j)/\sqrt{K+1}$. The identities $\sum b_j^2=1$ and $\sum b_j b_{j+1}=\cos\gamma$ follow by summing cosines and using the adjacent cosine recurrence with zeros at $j=\pm(K+1)$. For the free clock the mean squared chord distance from $u$ is

```math
 2-2\sum_{j=-K}^{K-1} b_j b_{j+1}
 \cos((2j+1)(u-1/2)/N)\le d^2 ,
```

since the weights are nonnegative, $|u-1/2|\le1$ and $2(1-\cos x)\le x^2$. The shorter arc is at most $\pi/2$ times the chord. The gate has slope bounded by $2\pi$. Thus the norm of $([\chi]-\chi(u))c(u)$ is at most $\pi^2d$, since final projection cannot increase the norm. Differentiate the product of the inverse actual propagator and the ideal propagator. Integrating the difference on the ideal state gives a norm error bounded by $r\pi^2 d\int s_h=\epsilon$.

For $K$ near $\sqrt{\pi N}/2$, fixed $r$ gives error probability bounded by a constant times $1/N$. The choice $r=3$, $a=\pi/6$ obeys the positivity condition. For $N=500{,}000$, $K=627$ the bound guarantees over 95.60% success. For $N=10{,}000{,}000$, $K=2802$ it guarantees over 99.77%. These are sufficient sizes. A much smaller case can be checked directly.

## 5 · A check at 512 carriers

[The program](recoil.py) first integrates (2) in both logical sectors and repeats with a smaller allowed time step. The last column is the largest absolute change in the mean momentum over the two drives and two logical branches. All probabilities refer to the same tag measurement, without inspecting the outgoing clock.

| Carriers | Clock states | Success on plus | Success on minus | Largest absolute mean kick |
| ---: | ---: | ---: | ---: | ---: |
| 32 | 11 | 0.5345679 | 0.8318562 | 0.8767250 |
| 128 | 21 | 0.8905029 | 0.9327115 | 0.6979976 |
| 512 | 41 | 0.9866725 | 0.9872900 | 0.2028132 |

The following separate arithmetic check certifies **success above 98.31%** in the last row, allowing for integration and rounding errors. This is a mathematical estimate with executable integer arithmetic. It has no Lean dependency and the error analysis has not been formalized.

Translate the circle origin to $1/2$ so the gate matrix is real and symmetric. Direct integration of each cosine window gives

```math
 [\chi]_{jk}=b_l(2\cos(l/2)-1),\qquad l=|j-k|,\qquad
 b_l=\frac{2\pi\sin(l/2)}{l(4\pi^2-l^2)}\ (l>0),\qquad b_0=\frac1{4\pi}.
```

Here $b_l$ denotes the single-window Fourier coefficient, unrelated to the clock weights in §4. Drop the scalar common energy and set $E_j=j+j^2/512$. Evolve each unit-norm clock branch $z$ by the matrix $\mathrm{diag}(E_j)+3z s_h[\chi]$. Its initial amplitudes are $\cos(j\pi/42)e^{iE_j}/\sqrt{21}$. Given outgoing branch vectors $w_+,w_-$ the amplitude of a wrong result is

```math
 \tfrac12\|w_+ + e^{-3i(1-ha)}w_-\|.
```

Here is the error budget for the function named **certify** in the program.

1. Use a piecewise constant drive at the midpoints of 2,048 steps of length $1/1024$. Only the middle unit interval varies. There $s_h=1+ha(\cos(2\pi u)-\cos(6\pi u))$, so $|s_h'|\le8\pi a$. Integrating the distance to each midpoint and comparing unitary propagators bounds the state error by $3(8\pi a)/(4\cdot1024)<0.00964$.
2. Auxiliary constants use integer scale $C=2^{180}$. The code evaluates $\pi=16\arctan(1/5)-4\arctan(1/239)$, obtained by tangent addition on the principal branch. With 48 alternating terms per arctangent, the next-term bound and the integer divisions give error below $1000/C$. All trigonometric arguments have magnitude at most 21. The Taylor remainder after order 160 is less than $21^{161}/161!<10^{-65}$. Each power term is made by multiplying its predecessor by the argument and dividing by the order. Each integer rounding error contributes at most $e^{21}/C$ to the sum of subsequent absolute errors. The input-angle errors are below $10^5/C$, and sine and cosine are 1-Lipschitz. The gate denominators for positive $l$ exceed 10 in magnitude, checked in the code, and the square root is rounded down at scale $C$. These margins leave errors below $10^{-30}$ in the matrix entries, initial amplitudes and analyzer before the coarser rounding.
3. Matrices and vectors use scale $B=2^{26}$. Each real matrix entry or initial vector component has error below $2/B$. The operator error accumulated over duration 2 is at most $2\cdot41\cdot 2/B$, and the initial vector error at most $2\sqrt{82}/B$. The matrices are real symmetric by construction, with norm below 27 from $\max |E_j|<21$, $s_h<2$, $`\|[\chi]\|\le1`$ and the rounding margin.
4. Apply the degree-five Taylor polynomial of each exponential to the current vector. The norm of its input is below 10 from the checked component cap. The local truncation error is below $10(0.027)^6/720$ by the integral remainder for a unitary exponential. At each of the five terms the matrix product is exact before division. The largest possible signed dot product is bounded by $41(28B)(1.1B)<2^{63}-1$. The program checks both factor bounds before multiplying. The two real components are divided with floor rounding. The total roundoff per step is at most $5e^{0.027}\sqrt{82}/B<7.0\cdot10^{-7}$, by propagating each term's vector error through the remaining factorial recurrence. Exact unitary steps have norm one, so the local errors add over 2,048 steps.
5. These errors sum to less than $0.013$ per branch, including the analyzer error below $10^{-29}$ on the checked vectors. The two half-weighted branches then give the same error allowance for the wrong amplitude. The final integer squared norms give amplitudes below $0.117$ under each hypothesis. Thus the true failure probability is below $(0.117+0.013)^2=0.0169$.

The [log](recoil.txt) reports both the numerical probabilities and the integer check. At 512 carriers the bank uses 1,536 two-level tags. The shared clock has 41 states. The specified code limits the deviation of the wave source coefficient from its balanced value to $6/512$ in relative units while the reference and counter parameters are held fixed. This bound applies to the selected channel. It does not control an entire nonlinear field solution or the effect of imperfect initial states.

## 6 · Where this leaves the physical recorder

Three statements can now be separated. A fixed total occupation allows a relative phase. A perfectly quiet instantaneous source of the signal Hamiltonian prevents learning that signal. A finite clock between those extremes can leave a highly reliable record even after the clock is discarded.

The constructed signal histories are positive ratios chosen to test the detector. We have not shown that they arise from the same self-gravitating wave model as the geometrical histories, or that the entire recorder can be assembled from its own observations. A useful next test is to replace them with two constrained dynamical solutions and use an error estimate on the induced Hamiltonians, including branch-dependent feedback. For example, if an additional drive change of known operator norm integrates to $\eta$ on the same Hilbert space, the wrong-amplitude bound increases by at most $\eta$ by the same propagator comparison. Establishing such a bound from the field equations is a separate task.

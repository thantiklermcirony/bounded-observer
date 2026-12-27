# A speed that disappears when the sender stays small

**Daniel John Murray · R248 · Exact single-excitation model**

[Guide](README.md) · [General criterion](Front.md) · [Phase test](Phase.md) · [Check the numbers](Checks.md)

The same finite rule below moves a message either one site or two sites along a chosen axis in a tick. Every fixed localized input eventually falls behind the fast front. A widening input delivers an arbitrary qubit at that front with probability approaching one. The proof also gives the exact smallest width at a specified finite deadline.

## 1 · A reversible scattering rule

Use a plane of fast registers $F$ at $z=0$ and a slow register $B$ at every site $(x,y,z)$. Each can be blank or carry the excitation with either value of its independent qubit label. At the plane, scatter incoming $F,B$ amplitudes by

```math
 \begin{pmatrix} K&L\\L&K\end{pmatrix},\qquad
 K=(I+uT)/2,\quad L=(I-uT)/2,\quad u=(3+4i)/5 ,
```

where $T$ advances $y$ by one. In the sum and difference basis this is the direct sum of the identity and $uT$. Next advance $F$ by two in $x$, and $B$ by one each in $x$ and $z$. This includes the outgoing $B$ at the plane. The speeds here are longitudinal advances, in sites per tick.

The unitary acts on the single-excitation space, preserves number and has finite range. Onsite mixing extends from the one-excitation sector by identity on the empty and higher sectors. Register shifts are local permutations. If a bounded-depth circuit is desired, each translation can be paired with an opposite translation on a blank register. Swap across neighboring pairs in opposite registers, then swap the registers onsite. Two applications implement a shift by two. A discrete schedule and the blank registers are supplied. There is no derived continuous Hamiltonian or physical energy dispersion.

On a transverse ring of length $Y$, a nonzero input wholly on $F$ could stay wholly there for one tick only if $uT f=f$, hence $u^Y=1$. This is impossible. Evaluate integer pairs $a+bi$ modulo 5 at $i=2$, which respects multiplication since $2^2=-1$ modulo 5. Then $(3+4i)^Y$ maps to 1 and $5^Y$ to 0. [Lean](Record.lean) verifies the obstruction. On the infinite line a single generalized plane wave is lossless. It is not square summable. States that include returning slow waves on a finite torus can recur.

## 2 · Count every arrival, including late scattering

Start at $x=z=0$ on $F$ with a normalized transverse profile $f$ on $W$ consecutive sites. All slow registers start empty. For a deadline $t$ use periods $X>2t$, $Z>t$, $Y\ge W+t$ and place the input at $0,\ldots,W-1$ in $y$. This suffices to avoid wrap before readout. A fixed finite room observed forever is a different experiment.

After $j$ successful fast steps, an emission at the next step produces the transverse state $LK^j f$ at $(x,z)=(t+j,t-j)$ at the deadline. The surviving $K^t f$ is at $(2t,0)$. Different histories here are orthogonal because of their positions. For $0\le A\le t$, put $n=t-A$. Collecting every site with $x\ge 2t-A$ gives probability

```math
 \|K^t f\|^2+\sum_{j=n}^{t-1}\|LK^j f\|^2=\|K^n f\|^2.
```

Indeed $`K^*K+L^*L=I`$. Thus the test counts even those records that finish on the slow channel. For every fixed square-summable launch on the infinite array the right side goes to zero as $n\to\infty$, by dominated convergence in Fourier space. At any longitudinal speed strictly above one the required $n$ grows linearly with $t$.

## 3 · Exact finite optimum

Write $f_j=u^j g_j$ on the launch interval. Multiplication by these phases removes $u$ from the walk on the unwrapped region. Set $P=(2I+T+T^{-1})/4$. The positive operator for the preceding probability is $P^n$ compressed to the width $W$. Its matrix and ordered eigenvalues are

$$
 H_n(i,j)=4^{-n}\binom{2n}{n+i-j},\qquad
 \lambda_1(n,W)\ge\cdots\ge\lambda_W(n,W)\ge0 .
$$

Coefficients outside the binomial range are zero. This follows by expanding $T^{-n}(I+T)^{2n}/4^n$. The optimized whole-region probability is $\lambda_1(n,W)$. An arbitrary set of $W$ launch sites on the line cannot improve the answer. Taking absolute values increases or preserves the quadratic form. Compressing the gaps decreases every pair distance, which only increases this symmetric binomial kernel.

**Two instruments of equal width.** At $t=2m$ receive only on $F$ at $x=2t$, in the $W$ sites shifted transversely by $m$. Recenter and remove the known phases. The amplitude map itself is now $H_m$, as $T^{-m}(I+T)^{2m}/4^m=P^m$. The optimal probability is therefore $\lambda_1(m,W)^2$. It is achieved by a positive eigenvector with the prescribed phases. This is the optimum for these paired intervals.

The receiver controls a region at the deadline. With known output profile one can park its contents and combine adjacent amplitudes by successive two-site rotations, identical on each label, in $O(W)$ additional stages. Preparation reverses this construction. This needs timed gates and temporary storage. The extra time is sublinear if $W=o(t)$. An unknown calibration offset can require measuring the occupation site first and routing its intact internal label.

| Ticks | Required probability | Smallest sender for the entire front | Smallest common width for paired intervals |
|---:|---:|---:|---:|
| 16 | 99% | 60 | 61 |
| 64 | 99% | 119 | 121 |
| 256 | 50% | 17 | 21 |
| 256 | 90% | 65 | 69 |
| 256 | 99% | 238 | 242 |

[All 18 thresholds](width.txt) use positive eigenvector bounds with integer arithmetic. For the last entry width 241 gives at most 0.98997153 and width 242 gives at least 0.99005076. By comparison, one launch site with access to the entire front at 256 ticks gives about 0.0352446. The [direct walk check](walk.py) independently evolves the amplitudes on small tori.

**Certification.** For any symmetric nonnegative matrix $H$ and strictly positive vector $v$, componentwise $a v\le Hv\le b v$ implies $a\le\lambda_{\max}(H)\le b$. The lower bound uses $v$ in the Rayleigh quotient. The upper bound follows by summing $2x_i x_j\le x_i^2 v_j/v_i+x_j^2 v_i/v_j$ against the entries of $H$. [Lean](Record.lean) checks these inequalities on real vectors. Complex phases cannot increase the upper bound. Enlarging a principal interval cannot decrease its optimum, so checking the two adjacent widths suffices.

## 4 · How large must the observer become?

For any nonnegative integer padding $r$, $n\ge1$, and $1\le j\le W$,

$$
 \cos^{2n}\frac{j\pi}{2(W+1)}
 \le\lambda_j(n,W)\le
 \cos^{2n}\frac{j\pi}{2(W+2r+1)}
       +2e^{-(r+1)^2/n}.
$$

**Proof.** The compression of $P$ to length $W$ has normalized sine eigenvectors with eigenvalues $\cos^2(j\pi/(2(W+1)))$ by the three-term recurrence. For any normalized vector in the span of the first $j$, the spectral theorem and convexity give $\langle P^n\rangle\ge\langle P\rangle^n$. The variational principle gives the lower bound. The compression of a power allows paths that leave and return. Taking the power after compression would lose them.

For the upper bound kill paths only upon leaving the interval padded by $r$ on each side. The resulting matrix on the starting interval is a principal compression of the padded single-step matrix raised to the power $n$. Its $`j`$th eigenvalue is bounded by the corresponding padded eigenvalue. The discarded symmetric kernel has nonnegative entries. Its norm is at most the largest row sum, bounded by the chance of exiting the padded interval in $n$ steps. Here $P$ is a walk with probabilities $1/4,1/2,1/4$ on $-1,0,1$. Its moment generating function is $\cosh^2(\theta/2)\le e^{\theta^2/4}$. Stop the normalized exponential martingale at first upward displacement $r+1$ or step $n$. On hitting, its value is at least $e^{\theta(r+1)-n\theta^2/4}$. Taking $\theta=2(r+1)/n$ and including both signs proves the error estimate. The variational principle completes the proof.

Three consequences follow.

1. For $W/\sqrt n\to0$ and $n\to\infty$, $\lambda_1\sim W/\sqrt{\pi n}$. The central binomial estimate and the products of ratios of successive entries give $H_n(i,j)\sim1/\sqrt{\pi n}$ uniformly on this interval. Test the constant vector and bound the row sums. If $W/\sqrt n$ stays bounded, the maximal row sum stays below one by a fixed margin, by the normal limit with variance $n/2$.
2. For $W/\sqrt n\to\infty$, take $r=\lceil\sqrt{2n\log(W^2/n)}\rceil$. Then $r=o(W)$ and the tail is $o(n/W^2)$. Expanding both cosines gives $1-\lambda_1\sim\pi^2 n/(4W^2)$. The paired probability at even $t$ has the same leading loss $\pi^2 t/(4W^2)$ as the whole front. Thus $W/\sqrt t\to\infty$ is necessary and sufficient for delivery tending to one.
3. When $n\to\infty$ and $W/\sqrt n\to\infty$, the number of orthogonal input modes in a subspace where **every** normalized input has probability at least $1-\eta$, for fixed $0<\eta<1$, is asymptotic to $2W\sqrt{-\log(1-\eta)}/(\pi\sqrt n)$. Indeed $j\sqrt n/W\to a$ gives $\lambda_j\to e^{-\pi^2a^2/4}$ by the same padded estimate. Bracket the cutoff from both sides. This counts spatial modes satisfying a survival test. It does not promise many simultaneous particles or the same number of independent error-corrected qubits.

## 5 · Interpretation

The result is for one excitation in a coherent packet. Independent copies of a classical message, relays and preloaded receiving resources change the task. Calibrating the phases also has a cost. [The next calculation](Phase.md) gives a sharp test even when one phase is uncertain.

There is no implication that matter in nature obeys this walk. The construction rejects a proposed inference from communication to stability. A sequence of reliable journeys can coexist with eventual loss of every fixed packet. Treating that sequence as a single persistent moving clock would add a premise.
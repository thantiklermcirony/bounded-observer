# One machine that writes, tests and keeps its answers

**Daniel John Murray · Bounded Observer programme · R80 · 24 December 2026 · Local study**

[Guide](../README.md) · [Closed machine](../machine.py) · [Closed results](../machine.txt) · [Capture](../capture.py) · [Open results](../capture.txt) · [Scalar proofs](Capture.lean) · [Report](Lean-log.txt)

Does combining the source, two meters, notebooks, late test and clock change their predictions? Can a finished answer be stored without somebody knowing exactly when to stop the clock?

**In this model the entire experiment works in one fixed sector of bare energy. A reversible machine writes the answer and later undoes it. Adding a single directed transition at the end protects the completed result.** Detection which is too fast increases the mean wait. The best detection rate can be calculated exactly.

## 1. Build one data space

Use six modes in order $S_1,R,S_2,A_1,B,A_2$ with excitation number three. Their space has dimension $\binom63=20$. Add two blank four-state notebooks, a blank six-state question register and a blank binary tag. All four registers have degenerate energy. With nine clock positions, this gives $20\cdot4\cdot4\cdot6\cdot2\cdot9=34560$ amplitudes. Start with $000111$, all registers blank, clock at 0. Work in units $\hbar=1$.

| Clock bond | Operation on data |
|---|---|
| $0\to1,\ 1\to2,\ 2\to3$ | Rotate the three disjoint pairs to the single-excitation Bell state. |
| $3\to4$ | Write $(s_1,r_1)$ using the [first balanced meter](../../R79/Echo.md) on $S_1,R$. |
| $4\to5$ | Idle. No data operation. |
| $5\to6$ | Write $(s_2,r_2)$ with the second meter on $S_2,R$. |
| $6\to7$ | Populate the six questions by a Fourier rotation on the blank question register. |
| $7\to8$ | Use that question to control the [partner measurement](../Device/README.md), recording its sign. |

Each writer is the isometry $\sum_y K_y\otimes |y\rangle$ on its blank subspace. For the last gate use the positive square roots of the two effects. Complete orthonormal columns separately in each energy sector. These are invariant unitaries. During the forward sequence no later gate reads either notebook. All question branches have probability $1/6$. The coherent question register produces the same final statistics as a private random choice when read in its designated basis. It does not implement an externally chosen intervention. An independent experimenter can instead choose the test as in [Device](../Device/README.md).

The four clean record bits are a sufficient supply here. [Tape](../Tape/README.md) derives a minimum for a different output specification with the R79 effective reference. That minimum does not automatically apply to every instrument compatible with the six contrasts. The present machine also needs clean question and tag registers, mode preparation and a clock.

## 2. A reversible controlled experiment

Let $U_j$ denote the eight operations, $W_0=I,\ W_{j+1}=U_j W_j$. Take the time-independent Hamiltonian
$$
 H=I\otimes N+\gamma\sum_{j=0}^7\sqrt{(j+1)(8-j)}
 (|j+1\rangle\langle j|\otimes U_j + {\rm h.c.}),\qquad \gamma>0 .
$$
The starting state is sharp in bare number $N=3$. It is **not** stationary under $H$. The initial clock location supplies a time origin. The [clock conjugation](../Clock/README.md) by $\sum_j|j\rangle\langle j|\otimes W_j$ reduces the propagation to a scalar weighted path multiplying the data history. There is no time-dependent control between meters. The clock is extra hardware whose amplitudes factor from the answer at a fixed stage. An arbitrary clock able to carry a message would invalidate the one-qubit hypothesis.

In the symmetric subspace of eight auxiliary spins the path is the restriction of $\sum_j X_j$. Counting flips from a normalized weight-$`j`$ state to weight $j+1$ gives exactly the bond factor above. Exponentiating the independent flips gives terminal amplitude $(-i\sin(\gamma t))^8$ up to the common energy phase. Thus the joint probability of readiness and any final record $y$ is
$$
 \Pr(8,y;t)=\sin^{16}(\gamma t)\Pr_{\rm circuit}(y).
$$
This is the standard mechanism of [perfect state transfer with fixed couplings](https://arxiv.org/abs/quant-ph/0309131). The [direct replay](../machine.py) constructs the full sparse generator and propagates the launch vector. All 192 endpoint probabilities match the separate operator calculation at nine times. At $\gamma t=\pi/2$ every trial finishes, $q=\sqrt{3/32}$ and $H_{\rm trace}=q/4$. At $\gamma t=\pi$ the starting state returns up to phase.

If unfinished trials score zero, define each score as six times its question-indicator-weighted mean over **all** launches. Then the score is the ideal contrast times the ready probability. The window around the peak for a score of at least 0.30 is $|\gamma\Delta t|\le\arccos[(0.30/\sqrt{3/32})^{1/16}]\simeq0.05050$. The [five-score theorem](../Blind/README.md) uses the normalized instrument. Do not treat arbitrary losses or setting-dependent detection as this independent attenuation.

## 3. One directed step

Add a storage position $s$ with no Hamiltonian link back and the same bare data energy. Use the single time-independent Lindblad jump

```math
 J=\sqrt\kappa\,|s\rangle\langle8|\otimes I,\qquad\kappa>0 .
```

This is an explicit assumption of an open system. It preserves bare number. The work and entropy cost of realizing the directed reservoir, lifetime of the protected register, and absence of reverse jumps are assumptions or open questions. The closed Hamiltonian alone has no such protection.

Write $T$ for the scalar clock matrix including $\gamma$, $P_j=|j\rangle\langle j|$ and $G=-iT-\kappa P_8/2$. The evolution in the uncaptured subspace has amplitudes $a(t)=e^{tG}|0\rangle$. Its norm squared is survival probability. For input $|\phi\rangle$ the terminal component is exactly $a_8(t)W_8|\phi\rangle$ up to phase. The jump therefore has density

```math
 \Pr(\text{capture in }dt,y)=\kappa|a_8(t)|^2\,dt\,\Pr_{\rm circuit}(y).
```

The time of capture is independent of the completed answer. Any fixed waiting deadline leaves a reportable rate of unfinished trials. This factorization holds for arbitrary input states and untouched external partners. It would fail for a detector whose rates depend on the answer.

Every eigenvector of $G$ has eigenvalue of strictly negative real part. Zero real part would require vanishing terminal amplitude by taking the real part of the eigenvalue equation in that vector. The tridiagonal recurrence with nonzero bonds would then erase every component. Consequently survival decays to zero. Capture eventually occurs with probability one and the data remain in storage in this ideal model.

## 4. Exact optimization for any reflected path

Let $T$ be any real symmetric tridiagonal matrix of size $n=m+1\ge2$ with nonzero bonds, invariant under path reflection. Place the start at 0 and detector at $m$. Delete the last row and column to get $T'$. Choose an orthonormal real eigenbasis $u_j$ for $T'$ with eigenvalues $\lambda_j$. Set
$$
 b_j=\langle u_j|0\rangle,\qquad d_j=\langle u_j|T|m\rangle .
$$
Both are nonzero by the endpoint recurrence. Then the mean wait and optimal rate are

```math
 \boxed{\mathbb E\,\tau=\frac{n}{\kappa}+\kappa B,\qquad
 B=\frac14\sum_j\frac{b_j^2}{d_j^2},\qquad
 \kappa_*=\sqrt{n/B}.}
```

**Proof.** Put $`R=\int_0^\infty a(t)a(t)^\dagger\,dt`$. Its trace integrates survival and gives the mean time. Integrating the derivative gives

```math
 -i[T,R]-\tfrac{\kappa}{2}\{P_m,R\}=-P_0 .
```

The real eigenvectors $v$ of the full $T$ have definite reflection parity. Indeed the recurrence fixes each eigenvector by its nonzero initial component, so the spectrum is simple. Taking a diagonal entry in this basis gives
$$
 \kappa v_m\Re\langle v|R|m\rangle=v_0^2=v_m^2.
$$
Therefore $\Re R|m\rangle=|m\rangle/\kappa$ in the real site basis.

Switch to the basis of $T'$ plus the endpoint. Write $R_{jm}=i a_j'$ for real $a_j'$. The $jj$ entry gives $2d_j a_j'=b_j^2$. For distinct truncated eigenvectors $j,k$ the imaginary part of the integrated equation gives $(\lambda_j-\lambda_k)\Re R_{jk}=0$, hence $\Re R_{jk}=0$. The imaginary part of the $jm$ entry now gives
$$
 d_j(R_{jj}-1/\kappa)=\kappa a_j'/2.
$$
Sum the resulting diagonal entries and include $R_{mm}=1/\kappa$. This proves the formula. The positive rate minimizing the sum makes the two terms equal, yielding minimum $2\sqrt{nB}$. Weak capture leaves repeated returns. Strong capture suppresses access to the final site.

For a uniform path with constant hopping $g$ and constant on-site term, the truncated eigenvectors have equal endpoint magnitudes, so $B=(n-1)/(4g^2)$. For background on open-chain transport see [Optimal dephasing for ballistic energy transfer in disordered linear chains](https://arxiv.org/abs/1706.09524). We make no priority claim for trapping-time formulas.

## 5. Apply the law to the assembled apparatus

Set $\gamma=1$ temporarily. Let $p$ be the characteristic polynomial of the path on sites 1 through 7. Backward recurrence from the last component of each eigenvector of $T'$ gives $b_j/d_j=p(\lambda_j)/\prod_{k=1}^8 g_k$ with $g_k=\sqrt{k(9-k)}$. The product is $8!$. Consequently

```math
 p(x)=x^7-104x^5+2864x^3-17920x,\qquad
 B=\frac{\mathrm{Tr}\, p(T')^2}{4(8!)^2}=\frac{134}{735}.
```

Restoring units,

```math
 \mathbb E\,\tau=\frac9\kappa+\frac{134\kappa}{735\gamma^2},\qquad
 \kappa_*/\gamma\approx7.02607,\qquad
 \gamma\,\mathbb E\,\tau_{\min}\approx2.56189.
```

The [replay](../capture.py) verifies the trace by rational diagonal similarity. A second check avoids eigenvectors. In the similarity basis with diagonal $(-i)^j\sqrt{\binom8j}$, the matrix $A$ similar to $-iT$ has lower entries $j$ and upper entries $-(9-j)$ on bond $j$. Solve for the transformed $R$ at rates 1 and 2 to propose $R=I/\kappa+V+\kappa U$ in these coordinates. The code then verifies the exact identities

```math
 \{P_8,U\}=0,\quad [A,U]=\{P_8,V\}/2,\quad [A,V]=P_8-P_0,
 \quad\mathrm{Tr}\,V=0,\quad\mathrm{Tr}\,U=134/735 .
```

They prove the equation for every positive rate. Stability makes the solution unique. No fitted approximation is needed.

The independent floating-point checks compare 96 reflected paths, five rates on the apparatus and full uncaptured evolution against scalar propagation. At the optimal mean-time rate the computed capture probabilities by $\gamma t=2,12,24$ are 82.98%, 98.11% and 99.35%. Optimizing the mean need not optimize a deadline. [Lean](Capture.lean) checks the scalar elimination and minimization. The spectral argument is a written proof and the rational matrix check uses SymPy.

A real device could test more than the histogram. Split captured trials by waiting time and compare their full notebooks. A difference would refute the assumed factorization, even if every pooled meter score were right. The calculation identifies a specific assumption behind reliable records. Explaining what creates a protected, directed transition in a world containing the detector is still open.

Earlier programme note · Inside-Flags/Windows/README.md · Links to omitted assets shown as archive paths.

# How long must two flags run?

**R44 · Finite-window estimate**  
Original grid and proof (archive file `../Original/flags.md`) · Numerical check (archive file `check.py`) · Results (archive file `results.txt`) · Irreversible reader (archive file `../Reader/README.md`)

Two registers can distinguish commuting and anticommuting hidden interactions without being told the time of a single readout. The apparatus runs under a constant Hamiltonian. A read time is sampled uniformly on any interval of length $L$, independently of the preparation and hypothesis. The decision uses just the final flags. It never announces anticommutation for a commuting pair.

For flag dimensions $m,n\ge2$ and equal prior probabilities, the probability of a wrong answer obeys

```math
\boxed{\displaystyle
P_{\rm err}\le
\frac{1}{2m}+\frac{1}{2n}+\frac{288}{\sqrt3\,L}.}
```

Dimensions and window length proportional to $1/\epsilon$ suffice for error at most $\epsilon$. Section 5 gives lower bounds with the same scaling under stated restrictions. For example, two 256-level registers and a window of length 30,000 give a certified error below 0.95%. Time units satisfy $U(t)=\exp(2\pi i tH)$. No laboratory calibration is assumed.

The change from the original calculation (archive file `../Original/flags.md`) is to control **one flag at a time**. Frequencies need only separate within a row or column of the field grid. The proof allows coincident frequencies when both coordinates change.

## 1. Assumptions and Hamiltonian

On two visible qubits let $X_i,Z_i$ be the Pauli operators. On a finite hidden space let $S,T$ be Hermitian involutions. In hypothesis C, $ST=TS$. In hypothesis Q, $ST=-TS$. The allowed interaction and added fields are

$$
H=\frac{Z_1(S+T)+Z_2(S-T)}4
+(X_1-I)A+(X_2-I)B,
$$

$$
A=\mathrm{diag}(a_j),\quad B=\mathrm{diag}(b_k),\quad
g=\frac1{2\sqrt3},\quad
a_j=g-\frac1{32}+\frac{j}{16m},\quad
b_k=-g-\frac1{32}+\frac{k}{16n}.
$$

The indices start at zero and stop at $m-1$ and $n-1$. The two diagonal operators act on separate registers. The identity subtractions are physical flag potentials. There is no direct readout of the hidden space. An arbitrary inaccessible reference may be entangled with the hidden input. A hidden term commuting with both involutions factors out and is excluded from the stated norm budget.

Start the data in $|++\rangle$ in the $X$ basis and the registers independently in the uniform states $|F_d\rangle=d^{-1/2}\sum_{\ell=0}^{d-1}|\ell\rangle$. Set $P_d=|F_d\rangle\langle F_d|$ and $Q_d=I-P_d$. Report Q only upon $Q_m\otimes Q_n$. For binary dimensions the flags use $\log_2 m+\log_2 n$ qubits. Binary expansion of $j,k$ implements the added fields using single-site terms and data-to-flag two-site couplings. Exact preparation and field settings are assumed.

In C, simultaneous hidden sign sectors have either $\pm Z_1/2$ or $\pm Z_2/2$ in the first term. The inactive data qubit stays in its positive $X$ state, so its field vanishes and the corresponding register stays ready. The joint alert annihilates every sector, including coherent superpositions and entangled inputs.

In Q write $R=(S+T)/\sqrt2$ and $W=(S-T)/\sqrt2$. They are anticommuting Hermitian involutions. With any normalized hidden-reference vector $\psi$, use the same orthonormal four vectors at every grid point,

$$
|++\rangle\psi,\quad |-+\rangle R\psi,\quad
|+-\rangle W\psi,\quad |--\rangle WR\psi .
$$

The first term of $H$ flips one sign and applies its associated involution. The relation $RW=-WR$ supplies the minus signs in the resulting restricted matrix

```math
M(a,b)=
\begin{pmatrix}
0&c&c&0\\
c&-2a&0&c\\
c&0&-2b&-c\\
0&c&-c&-2(a+b)
\end{pmatrix},
\qquad c=\frac1{2\sqrt2}.
```

The amplitudes $u_{jk}(t)=\exp(2\pi itM(a_j,b_k))e_0$ determine the flag state through the entries $\langle u_{j'k'},u_{jk}\rangle/(mn)$. This expression is independent of $\psi$. It applies to mixed hidden inputs by purification.

## 2. Quantitative separation along either axis

At $(g,-g)$ the four eigenvalues in Q are $-3g,-g,g,3g$, obtained by factoring the characteristic polynomial as $(z^2-g^2)(z^2-9g^2)$. All hidden directions are covered by taking the four-vector construction for an orthonormal hidden basis. In C the norm at the same center is $\sqrt{1/4+g^2}+g=3g$. Throughout the enclosing closed field rectangle the change has norm at most $2|a-g|+2|b+g|\le1/8$. Hence $`\|H\|\le3g+1/8<1`$ under either hypothesis. The eigenvalue variational principle bounds the shift of each ordered Q eigenvalue by $1/8$. Distinct bands at any two points are separated by at least $1/\sqrt3-1/4>0$.

**Sign weight.** For either visible axis let $s$ be its field and $t$ the other field. Order the positive sign of the chosen axis first. For the first axis change the sign of the last basis vector in the negative block. For the second axis no sign change is required. In both cases the matrix becomes

```math
\begin{pmatrix}D&cI\\cI&E\end{pmatrix},\qquad
D=\begin{pmatrix}0&c\\c&-2t\end{pmatrix},\quad
E=\begin{pmatrix}-2s&-c\\-c&-2s-2t\end{pmatrix}.
```

For a normalized eigenvector $(x,y)$ set $`p=\|y\|^2`$, the probability of the negative sign. Multiply the first eigenvector equation by $y^\dagger$ and use the adjoint of the second multiplied by $x$. Subtracting cancels the eigenvalue and gives

$$
y^\dagger(D-E)x=c(1-2p),\qquad
c|1-2p|\le 2(|s|+c)\sqrt{p(1-p)} .
$$

Putting $r=1+|s|/c$ gives $|1-2p|\le r/\sqrt{1+r^2}$. Since $|s|\le g+1/32<8/25$ and $c>7/20$, we have $r<67/35<8/\sqrt{17}$. Thus $|1-2p|<8/9$, proving

```math
\frac1{18}<p<\frac{17}{18}.
```

Differentiating the simple eigenvalue equation in $s$ and pairing with the normalized eigenvector gives $\partial_s\lambda=-2p<-1/9$. At fixed $k$, adjacent first fields differ by $1/(16m)$. Within a band, integrating the derivative gives separation at least $1/(144m)$ for different $j$. The distinct-band estimate is stronger. Thus all $4m$ lines at a fixed $k$ have this separation. At fixed $j$ the corresponding $4n$ lines have separation at least $1/(144n)$.

## 3. A window inequality

Let $\lambda_\ell$ be finitely many distinct real frequencies with mutual gaps at least $\Delta>0$. For vectors $v_\ell$ and an interval $I$ of length $L$,

```math
\int_I\left\|\sum_\ell e^{2\pi i\lambda_\ell t}v_\ell\right\|^2dt
\le\left(L+\frac{2}{\sqrt3\,\Delta}\right)\sum_\ell\|v_\ell\|^2 .
```

Enlarge $I$ by $h/2$ at each end and convolve its indicator with the uniform density on $[-h/2,h/2]$. The resulting nonnegative function equals one on $I$ and integrates to $L+h$. For frequency $\xi\ne0$ its Fourier transform has absolute value

$$
\left|\frac{\sin(\pi(L+h)\xi)\sin(\pi h\xi)}
{\pi^2h\xi^2}\right|\le\frac1{\pi^2 h\xi^2}.
$$

Sorting the frequencies, the $`q`$th neighbor to either side is at least $q\Delta$ away. Each off-diagonal absolute row sum is at most $2\sum_{q\ge1}q^{-2}/(\pi^2h\Delta^2)=1/(3h\Delta^2)$. Bound each cross product by the half-sum of the two squared norms. The total factor is at most $L+h+1/(3h\Delta^2)$. Set $`h=1/(\sqrt3\,\Delta)`$. The estimate is independent of the starting time.

## 4. From line separation to decision error

In Q the first ready probability is

```math
p_1(t)=\frac1{m^2 n}\sum_k\left\|\sum_j u_{jk}(t)\right\|^2.
```

At fixed $k$, decompose each $u_{jk}$ into its four spectral terms. Their coefficient vectors are eigenprojections of $e_0$ with squared norms summing to one per label. Over all $j$ the sum is $m$. Apply Section 3 separately for each $k$ with $\Delta=1/(144m)$, then divide by the window length. In the same way for the other flag,

$$
\overline p_1\le\frac1m+\frac{288}{\sqrt3 L},\qquad
\overline p_2\le\frac1n+\frac{288}{\sqrt3 L}.
$$

A miss means at least one register is ready. Its probability is at most $p_1+p_2$ since the two projectors commute. C gives no mistakes and Q has prior $1/2$. This proves the displayed decision bound. The trivial bound $1/2$ also holds. No factorization of the flag state is used.

## 5. What the resource costs buy

**Time.** Suppose a fixed alert effect $0\le E\le I$ has zero probability on the initial Q state, and its Q evolution has spectral width $D=\lambda_{\max}-\lambda_{\min}>0$. Purify the initial state to $|\phi\rangle$ if necessary. Zero initial alert implies $E|\phi\rangle=0$ on the enlarged system, so the probability of no alert is at least $|\langle\phi|U(t)|\phi\rangle|^2$. Remove the midpoint energy as a phase. For $0\le t\le1/(2D)$ every eigenphase lies within $\pi Dt$ of zero and the real part of the survival amplitude is at least $\cos(\pi Dt)$. For a uniform read on $[0,L]$ and equal priors,

```math
P_{\rm err}\ge
\frac1{2L}\int_0^{\min(L,1/(2D))}\cos^2(\pi Dt)\,dt
\ge
\begin{cases}
1/4 & L\le1/(2D),\\
1/(8DL)& L\ge1/(2D).
\end{cases}
```

For $D=0$ the Q state stays unchanged. The displayed lower bound uses the window beginning at preparation, which any guarantee uniform over starting times must include. It places no such constraint on an isolated window selected later.

**Register dimensions.** Consider diagonal flag labels with uniform initial states and at most four occupied frequencies per label, and the same AND test. For each fixed $k$ project the sum of the $m$ trajectories onto the common initial data vector $e_0$. The scalar return is a sum of at most $4m$ exponentials with nonnegative spectral weights of total $m$. Its long-window mean square equals the sum of squared weights after combining equal frequencies. Cauchy–Schwarz gives at least $m^2/(4m)=m/4$. The full vector norm can only be larger. Consequently $\lim\overline p_1\ge1/(4m)$, and similarly $\lim\overline p_2\ge1/(4n)$. A miss contains either individual ready event. Hence

```math
\lim_{L\to\infty}P_{\rm err}\ge
\max\{1/(8m),1/(8n)\}.
```

For this symmetric construction the within-row and within-column gaps give the stronger exact marginal limits $1/m$ and $1/n$, by averaging away every off-diagonal term in each line sum. Its limiting error is at least $`\max\{1/(2m),1/(2n)\}`$. The generic dimensional bound concerns the stated class of registers and tests. It allows no inference about arbitrary alternate readers.

**Scaling and limitation.** Taking $m,n\ge 2/\epsilon$ and $`L\ge576/(\sqrt3\,\epsilon)`$ suffices. Conversely, at fixed spectral width an all-window guarantee for small $\epsilon$ requires order $1/\epsilon$ in time, and the diagonal four-line class needs order $1/\epsilon$ in each register dimension if the guarantee includes all longer windows. The number of binary qubits grows logarithmically with register dimension. Field spacings shrink with increasing dimensions. Calibration errors over long waits have not been bounded here.

Finite closed systems recur arbitrarily close to their initial unitary. For example, partition the torus of relative eigenphases into small boxes and subtract two arbitrarily separated integer times visiting the same box. Consequently the time-averaged signal does not supply a permanent record or a law for when someone looks. The separate reader (archive file `../Reader/README.md`) uses irreversible dynamics and different fields to address that issue.

## 6. Reproduction

Run `python -B check.py` with NumPy and assertions enabled. The check diagonalizes the physical Hamiltonian in a small example with a coherent reference, verifies projected weights and directional gaps on several grids, and integrates the probabilities in the spectral basis over shifted windows. The numerical checks supplement the written proof. No hardware data or Lean certification of this calculation is claimed.

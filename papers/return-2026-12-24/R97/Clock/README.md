# A clock that records which port, without asking when

[R97](../README.md) · [Twin reference](../Twin/README.md) · [R96 exchange](../../R96/Exchange/README.md) · [Internal and external comparison](../../R96/Compare/README.md) · [Replay](check.py) · [Results](results.txt)

**One static Hamiltonian can perform the internal comparison without an exponential timer.** Give a signal and a reference the same path to a recorder. The chance of reaching the recorder varies in time. Among arrivals, the fraction that took the signal port is exact at every delay. A blank must be counted separately.

This is a finite quantum model, with an explicit resource cost. It replaces the original stopping experiment by a different experiment with the same population invariant. The ready record is temporary.

## 1. The splitter

Use the actual transition $gV:\mathcal E\to\mathcal O$ from the empty to the occupied sector. The apparatus does not receive the preparation label. Add an orthogonal reference channel $\delta I:\mathcal E\to\mathcal E$ with fixed $\delta>0$. The first link and the finite space are

```math
B=\binom{\delta I}{gV},\qquad
\mathcal H=\mathcal E_0\oplus\bigoplus_{j=1}^L(\mathcal E\oplus\mathcal O)_j .
```

Site zero has energy $`M_*`$, every output site has energy $`M_*+\Delta`$. The forward hop $0\to1$ is $B$ and every subsequent hop is $\nu I$, $\nu>0$. Include each adjoint. This is a time-independent Hermitian matrix. Both port labels travel on the same line. No clock pulses, frequencies indexed by the answer, measurements of $V^\dagger V$ or tabulated functions of its eigenvalues enter the Hamiltonian.

Launch a supplied empty preparation $s$ with $V^\dagger V s=\xi_s s$. Define, for analysis only,

$$
\mu_s^2=\delta^2+g^2\xi_s,\qquad b_s=Bs/\mu_s.
$$

Since $B^\dagger b_s=\mu_s s$, only one output direction per position is ever populated. The state is

$$
A_0(t)|0,s\rangle+\sum_{j=1}^L A_j(t)|j,b_s\rangle.
$$

Every nonempty subset of output sites with positive detection probability therefore gives

$$
\boxed{\Pr(\text{signal}\mid\text{ready},s)=p_s
=\frac{g^2\xi_s}{\delta^2+g^2\xi_s}.}
$$

The ready criterion can be $j\ge J$ for any $1\le J\le L$. Unknown elapsed time, arbitrary averaging over that time, and even different delay distributions for each preparation preserve this identity. At zero yield there is no conditional result. A coherent or classical mixture of different strengths in one preparation generally changes the result through selection by yield.

The map $\xi\mapsto p$ is fractional linear. For $G,A,B,AB$ with strengths $x,x-a,x-b,x-a-b$, a common affine readout $y_s=\alpha+\beta p_s$ with nonzero gain gives

$$
\frac{(y_G-y_A)(y_B-y_{AB})}{(y_G-y_B)(y_A-y_{AB})}=(a/b)^2 .
$$

This is the R96 comparison, including its strength degeneracy control since $p_s$ is strictly increasing. A fair independent bit accepting half the signals and $\delta^2=(\Delta^2+\hbar^2\gamma^2)/4$ would even reproduce the original conditional click probabilities for exponential stopping at rate $\gamma$. Neither the extra bit nor that setting is needed for the ratio.

**Energy accounting.** At $L=1$ the coupled splitting squared is $\Delta^2+4\delta^2+4g^2\xi_s$. The reference shifts every squared splitting by the same amount. At longer lengths the apparatus has many levels. An external test of the original two branches must use the original Hamiltonian, with the extra links absent, and establish that the same $gV$ and preparations are used. Interpreting the open delay line as that spectrometer would be incorrect. The [twin construction](../Twin/README.md) considers another reference.

## 2. A physical record and its lifetime

Add two degenerate blank bits. On the first forward hop flip the signal bit on the occupied port only. On the hop entering site $J$ flip the ready bit for both ports. Reverse hops unwrite the same bits. For $J=1$ apply both on the first link. Formally, conjugate the Hamiltonian tensored with idle bits by a position- and port-controlled permutation that writes the two labels. This changes only the specified links. The two bits follow the labels coherently, even during interference and return. More independent blank bits can acquire copies of the classical port label on successive hops. This supplies no copies of an arbitrary quantum state.

Both bits can be read at a common unknown phase. In a successful read the signal bit has already been written. Reading the ready bit alone and retrying after a blank preserves the single output direction, though repeated tests can suppress arrival. A phase average of the **whole** evolving system still gives the same conditional correlation. Neither bit projector commutes with the entire interacting Hamiltonian. This describes the internal records present at a query, without claiming a universally energy-conserving external measurement or free reset.

For a ready state supported on $j\ge J$ the signal bit can change only after at least $J$ hops back. In the band below, the centered Hamiltonian divided by $\nu$ has norm at most 2 on the full accessible space, including the orthogonal line directions. After a read of both bits, each of the first $J$ Taylor terms of the propagator, orders $0,\ldots,J-1$, has zero amplitude for a different signal bit. The integral remainder of the unitary series bounds the probability of a changed signal bit after a further $`\sigma=\nu\,\Delta t/\hbar`$ by

```math
\Pr(\text{changed signal bit})\le \min\{1,[(2\sigma)^J/J!]^2\}.
```

This bound concerns the stored signal. The ready indicator itself can turn off at the near edge. For $J=10$ and $\sigma\le1$ the bound is below $8\times10^{-8}$. Permanent autonomous stopping is impossible here. Finite unitary evolution recurs arbitrarily close to the blank, by simultaneous recurrence of its finitely many eigenphases. Also any projector commuting with a fixed Hamiltonian has constant probability. A permanent record would require another physical resource.

## 3. How often is the record ready?

Drop the common energy $`M_*+\Delta`$ and use $\tau=\nu t/\hbar$, $d=-\Delta/\nu$, $u=\mu_s^2/\nu^2$. The reduced dimensionless chain has initial diagonal $d$, all others zero, first hop $\sqrt u$, remaining hops one. Suppose $u>0$ and $|d|<2-u$. For $\theta\in(0,\pi)$ set

$$
D=((2-u)\cos\theta-d)^2+u^2\sin^2\theta,\qquad
\phi=\arg((2-u)\cos\theta-d+i u\sin\theta).
$$

The $L+1$ eigenvalues are $2\cos\theta$ at the roots

$$
(L+1)\theta+\phi=n\pi,\qquad 1\le n\le L+1.
$$

Indeed the unnormalized components are $\sin((L+1-j)\theta)$ for $j\ge1$ and $\sin((L+1)\theta)/\sqrt u$ at zero. The initial boundary equation gives the displayed condition. The phase increases from zero to $\pi$ with $\phi'=u(2-u-d\cos\theta)/D>0$, proving completeness and simplicity. Uncoupled output directions are ordinary length-$`L`$ chains with norm below 2. If the band holds for every sector, $`M_*+\Delta>2\nu`$ is sufficient for positive total energy.

Summing the squared components gives

$$
\frac L2-\frac{\sin(L\theta)\cos((L+1)\theta)}{2\sin\theta}
+\frac{\sin^2((L+1)\theta)}u
=\frac{L+1+\phi'}2 .
$$

Each normalized mode therefore has probability at most $2/(L+1)$ at each positive site and $2/[u(L+1)]$ at zero. Complete dephasing, equivalently a long-time Cesàro mean in this sector, gives

$$
\overline{\Pr(\text{ready})}\ge 1-\frac{2(J-1+1/u)}{L+1}.
$$

### A broad finite window

Here is a deterministic bound that does not assume full dephasing. Choose

$$
0.95\le u\le1.05,\quad |d|\le0.25,\quad
J=10,\quad L=12287,\quad 1024\le\tau\le2048.
$$

**At every delay in this interval the ready probability exceeds 0.99865.** The phase-average bound above exceeds 0.99836. The following details establish the finite-window claim independently of simulation.

Take the length to infinity at fixed $j$ in the eigenvector sum for the amplitude. The angle mesh and normalization above give the Riemann integral

```math
A_j^\infty(\tau)=\frac2\pi\int_0^\pi e^{-2i\tau\cos\theta}\sin\theta\,B_j(\theta)\,d\theta,
```

$$
B_0=\frac{u\sin\theta}{D},\quad
B_j=\frac{\sqrt u}{D}\left[
\sin((j+1)\theta)-d\sin(j\theta)+(1-u)\sin((j-1)\theta)\right]\quad(j\ge1).
$$

In fact the mode product uses $`\sin\phi\,\sin(\phi+j\theta)`$ for $j\ge1$. Integration by parts gives $|A_j^\infty|\le\mathrm{TV}(B_j)/(\pi\tau)$ where TV denotes total variation. The denominator satisfies $`D\ge(0.95-0.25)^2=:D_*`$ by the triangle inequality. As a quadratic in $\cos\theta$ it gives at most two monotone pieces for $1/D$, with total variation at most $`2/D_*`$. Since $\sin(k\theta)$ has variation $2k$, valid bounds on $\mathrm{TV}(B_j)/\pi$ are

```math
T_0=\frac{4(1.05)}{\pi D_*},\qquad
T_j=\frac{2\sqrt{1.05}}{\pi D_*}
\left[j+1+0.25j+0.05(j-1)+1.30\right].
```

Compare the finite chain with any longer one. The first $L+1$ Taylor terms on the launch vector agree by locality. Their remainder norms sum to at most $2(2e\tau/(L+1))^{L+1}$, below $10^{-525}$ throughout the window. Restricting to $`j<J`$ and taking the longer length to infinity bounds the failure probability by

$$
\left[\frac{\sqrt{\sum_{j=0}^{J-1}T_j^2}}{\tau}
+2\left(\frac{2e\tau}{L+1}\right)^{L+1}\right]^2 .
$$

The length buys a large timing tolerance. A supplied launch and a chance to consult the records are still required.

## 4. Numerical controls and assumptions

In common energy units take $\Delta=1,\ \nu=4,\ \delta^2=13,\ g=0.04$. The eight R96 preparations fit the window without selecting a branch. The operator band $|d|<2-u$ holds even for $0\le\xi\le2208$. The space with both bits has dimension $4[\dim\mathcal E+L(\dim\mathcal E+\dim\mathcal O)]$. It takes a fresh launch, spare output states and blank records. The preparation, stable reference, matched transport and readable port label are supplied.

| Model | $p_G$ | $p_A$ | $p_B$ | $p_{AB}$ | Cross ratio |
|---|---:|---:|---:|---:|---:|
| Real | .170664 | .168628 | .169308 | .167265 | $9/4$ |
| Complex | .210935 | .202571 | .209092 | .200689 | $81/4$ |

Three controls matter.

1. Count blanks separately. At $L=J=1$, $\tau=2.94$, counting blanks as no gives ratios about 2.25033 and 20.31534. A setting-dependent reference $\delta_s^2=g^2\xi_s$ makes every valid fraction one half.
2. Change the common reference. The signal odds must scale as $\delta^{-2}$ and the cross ratio must stay fixed. Interchanging the two port labels must complement the ideal signal. Port-dependent loss or transport requires a new analysis.
3. Bound mismatches. If the actual Hamiltonian differs by operator norm at most $\epsilon\nu$, the unitary integral identity bounds the change of any output probability by $\tau\epsilon$. For a conditional fraction the bound becomes $\tau\epsilon/\Pr_{\rm ideal}(\text{ready})$ provided the actual yield is positive. Apply the same probability-distance bound to the score $\mathbf1_{\rm signal,ready}-p_{\rm actual}\mathbf1_{\rm ready}$, whose range has width one. In the example the ideal contrasts $-2p_G-p_A+3p_B$ are $-0.0020333$ and $+0.0028335$. The uniform worst-case bound preserves these signs for $\epsilon\le1.6\times10^{-7}$ throughout the window, before counting noise. This sufficient bound is conservative.

Run the [Python and NumPy replay](check.py). It diagonalizes a short two-port apparatus including both bits, checks the reduced eigenvectors and exact cross ratios, evaluates all eight long lines and tests the two failure controls. The probability guarantees come from the inequalities above. They describe this finite model and do not establish a natural realization.

# A reader that stops itself

**Companion to the R44 flag construction. Mathematical model, local checks and explicit irreversibility assumption.**

The original two flags can indicate a difference at an unknown time, but the analysis needs a law for when somebody looks. This extension makes the answer appear at a physical event in the apparatus. Either of two terminal registers then holds the answer. Looking later gives the same answer. The extra assumption is a specific irreversible quantum evolution on a finite space.

| Choice of internal timer | Probability of a wrong answer in C | Certified probability of a wrong answer in Q | Mean stopping time in C |
|---|---:|---:|---:|
| One transition at rate 0.006 | 0 | Between 0.017963 and 0.017964 | 166⅔ |
| Thirty transitions at rate 1 | 0 | Below 0.00946 | 30 |
| One hundred transitions at rate 1 | 0 | Below 0.0000000271 | 100 |

Time is measured in the dimensionless units specified below. The mean stopping time in Q is below 3.034111 units in all three rows. The entries follow from exact rational inequalities. They are predictions for the model, with no hardware data. The [integer checker](check.py) uses only the Python standard library and the [witness matrices](witness.json).

## 1. What changed

There are two visible data qubits, an arbitrary finite hidden system and two visible flags. The first two levels of each flag are active. Additional levels hold a waiting counter and two absorbing labels, YES and NO. All settings and rates are time independent. The detector responds to a **joint** property of the two flags. No coupling to the hidden system is added. The field values below differ from R44's evenly spaced small perturbations. The detector is allowed to disturb the active dynamics.

Let $S,T$ be Hermitian involutions on the hidden system. In C the pair commutes, in Q it anticommutes. The data start in $|++\rangle$ in the $X$ basis. Each active flag starts in $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ in its label basis. The initial hidden state can be entangled with an arbitrary external reference. It starts independently of the data and flags.

Put $c=1/(2\sqrt2)$ and $\tau=2\pi c t$ for the R43 convention $U(t)=\exp(2\pi i t H)$. Write physical rates below per unit $\tau$. Let $X_i,Z_i$ be the data Pauli matrices. In the unscaled Hamiltonian choose
$$
 H=\frac{Z_1(S+T)+Z_2(S-T)}4 + (X_1-I)A+(X_2-I)B,
 \qquad
 A=\frac c2\mathrm{diag}(-3,3),\quad
 B=\frac c2\mathrm{diag}(-1,2).
$$
$A$ acts on the first active flag, $B$ on the second. Their scalar identity subtractions on the data are physical flag potentials. Extend them identically across every active counter stage and by zero on terminal levels. The generator in $\tau$ units is $iH/c$. The active Hamiltonian obeys $`\|H\|\le1/2+5c`$ since the hidden interaction squares to $I/4$. A common hidden-only motion commuting with $S,T$ can be factored out, with its energy budget counted separately.

## 2. A finite dynamics with a first terminal event

Take $k\ge1$ active stages on the first flag. Its levels are $|h,j\rangle$ for $`0\le h<k`$, $j=0,1$, and $|Y\rangle,|N\rangle$. The second flag has levels $|0\rangle,|1\rangle,|Y\rangle,|N\rangle$. Initially $h=0$. Thus the two flag site dimensions are $2k+2$ and $4$. For a given stage write $|h,--\rangle$ for the product of minus states on the active pair. The following jump operators are identities on all data, hidden and reference sites.

```math
 \begin{aligned}
 L_{Y,h}&=2|YY\rangle\langle h,--| &&(0\le h<k),\\
 L_{h}&=\sqrt r\sum_{j=0}^1|h+1,j\rangle\langle h,j|\otimes I &&(0\le h<k-1),\\
 L_{N,j\ell}&=\sqrt r\,|NN\rangle\langle k-1,j,\ell| &&(j,\ell\in\{0,1\}).
 \end{aligned}
```

The middle transition is **one coherent sum** for each $h$. Splitting it into separate measured labels would erase the flag coherence. The jump operators act on at most two flag sites. The enlarged sites are multilevel systems, and this statement does not assume an implementation by two-qubit gates.

Take the autonomous generator

```math
 \frac{d\rho}{d\tau}=i[H/c,\rho]+
 \sum_L\left(L\rho L^\dagger-\tfrac12\{L^\dagger L,\rho\}\right).
```

This is an explicit finite Lindblad dynamics. YES means Q and NO means C. Both labels are absorbing and stored twice. A terminal label cannot be changed by the Hamiltonian or any later jump in this model. The output statistics can be computed entirely from the unmonitored master equation. Counting a first event gives the same law because all terminal population enters through one-way transitions. No monitoring of the environment is required.

## 3. The dark sector and the signed square

In C, each simultaneous hidden sign sector couples the visible system through $\pm Z_1/2$ or $\pm Z_2/2$. With equal signs the second data bit stays plus and its flag stays plus because $(X_2-I)|+\rangle=0$. Opposite signs exchange the roles. The joint minus projector annihilates either trajectory. Consequently the YES jumps and their loss terms have no action. This remains true under coherent hidden superpositions, classical mixtures and entangled references. The stage changes leave the active pair coherent. C always records NO.

In Q, set $U=(S+T)/\sqrt2$ and $V=(S-T)/\sqrt2$. Both square to the identity and they anticommute. For any normalized hidden-reference vector $\psi$, the four vectors
$$
 |++\rangle\psi,\quad |-+\rangle U\psi,\quad
 |+-\rangle V\psi,\quad |--\rangle VU\psi
$$
are an orthonormal, invariant set of basis vectors for the data and hidden interaction with fixed flag labels. The signed-square Hamiltonian on their span, in $\tau$ units, is

```math
 D_{\alpha\beta}=
 \begin{pmatrix}
 0&1&1&0\\
 1&-\alpha&0&1\\
 1&0&-\beta&-1\\
 0&1&-1&-\alpha-\beta
\end{pmatrix},\qquad
 \alpha\in\{-3,3\},\quad \beta\in\{-1,2\}
```

The negative edge is the sign acquired on exchanging $UV$ and $VU$. Form the block diagonal matrix $D$ with $\alpha$ outermost and $\beta$ innermost, taking each in increasing order. Write
$$
 z=\tfrac12(1,-1,-1,1)^T,\qquad P=zz^T\otimes I_4,\qquad
 u=\tfrac12(1,1,1,1)^T\otimes(1,0,0,0)^T,\qquad G=iD-2P .
$$
The flag-basis projection $P$ preserves this 16-dimensional reduction, so the no-YES amplitude without the countdown is $e^{G\tau}u$. Its squared norm is $s(\tau)$ with

```math
 s(0)=1,\qquad s'(\tau)=-4\|P e^{G\tau}u\|^2 .
```

The result is independent of $\psi$, including when $\psi$ is entangled. Mixed initial hidden states follow by purification. Section 5 proves that $s$ tends to zero and integrates to less than 3.034111. With no countdown the Q apparatus eventually records YES with probability one. Without some way of stopping, the absence of a YES cannot settle C in finite time.

## 4. The internal deadline

In any initial pure branch, put $v(\tau)=e^{G\tau}u$ in Q. With the countdown running, the still-active density in stage $h$ is exactly
$$
 \rho_h(\tau)=e^{-r\tau}\frac{(r\tau)^h}{h!}v(\tau)v(\tau)^\dagger.
$$
Differentiate the formula. The terms are $G\rho_h+\rho_hG^\dagger-r\rho_h+r\rho_{h-1}$ with $\rho_{-1}=0$. These are exactly the projected master equations and the initial conditions agree. The same result holds with the dark evolution in C.

Integrating the last-stage NO flux gives

```math
 P(N\mid Q)=\int_0^\infty \frac{r^k\tau^{k-1}e^{-r\tau}}{(k-1)!} s(\tau)\,d\tau.
```

Equivalently it is $\mathbb P(T_Q>D_k)$, where $T_Q$ has survival $s$ and $D_k$ is an independent sum of $k$ rate-$`r`$ exponential waiting times. This is a consequence of the chosen static jump operators. An observer was never asked to draw a sample time from a uniform distribution. The countdown is a supplied physical clock and its stochastic dynamics are specified inputs.

In C the timer alone determines the answer time, so $\mathbb E T_C=k/r$. In Q the mean time to either terminal event is at most $`\int_0^\infty s(\tau)\,d\tau`$. For both hypotheses active weight tends to zero. If a finite cut-off is imposed from outside, there may still be active trials. Any such unfinished fraction must be reported separately.

## 5. Exact certification of the bounds

The [witness file](witness.json) contains three Hermitian matrices $X$ with real and imaginary parts stored as integers divided by $10^{10}$. For $\delta=0,-1/5,3/500$ use the keys mean, tail and slow respectively. Put $K=G-\delta I/2$. For each, the [checker](check.py) proves

```math
 X\succ0,\qquad \|K^\dagger X+XK+I\|_2\le e<10^{-7}.
```

Realification sends $A+iB$ to the symmetric block form $[A,-B;B,A]$ for Hermitian inputs. Fraction-free elimination verifies all leading principal minors are positive. The maximum absolute row sum of the symmetric residual bounds its operator norm. All comparisons use integers and rational arithmetic.

Along $w(\tau)=e^{K\tau}u$ the derivative of $w^\dagger X w$ lies between $`-(1+e)\|w\|^2`$ and $`-(1-e)\|w\|^2`$. The latter is at most $`-(1-e)w^\dagger Xw/\|X\|`$, so the terminal term vanishes exponentially. Therefore

```math
 \frac{u^\dagger Xu}{1+e}\le
 \int_0^\infty e^{-\delta \tau}s(\tau)\,d\tau
 \le\frac{u^\dagger Xu}{1-e}.
```

At $\delta=0$ the integral lies strictly between 3.034110 and 3.034111. At $3/500$ multiply by $3/500$ to get the one-stage miss bound in the table. At $-1/5$, integration of the survival function gives

```math
 \mathbb E e^{T_Q/5}
 =1+\tfrac15\int_0^\infty e^{\tau/5}s(\tau)\,d\tau<2.243 .
```

The inequality $\mathbf 1_{T_Q>D_k}\le e^{(T_Q-D_k)/5}$ and independence give
$$
 P(N\mid Q)\le2.243\left(\frac r{r+1/5}\right)^k .
$$
At unit rate this proves both multistage rows. For equal prior odds the error is half the Q miss. The stronger numerical values in [physical.txt](physical.txt) are checks, not the certified bounds.

## 6. A price that cannot be removed by a different independent countdown

Since $P$ is a projector, $s'\ge-4s$. Thus $s(\tau)\ge e^{-4\tau}$. Any independent NO deadline $D_0$ of finite mean in this competing-event design has
$$
 P(N\mid Q)=\mathbb E s(D_0)\ge\mathbb E e^{-4D_0}
 \ge e^{-4\mathbb E D_0}.
$$
A Q miss at most $\epsilon$ costs mean C waiting time at least $\log(1/\epsilon)/4$. Exact zero miss at finite mean is impossible here. A unit-rate counter with $\lceil\log(2.243/\epsilon)/\log(6/5)\rceil$ stages suffices. This proves logarithmic order in the required inverse error, with no claim about the best leading constant or all possible readers. The active-stage count also grows. This lower bound uses the same alert hazard ceiling and independent deadline assumption.

## 7. What has been assumed about time and irreversibility

This construction counts the process that declares an answer, gives an explicit conditional response to the physical hidden operations, and records both answers without a timed external pulse. It still requires prepared product flags, a known Hamiltonian, irreversible channels of known strength, allowed joint operations on the two visible flags and terminal states with exactly no loss. The rate law replaces the external time-selection law. No microscopic reservoir, energy supply, entropy accounting, reset or derivation of a thermodynamic arrow has been given. A finite Lindblad state space need not have a finite isolated unitary realization.

There is a direct obstruction to the same permanent record in an isolated finite device. Take both candidate Hamiltonians, including any finite clocks and memories, and put all relative eigenfrequencies on a finite torus. Among integer times, a sufficiently small box is visited infinitely often. Differences of two such visits can be arbitrarily large, with both propagators simultaneously as close to a scalar identity as desired. All fixed accessible distributions therefore return arbitrarily close to their initial ones. If they agree initially, no fixed readout can retain a nonzero separation at every sufficiently late time. Adding an unrecorded projective intervention circumvents this argument by changing the dynamics.

## Reproduction

- Run `python -I -S -B check.py` from a clean copy for all rational bounds, using only the Python standard library.
- Run `python -B physical.py` with NumPy and SciPy for propagation of the unreduced active 64-dimensional device with an additional four-dimensional reference. This also checks terminal probabilities by repeated Lyapunov solves.
- The optional [generator](generate.py) uses SciPy to propose matrices. Run it with stdout redirected to a new ASCII file and call the checker with the new path. Different rounding choices can yield different valid witnesses. The exact check is the acceptance test.

The local numerical search used simple integer field choices and a few alert rates. This is an exhibited setting. It has not been optimized globally. No external submission or hardware run has been made.

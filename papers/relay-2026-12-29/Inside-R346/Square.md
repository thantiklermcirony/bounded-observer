# When the energy ordering supplies a reference

**Daniel John Murray · R346 · Derivation of the observable probabilities**

[Guide](README.md) · [Blind clocks](Tables.md) · [Measured histories](Controls.md) · [Block algebra](Channels.lean) · [Population bounds](Bounds.lean)

The [R345 sign ambiguity](../Inside-R345/Square.md) assumes that the state of the instrument and its inputs transform with the dynamics. On the bipartite square, with $Q=(-1)^{n_L+n_R}$, reversing the sign of the interaction sends $h$ to $-Q\bar h Q$. A change that preserves every allowed occupation history also **reverses energy ordering**. What if both instruments start with lower energies preferentially occupied?

## 1. The physical premises

Use four two-level sites with dimensionless Hamiltonian $h$ as in [the signed square](../Inside-R345/Square.md). A particle can hop along each of four edges with amplitude 1, except for the negative bottom-left link. Each occupied adjacent pair adds energy $\Delta$. Energies are in units of $J>0$, times in units of $\hbar/J$. Initial states are stationary under this Hamiltonian. Work within the two-particle sector and normalize it unless stated otherwise.

Passivity here means that no unitary within the fixed number sector can lower the mean energy. This is a condition on the preparation. It is stronger than testing an arbitrarily small set of allowed moves. It requires stationarity and ordered populations. Indeed varying a unitary infinitesimally in both directions gives zero commutator with energy. Diagonalize within degeneracies. An inverted pair could be swapped to lower energy. Conversely the squared moduli of a unitary form a doubly stochastic matrix, and an ordered population list already gives the minimum energy among permutations. See [Pusz and Woronowicz on passivity](https://doi.org/10.1007/BF01614224). We use single-copy sector passivity. We do not infer a Gibbs state from it.

## 2. How a two-bit history knows the sign

Denote the two opposite configurations by $x=LR$ and $y=TB$, and write $u=hx/2$, $v=hy/2$. In the adjacent order $LT,TR,RB,BL$ the two columns are $(1,1,-1,1)/2$ and $(-1,1,1,1)/2$. They are orthonormal. Each pair $(x,u)$ and $(y,v)$ carries the same block

```math
h_*=\begin{pmatrix}0&2\\2&\Delta\end{pmatrix},\qquad
\Omega^2=4+\Delta^2/4,\qquad k=\Delta/(2\Omega).
```

The two orthogonal remaining directions are adjacent configurations in superposition, each of energy $\Delta$. Call their span dark because it cannot reach an opposite pair. The active block energies are $\Delta/2\mp\Omega$, strictly below and above the dark energy. A stationary state has no coherence between distinct energies. It can have arbitrary coherence inside the degenerate spaces.

Let $L,M,U$ be the total weights at the low, middle and high energies. Use $H=L+U$, $G=L-U$. Within the active subspace the measurement only asks which member of a pair is occupied. Tracing over which copy of the block is present leaves a two-by-two matrix. The two spectral projectors are $`(I\mp(h_*-\Delta I/2)/\Omega)/2`$. The reduced state is thus

```math
\rho_*=\begin{pmatrix}A&c\\ c&B\end{pmatrix},
\quad A=(H+kG)/2,\quad B=(H-kG)/2,\quad c=-G/\Omega.
```

In particular $2(A-B)=-\Delta c$. The first row of the propagator, omitting a common phase, is $(\cos\Omega T+i\Delta s/2,-2is)$ where $s=\sin(\Omega T)/\Omega$. An initial parity measurement separates the opposite and adjacent spaces. It clears $c$ and leaves the diagonal masses. The two directional joint crossing probabilities are $4s^2 A$ and $4s^2 B$. This proves the [table](Tables.md). It also yields the signed difference

$$
P(+,-)-P(-,+)=4s^2 kG.
$$

The same formula averages over common independent waiting times. The signal is zero at revivals. For positive $G$ away from these times its sign equals that of the interaction. No difference between $A$ and $B$ is assumed.

**Why nonuniformity suffices.** In a passive sector let the six populations in descending order be $p_1,\ldots,p_6$. Then $G=p_1+p_2-p_5-p_6$. It vanishes only when all six coincide. For $D=\frac12\sum_j|p_j-1/6|$ the sharp bounds are

$$
\frac65 D\le G\le 2D .
$$

The upper bound follows by subtracting the uniform population and using absolute values. For the lower bound decompose the descending list into mixtures of uniforms on the first $j$ levels with weights $j(p_j-p_{j+1})$, taking $p_7=0$. Their gaps are $1,1,2/3,1/2,1/5,0$ and their distances $1-j/6$. Use linearity of the gap and convexity of distance. A pure lowest state attains the lower ratio. Moving probability from the last to the first level of the uniform state attains the upper. [Bounds.lean](Bounds.lean) verifies both sharp bounds. At a uniform input the original sign ambiguity survives every restricted history. If higher energies are favored, the sign rule can reverse.

## 3. Obtain the table using local readings

A direct parity measurement must preserve superpositions within the two outcomes. [One possible meter](Meter.md) does so on a restricted interaction family. For the endpoint inference alone there is a simpler route. Use two arms on identically prepared trials, with the same delay law.

* Read all occupations initially and finally. This gives $A$ and the rate $r$ of moving from an opposite pair to any adjacent pair. Resolving which opposite configuration was present does not change this rate. Call the final opposite frequency over all inputs $f_{\rm all}$.
* Read just the left occupation initially, preserving coherences within each outcome. Ignore that result. Read all occupations finally. Call the final opposite frequency $f_L$.

Let $P=uu^\dagger+vv^\dagger$ be the projector onto the returning adjacent directions. Its diagonal is $1/2$. Its only nonzero off-diagonal entries join $LT$ with $RB$ and $TR$ with $BL$. The left reading destroys both. The returning adjacent population after either initial procedure is $(1-A)/2$. The first arm loses all opposite-to-adjacent coherence. In the second, half of each relevant coherence survives. Indeed $\langle u|n_L|u\rangle=\langle v|n_L|v\rangle=1/2$ and $\langle v|n_L|u\rangle=0$. Opposite-to-dark matrix elements vanish by stationarity. With no initial intervention the interference term must be $r(A-B)$ to maintain the stationary probability $A$. Thus

$$
f_{\rm all}=A+r(1-3A)/2,\qquad
f_L-f_{\rm all}=r(A-B)/2,\qquad f_L=A+r(M-A)/2 .
$$

Consequently $M=A+2(f_L-A)/r$ and $B=1-M-A$ whenever $r>0$. Only one extra arm is needed at the first duration. The separate [intermediate-record test](Controls.md) has an exact factor-of-two correction when using resolved sites on the paths specified there. A miscalibrated first read, unequal delays or record-dependent loss can mimic a difference. [The spin calculation](blind.py) tests both arms.

## 4. An alternative without selecting the particle number

The [four-arm check](passive.py) uses joint, unnormalized probabilities. For the pair $LR$, in the coarse arm require an initial left occupation, then a final left and right occupation. In the fine arm also measure and forget the initial right occupation after the left. Repeat for $TB$. Sum the two coarse-minus-fine differences. In the two-particle sector only the selected opposite configuration can contribute to each final result. The extra read removes the remaining half interference for that channel. The adjacent terms are unchanged since on adjacent pairs the other occupation is determined by the first. The sum is

```math
S=\Delta\,\frac{\sin^2(\Omega T)}{\Omega^3}G,
```

now with $G$ using **unnormalized** sector masses. Zero or one particle never meets the final condition. Four particles give equal results. Three particles are a single hole with Hamiltonian $2\Delta I+K_h$, where $K_h$ is real hopping and $K_h^2=2I$. After requiring the left site occupied the hole may be at $R,T,B$. Reading the right site removes terms between $R$ and $T,B$. To finish at $T,B$, amplitudes from $R$ are purely imaginary and those from $T,B$ are real, up to a common phase. The interference sum is proportional to $`\sum_{j=T,B}(K_h)_{jR}\,\mathrm{Im}(\rho_{Rj})`$, zero by the $RR$ component of stationarity. The exchanged pair has the same cancellation. Cross-number terms are invisible to all these effects.

This is one example of using a deliberately added measurement to reveal a distinction. Related protocols and their environmental limitations are discussed in [Subtleties of witnessing quantum coherence in nonisolated systems](https://doi.org/10.1103/PhysRevA.98.052328). [The report](passive.txt) also gives a nonstationary preparation with identical energy populations that reverses the predicted sign. Ordering alone without the commuting state is inadequate.

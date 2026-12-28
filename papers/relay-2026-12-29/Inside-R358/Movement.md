# Can the observer's switch and clock run on the same motion?

**R358 · A finite realization, a return cost and an ambiguity about orientation**

[Two-step experiment](Quarter.md) · [Calibration](Reference.md) · [Calculation](movement.py) · [Output](movement.txt)

One time-independent Hamiltonian can run every instruction of the proposed seven-setting test, including the preparation, switch, clock and output memories. At each completed instruction it restores the work bits and two phase references while leaving the result in fresh record slots. The Hamiltonian conserves total excitation number. The price includes a prepared program, low-entropy registers, specifically chosen interactions and a finite reading window.

There is a limit to what even perfect records would establish. With one preparation the device has two separate references of definite orientation. With a second, real preparation neither reference has any local orientation. **Both preparations produce the same entire record state** on this menu. The detector can be sensitive to the relation between references even when neither has a separate direction. The second preparation violates the independence needed to interpret the calibration as measuring a local scalar phase.

## 1. One design for all seven instructions

All quantities below are logical until encoded in section 4. Site $S=0$ is home and $S=1$ away. A hidden bit $A$ and the site begin at zero. There are two reusable reference bits $R,T$ and two fresh record bits $X,Y$ per instruction. Let

```math
H=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},
\qquad J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},
\qquad |r_\sigma\rangle=(|0\rangle+i\sigma|1\rangle)/\sqrt2,\qquad \sigma=\pm1.
```

Then $J|r_\sigma\rangle=i\sigma |r_\sigma\rangle$. First take the product $|r_+\rangle_R |r_+\rangle_T$. A pulse applies $J_R^g$ only when $S=0$, where $g=0,1,2$ means idle, quarter turn, sign. The reference state is unchanged and the home amplitude receives $(i\sigma)^g$. A fourth instruction $g=3$ copies the site into $X$ by controlled XOR instead. One route bit selects calibration or main. The pulse slot does not consult the route bit. The six operations in order are

| Slot | Operation |
|---|---|
| 1 | Apply $`V=(H_S\otimes I_A)\mathrm{SWAP}_{S,A}`$. |
| 2 | Use the pulse or copy the site into $X$. |
| 3 | Main uses $V$ again. Calibration applies $J_T^{-1}$ conditional on home and then $H_S$. |
| 4 | Copy the site into $Y$. |
| 5 | XOR $Y$ back into $S$, clearing $S$. |
| 6 | Restore the remaining working registers by the rule below. |

The calibration menu has three pulse choices. The main menu has all four choices. Each slot is a unitary, extended by an arbitrary unitary on unused program labels. All its matrix entries in the indicated basis are real. The calibrated click is $Y=0$. The joint read uses the ordered pair $X,Y$. The deterministic program is part of the initial state. There is no outside step selection once launched.

### Main route

Slot 1 gives $|+\rangle_S|0\rangle_A$ where $|+\rangle=H|0\rangle$. Slot 3 puts the entire preceding state of $S$, including any correlations, on $A$ and creates a fresh $|+\rangle$ on $S$. Thus the final probabilities are $1/2,1/2$ for every pulse. With a read, all four joint probabilities are $1/4$. Keeping the first copy in $X$ reproduces the projective probabilities because the two branches retain orthogonal records.

For a pulse, slot 6 applies $J_R^{-g}$ conditional on $A=0$ and then $H_A$. For a read it XORs $X$ into $A$. Either way $A$ returns to zero. The final record state is $|0,+\rangle_{XY}$ for a pulse or $|+,+\rangle_{XY}$ for a read. The site and hidden bit supply exactly four internal dimensions for this two-step data table, consistent with the lower bound for the pure reversible rival in [Quarter](Quarter.md). This counts only the motion between externally specified operations. The complete laboratory has additional resources. Agreement here concerns this menu, with no claim about arbitrary injected states or longer experiments.

### Calibration route

Consider either aligned product $|r_\sigma,r_\sigma\rangle$. After slot 3 the site amplitudes are

$$
\frac{z+1}{2},\qquad\frac{z-1}{2},\qquad z=(i\sigma)^k,\qquad k=g-1.
$$

For $k=0$ the site is home with certainty. No cleanup is required in slot 6. For $k=\pm1$ the two amplitudes have ratio $z$ and equal magnitude. Slot 6 applies $J_R^{-k}$ conditional on $Y=1$, followed by $(I-kJ_R)/\sqrt2$ unconditionally. The first operation cancels the ratio. The second cancels the remaining phase because $(1+z)(1-z)=2$. Both operations preserve the recorded outcome probabilities, and both are after the fixed detector has written its answer. They leave the record state $|0,+\rangle$ independently of $\sigma$. The reference pair returns exactly, including relative phases between the two aligned sectors. This realizes the calibration table $(1/2,1,1/2)$ in the order idle, quarter, sign.

## 2. Which orientation has actually been measured?

At the quarter setting the home branch applies $J_R J_T^{-1}=-J_R J_T$. Since this product is Hermitian, the click probability for an arbitrary initial pair state $\rho$ is

$$
p_{\rm click}=\frac{1+\mathrm{Tr}(\rho(-J_R J_T))}{2}.
$$

For independent references the expectation factors into their two real orientations $\langle -iJ_R\rangle\langle -iJ_T\rangle$. However the real state

$$
|\Phi\rangle=(|00\rangle-|11\rangle)/\sqrt2
=\frac{|r_+,r_+\rangle+|r_-,r_-\rangle}{\sqrt2}
$$

also gives a certain click. Each reference separately has density $I/2$, with $\langle-iJ\rangle=0$. Tracing out the pulse reference immediately after the home-controlled quarter turn erases the site's coherence. The analyzer can recover it using the partner reference. At the point of recombination the site and analyzer are correlated. A fixed binary effect on the reduced site state alone need not represent the analyzer.

The cleanup calculation proves more than matching probabilities. On the two-dimensional aligned subspace the completed instruction acts as the identity on the pair tensored with the same output for each basis vector. It therefore works on every superposition in that subspace. By induction a whole fixed batch has the same pure record state for the product and entangled preparations. Even a joint measurement of all finished record slots cannot distinguish those preparations. The pair itself remains distinguishable with further access. This result is specific to the given instructions and preparation. It supplies an explicit reason to test independence or to treat both references as part of the instrument.

The output states remain coherent. The stated statistics use a read in the record basis. Extra redundant copies in that basis can be incorporated with extra blank bits and controlled copies. The construction supplies no irreversible selection of a unique outcome.

## 3. Where the changed charge goes

Suppose the visible site is one physical mode with occupation $N_S=0,1$. If a closed unitary preserves $N_S+Q_{\rm rest}$ and takes the empty mode to occupation probability $1/2$, the rest must lose mean charge $1/2$. It cannot return unchanged at that instant. More generally let $Q_{\rm rest}$ have spectral range $r>0$. If the site's occupation differs from $1/2$ by at most $\epsilon$, the trace distance of the two rest states obeys

```math
\frac12\|\rho'_{\rm rest}-\rho_{\rm rest}\|_1\ \ge\ \frac{1/2-\epsilon}{r}.
```

Subtract the lowest eigenvalue of $Q_{\rm rest}$ and divide by $r$ to obtain an effect. Its expectation change is bounded by trace distance. This proof requires no tensor-product assumption on the final state. Exact recovery of every other marginal would also leave the total mean charge of the rest unchanged for an additive charge.

Use a partner mode $B$ and encode $|0\rangle_S$ as $|0,1\rangle_{S B}$ and $|1\rangle_S$ as $|1,0\rangle_{S B}$. The initial split moves half a charge out of $B$ in expectation. Its reduced density changes from one occupied mode to $I/2$, with trace distance exactly $1/2$. This saturates the bound for a single-unit partner when the other charges are fixed. A physical observer who can touch only the bare mode cannot implement the coherent recombination in this encoding. Access to the partner rail is essential. The fifth slot returns the charge after the site has been copied. The reusable laboratory restores the pair of rails over the complete instruction.

## 4. A single time-independent generator

Use one excitation in two modes per logical bit, and one in four modes for the pulse label. For $b$ trials there are four reusable logical bits, two program labels per trial, two record bits per trial and one clock excitation. Thus the total occupied-mode count is $Q=5+4b$. In each slot the logical gates act on the corresponding one-excitation subspaces and can be extended by identity on other occupation sectors of their participating registers. Each then commutes with the number in each participating register. The pulse gate uses the same logical matrix regardless of the route or trial. The Hamiltonian assumes the physical couplings realize those identities.

Concatenate the $6b$ slots and append $6b$ idle slots. Write $N=12b$, let $G_j$ denote slot $j+1$ and place the clock excitation at position zero on a path $0,\ldots,N$. With $\hbar=1$, a positive energy scale $\Lambda$ and a common bare excitation energy $\omega$, use

$$
K=\omega Q+\frac{\Lambda}{N}\sum_{j=0}^{N-1}\sqrt{(j+1)(N-j)}
\left(|j+1\rangle\langle j|\otimes G_j+
|j\rangle\langle j+1|\otimes G_j^\dagger\right).
$$

Here $Q$ in the operator formula is the total number operator. The displayed clock action is on the one-excitation sector. Each hop preserves the clock excitation and the data charges. Thus $[K,Q]=0$. The couplings join neighbouring clock positions but can condition on several other registers. This is no claim of a spatially local two-body law. A register returning to its logical state at a completed clock position is a conditional statement during propagation. The clock stays coherent across positions.

Put $W_0=I$ and $W_{j+1}=G_j W_j$. Conjugating by $\sum_j |j\rangle\langle j|\otimes W_j$ removes the gates from the interaction in the transported basis. The remaining weighted path is $\Lambda\sum_{k=1}^N X_k/N$ on symmetric states of $N$ mathematical bits, grouped by Hamming weight. A single flip joins successive normalized weight states with summed coefficient $\sqrt{(j+1)(N-j)}$ by counting the $N-j$ options per string. Thus the interaction has norm $\Lambda$, initial mean zero and initial variance $\Lambda^2/N$. The bare energy in the selected sector is $\omega(5+4b)$. The interaction width is fixed while the clock length and travel time grow.

Expanding the product of commuting bit rotations gives the exact state, up to a common bare phase, from a clock-zero launch with data $\psi$,

$$
\sum_{j=0}^N \sqrt{\binom Nj}(-i\sin u)^j(\cos u)^{N-j}
|j\rangle W_j\psi,\qquad u=\Lambda t/N.
$$

At $\tau=\pi N/(2\Lambda)$ the complete tape has executed with certainty. No externally applied pulse or pause is required after launch. For every clock position $j\ge N/2$ the records and restored work registers are identical. For $2\tau/3\le t\le4\tau/3$ put $p=\sin^2 u\ge3/4$. The probability of an unfinished clock position is at most

```math
\sum_{j<N/2}\binom Nj p^j(1-p)^{N-j}
\ \le\ [4p(1-p)]^{N/2}\ \le\ (3/4)^{N/2}.
```

Each summand's probability factor is bounded by $[p(1-p)]^{N/2}$. At $b=5,800$ this gives 69,601 clock positions, 23,205 occupied modes and a window miss probability below $10^{-4347}$ in the ideal model. A clock miss must count as a failed run or be charged to the error budget. At $2\tau$ the motion has rewound the records. There is no permanent memory from a finite cycle. Preparing the blanks, arranging an actual read within the window and preserving its results require further physical resources.

## 5. Reproduction and limits

Run `python -B movement.py` with NumPy. The [calculation](movement.py) builds the six real gates for each instruction, checks the two product orientations and their real entangled superposition, then evolves an 832-coordinate one-instruction Hamiltonian directly by Taylor steps at 48 times. It checks the complete state in the finished positions, the clock distribution, the interaction variance and the return. The [output](movement.txt) also includes an integer check on the batch window bound. The full 5,800-trial result follows by induction and the path formula. No physical run is reported.

The construction uses established methods of [circuit clocks](https://arxiv.org/abs/1712.07395), [perfect state transfer](https://arxiv.org/abs/quant-ph/0309131) and [simulating complex operations with real matrices](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.102.020505). It is an implementation of a finite experiment within assumed quantum mechanics. It leaves open why these interactions, initial states and conserved charges would occur in nature. The Hamiltonian is real in this basis, while time evolution still uses the complex Schrödinger equation.

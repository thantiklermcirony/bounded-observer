# Everyone has a revealing question. Is it the same question?

**Daniel John Murray · Bounded Observer · R379 pilot · 29 December 2026 · Local proof for review**

[Finite service theorem](../Draft-R378/Room.md) · [Calculation](parity.py) · [Results](parity.txt) · [Scalar checks](Order.lean) · [Lean dependencies](Order-log.txt)

A closed device can supply four fresh operations and fail on the fifth. The large tester in R378 knew how to save every quantum output. Here the observer can discard each output immediately after reading it, keeping only one running sign. What can that observer establish?

[The sharper six-call result](Six.md) uses the reset identity in Section 6 to find the minimum horizon. The preliminary fourteen-call construction below is retained because it explains independent preparation.

**For every minimal device studied below some such question detects the fifth-use failure. For every single fixed binary question there is a minimal device for which that question gives exactly the independent answer.** The second statement even allows a tester with unrestricted quantum memory. This is a difference in what an observer knows about the instrument. A common binary question becomes possible over fourteen calls on that same device. The accuracy of its first four uses forces the hidden reset needed for the test.

## 1. The experiment

Take the two qubit examples of R378. The same joint unitary acts at each call on port and hidden reservoir, initially maximally mixed and independent of the tester. Require the first four calls to agree exactly with four independent uses of either real-basis dephasing or replacement by $I/2$ for every ordinary fixed-order intervention, including coherent ones. Use the respective minimum reservoir dimensions $D=4,16$. Compare five calls with five independent uses of the same target channel.

The small test fixes a pure input at each of five calls and either ignores the output or measures a specified two-outcome spin component. It multiplies the observed signs, recording just the running parity. No quantum state persists in the tester. The schedule, counter, fresh state preparations, exact axes and classical parity register are supplied. One bit counts the outcome memory alone. Every contrast quoted is an absolute difference in **expectations of signs**. The difference in the probability of a positive answer is half that number. A nonzero contrast is not a guaranteed decision on one run.

| Target | Guaranteed contrast for some fixed product test on each device | Mean product of signs from independent twins under a common random setting |
|---|---:|---:|
| Dephasing | $1/\sqrt{54}$ or greater | At least $1/108$ |
| Replacement | $1/144$ or greater | At least $1/62208$ |

The independent target gives zero for the tests in the table. We do not claim the guaranteed contrasts are optimal.

### A mathematical tool, not part of the small instrument

Write $\rho$ for the joint state obtained in thought by supplying halves of five normalized Bell pairs and retaining outputs with their partners. Its rank is at most $D^2$ by R378. All ordinary tester probabilities are linear in this state. Indeed expanding the five slots in matrix units gives each tester probability as a contraction of the entries with fixed coefficients from the tester's operations. This remains true for adaptive settings when the path probabilities are summed without postselection.

For $m$ qubits use Hermitian Pauli strings $P$ from $I,X,Y,Z$ with $c_P=\mathrm{Tr}(\rho P)$. Orthogonality gives $\sum_P c_P^2=2^m\mathrm{Tr}(\rho^2)$. The identity coefficient is one. For an input state $\sigma$ and output observable $Q$, insert $2\sigma^T\otimes Q$ into that slot of $\rho$ to obtain the expectation. This follows by expanding the Bell projector in matrix units. The tensor product of these insertions gives the output parity expectation for the actual sequential product experiment.

## 2. Dephasing

Since the first call leaves both basis states unchanged and the reservoir has full rank, each basis subspace $|x\rangle\otimes\mathbb C^D$ is invariant. Indeed the average leakage is a sum of nonnegative squared amplitudes with all starting bath states weighted positively. The interaction is therefore controlled by the input bit with unitary reservoir blocks $V_0,V_1$. The Choi state is supported on $|00\rangle,|11\rangle$ in each slot. Use these as the two basis vectors of one logical qubit per slot. The target is $I/32$. For bit strings $x,y$ of length five,
$$
 \rho_{xy}=\mathrm{Tr}(V_y^\dagger V_x)/(32D),\qquad
 V_x=V_{x_5}\cdots V_{x_1}.
$$
If $x_1=y_1$ the first blocks cancel by trace cyclicity. If $x_5=y_5$ the last blocks cancel directly. The four-call hypothesis in either case gives the target entry. Thus all nonidentity Pauli coefficients vanish except those using $X$ or $Y$ at both endpoints. Their total squared weight is at least $32/16-1=1$.

At the first and last slots prepare $|+\rangle$ and measure $X$ or $Y$ uniformly. The resulting logical operator is precisely the chosen axis, by restriction to the two-dimensional support. At each interior slot independently choose one of three actions with equal probability.

* Prepare $|+\rangle$ and measure $X$.
* Prepare $|+\rangle$ and measure $Y$.
* Prepare a fair computational bit $b$ and ignore the output. The logical insertion is $I+(-1)^b Z$.

For the last option the mean square of $a+(-1)^b c$ is $a^2+c^2$. In local Pauli coordinates the second moment of the interior insertion is therefore $I_4/3$. The endpoints have second moment $I_2/2$ on the supported two axes. Independence gives a mean squared parity expectation at least $1/(2^2 3^3)=1/108$. Keep all but the last setting fixed. The expectation has two components as the last axis varies over $X,Y$. Measuring along the normalized vector of these components gives a square equal to their sum of squares, twice their average. Some deterministic setting thus has contrast at least $1/\sqrt{54}$.

## 3. Replacement

Now $m=10$. The nonidentity coefficients have total squared weight at least $1024/256-1=3$. Tracing out the last output removes the last interaction and leaves four independent calls with the last untouched partner. Thus all these nonconstant coefficients use a nonidentity final output. The target is $I/1024$.

Choose each input uniformly among the six signed Pauli eigenstates. Its transposed insertion has second moment $\mathrm{diag}(1,1/3,1/3,1/3)$ in Pauli coefficients. On each earlier output uniformly choose to ignore it or measure $X,Y,Z$, giving second moment $I_4/4$. Always measure the last output, choosing a uniform Pauli axis with moment $I_3/3$. Every squared term has weight at least $1/(3^5 4^4 3)$. Summing gives mean square at least $1/(3^5 4^4)=1/62208$. Optimizing the final axis as above gains a factor three in the square. Hence some fixed test achieves at least $1/144$.

**A check on the spectrum.** The rank inequality suffices. In both examples equality holds for the stated dimensions. Under maximally mixed inputs the hidden reservoir evolves by the unital trace-preserving map with Kraus operators given by port blocks divided by $\sqrt2$. Four-step products are a full orthogonal basis of the bath matrix space with equal norms by the four-call Choi table and minimality. Their sum of Kraus actions is complete depolarization, as is seen by changing to normalized matrix units. Composing once more leaves it unchanged. Thus the fifth-call history Gram matrix has exactly $D^2$ equal nonzero eigenvalues, the spectrum of the normalized Choi matrix of that reservoir map. The two matrices have the same nonzero spectrum as the two Gram products of its vectorized Kraus matrix.

## 4. Why a single preselected binary answer can always be fooled

**Dephasing family.** Take two maximally mixed qubit cells, acting on the first then swapping the cells after every call. For port bit $x$, apply to the active cell
$$
             V_x(\theta)=H\mathrm{diag}(1,e^{i\theta})Z^x ,
$$
where $H$ is the Hadamard matrix. Each cell supplies two perfect uses. Indeed its one-visit products are orthogonal. For two visits the only additional trace to check has different first and last bits. The first difference transforms $Z$ into $X$ by the common factor $H\mathrm{diag}(1,e^{i\theta})$. It is then traced against $Z$, giving zero. These history identities give agreement under all four-call interventions, since the cells are independent.

At $\theta=0$ the five-slot logical state is
$$
                    \rho_0=(I+X\otimes I\otimes Z\otimes I\otimes X)/32 .
$$
The second cell contributes two independent slots. For the first cell's three visits the only possible off-diagonal entries differ at the first and last bits. For middle bits $b,b'$ their relative weight is
$`\mathrm{Tr}(X Z^b X Z^{b'})/2=(-1)^b\mathbf{1}_{b=b'}`$.
This proves the displayed formula. At $\theta=\pi$ the two labels exchange on every visit. Conjugating each logical slot by $X$ flips the sign of the middle $Z$, so $(\rho_0+\rho_\pi)/2=I/32$.

Any fixed binary tester has some probability $p(\theta)$ of a positive answer. Its ideal probability is the average at the two endpoints by linearity. Since $p$ is continuous, some single fixed device in this family gives the ideal probability exactly. The device depends on the question. It does not choose the parameter mid-experiment.

**An observer can miss this forever.** In the $\theta=0$ example, prepare $|+\rangle$ and measure $X$ every time. This measures the active cell in the computational basis and then applies $H$. At the next visit its two outcomes are equiprobable conditional on the entire previous record. Thus every finite string is fair and independent, identical to the fresh target. Now keep the first and fifth $X$ readings, but send $|0\rangle$ at the third call and ignore that output. On the active cell this extra visit simply applies $H$ again, undoing the previous $H$. The fifth sign must equal the first. Calls two and four touch the other cell. The matching probability was $1/2$ in the ideal device and is now one in the closed device. Only the third input needs changing.

**Replacement family.** Use a queue of four maximally mixed qubits. Emit the front one and append the incoming qubit after an arbitrary fixed rotation $U$. The first four outputs are exactly independent. The fifth is the first input rotated by $U$, including any correlations with the tester. Averaging $U$ over $I,X,Y,Z$ completely depolarizes this input even with an entangled partner. Thus the average of the four five-call processes is the independent target. Some two values bracket the target probability of any fixed binary tester. Join the rotations by a continuous unitary path, obtained by diagonalizing their relative unitary and interpolating its eigenphases. The intermediate value argument gives an exact match by one member.

These failures cover binary decisions with private randomization and coherent control within ordinary channel slots. The final answer must really be binary. Reporting the chosen setting together with the outcome retains more information. A binary answer at each of many independently restarted trials is a different experiment.

## 5. A way to ask one common question

Use two independently initialized copies of the **same** device. Choose one random product setting by Section 2 or 3 without optimizing the last axis. Use it on both, including identical input choices. Return the product of their output parities. Conditional on the setting $s$ the expectation is $\mu_s^2$, the square of the single-device expectation. Averaging over $s$ now gives the strictly positive lower bounds in the table for every device. The ideal product has expectation zero. Equivalently the twins agree with probability at least $1/2+1/216$ or $1/2+1/124416$, respectively. The guaranteed excesses are small. They do not constitute a high-confidence decision on one pair.

This is a precise cost of dropping calibration in this comparison. Independent replication and identical design replace a device-specific choice of axis. Simply repeating the experiment on the same exhausted reservoir need not work. A second copy with a different hidden orientation need not work either. The next section removes the second copy.

## 6. The device supplies its own reset under a specified input

The independent twin is unnecessary in this exact class. One can ask a single binary question of the same device over **fourteen calls**.

1. Draw one setting by Section 2 or 3, including all preparation signs. Run the five product measurements and hold their parity.
2. For four calls supply a new uncorrelated $I/2$ each time and discard each output. Keep the parity isolated.
3. Repeat the same five settings and continue multiplying into the previous parity. Return that single sign.

The final expectation has the same uniform lower bound as the twin test. It is zero for the independent target. In the dephasing model each of the four intervening inputs may even be the pure state $|+\rangle$, because tracing a controlled interaction over the port removes its off-diagonal entries. For replacement we use genuinely fresh maximally mixed inputs. The measurement program and the ability to discard outputs are real resources. We have removed the assumption of an independent reservoir restart, not all external resources.

### Why the reset is forced

Here is the underlying identity without any qubit convention. Let the port dimension be $d$, and let $U_{ij}$ be the blocks of a fixed joint unitary acting on a reservoir of dimension $D$. Put $B_{ij}=U_{ij}/\sqrt d$. The map on the reservoir for one discarded maximally mixed port is
$$
 T(X)=\sum_{ij}B_{ij}X B_{ij}^\dagger .
$$
Write $B_w$ for the ordered product of these blocks for an $n$-call history $w$. Form a matrix $A$ with columns $\mathrm{vec}(B_w)/\sqrt D$.

* The normalized Choi state for the **visible** $n$-use experiment with an initially tracial reservoir is $(A^\dagger A)^T$, up to reordering the signal indices.
* The normalized Choi state of the **hidden** channel $T^n$ is $AA^\dagger$.

Both identities follow by expanding the Bell pairs. Hence the nonzero spectra agree, with multiplicities, even if the device fails to give independent uses.

Suppose now the visible state is flat on a support of exactly $D^2$ dimensions. Then $AA^\dagger=I_{D^2}/D^2$. Applying that Choi identity to matrix units gives the **replacement map on every reservoir input**
$$
                  T^n(X)=\mathrm{Tr}(X)I_D/D.
$$
For any retained register $R$ and any joint input $Y$ the extended map returns

```math
          (\mathrm{id}_R\otimes T^n)(Y)=\mathrm{Tr}_{\rm bath}(Y)\otimes I_D/D .
```

This follows by linearity on each matrix element of $R$. In particular, the previous answer is intact and has no correlation with the new reservoir. Recovery of the reservoir marginal alone would have been insufficient.

For four independent dephasings the visible support size is $2^4=4^2$. For four independent replacements it is $4^4=16^2$. Both are flat, so the identity applies without any assumption on the particular hidden unitary beyond those of Section 1. The repeated sign expectation given the setting is exactly the square of the first. The square survives averaging over settings despite the ambiguity about the first sign.

**Four discarded calls are minimal for this reset task.** Each tracial-input step of a controlled dephasing interaction has at most two Kraus operators, and any such qubit-port step has at most four. Three steps therefore have Choi rank at most eight or 64, respectively. A fully replacing reservoir channel has rank 16 or 256. This proves minimality for complete replacement by this discarded-input protocol. It does not prove that fourteen calls are necessary for every possible binary tester. The [cyclic test](Six.md) sharpens the horizon to exactly six for the two qubit examples.

### A stability check

If the visible normalized Choi state is within trace distance $\epsilon$ of any flat rank-$`D^2`$ target, then the hidden normalized Choi state is within $\epsilon$ of $I_{D^2}/D^2$. Indeed the sum of its eigenvalue excesses above $1/D^2$ equals its trace distance from the uniform state. Project the visible state onto the same high-eigenvalue sector of its own spectrum. The flat target assigns at most the sector rank divided by $D^2$ there, so the excess is bounded by the visible trace distance.

For a joint input including a reference, the hidden output is consequently within trace distance $\min(1,D\epsilon)$ of an independent tracial replacement. To see this, purify the input and express the pure vector as $(L\otimes I)|\Phi_D\rangle$ for a normalized maximally entangled vector and $\mathrm{Tr}(L^\dagger L)=D$. Left and right multiplication of the normalized Choi difference by $L\otimes I$ and its adjoint costs at most $`\|L\|_{\rm op}^2\le D`$ in trace norm. Discarding the purification cannot increase trace distance. The error in a final sign expectation due to the imperfect separating reset alone is thus at most $2D\epsilon$. The earlier five-use guarantees have their own exact premises. This estimate does not automatically extend those guarantees to arbitrary imperfect devices.

### Scope for a finite observer

A single stored sign suffices for the response, but the random program must survive to be repeated. If the device can also read this program, if the source of fresh probes is correlated with the reservoir or if extra hidden states enlarge $D$, the argument can fail. The five-use impossibility and the fourteen-use construction make this dependence on physical access explicit.

## 7. Verification and limits

Run `python -B parity.py` with NumPy. The script constructs all four- and five-use history matrices for the displayed families, checks their ranks via their Gram products, performs the Pauli transforms, checks the endpoint mixtures and evaluates the simple interventions directly. It samples 17 angles in the first family. It also checks all entries of the hidden reset superoperator for 34 cases and runs 306 fourteen-call comparisons including the signed register at the reset boundary. All finite examples are synthetic. The initial implementation normalized the replacement blocks twice. The four-use identity check rejected that version. The corrected code uses unscaled port blocks and a single Bell normalization.

[Order.lean](Order.lean) checks a sign second moment, an intermediate-value argument on connected spaces, extraction of a setting from a weighted average, the independent agreement identity and the change of quantifiers. The channel and measurement reductions above are written proofs for review. The R378 result uses the same model of a fixed joint unitary. If one only requires a device to reproduce a particular sequence of votes, the resource bounds and the conclusions here need not follow.

# A reset that works only when the source is known

**R81 · Daniel John Murray · Bounded Observer programme · Local theoretical study**

[Combined apparatus](README.md) · [Replay](audit.py) · [Interval results](audit.txt) · [Energy-sector budget](../Fuel/README.md)

In the [14-round construction](README.md) the head can be restored because the source and the state attached to each final letter are known. What if we ask the same apparatus about something it could not predict?

After preparing the three pairs, independently choose a private fair sign on each pair. This changes only a relative phase. Each pair becomes $(|01\rangle\pm|10\rangle)/\sqrt2$ and still has one excitation. The eight choices are mutually orthogonal. Their mean input has exactly the same energy, and the same individual qubit states, as the original source. The sign settings and all audit information are isolated from the writer. The meter and question circuit stays fixed. Give the reset mechanism the benefit of an optimal redesign.

| Test using the same 1,417-cell bath | Fixed original source | Independent hidden signs |
|---|---:|---:|
| Best valid first write and reset | 1 | 0.862240505192… |
| Best probability of all 14 valid, conditional on carrying out the work | 1 | Between $3.2004\times10^{-7}$ and $3.2315\times10^{-7}$ |
| Least bath size for 14 certain resets in the respective task | 1,417 | 11,276 |

The [online calculation](../Online/README.md) sharpens the 14-round bracket to an exact recurrence. The sealed optimum is about $3.229919003123\times10^{-7}$. It also solves the variant in which the writer may consult the earlier letters.

The change comes from having to put the information left in the measuring head somewhere. The three signs are a supplied input. This audit addresses the cost of receiving them. It does not generate that input independently inside the original closed machine.

## 1. A test the writer cannot change after the fact

Retain an isolated audit copy of the actual letter $y$ immediately before transfer. Check that the archive receives that letter, the used battery is discharged and the complete head returns to the specified pure launch state. Without the audit copy, a successful-looking device could replace an inconvenient letter by another. The copy and the test need their own resources. The writer has no access to either. One can use an ideal projective check of the head after each round and isolate its pass flag. Count any failed round as a failure for the whole prefix. No extra states carrying rejected information are allowed in the pass subspace.

Grant the writer the head, the next mixed archive cell, one charged bit and the entire bath. It may depend on the actual letter but cannot alter the earlier meter gates, read the private settings, use old letters as extra workspace or export other information on a successful branch. This is the [online transfer model](../Fuel/README.md). The timing circuit may schedule the work independently. It cannot receive residual data.

## 2. Why one question can cost eight dimensions

Define the eight-dimensional code $`\mathcal C=\mathrm{span}\{|x,\bar x\rangle:x\in\{0,1\}^3\}`$ in the signal and partner order of [Device](../../R80/Device/README.md). The hidden-sign input is $I_{\mathcal C}/8$ when the private settings are not revealed. Let $A_y$ be the map from this code to the 20-dimensional three-excitation space, obtained from the two meter gates, question rotation and binary test by selecting the output register $y$. Put
$$
 \sigma_y=A_y A_y^\dagger/8,\qquad
 \lambda_{y,1}\ge\lambda_{y,2}\ge\cdots\ge0 .
$$
These eigenvalues are unnormalized. Their sum over all letters and indices is one. For fixed $y$, a unitary that resets the residual head without any other place to store information could only handle rank one. Here 64 energy-test letters have rank four. All **128 transverse-test letters have rank eight**.

For a direct check, let $V$ be the joint signal map on the three meter inputs at the selected two sign pairs, and $F$ the selected binary effect on the three partners. The nonzero eigenvalues are those of the eight-by-eight Gram matrix

```math
 \frac1{48}\left[\langle Vx|Vx'\rangle\,
 \langle\bar x|F|\bar x'\rangle\right]_{x,x'}.
```

The factor includes $1/6$ from the question and $1/8$ from the mixture. Energy tags keep four diagonal entries. Transverse tags have diagonal $1/2$ and connect only disjoint pairs of complementary partner words by exchanges. The off-diagonal magnitude of the tag on each such pair is $1/2$. Each block reduces to a singleton or a two-by-two Hermitian eigenproblem. The meter phases depend only on the original signal bits and drop out of the block eigenvalues.

The [checker](audit.py) uses 210-bit ball arithmetic for the radical entries, then sorts rational lower and upper endpoints separately. It also applies the full original gate matrices to all eight input columns, comparing singular values with the independent block calculation. The interval arithmetic supplies the strict inequalities. The direct matrix replay tests the reduction numerically.

## 3. Optimal single round

For a fixed letter the input contains $mN$ uniform hidden slots for each eigenvalue of $\sigma_y$, with $m=192,N=1417$. The output after a valid write and complete reset has only $g_1=\binom{N}{2}$ possible hidden states. The ratio is
$$
 \frac{g_1}{mN}=\frac{708}{192}=3+\frac{11}{16}.
$$
Each unit of input weight can contribute at most its full weight, and the sum of projected occupation factors cannot exceed the output dimension. Filling the available slots in order of decreasing eigenvalue is optimal. This is the [sector bound](../Fuel/README.md). Different $y$ have orthogonal input registers and disjoint prescribed archive labels. The optimal assignments can therefore be made simultaneously and extended to a unitary on the energy shell. The maximum is exactly
$$
 \sum_y\left(\lambda_{y,1}+\lambda_{y,2}+\lambda_{y,3}
              +\tfrac{11}{16}\lambda_{y,4}\right)
 \in (0.862240505192,\ 0.862240505193).
$$
This calculation is conditional on the actual supplied meter. It does not bound an alternative experiment with a different post-measurement state.

## 4. Endurance

For certainty, the rank-eight letters force room for eight orthogonal head states per fresh hidden input. At any prefix $k$ along a string of such letters,
$$
 g_k\ge N(8m)^k .
$$
The hidden inputs are independent and all their conditional supports occur with positive weight. Successful reset leaves the same head state and the given archive string. An isometry must carry the full remaining dimension into the bath. Conversely label the conditional eigenvectors by a digit $0,\ldots,7$ (pad lower ranks with unused digits). Append that digit and the old mixed cell value to the live bath index at each step. Map the head to its prescribed state and write the known letter. Distinct input basis states have orthogonal outputs with the same energy, so a conserving unitary extension exists. The decreasing adjacent shell ratios mean it suffices to check the final inequality. For 14 rounds the smallest size is 11,276 cells. For one round it is 3,073.

For an approximate result at $N=1417$ write $S=\sum_y\lambda_{y,1}\simeq0.343626751053$. The writer can always accept the leading conditional eigenvector of each letter and fold only the old cell value into the bath. It uses the rank-one capacity already verified for all 14 rounds. The other modes can be sent to an orthogonal failure flag by completing the unitary. This guarantees $S^{14}$. For an upper bound fix a sequence of audited letters. Successive contractions onto the required blank head give a contraction from the product of the conditional residual spaces, mixed bath and mixed cells into the final bath. Its output rank is at most $g_{14}$. This follows by accounting for each accepted, fixed head as a fresh factor at the next input. No accepted flag or archive label adds free dimensions. The largest input eigenvalue is $\prod_i\lambda_{y_i,1}/(N m^{14})$. Sum the rank times that eigenvalue over the sequences to get

```math
 S^{14}\le P_{\rm best}\le
 \frac{\binom{1417}{15}}{1417\,192^{14}} S^{14}.
```

The two bounds differ by less than one percent relative to the lower one. No assumption that successive successes are independent was used for the upper bound.

## 5. A first experiment

Use the single-round audit before testing endurance. Prepare the eight hidden settings uniformly after instrument calibration, protect the letter copy, count every launch and verify the return of the head. Use a schedule with assured completion or count unfinished launches as failed. With independent trials and systematic error bounded by one percentage point separately, an observed success of 0.93 or higher on 1,500 hidden-input trials has probability below $0.000046$ under the model by the one-sided bounded-mean inequality. A crossing would challenge the hardware budget, isolation, instrument model or calibration. The known-source arm can serve as a control. A poor result on both arms would leave ordinary implementation error open.

The clock, audit copy, independent phase choices and hidden bath preparation must all be counted when comparing actual experiments. These are theoretical tests. The rank analysis and interval certificate are separate from the [combined Lean file](Together.lean).

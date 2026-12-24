# What is one look back worth?

**R81 · Daniel John Murray · Bounded Observer programme · Local theoretical study**

[Guide](../README.md) · [Setup and branch spectra](../Together/Audit.md) · [Calculations](check.py) · [Numbers](results.txt) · [Lean](Online.lean) · [Report](Lean-log.txt)

Two writers have the same battery, bath and archive. Each has to receive an unknown input and put its own head back into the same ready state. One can consult the previous archive but cannot change it. The other loses access as soon as it writes.

In a two-round example the best chance of both writes and resets succeeding is **$17/27$ with the first letter sealed and $35/54$ with read access**. The difference is $1/54$. This comparison is between optimal controllers. Neither gets a fresh blank bit for keeping a copy of the old letter. Access itself is the controlled difference.

The same calculation sharpens the [14-round bounds](../Together/Audit.md). Those earlier bounds are valid with or without the added access. We derive the exact optima below.

## 1. A recurrence for the whole hidden state

Use the audited experiment, starting with the supplied mixed archive cells, charged batteries, and an initially uniform bath in a shell of dimension $g_0$. Fresh inputs are independent. Let $\sigma_y$ be the unnormalized conditional state of the head left by the meter when the current record is $y$. Its ordered eigenvalues are $\lambda_{y,j}$ and $\sum_{y,j}\lambda_{y,j}=1$. Only the bath can carry extra information from one successful step into the next. Require a prescribed reset state and discharged flag. All the residual states used within each step have the same bare energy. The earlier audit copies, private choices and other auxiliaries remain isolated. In this calculation the duty is to keep the actual **basis labels**. Coherence between different labels is not tested.

Let $w$ list the ordered eigenvalues of the live bath, unnormalized and averaged over sealed earlier letters, starting with $g_0$ entries of $1/g_0$. For each new letter $y$, sort the numbers
$$
 w_i\lambda_{y,j}/m,
$$
each repeated $m$ times for the unknown old contents of the new cell. Keep the largest $g_k$ entries, padding with zeros if necessary. Sum these sorted lists componentwise over $y$ to get the next $w$. After $k$ rounds the sum of $w$ is the best probability of all successes through that round.

**Proof.** For a particular letter the successful branch is a contraction into the prescribed output bath shell. Project its image onto any $r$ dimensions of that shell. The pulled-back effect is bounded by the identity and has trace at most $r$. Thus the retained weight is bounded by the sum of the $r$ largest input eigenvalues, by the same argument as in [Fuel](../Fuel/README.md). This holds on the same output projection for every letter. Summing proves an upper bound on each leading partial sum of the next live spectrum.

It is attained for all $r$ simultaneously. For each current $y$, send the sorted input eigenvectors to the same ordered bath axes with the required new archive value $y$. Different letters have orthogonal archive outputs, so the assignments do not conflict. Fill the remaining unitary on the shell. Since previous letters are sealed, only the summed density matrix is needed to choose the next basis. Every later operation uses the same rule for the same current letter regardless of the sealed history.

To see why optimizing each step suffices, suppose one list has every leading partial sum at least as large as another. Tensoring with a nonnegative list preserves that order. Indeed the sum of the top $r$ products is the maximum over allocations of $r$ slots among the factors in the second list, taking a leading sum from the first list per factor. Truncating and summing sorted lists again preserves the order. Induction gives a simultaneous optimum at all prefixes. No claim is made that the gate sorting a large shell is easy to implement.

## 2. When the calculation fits in two numbers

Write $H_i=m^i g_0$. Suppose $g_i\ge2H_i$ for $`0<i<k`$ and $H_k\le g_k\le2H_k$. Write $a_y,b_y$ for the leading two eigenvalues and $S=\sum_y a_y$. Omit zero-probability letters. In the sorted recurrence the leading $H_i$ places can all be filled at the same weight, with another equal-weight group in the next $H_i$ places, truncated as necessary on the last round. Call their masses before truncation $A_i,B_i$. With $A_0=1,B_0=0$,

```math
 A_i=SA_{i-1},\qquad B_i=\sum_y\max\{a_yB_{i-1},b_yA_{i-1}\}.
```

The first group for a given $y$ is the product of the two leading groups. The next largest value is either the old second group times the new leading value, or the old first group times the new second value. Each candidate has enough copies to fill the second group. This proves the recurrence even at ties.

Let $R$ take value $b_y/a_y$ with probability $a_y/S$. These are auxiliary probabilities in the optimization. The observed frequencies of letters are $`\mathrm{Tr}\,\sigma_y`$. Dividing the recurrence by $A_i$ gives the sealed optimum
$$
 v_0=0,\quad v_i=\mathbb E\max(R,v_{i-1}),\qquad
 P_{\rm sealed}=S^k[1+(g_k/H_k-1)v_k].
$$
Mathematically $v_i$ is the value of choosing one reward in $i$ independent draws, taking the current one or retaining the value of the remaining draws. The physical algorithm sorts the available states.

If earlier letters may be consulted as controls, optimize the live spectrum **separately for each earlier word**. For each complete word the largest group now has weight proportional to $\prod a_y$. The second has the same weight times the largest single replacement ratio $b_y/a_y$ in that word. The earlier room for two groups suffices to attain these two values at every prefix. In particular there is no need to know future letters. Thus
$$
 P_{\rm read}=S^k[1+(g_k/H_k-1)\mathbb E\max(R_1,\dots,R_k)] .
$$
The same expression follows from a final joint compression with all letters available. The physical difference is that a writer with read access can remember which conditional spectrum it actually faces without spending further bath capacity.

## 3. A small experiment

Take six bath bits initially in their ground state, two excited battery bits and two mixed three-state cells. The shell dimensions are $1,6,15$. Each incoming head contains a hidden fair bit. Record a letter by an isometry that retains the bit while producing conditional probabilities $(2,2,2)/6$ on bit zero and $(0,4,2)/6$ on bit one. This is realized by controlled rotations of a blank three-state register at equal energy. The conditional spectra are $(2,0)/12,(4,2)/12,(2,2)/12$ in descending order. The letter is the record to preserve. Reset the bit and register after archiving.

Here $S=2/3$ and $R$ takes $0,1/2,1$ with probabilities $1/4,1/2,1/4$. Then $v_1=1/2,\ v_2=5/8$ whereas the mean of the larger of two draws is $11/16$. Since $g_2/H_2=15/9$, the probabilities are $17/27$ and $35/54$. The [code](check.py) also computes them independently using full lists. A control shell of size 18 gives $13/18$ and $3/4$.

For a test, seal the first letter after writing it and challenge the optimal sealed bound. Protect the verification copy and check that no other memory carries the earlier outcome. A result above $17/27$ after uncertainty challenges the sealed model. Read access is one possible explanation. A weak result cannot establish that access was absent.

## 4. The 192-letter machine

For $g_i=\binom{1417}{1+i}$, $m=192$ and $k=14$, the smallest pre-final capacity is $2.072546\ldots$ groups. The last capacity is $1.0096467\ldots$. The result is

```math
 3.229919003122\times10^{-7}<P_{\rm sealed}<3.229919003123\times10^{-7},
```

```math
 3.230278639595\times10^{-7}<P_{\rm read}<3.230278639596\times10^{-7}.
```

The difference here is extremely small. The six-cell experiment is more useful for separating the designs. The numerical brackets come from applying monotonicity to both rational endpoint lists supplied by the [interval calculation](../Together/audit.py). The optimization formulas are exact. [Lean](Online.lean) checks group-order inequalities, the normalized decision step and the small-case arithmetic. The unitary and spectral arguments above remain paper proofs.

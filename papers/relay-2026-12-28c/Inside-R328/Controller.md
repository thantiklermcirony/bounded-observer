# A clock that writes its own history

**R328 · Daniel John Murray · Reversible finite models for review**

[Calculation](controller.py) · [Results](controller.txt)

Every sixth tick an internal writer puts another bit into an observer's ledger. After six writes, all 64 messages are equally likely and the source still holds the message. How much initial order must the apparatus carry?

| Requirement at six ticks per bit and six bits | Minimum joint deficit |
|---|---:|
| Second copy at a specified final time | 8.584963 bits |
| Ledger also identifies its age, including the blank stage | 9.573647 bits |
| Specified final time and full unpredictability to an external purification | 14.584963 bits |
| Both age and full unpredictability | 15.573647 bits |

The phase returns every six ticks. The entire apparatus eventually returns too, at the cost of losing its copy. The last two lines ask a stronger question about the origin of the bits.

## 1. Specify what is counted

Let $n,K\ge2$ be integers. The interior has an $n$-position clock, a source with $d=2^K$ words, a ledger of dimension $M$ and all other internal degrees of freedom of combined dimension $a$. For total dimension $D=ndMa$ and launch $\rho$, write

```math
 \Delta=\log_2 D-S(\rho),\qquad P=D\,\mathrm{tr}(\rho^2).
```

Entropy uses bits. These quantities refer to the joint state and are invariant under the same unitary applied at every tick. Require an exact phase zero at launch and each pulse $jn$ for $0\le j\le K$. A relative phase works too if its zero sector on clock and auxiliary registers has dimension $a$ out of $na$. The proof assumes this sector size explicitly.

At pulse $j$ the source stores a word of $K$ bits with a known reordering permitted. Its first $j$ letters must agree with a readable prefix in the ledger. The two copies are the source and ledger. They agree in one prescribed basis. Arbitrary quantum states are never cloned.

* **Timed read.** The reader knows the number of pulses. For the bound it suffices to test the full word at $j=K$. The example also works at every earlier age if supplied.
* **Ledger with its own age.** A single ledger measurement must identify age and prefix from $j=0$ to $K$, including leading zeroes. Perfectly distinguishable labels have orthogonal record spaces.

The ledger itself is the internal record. Each comparison asks about that state of the closed apparatus. Tick duration, the launch and final access to selected observables are supplied. No sequence of outside measurements is assumed to happen for free.

## 2. The price of a second copy

Put $`J=\{K\}`$ for a timed read and $`J=\{0,\ldots,K\}`$ for a ledger with its own age. Let $T=\sum_{j\in J}2^j$, respectively $2^K$ and $2^{K+1}-1$.

At age $j$ write $m_{jw}$ for the ledger dimension assigned to prefix $w$, and $m_j$ for their sum. Disjointness gives $\sum_{j\in J}m_j\le M$. The correct joint sector at pulse $j$ has dimension $`a\,2^{K-j}m_j`$ since exactly $2^{K-j}$ source words extend each prefix. The conserved state rank $r$ must fit inside each required sector. Sum $m_j\ge r2^j/(ad)$ to get $r\le D/(nT)$. Entropy is at most $\log_2 r$ and Cauchy–Schwarz gives purity at least $1/r$. Thus

$$
 \boxed{\Delta\ge\log_2(nT),\qquad P\ge nT.}
$$

No independence of the internal registers was used. With full word support the ledger needs at least $T$ levels since every label occurs. The added price of the date is $\log_2(2-2^{-K})$ bits. It approaches one bit despite there being $K+1$ possible ages, because short histories require less room.

### Allowing errors

Keep exact phase and the same projective assignments. At pulse $j$ let $p_j$ be the probability of passing the full assigned comparison. The uniform state on the phase-zero sector passes with probability $q_j=m_j/(2^j M)$. Dephasing in a basis adapted to the test cannot decrease entropy. Group the diagonal probabilities by pass and fail using the log-sum inequality. This gives

```math
 \Delta-\log_2 n\ge d_2(p_j\,\|\,q_j),\qquad
 d_2(p\,\|\,q)=p\log_2(p/q)+(1-p)\log_2((1-p)/(1-q)).
```

Use limits at zero weight. Average with weights $2^j/T$. The log-sum inequality bounds the average divergence below by the divergence of the averages. The average reference success is at most $1/T$. If average success is at least $p\ge1/T$, monotonicity gives

```math
 \Delta\ge\log_2 n+d_2(p\,\|\,1/T).
```

This concerns whole-prefix success. A mean fraction of correct bits would require a different test.

## 3. One tick for waiting, writing and returning

Take $a=1$. Increment the clock modulo $n$, applying a fixed unitary $V$ to source and ledger exactly on the transition from $n-1$ to zero. This is one permutation of phase sectors with unitary blocks. Its $`n`$th power is identity on the clock tensored with $V$. A time-independent Hermitian logarithm realizes that tick at prescribed integer times. It need not be spatially local. The behavior between ticks and the energy cost are separate questions.

Both examples use the uniform mixed source and a blank ledger of dimension $T$. Thus $D=ndT$, $S(\rho)=K$ and $r=d$. Both exact bounds are equalities. To attain the noisy bound give the blank probability $p$, spreading the rest uniformly over the other $T-1$ ledger levels independently of the source. At each tested age the correct sector has dimension $d$. The unitary maps the entire blank launch sector onto it. Every nonblank launch is then orthogonal to success.

### Timed read with a rotating ledger

Let $x,y$ be source and ledger words with first letters $s,t$. On a pulse move those letters to the respective tails, changing the ledger letter to $t\oplus s$. Multiply the amplitude by $i^s(-1)^t$. This signed permutation is reversible. After $j$ pulses on a blank launch the source has rotated left $j$ places. Undo this known rotation when interpreting its original prefix. The ledger is $K-j$ zeroes followed by the first $j$ original letters.

For arbitrary initial words, with $|x|$ counting ones, a sweep gives

$$
 V^K|x,y\rangle=i^{|x|}(-1)^{|y|}|x,y\oplus x\rangle .
$$

Two sweeps restore both words and all phases because the parity of $|y|+|y\oplus x|$ equals that of $|x|$. Thus $V^{2K}=I$. No additional bank of blank sites or age counter was used.

**Can the observer guess the age?** With a uniform prior over pulse ages and the uniform mixed source, the best guess is the earliest compatible age. Each later age halves the likelihood of that string. One string appears at zero and $2^{j-1}$ appear first at each positive age. Success is $(1+K/2)/(K+1)$, only $4/7$ at six bits. Even access to the current source gives the same optimum here. For each current source word the distinct possible ledgers number one plus its count of ones, and each compatible pair has the same likelihood. This score describes this writer.

### Reading the date inside the apparatus

Give the ledger one basis state for each binary string of length zero through $K$. For each source word $x$ cycle its valid prefixes in length order, returning from $x$ to empty. Put the remaining ledger words in a separate cycle in length and lexicographic order. The latter has at least two elements when $K\ge2$. This defines one fixed controlled permutation on every input. No separate register stores the stage. A valid launch returns after $K+1$ pulses. The age and prefix can be read from the ledger alone at any stage before the return.

This design buys its exact space count with a potentially large control operation. It can inspect the whole source and ledger. The theorem does not bound the size of a local implementation, any additional workspace for a circuit decomposition or the preparation of a measuring apparatus. A single pulse is specified as a unitary primitive.

### A channel comparison on the same dynamics

Take the whole ledger as visible. In separate calibration launches replace the blank by half of a maximally entangled pair, leave the reference isolated and compare with the identity channel. Through tick $n-1$ the pair is untouched. At tick $n$ the amplitude of projecting back onto the original pair is the partial trace of $V$ over the ledger divided by $M$, acting on the source. It vanishes for both designs.

For the first design, if $s=1$ the flipped bit changes parity, so no diagonal ledger entry survives. If $s=0$ the two constant ledger words contribute opposite signs. For the second design neither cycle has a fixed point. Thus the first $n-1$ Bell comparisons pass with certainty and the $`n`$th fails with certainty. The hidden register in this calibration, clock plus uniformly mixed source, carries exactly $\log_2 n$ bits of order.

This calibration is an alternative preparation. It uses an additional reference of dimension $M$ and a pure pair requiring $2\log_2 M$ bits of joint order, replacing the $\log_2 M$-bit blank cost. The ordinary writer produces no stored Bell verdict. A zero bit may look like a blank. If the initial phase is fully mixed independently of the source, the first pulse is spread uniformly over ticks one to $n$ and the first-tick comparison already fails with probability $1/n$.

## 4. How fresh are the bits?

Uniform basis readings imply one bit of surprise per new letter conditional on the earlier letters. For the mixed launch the entire string could already have been fixed in a private list. To ask a stronger question, let $E$ purify the whole counted interior and remain isolated. At pulse $j$ measure the full source word $X_j$ in its designated order in a hypothetical final read. Put $h_j=H(X_j|E)$, the quantum conditional entropy of the resulting classical word given that reference. It measures a property of the joint state. It does not equal a general single-try guessing probability.

For exact prefix agreement we have the stronger bound

$$
 \boxed{\Delta\ge\log_2 n+\log_2\left(\sum_{j\in J}2^{j+h_j}\right).}
$$

To prove it let $p_x$ be the word probabilities at a fixed age. Conditional on source word $x$ the remaining interior and $E$ together are pure, because the source read was rank one. For prefix $w$ of $x$, the interior remainder occupies at most $a m_{jw}$ dimensions. Its entropy equals that of the conditional reference. The unconditional reference entropy is $S(\rho)$. The block entropy formula for a classical label gives

```math
 \begin{aligned}
 h_j+S(\rho)
 &= H(p)+\sum_x p_x S(E|X_j=x) \\
 &\le H(p)+\sum_x p_x\log_2(a m_{jw})\\
 &\le \log_2(a\,2^{K-j}m_j).
 \end{aligned}
```

The last line is the log-sum inequality over all source words, omitting zero weights. Rearrange and sum over $j$. In particular when the word has the same conditional entropy $h$ at each tested age, each bit of that entropy adds one bit to the required joint deficit. Also $P\ge2^\Delta$ by concavity of the logarithm applied to the positive eigenvalues with their own probabilities.

### All intermediate costs are attained

Keep the launch clock and ledger pure as before. Put each source bit in $\rho_b=(I+bX)/2$ with $0\le b\le1$ and $X$ the Pauli flip. Use the product of these states. Both designs preserve the word up to known reordering and phases. Every basis history is still uniform. Given a complete word the remaining interior is in a definite basis state, so the conditional external reference is pure. Hence at every required age

$$
 h_j=K-S(\rho),\qquad
 S(\rho)=K H_2((1+b)/2),\qquad
 \Delta=\log_2(nT)+h_j .
$$

Here $H_2$ is the binary entropy. The two eigenvalues are $(1\pm b)/2$, so the scaled purity is $P=nT(1+b^2)^K$. This typically exceeds the entropy-based lower bound. Both are sharp simultaneously for a uniform mixture of any $r$ orthogonal source words in the Pauli $X$ basis. Those states give uniform computational words, entropy $\log_2 r$ and $P=ndT/r$.

At $b=0$ the reference can distinguish all words perfectly. At $b=1$ it knows nothing about the word. In this second case the two basis copies are a coherent superposition of agreeing records. Requiring a diagonal classical mixture of both copies with no further interior degrees of freedom would give the purification the missing label.

**A distinguishing test.** In separate runs let the writer finish a full return. Measure the first source bit in the Pauli $X$ basis. The probability of plus is $(1+b)/2$. Now consider a counterfactual intervention which copies the complete ledger at the full stage to a third, inaccessible blank and leaves it there. Orthogonal tags kill every off-diagonal word term after tracing them out. The same return now gives plus with probability $1/2$. This last comparison requires an extra copy register and intervention. It is outside the two-copy budget. The launch parameter affects the phase test even though the original reading statistics are identical.

The external purification only specifies what additional information could exist. It is excluded from $D$ and never controls the dynamics. If physically retained inside the accounting boundary it must be counted. For instance, adjoining a minimal purification of rank $r$ makes a pure enlarged system of dimension $Dr$ and deficit $\log_2(Dr)$. A mixed-state budget cannot be used unchanged for that larger system.

## 5. Initial correlations and the end of a run

A clock dial can look completely disordered while its difference from another dial is sharp. Launch two $n$-position dials at the same uniform position. Advance the first, firing on its return to equality. This costs $\log_2 n$ bits of mutual information. Similarly start two ledger words at the same uniform string and use their bitwise difference as the blank logical ledger. Keep one word fixed and apply the timed design in these reversible coordinates. At completion the physical words are $r\oplus x$ and $r$ for a uniform independent word $r$. Neither alone tells the reader anything about $x$. Access to both recovers it. All physical marginals can start uniform. The joint launch is uniform on $nd^2$ states out of $n^2d^3$, exactly the original deficit $\log_2(nd)$.

A clock returning to its phase is reusable before the ledger is reusable. Another sweep of the timed writer erases the copy. Another sweep after restoration repeats the same word for a classical source. Keeping $B$ independent complete strings and their matching sources would require at least $\log_2 n+BK$ bits of joint deficit by applying the rank test to the concatenated word.

More generally, a finite closed unitary cannot acquire a new record that stays readable forever with a fixed positive advantage over its launch score. Powers of the unitary approach identity at arbitrarily late times. To see this, divide the finitely many eigenphase circles into small arcs and compare two powers in the same product cell. Their positive difference approaches identity as the cells shrink. If bounded differences suffice, there is an exact period and its multiples give arbitrarily late returns. Every fixed reading probability therefore returns arbitrarily close to its initial value. This includes the comparison between a source and its alleged permanent copy. A finite retention deadline is a different requirement.

The [replay](controller.txt) tests the signed permutations, blank and nonblank launches, Bell trace, age ambiguity, correlated launch and coherent return. It uses synthetic finite examples. No external physical observation or universal law of time is inferred.

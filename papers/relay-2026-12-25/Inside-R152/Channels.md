# Which instrument makes finite rank a physical restriction?

[Main study](README.md) · [Exact calculation](channels.py) · [Transcript](channels.txt)

**R152 · Written proofs and model checks.** A stored record used once and a small processor allowed to keep querying a setting impose different restrictions. Even two output flags can reproduce a nonrelativistic curve in the mean. The decisive question is what information about the initial state can reach the final reader during the entire experiment.

## 1. A sufficient experimental separation

Prepare an initial setting $i$. Disconnect the preparation station after it supplies a record. Only then give the final reader the target $k$. The reader has no access to $i$ except through that record. Include any auxiliary correlations with the station, arrival times, pulse strengths and other side information in the accounting. Fix a score for every trial, including failures and timeouts. The claim to check is that its **unconditional mean** equals the desired gain $S(i,k)$. A second score or a second apparatus must do the same for $1/S(i,k)$.

For $d$ possible records write $p_j(i)$ for the sending probabilities and $h_j(k)$ for the reader's expected scores. Then

$$
F(i,k)=\sum_{j=1}^d p_j(i)h_j(k).
$$

Every sampled matrix has rank at most $d$. All further processing, private randomness and even unbounded reading time fit in $h_j$ if the score is integrable. For a quantum record of dimension $d$ with bounded scores, the mean is $\mathrm{Tr}(\rho_i H_k)$. Expansion in a real basis of Hermitian matrices gives at most $d^2$ products. Internal feedback at the reader does not change linearity in the input state. These conclusions allow arbitrary local dependence on a continuous setting.

More generally consider a fixed finite circuit split between the stations. Expand each crossing classical wire into its $d$ labels and each quantum wire into $d^2$ operator coordinates. Include both directions, all feedback, stopping flags and any final messages used in scoring. If initially shared resources split into $r$ products of local terms, expand those too. For each tuple of indices the two local contractions are functions of separate inputs. Summing them bounds the rank by $r$ times the product of the wire bounds. A hard limit on rounds can be padded with idle symbols. This argument assumes linear operations on unnormalized states including all branches, an input-independent circuit layout and no further common source. It is enough to bound the information crossing this separation. Local storage sizes alone give no such guarantee.

A known row factor times a column factor can be divided out safely. More generally, entrywise multiplication by an array of rank $s$ increases a rank bound by at most a factor of $s$ by expanding both sums. For a selection probability $Z(i,k)>0$, the relevant multiplier is **$1/Z$**. A bound on the rank of $Z$ alone gives no bound on that multiplier.

## 2. A common selection rule that works for every energy curve

In the notation of the reflection study, $g=R-L$, $gp=X(k)-X(i)$ and $gq=Y(i)-Y(k)$. The gain is $q/p$. Immediately $pS=q$ and $q/S=p$ both have rank at most two for every branch. Even a **single common weight** $pq$ converts the gain and its reciprocal to $q^2$ and $p^2$, each of rank at most three. The weight itself has rank at most four. Measuring two transmitted amounts and dividing their averages therefore gives no finite rank premise for their ratio.

Here is a finite instrument realizing that issue. On any pair of compact, strictly separated initial and final intervals let $D=p$ and $N=q$. Each has the form

$$
T=m+u(i)+v(k),\qquad 0\le u\le U,\quad 0\le v\le V,\quad M=m+U+V,\quad m>0.
$$

Indeed, each is a sum of two local differences from the extrema, plus its strictly positive minimum. Denote the bounds by $m_D,M_D,m_N,M_N$. The same construction works for any positive $D,N$ of this form with $S=N/D$.

For each $T$, generate independent bits with probabilities $u/U$ at the initial station and $v/V$ at the final station. Omit zero-width terms. Adding $m$ to the bits weighted by $U,V$ gives an unbiased sample in $[m,M]$. Make two independent packets $(D_1,N_1),(D_2,N_2)$ with these means. The first station sends four bits in total. The second uses its local bits and a private coin. All score values and coin probabilities after the bits arrive belong to finite sets.

Accept with probability $N_1D_2/(M_N M_D)$. On that one event report both $G=N_2/D_2$ and $H=D_1/N_1$. Put $I=1$ on acceptance and zero otherwise. Independence of the two packets gives

$$
Z=\mathbb E I=\frac{ND}{M_N M_D},\qquad
\mathbb E[IG]=\frac{N^2}{M_N M_D},\qquad
\mathbb E[IH]=\frac{D^2}{M_N M_D}.
$$

Thus the two accepted means are exactly $S$ and $1/S$. The same screen is used for both. Even the worst success probability is at least $\epsilon=m_Nm_D/(M_N M_D)>0$.

## 3. Both ranks can be infinite, uniformly down to arbitrarily small kicks

Choose $L=-1$, $R=1$ and parametrize a body by

$$
1\le a\le2,\qquad X=5-a^2,\qquad Y=1+(a-1/2)^2,
\qquad t=(X-Y)/2,\quad E=(X+Y)/2 .
$$

Here $t$ is momentum and increases as $a$ decreases. We have $dY/dX=-1+1/(2a)<0$ and $d^2Y/dX^2=1/(4a^3)>0$. Consequently $dE/dt=(1+Y')/(1-Y')$ lies between the signal slopes and increases strictly with $t$.

For an initial $a$ and final $`b<a`$, divide both actual impulses by their common factor $(a-b)/2$. This gives

$$
D=a+b,\qquad N=a+b-1,\qquad S=1-\frac1{a+b},\qquad
\frac1S=1+\frac1{a+b-1}.
$$

These reduced amounts have the required form on the **entire interval**, with $\epsilon=1/6$. No station needs to learn the difference $a-b$. For distinct initial values the rows of each kernel, as rational functions of $b$, have distinct simple poles with nonzero residues. A linear combination vanishing throughout a lower interval vanishes identically after clearing denominators. Evaluating at each pole forces every coefficient to vanish. Thus there are arbitrarily many independent rows, hence arbitrarily large sampled ranks on ordered rectangles. The poles are used only in a polynomial identity. All physical readings are finite.

## 4. Removing the rejected entries from the design

**Restart with fresh packets.** Treat the entire computation as one trial. On rejection clear both packets and repeat with fresh coins at the same settings. The probability of requiring more than $n$ attempts is $(1-Z)^n\le(1-\epsilon)^n$. The device terminates almost surely, with mean at most $1/\epsilon$ attempts, six in the parabola example. Every completed trial yields bounded scores whose unconditional means are exactly $S,1/S$ by the geometric sum. It uses finite control, repeated access to both settings and a retry signal. Total traffic has no hard cap. With a hard cap of $n$ attempts and zero scores on timeout both means are multiplied by $1-(1-Z)^n$. Discarding the timeouts restores conditional means. The cap gives exponentially good approximation with a finite circuit.

**One final message with two bits.** Even that traffic can be reduced if the stations have an independent shared stream of random symbols with unbounded length. For each $T$ draw a public symbol with probabilities $m/M,U/M,V/M$. To obtain a joint pass probability $T/M$, the first symbol type always passes, the second calls for the initial station to pass with probability $u/U$ and the third calls for the final station to pass with probability $v/V$. An inactive station passes automatically.

To obtain a joint pass probability $m/T$, repeat the public draws until the first type occurs. On the other types perform the same local tests with complementary pass probabilities. Each station keeps a flag that remains down once any local test fails. Continue drawing even after failure. The probability of continuing with both flags still up in a fresh step is $1-T/M$. Thus the final joint pass probability is

$$
\sum_{j\ge0}(1-T/M)^j m/M=m/T.
$$

Use independent copies for the four factors. Multiply the joint flags for $N/M_N$ and $m_D/D$ and pay $M_N/m_D$ on success, zero otherwise. Exchange $N,D$ for the other score. Each station only needs its two combined flags. The initial station sends those two bits to the final reader, who computes both payouts. All trials count. The public sequence has finite expected length and finite entropy since it uses a finite alphabet with geometrically distributed stopping lengths. Its support is infinite. Treating it as a finite shared resource would omit the dependence of the final reader's local tests on the same sequence as the sender's.

## 5. The boundary for an actual reflection

The constructions simulate expectations given local settings and access to calibrated local coins. They do not generate scattering, prepare the incident pulse or enforce exact outgoing momentum shot by shot. A real source whose strength already depends on both endpoints could itself carry extra information across the proposed separation.

If instead the two scores must be a single positive reading $G$ and its literal inverse, equality of the two required means forces zero noise. In fact

$$
\mathbb E[(G-S)^2/G]=\mathbb E G-2S+S^2\mathbb E[1/G]=0.
$$

Then $G=S$ almost surely. With a fixed final target, a disconnected finite record cannot report a continuum of distinct such values exactly. Distinct deterministic answers need disjoint classical record supports. For quantum records, the effect for one answer must act as identity on its state's support and as zero on each other support, so the supports are orthogonal. This restriction would exclude even many intended relativistic instruments.

**What to audit.** Record both raw score totals, the number of all starts, the number of successes and any retries. Check whether the target or pulse can convey information outside the finite record. Establish the two unbiased gain identities independently. A device that measures only $p,q$ and reports their quotient has yet to establish either identity for a linear score.

**Reproduction.** Run the linked Python file with the standard library. It enumerates 256 bit patterns per pair and integrates the acceptance coin exactly. The first example uses $X=5-a^2$, $Y=1+a^3$, $3/2\le a\le2$, $1\le b\le5/4$ and the physical amounts themselves. The second uses the parabola with the common factor removed. Each samples 64 ordered pairs. The raw numerator ranks are three and three in both runs. The screen ranks are four and three respectively. All four conditional arrays reach rank eight on the eight by eight grids. The continuum conclusion for the parabola comes from the pole argument.

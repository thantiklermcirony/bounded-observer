# Which neighbours does an event clock require?

**Daniel John Murray · Bounded Observer · R387 · 29 December 2026 · Written mathematical argument**

A clock can reveal every event, in order, and still conceal whether its first and last switches interact directly. In a three-switch example a line and a triangle agree on every history of ordinary readings. A single deliberately misplaced mark and a phase measurement separate them with probabilities $55/64$ and $9/64$.

The ambiguity has a precise boundary. With one physical qubit per event, the clock forces a minimum graph of interactions. The two-copy mean law of R386 has a further consequence. Every event has at most two immediate prerequisites and at most two immediate successors. Three-site interactions always suffice, even when flip amplitudes must remain nonnegative on records the clock never produces.

## 1. What is held fixed

Use the [event model of R386](../Draft-R386/Count.md). A record is a string of bits. A string is legal if each recorded event has all its prerequisites recorded. On their span the Hamiltonian flips one bit at a time, with amplitude $c_a>0$ for each legal flip of event $a$. The proof works for any such strengths, including the selected clock rates.

Here every bit occupies **its own physical qubit** in the specified product basis. An extension is any Hermitian Hamiltonian $H$ on the whole register with exactly this action on legal strings, including zero amplitude to leave their span. Use units with $\hbar=1$. Expand $H$ in Pauli strings and join two sites whenever some nonzero string acts on both. The largest number of sites on such a string is the interaction order. These definitions avoid counting terms which cancel. A three-site term gives three edges, even if there are no separate two-site terms.

All extensions agree for legal inputs under any sequence of waits and interventions preserving the legal span. This includes coherent experiments with external memories and adaptive readings. On each outcome branch the same operations act on the same evolving state. The conclusion concerns the common restricted dynamics. A physical implementation of the interventions could give additional information.

## 2. A sharp minimum graph

Let $L_a$ and $U_a$ be the immediate predecessors and successors of $a$ in the prerequisite order. Write $`n_i=|1\rangle\langle1|_i`$, and use empty products equal to one. Define

$$
P_a=\prod_{p\in L_a}n_p,\qquad S_a=\prod_{s\in U_a}(1-n_s).
$$

**Theorem.** The smallest graph is the union, over all events, of the complete graphs on $`\{a\}\cup L_a`$ and $`\{a\}\cup U_a`$. The least interaction order is one plus the largest number of immediate predecessors or immediate successors of any event. One extension achieves both bounds.

**Necessity.** Start with all strict predecessors of $a$ filled and everything else blank. Its immediate predecessors can be independently cleared, since they are maximal among those filled. Every source word $x$ so obtained is legal. The matrix element to $x$ with bit $a$ flipped is exactly $c_a\prod_{p\in L_a}x_p$, including zero when the target is illegal. Take the difference between one and zero in each of these variables in turn. The result is $c_a$. Any Pauli string missing a predecessor contributes zero to that difference, and one missing $a$ cannot flip it. Thus a single string must touch the whole lower set of sites in the theorem. Complementing the bits and reversing the order proves the upper assertion.

**Attainment.** When $a$ is blank, $S_a=1$ on legal words. When it is filled, $P_a=1$. So the following two operators agree there.

$$
H_{\rm both}=\sum_a c_a X_a P_aS_a,\qquad
H_{\rm split}=\sum_a c_a X_a(P_a+S_a-1).
$$

The second uses exactly the required sets. The first can add shortcuts between a predecessor and a successor. For a long chain the end-to-end distances are respectively $\lceil(m-1)/2\rceil$ and $m-1$ for $m$ events. Both use bounded interaction order.

## 3. Three switches and a discriminating observation

Take $1<2<3$ with the R386 rates at $g=1$. Use

$$
H_q=\sqrt3 X_1(1-n_2)+2 X_2[n_1(1-n_3)+q(1-n_1)n_3]+\sqrt3 X_3 n_2.
$$

The legal words $000,100,110,111$ evolve identically for every $q$. The split line has $q=-1$. The two triangles $q=0,1$ use the joint check and the absolute value of the split amplitude respectively.

**Even unrestricted word readings can fail.** Let $D$ multiply $010,011$ by $-1$ and leave every other word alone. Direct inspection gives $H_{+1}=D H_{-1}D$. Thus the line and the second triangle give identical transition probabilities at every time **even from every illegal word**. The identity persists through any adaptive sequence of diagonal operations on the words, including word-controlled interactions with joint memories. The intervening operations commute with $D$, which cancels from the final probabilities for diagonal inputs and effects. This sign change depends jointly on two sites. Fixing the local phase axes matters.

**A phase test.** Start blank, flip switch 3 once to make $001$, wait $t$, then measure Pauli $Y_2$. In the order $101,001,011,010$ the other four words form a path with links $\sqrt3,2q,\sqrt3$. For $q=\pm1$ the amplitudes at $001,011$ are

$$
\cos t(1-3\sin^2t),\qquad -iq\sin t(2-3\sin^2t).
$$

For $q=1$ these are the one- and two-excitation amplitudes of three independently rotating qubits starting in the symmetric one-excitation state. Counting the three possible occupied sites gives the two formulas. Conjugation by $D$ gives the other sign. These are the only two populated words paired by $Y_2$. At $t=\pi/12$ its mean is $-23q/32$, giving the stated probabilities for the positive answer. The test requires a calibrated phase reference.

**A direct signal test.** Prepare $|b,+,+\rangle$ with $b=0,1$ and $X|+\rangle=|+\rangle$. Read $Y_3$ and subtract the mean for zero from that for one. Call this difference $\Delta_q$. The initial slope from $i[H_q,Y_3]$ is $2(1+q)$. At a finite time, writing $u=\cos(2t)$,

$$
\Delta_{-1}=\tfrac{\sqrt3}{4}\sin(2t)(1-u)^2,\qquad
\Delta_{+1}-\Delta_{-1}=\tfrac14\sin(2t)(1+u)(1+3u).
$$

One way to check the identities is to start at $A_0=Y_3$ and iterate $A_{j+1}=i[H_q,A_j]$. Taking the two preparation differences for $j=1,3,5$ gives $(0,0,240\sqrt3)$ on the line and adds $(4,-76,1984)$ on the triangle. Both paths in each Hamiltonian have energies $-3,-1,1,3$ by the symmetric three-qubit representation. The means are odd in time by complex conjugation. Only sine frequencies $2,4,6$ remain, so these three derivatives determine each formula. At $t=\pi/12$ the two contrasts are about $0.00389$ and $0.84315$.

**A blank read alone.** For a different comparison, start blank, flip 3, wait, flip 3 again and check for blank. When $q=0$, $001$ is coupled only to $101$, a two-state oscillation. At $t=\pi/2$ the blank probability is $\cos^2(\sqrt3\pi/2)\simeq0.8331$ versus zero for $q=\pm1$. Here the second pulse brings the distinction back into the legal register. With only the first pulse, legal effects plus an undifferentiated rejection could never see how an escaped component evolved.

## 4. If positivity is extended to every word

The line uses a negative amplitude outside the legal span. Suppose every physical single-bit flip matrix element must be real and nonnegative there too, in the given product basis. This extra condition concerns the total matrix element after summing all contributions.

**Exactly which pairs are compulsory?** Add to the graph of section 2 every pair $`p<s`$ with exactly one event $a$ strictly between them.

To see why, fill all strict predecessors of $s$ except $a$. Removing $p$ still gives a legal word because the interval contains only $a$. Filling $a$ and then $s$ also gives legal words. Hold all other bits fixed and consider the amplitude for flipping $a$. For $(x_p,x_s)=(1,0),(0,0),(1,1),(0,1)$ its values are $c_a,0,0,z$ with $z\ge0$. For the third value use Hermiticity and the legal endpoint with $a$ filled. The mixed difference has magnitude $c_a+z$, forcing a joint term on $p,a,s$.

For sufficiency consider a pair joined by the joint check but absent from the proposed compulsory graph. It must be $`p<s`$ across a centre $a$ with $p\in L_a$, $s\in U_a$ and some other event $`p<y<s`$. In each such centre's check replace $P_a S_a$ by

$$
(1-n_y)P_a S_{a,\text{omit }s}+n_y P_{a,\text{omit }p}S_a.
$$

On legal words a blank $y$ guarantees a blank $s$, and a filled $y$ guarantees a filled $p$. This check is nonnegative everywhere and eliminates the chosen pair. All pairs outside the original joint check were already avoidable.

**For arbitrary orders the compulsory pairs need not suffice together.** Take two paths $`p<a<s`$ and $`p<y<u<v<z<s`$ with no further order relations except transitivity. In the compulsory graph the only neighbours of $a$ are $`\{p,y\}`$ and $`\{z,s\}`$, with no edges across the two groups. Any flip amplitude at $a$ on this graph would therefore be $f(x_p,x_y)+h(x_z,x_s)$. For group settings $(11,00),(00,00),(11,11)$ the amplitudes are $c_a,0,0$ from a legal enabling word, the blank word and the full word. The fourth setting $(00,11)$ must then give $-c_a$. Thus a further contact is necessary, yet no specific further contact is compulsory. This example fails the mean law considered next.

The minimum interaction order still has a simple answer. If any event has both kinds of neighbour, raise the section 2 bound to at least three. When all degrees in each direction are at most one, such a site lies inside a chain and the singleton-interval proof forces three. For attainment add to each split check the product of the number of missing predecessors and the number of filled successors, counting only immediate neighbours. This vanishes on legal words and repairs every negative value using at most two controls. This construction allows larger flip amplitudes on illegal words.

## 5. The two-copy law restores a smallest positive graph

Let $w_a=c_a^2$. Write $d(I)$ for the sum of weights of addable events minus the sum of weights of removable events in a record $I$. Its count has initial mean acceleration $2d(I)$. Suppose for two independent devices this combined acceleration depends only on their combined initial count, as in R386.

**A branching restriction.** For incomparable events $x,y$ simultaneously addable to $I$, compare the pairs $(I,I+x+y)$ and $(I+x,I+y)$. Here plus denotes adding the named events. The hypothesis makes the following difference zero.

$$
M(I)=d(I+x+y)-d(I+x)-d(I+y)+d(I).
$$

The $x,y$ terms themselves cancel. A positive contribution comes from a common immediate successor enabled only by adding both, and a negative contribution from a common immediate predecessor removable at $I$ but blocked by either addition. These exhaust the possibilities since eligibility checks are products of bits or their complements.

Enlarge $I$ from the union of the strict predecessors of $x,y$ to the largest ideal avoiding them. Each positive contribution can only appear or persist. Each negative one can only disappear or persist. If $x,y$ share an immediate predecessor $p$ with a third immediate successor, then $p$ is removable at the small ideal and blocked at the large one. Thus $M$ increases by at least $w_p$, a contradiction. This gives an experimental gap for any such fork. One of the two comparisons has an absolute acceleration difference of at least $w_p$. Reversing the order and complementing the bits gives the same restriction on immediate predecessors.

**Equal ranks.** If $x,y$ are immediate predecessors of $s$, the largest ideal contributes $+w_s$ because all its other prerequisites are present. Cancellation requires a common immediate predecessor of $x,y$. Assign rank zero to minimal events. Working upwards, any two immediate predecessors of an event already have the same rank, being one step above a common predecessor. Give the event one more than that rank. This constructs a rank increasing by exactly one across every immediate relation. The two unequal paths of section 4 are impossible.

**Attainment.** Now any alternative $`p<y<s`$ beside $`p<a<s`$ has both its relations immediate. Start with each split check $P_a+S_a-1$. For every $p\in L_a$ and $s\in U_a$, add

```math
\begin{cases}
(1-n_p)n_s & \text{if only }a\text{ lies between them},\\
(1-n_p)n_y+(1-n_y)n_s & \text{if there is an alternative }y.
\end{cases}
```

These terms vanish on legal records. Whenever $p$ is missing and $s$ filled, the corresponding correction contributes one, so the repaired check is nonnegative. All its contacts are compulsory. In the second case $a,y$ share both immediate neighbours, and no term touches $p,s$ together. The interaction order is at most three by the branching restriction. Thus the compulsory graph really is the least positive graph for these clocks. Extra interactions are still possible. The mean law is an added physical premise throughout this section.

## 6. Scope and checks

The [replay](boundary.py) checks the Boolean constructions by exact finite differences on all 407 naturally numbered orders through five events and on the seven-event example. It checks the simultaneous repair whenever every pair of immediate predecessors has a common immediate predecessor. It diagonalizes the three-qubit matrices numerically and compares the test formulas at 25 times. Run with Python 3.11 or later and NumPy, using assertions. The general proofs are written arguments. All probabilities here are predictions for specified controls.

[R365](../Draft-R365/README.md) relates signal cost to distance with given local parts and control resources. [R366](../Draft-R366/README.md) studies ambiguity with hidden sites and pairwise interactions. Here the sites are specified and the accessible records are restricted. The [duplicate flags of R386](../Draft-R386/Corner.md) use a different physical encoding. Nothing above forces that device to have the graph of the one-qubit model, or identifies a graph distance with spacetime distance.

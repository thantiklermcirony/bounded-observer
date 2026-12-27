# Building a phase reference from two readers

R289 · [Return law](Return.md) · [Decision theorem](Decision.md) · [Matrices and costs](birth.py) · [Results](birth.txt)

Take two yes/no questions with equal positive weight, a uniform overlap $`0<a=\cos^2\chi<1`$ and zero dispersion as in the [first paper](Return.md). Inside each resulting plane use the $P$-yes direction and its partner as logical zero and one. A fresh carrier starts in the yes subspace. An unresolved multiplicity index can remain with a reference because the gates act identically on each plane. Fresh carriers cost something. In dimension $D$, filtering a maximally mixed sample succeeds with probability $d/D$ for a rank-$`d`$ question.

## What must be available

Assume reversible readers with all their work accessible, a reversible basis circuit including controlled bit flips and Toffoli, blank bits, ordinary readout, storage and feedback. Bit levels can be degenerate for any conserved charge. If logical modes have different charges, compatible readers and a reference for that difference are extra requirements. No continuously tuned phase or prepared coherent bit enters the construction.

Let $E$ insert a blank, $V$ be the reader, and $F$ the projector on the yes record. If $E^\dagger V^\dagger F V E=P$, expansion gives $(FVE-VEP)^\dagger(FVE-VEP)=P-P^2=0$. Read, toggle a bit for a no answer, then reverse the whole reader. The result is

$$
 C_P=P\otimes I+(I-P)\otimes X.
$$

An extra address bit controls the toggle alone. The reader runs in both branches. This requires an exact sharp effect. An inaccessible copy of the answer can destroy the reversal.

## Make the first minus sign

Let $S_P=2P-I=Z$ and similarly define $S_Q$. A bit in the minus eigenstate of $X$ returns unchanged and applies the sign $S_P$ to the carrier. This is [phase kickback](https://arxiv.org/abs/quant-ph/9708016). Where can the observer get the first such bit?

Start a spare carrier in logical zero and a bit in ordinary zero. Apply $(C_Q C_P)^m$ to this pair. The plus component of the bit leaves the carrier alone. The minus component rotates it by $2m\chi$, since $R=S_Q S_P$ is the plane rotation by $2\chi$. This is the two-reflection mechanism of [amplitude amplification](https://arxiv.org/abs/quant-ph/0005055). Now ask $P$.

**A no answer leaves an exact, independent minus bit.** Only its component could have moved the carrier. For $s=\sin(2m\chi)$ and $c=\cos(2m\chi)$ the successful pointer column is $(s/2,-s/2)$ and the success probability is $r/2$, where $r=s^2$. At $m=1$ this is $2a(1-a)$. Even with dispersion the minus bit is pure whenever this succeeds. Averaging over $P/d$ gives probability $2(a-a^2-\Delta)$ at one step. Commuting questions can have the right mean and give zero.

The minus bit stays available. A subsequent minus bit can control a flip on the first, changing the subsequent bit to plus by kickback.

For $\chi=\pi/(2n)$ take $m=\lfloor n/2\rfloor$. Even $n$ gives $r=1$ and odd $n\ge3$ gives $r=\cos^2\chi\ge3/4$. For $\chi=k\pi/(2n)$ with $\gcd(k,4n)=1$ choose $mk$ congruent to $\lfloor n/2\rfloor$ modulo $n$. At any interior angle, rounding $\pi/(4\min(\chi,\pi/2-\chi))$ to the nearest integer gives $r\ge1/2$.

## Flip a carrier without learning its value

A desired carrier can be selected coherently from two. Record its logical bit into a blank with $C_P$, apply $B=R^m S_P=cZ+sX$ to the same chosen carrier, then toggle the record with its new logical bit. Read just the change flag. The two branch operators are

$$
 K_{\rm changed}=(B-ZBZ)/2=sX,\qquad
 K_{\rm same}=(B+ZBZ)/2=cZ .
$$

On failure apply the selected $Z$ and try again. The restored input is exact up to a scalar. Both coefficients are independent of the address and input, including when entangled with other wires. First flip A, then flip A for address zero and B for address one. The net operation is identity or a simultaneous flip of A and B. No flag reveals which address was used.

## Assemble the input

Fix a bit $b$. For $n$ carriers prepare the real state

$$
 \Psi_b=2^{-(n-1)/2}\sum_{|x|\equiv b\pmod2}(-1)^{\lfloor |x|/2\rfloor}|x\rangle .
$$

Here $|x|$ counts ones. Start the first logical bit at $c_0=b$ and the rest at zero. At step $`i<n`$ the current bit is $c_{i-1}$. Make a plus coin $c_i$. Kick a minus sign if the current bit is zero and the coin is one. Apply the coin-controlled pair flip on current and next carriers. The current bit becomes $x_i=c_{i-1}\oplus c_i$, and the next holds $c_i$. Clear the coin from the next carrier with $C_P$. Finish with $x_n=c_{n-1}$, equivalently $c_n=0$.

The $n-1$ coin histories correspond one to one to words of parity $b$. Every rise is followed by a fall. There are $b$ extra falls. The rise count equals $\lfloor |x|/2\rfloor$, proving the sign. For four carriers with $b=0$, the empty and full words have positive amplitudes and each of the six two-one words has negative amplitude.

## The finite bill

Finish preparation before touching the unknown device. Use at most $A$ attempts per minus bit and $B_0$ per flip. Count either direction through an actual reader as one invocation.

| Operation | Required successes | Invocations per attempt, at most |
|---|---:|---:|
| Make a minus bit | $n$ | $4m+2$ |
| Selected flip | $2(n-1)+b$ | $8m+16$ |
| Extra sign and cleanup per pair | $n-1$ | $6$ |

The flip count allows both addresses, $2m+1$ signs, two flag writes and one correction per address. Bit permutations, carrier supply, timekeeping and storage are separate resources. A union bound on preparation failure is

$$
 f\le n(1-r/2)^A+(2n-1)(1-r)^{B_0}.
$$

For $n=4,k=1,A=24,B_0=12$ this is below $2.39\times10^{-7}$ with at most 3,666 reader invocations. The cap is conservative. If $r=1$, one attempt per flip suffices. For a fair $b$, pad the zero branch with an unused flip on a spare to equalize success probabilities. Alternatively calibrate just one fixed probe. A run forced to guess on failed preparation incurs at most $f/2$ extra error by guessing fairly.

In the canonical two-level example every permutation and either canonical XOR preserves the sum of amplitudes. Refining a measurement into computational branches makes their unnormalized sums add to the parent sum. Fresh zero bits leave it unchanged. If every leaf of a finite preparation from a basis state contained an independent minus bit, every leaf sum would vanish. The starting sum is one. Thus these operations cannot produce a guaranteed minus bit in a fixed finite number of steps. Some decisions need no such bit at all.

[What can now be decided?](Decision.md) · [When an exact decision takes longer](Limits.md)

# A moving receiver with no timed switches

**Daniel John Murray · The Bounded Observer · R263 · Research in progress**

[Guide](README.md) · [Replay](head.py) · [Results](head.txt)

A wave can spread while a receiver follows an exact schedule. Here the receiver has its own local degrees of freedom. One reversible update runs everywhere, including at the end of the recording. For any finite even deadline it reproduces the R262 record, with phases, for both input directions at once.

## What is prepared

Choose an initial separation $L\ge1$, a deadline $T=2J$ with $J\ge1$, and a ring of $N>M+T$ sites where $M=L+J$. Launch one excitation at site zero in any superposition of the right and left signal modes. Put an empty stationary recording mode at each site.

Give every site five further bits. Three are lanes $A,B,C$ for a single head. The other two are an inert end marker and a completion flag. Start with one $A$ at site $L$, an end marker at $M$ and all remaining bits zero. The deadline is encoded in the marker position.

## The same update every tick

1. Apply the signal coin $`\left(\begin{smallmatrix}c&s\\s&-c\end{smallmatrix}\right)`$ with $s=\sqrt{1-c^2}$. Shift the right signal and $A$ one site right. Shift the left signal and $C$ one site left. Lane $B$ stays put.
2. Wherever a $B$ is present, swap the right signal with the recording mode. At a marked site toggle the flag if exactly one of $B,C$ is present.
3. At unmarked sites exchange lanes $A$ and $B$. At marked sites cycle $A\to B\to C\to A$.

Each shift pair can be implemented by exchanging opposite lanes across every bond and then exchanging them on site. The swaps across bonds use disjoint registers. All controls are local. To undo a tick invert the lane permutation, repeat the contact and flag operation, reverse the shifts and repeat the coin. Even a swap with an occupied register is invertible. For a qubit implementation the coin can act as identity on the empty and doubly occupied signal states. This defines a unitary extension beyond the tested single-excitation sector.

## Why one head suffices

On tick $2j-1$ the head moves to $L+j$ and becomes a parked $B$ after the contact stage. On tick $2j$ it writes there, then becomes $A$ again unless it has reached the marker. Its position after tick $t\le T$ is exactly $L+\lceil t/2\rceil$.

Suppose the surviving signal is strictly behind the previous cut. On an odd tick the cut moves too, so no component reaches it. On an even tick the cut is stationary. Only a right mover at that one site can arrive. The swap takes precisely this amplitude and replaces it with vacuum. Since the sites $L+1,\ldots,M$ are distinct, no slot is written twice. This proves the induction from the launch. All relevant line coordinates lie in $[-T,M]$, which fit without identification on the chosen ring.

At tick $T$ the final write raises the flag and the marker sends the head into lane $C$. Recording stops. This idle head travels left, with no further writes while the flag is high. The archive is unchanged at the $N$ successive readings $T,\ldots,T+N-1$. At $T+N$ the returning head clears the flag and becomes $A$. Later reuse can disturb the archive. A finite reversible machine cannot enter a permanently absorbing halt from a distinct earlier state.

## What fails

[The calculation](head.txt) compares all stored and surviving amplitudes with an independently cut line on 24 rings, then reverses the full evolution. For $L=2,T=8$ the shorter ring $N=12$ identifies site $-6$ with the final recording site $6$. Seven left steps followed by a right step add an unwanted row of norm $sc^6$, equal to 0.0373248 at $c=0.6$. Starting in $B$ instead of $A$ at $L=1$ writes at tick one instead of tick two.

R184 used a fixed Hamiltonian to order operations. R221 used a clock to write a decision into a memory. Here a discrete reversible rule stores the complete sequence of arrival amplitudes in separate modes. Jointly decoding those distributed modes is a further task. The model assumes a shared tick, a synchronized launch, clean memory and an independent, nondispersive head law. It shows why a restriction on the signal coin alone cannot exclude a sharp receiver. It supplies no physical derivation of those extra resources or their energy cost.

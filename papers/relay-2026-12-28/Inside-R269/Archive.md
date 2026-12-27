# Who stores the first encounter?

**R263 · A finite reversible detector**

*Dependency from the R268 edition. Source references outside this selection are named in plain text. See the [verification guide](Checks.md).*

[Guide](README.md) · Replay (R268, archive.py) · Results (R268, archive.txt)

First contact can be recorded with the same local update at every site and every tick. The detector needs fresh storage. On a finite ring it can eventually give the pair back.

## One update

Start distinguishable species 1 and 2 at $-L,+L$ with arbitrary joint polarization. At each site give each species a right and a left mode. Supply $B$ stationary tag slots, initially blank. An occupied tag holds one unit of **each** species charge. For a deadline $T\ge L\ge1$, choose ring size $N>2(L+T)$ and $B=T-L+1$.

1. For each species $i$ apply the coin with rows $(c_i,s_i)$ and $(s_i,-c_i)$, where $s_i=\sqrt{1-c_i^2}$. Shift right and left modes one site in their respective directions.
2. Within each site rotate the slots by $j\mapsto j+1\bmod B$.
3. Exchange the local pattern consisting of a right mover of species 1, a left mover of species 2 and blank slot zero with the pattern consisting of empty signal modes and occupied slot zero. Leave other slots alone.

The exchange is a transposition. Leave all other local patterns fixed and extend each coin by identity on its empty and doubly occupied states. This gives a charge-preserving unitary. Undo the exchange, reverse the rotation and shifts, then repeat the coins to invert a tick. Neither the deadline nor a time counter enters the update.

## Why the archive matches

Before contact the second walker is an even positive distance ahead. The separation changes by at most two, so the first meeting can only be an inward pair. There is no meeting before tick $L$. A tag written at site $x$ on tick $t$ occupies slot $T-t$ there at the deadline. No earlier tag rotates back into the exchange port through tick $T$. The ring size keeps the full line interval $[-L-T,L+T]$ distinct.

Induction therefore gives the same surviving amplitudes and the same orthogonal site and time records as removing all first encounters into fresh outputs. The state retains phases. Reading absolute time labels requires knowing the age of the run. There is no internal stop.

## The memory price

The slot count is sharp for an always connected swap with a fixed unitary $V$ acting on the occupied tag space before each exchange. Let $e$ be the exchange port. To retain the earliest deposit locally with zero release for the next $T-L$ ticks requires

$$
\langle e,V^j e\rangle=0\qquad (1\le j\le T-L).
$$

By unitarity all $T-L+1$ vectors $e,Ve,\ldots,V^{T-L}e$ are orthonormal. The cycle attains the bound. This counts local paired states for this architecture, even on ticks when a new arrival would be impossible. A gated detector, spatial storage or compression of just the four launch columns is a different problem.

## Checks and failures

Six ring tests (R268, archive.txt) compare all four launch columns with a direct line calculation at every tick, then reverse to launch. For $L=1$ an input directed inward with certainty fills a tag at tick one. Two slots return the entire pair at tick three. For $L=4,N=10$ an outward launch with $c_1=0.6,c_2=0.8$ gives a spurious tag at tick three with probability $0.05308416$. The paths left-left-right and right-right-left reach the same site around the ring.

This construction assumes synchronized ticks, clean slots and a specified local coupling. Taking a lifetime limit requires increasing the resources. The calculation gives no physical mechanism guaranteeing them.

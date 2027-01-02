# A clock that counts the crossings inside its own trip

**R590 · A finite reversible example with movable records**

[Counter calculation](grid.py) · [Contact transcript](grid.txt) · [Aer test](diamonds.py) · [Results](diamonds.txt) · [Lean arithmetic](Grid.lean) · [Companion Hamiltonian model](Matter.md)

Two moving clock arms carry local readings to their next reunion. What they read cancels arbitrary initial settings in a background of counters. This construction shows exactly where the usual time dilation factor can enter a finite record model. The same example also supports signals with unequal effective speeds.

## A shared local rule

Use two directed streams on an integer grid. A right step increments $m$, a left step increments $n$. A slice $t=m+n$ has sites indexed by $m$ modulo $N$ with $n=t-m$ on the cover. Use $x=m-n$ for reporting displacement. Each edge carries finite data. At every crossing update the incoming right counter $a$ and left counter $b$ simultaneously by
$$
 a(m+1,n)=a(m,n)+1,\qquad b(m,n+1)=b(m,n)+a(m,n).
$$
All additions are in $\mathbb Z/10007$. The rule is invertible by subtracting one from the new $a$ and using the old $a$ to recover $b$. The two increments give
$$
 b(m+U,n+V)-b(m+U,n)-b(m,n+V)+b(m,n)=UV .
$$
Indeed sum the second update over $V$ rows at two columns separated by $U$. On every row the two $a$ values differ by $U$. There is no need to initialize the counter fields to zero.

A tag travels with the left stream on marked columns, another with the right stream on marked rows. When both tags are present, swap the right and left transport slots. Mark every $`U`$th column and every $`V`$th row. The rule is fixed, with the spacings set by the initial pattern. Take $N$ divisible by the periods, larger than the local interval of interest. Start two loaded arms at a marked base $S$, incoming left $M$ and incoming right $C$. They leave in opposite directions, turn at $E=S+(U,0)$ and $D=S+(0,V)$ respectively, and reunite at $F=S+(U,V)$.

Read $J=M+C+b_S$ before changing the payloads at a meeting. Add $2b_S$ to $M$ there. At a singly occupied marked corner subtract the local $b$ from the passing payload. At the next meeting
$$
 J'-J=b_S-b_E-b_D+b_F=UV.
$$
Each change uses an unchanged local control and reversible modular addition. In the simulation one arm carries a lap counter, initialized one before zero, a blank reference and a fault flag. Increment at a meeting, accumulate the initial reading into the reference at lap zero and XOR a fault bit on disagreement with the predicted cumulative difference. Every prediction in the assertions can be deleted without changing the trajectories.

## From a count to a rate

The trip takes $U+V$ slice steps and shifts $U-V$ in the $x$ coordinate. If clocks are calibrated to enclose the **same** count as a rest clock $(L,L)$ with $L^2=UV$, the rest-to-moving period ratio is
$$
 \frac{2L}{U+V}=\sqrt{1-v^2},\qquad v=\frac{U-V}{U+V}.
$$
In particular $(4,1)$ and $(2,2)$ both give four and have periods five and four. This is a theorem about the chosen clock calibration. A counter advanced on every elementary step reads the slicing instead. The background that does the summation is a physical input. The finite reading cannot distinguish four from 10011 without a size bound. Neither unrestricted boosts nor a continuum is claimed.

There is a direct link to [the square theorem](Cone.md). On the unwrapped two-stream graph the maximum subtraction along either axis is its coordinate. The integrated count $UV$ changes by precisely the margin multiplier on extending either side. In this case the equality of the two orders follows from the physical counter rule. For a finite modulus use rectangles whose possible positive counts have unique representatives. This gives the mechanism in two event dimensions. Extending it to three spatial dimensions remains open.

## A race in which the record has to come home

Two moving stations $A,B$ with the same $(4,1)$ clock have bases $(4k,k)$ and $(d+4k,-d+k)$ with $d=76$. A fast signal F follows a single directed stream. A slow outward signal S turns at $m=8$ modulo 5 and all rows, giving steps $(5,1)$ per cycle. A slow returning signal turns at $n=4$ modulo 5 and all columns, giving $(1,5)$. Only the marked incoming left slot is coupled for S. These separate transport slots implement a restriction on how the stations access signals. General unrestricted wavefronts still have the outer grid cone.

The emitter meets its spin three times and launches at lap two. At $B$ the arrival toggles an active bit and swaps a travelling qubit into local memory. A local age register counts from that immediate first meeting, and at its third meeting the station returns the qubit. At the first station the returning flag controls a swap, a receipt bit and addition of the station's own lap into a blank register. The two lanes run together. They share the background fields and have independent memory and spin slots. No planned arrival event is sent to the receiver.

Incoming flags are read before routing. Marked turns exchange slots, an emission toggles the flag in the appropriate outgoing slot, and data move by swaps. Empty returned data leave the old occupation tag moving. Occupation, mode tags and station roles distinguish the controls. Reversing the ordered gates recovers the inputs. The sparse implementation follows the legal sector with fresh outgoing slots and no return wrap in the stated interval. Infinite reuse, error correction and reliable reset are separate questions.

On outward S we require $(5j,j)=(d+4r,r-d)$, hence $r=6d$. On return S, $(j,5j)=(4r-d,r+d)$ gives $19r=6d$. F takes $d$ and $d/4$ respectively. The phases of the marked slots agree at launch and receipt for the chosen separation.

| Lane | Outward | Return | With four sensing laps | Observed receipt |
|---|---:|---:|---:|---:|
| FF | 76 | 19 | 99 | 99 |
| FS | 76 | 24 | 104 | 104 |
| SF | 456 | 19 | 479 | 479 |

Thus the two mixed lanes differ by **375** on the same local clock. The identical-lane control ties. The test repeats from three independent random counter initializations. The standalone clock test covers 871 meetings on six patterns.

## What is actually carried

Give each station a spin transported on one arm. Its one-step evolution is $\exp(-i s\pi h/3)$ with fixed local orientation $s=\pm1$ and $h=(\sqrt2 X+Z)/\sqrt3$. At each sense event the meter controls a Pauli Z on the local spin. The free interval between successive contacts is five steps. In the interaction picture the three Pauli axes are orthogonal, since the rotation axis has squared projection $1/3$ on Z and the relative angle is $120^\circ$. Their ordered product is a scalar phase with opposite signs for opposite orientations. Repeating the triple at the other station therefore gives
$$
 |0\rangle\mapsto |0\rangle,\qquad |1\rangle\mapsto -s_A s_B |1\rangle
$$
on the meter, with free evolution alone on both spins. The arbitrary transit interval cancels. See [the earlier calculation](../Draft-R589/Travel.md).

Prepare a fresh uniformly random X-basis sign on each meter with no other copy in the system. Just after the swap into B and before its first contact the sign resides entirely in that local memory. The other registers and spins are independent of it. If a channel there leaves trace distance at most $\eta$ between the two conditional states including any accessible environment, every later binary decoder succeeds with probability at most $(1+\eta)/2$ by contractivity and optimal binary discrimination. This holds for fixed orientations even with both labels supplied later. Losing only a local marginal while retaining a global copy would not suffice. A reversible reset with an accessible waste register is not an erasure for this test.

[The circuit](diamonds.py) takes the actual contact logs and compresses free propagation of empty slots into four swaps. Six qubits suffice for each lane, since the two classical routes are independent of the qubit values. The ideal Aer check compares all eight input columns, including arbitrary meter and spin superpositions, with the asserted isometry up to global phase. All other slots return empty. Six possible contact omissions per setting give half on mixed spins. The two [FS](route-FS.qasm) and [SF](route-SF.qasm) circuits are also reimported. The reversible grid is checked separately. There is no simulation of noisy hardware or of a coherent superposition of all counter backgrounds.

Related settings include [discrete Lorentz covariance](https://arxiv.org/abs/1404.4499) and [the geometry of small causal diamonds](https://arxiv.org/abs/hep-th/0703098). This example fixes two streams and exhibits a clock. It does not prove Lorentz covariance of all its dynamics.

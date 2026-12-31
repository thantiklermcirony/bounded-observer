# An exact local construction at the fast end

[Result](Main.md) · [Integer implementation](tile.py) · [Transcript](tile.txt)

All free Hamiltonians may be zero. The controls are scheduled and continuously tunable. Private sites start pure. We charge every dimension of the private Hilbert space. There is no free random seed.

## One block

Take $b$ ports and $n=d^b$ input words. Each word supplies one unit of probability in units of $1/n$. Each output word $y$ needs $w_y=n p^{\otimes b}(y)$ such units. Their sum is $n$ and the maximum is $W=(d p_{\max})^b\ge1$.

1. Give each positive row of weight below $1/2$ its own distinct input bin. Each bin has remaining capacity between $1/2$ and $1$.
2. Place the remaining row intervals consecutively along the line of remaining capacities and split at bin boundaries. Use only intersections of positive length. Each bin touches at most three such rows. Four would require two entire interior rows totalling at least one, plus positive pieces at both ends. With the reserved row, each bin has degree at most four.
3. Each row touches at most $2w_y+2$ bins because all interior bins consume at least $1/2$. Join bin $x$ and row $y$ by an edge of weight $t_{xy}$ for each piece. Colour the edges greedily using distinct colours at each endpoint. An edge has at most $(4-1)+(2W+2-1)$ previously coloured neighbours. At most $K\le 2W+5$ colours suffice.

Encode the colours in $\lceil\log_2 K\rceil$ private qubits, including any unused levels. Define columns on the actual input space by

```math
 |x,0\rangle\mapsto\sum_{y:t_{xy}>0}\sqrt{t_{xy}}\,|y,\mathrm{colour}(x,y)\rangle.
```

Each column has norm one. Different columns have disjoint basis support by the colour rule at a row. Within one column, different rows have distinct colours by the rule at a bin. Thus the columns extend to a unitary and the reduced output for a maximally mixed input is diagonal with the exact target weights. The private dimension is at most $2K\le14W$. A single most likely word already requires dimension at least $W$ by normalized rank. No claim of the exact optimum integer dimension is needed.

## Implementing every tile by adjacent gates

Here is an explicit existence argument for arbitrary finite site dimensions at least two. A two-level special unitary acts on a chosen pair of basis strings and fixes all others. Move those two strings to strings differing only at the last site. Scan from left to right, using adjacent permutations sending two distinct local pairs to $(0,0),(0,1)$ and a coincident pair to $(0,0)$. After a difference first appears it propagates one site to the right on each step. Reverse the permutations after the operation.

It remains to apply a two-level $SU(2)$ on the last site conditional on the entire prefix. Use induction on the number of controls. Zero or one control is local. For more, write the desired prefix as $P,b_0$. Choose $a_0\ne b_0$ at the penultimate site. By induction implement $iX$ on the pair $a_0,b_0$ conditional on $P$, with identity elsewhere. Conjugate an adjacent $a_0$-controlled $U$ by this operation and multiply by the original controlled gate's inverse. The product gives $U$ on $P,b_0$, $U^\dagger$ on $P,a_0$ and identity elsewhere. Its group commutator with an adjacent $b_0$-controlled $V$ isolates $UVU^\dagger V^\dagger$ on exactly the required prefix.

Every $SU(2)$ is such a commutator. Diagonalize it, choose a determinant-one diagonal square root for $U$ and $iX$ for $V$ in those coordinates. Finally, ordinary elimination zeros the entries below the diagonal of a unitary with two-level rotations. Each normalized pair $(z,w)$ can be rotated to $(1,0)$ by the rows $(\bar z,\bar w),(-w,z)$. The remaining diagonal phases of determinant one are products of opposite phases on pairs. A global phase can be applied on one site. This proves exact finite synthesis without extra workspace, even for unequal dimensions.

## Rate and time

The recursion with $s$ controls takes at most $4A(s-1)+6$ gates when the shorter controlled operation takes $A(s-1)$. There are $O(b)$ sites since $W\le d^b$. In full dimension $D\le14d^{2b}$ elimination takes $O(D^2)$ rotations including the phases. Thus even the serial gate count per tile is bounded by $C\exp(Cb)$ for a constant $C$ depending on $d$. Each gate can be pulsed in time at most $\pi/J$ for fixed $J>0$ using a Hermitian logarithm with eigenphases in $[-\pi,\pi]$.

Use disjoint tiles in parallel and a final exact shorter tile for the remainder. Choose $b=\lfloor\delta\log\log N\rfloor$ for large $N$ with $`0<C\delta<1/2`$. Both depth and $JT_N$ are $o(\log N)$. The independent output blocks give exactly the desired whole word, and
$$
 R_N\le D_\infty+\frac{\lceil N/b\rceil}{N}\log 14.
$$
Thus the endpoint is attainable with overhead $O(1/\log\log N)$. Even fixed-size tiles achieve any fixed positive slack at bounded depth. No fixed depth is asserted to achieve the endpoint universally.

The construction pays for local registers. It assumes an external schedule and exact gates. With imperfect gates, telescoping bounds the final total variation error by the sum of operator-norm errors across **all** applied gates. Fixed per-tile accuracy gives no uniform guarantee as the number of tiles grows. Autonomous timing, restricted controls and joint energy optimality are further requirements.

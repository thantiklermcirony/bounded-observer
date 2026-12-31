# Put delivery inside the device

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Written proof for review**

[Stream theorem](Stream.md) · [History calculation](clock.py) · [Transcript](clock.txt) · [Precedents](Context.md)

The stream proof allows the next port to be delivered from outside. Instead put all $N$ independent uniform input systems in place at launch. This page gives one constant, closed Hamiltonian that processes them in sequence with the same three leading costs. It also bounds the effect of recording each output during an interval. The construction trades time and control complexity for a small clock register.

## 1 · A finite clock path

Take the unitary of [Stream](Stream.md). Call its application to the private device and port $i$ alone $U_i$. It commutes with the sum $H_f$ of the free source and all port energies. Add a private clock labelled $j=0,\ldots,L$ of zero free energy, initially at zero. For spacing $h\ge1$ set $L=(N+1)h$ and $s_i=ih$ for $1\le i\le N$. Edge $s_i-1\to s_i$ carries $U_i$. All other forward edges carry identity. With $G_j$ the gate on $j-1\to j$, use
$$
 H=H_f+A,\quad
 A=\sum_{j=1}^L \frac{\sqrt{j(L-j+1)}}{L}
 \left(|j\rangle\langle j-1|\otimes G_j+
 |j-1\rangle\langle j|\otimes G_j^\dagger\right).
$$
No chosen time enters the generator. The backward edge undoes the forward gate. Also $[H_f,A]=0$.

Write $F_j=G_j\cdots G_1$, $F_0=I$. Conjugating the plain clock path by $\sum_j |j\rangle\langle j|\otimes F_j$ gives $A$. The plain path is the restriction of $L^{-1}\sum_{k=1}^L X_k$ to the symmetric subspace of $L$ qubits, where $X_k$ flips bit $k$. The normalized equal sums of strings of weight $j$ form a basis. Counting edges between weights gives exactly the displayed coefficients. Its norm is one. This is a calculation on $L+1$ levels. The physical clock in this model counts those levels only.

Consequently, in the free interaction picture the undisturbed state from any input vector $\phi$ is
$$
 \psi(t)=\sum_{j=0}^L
 \sqrt{\binom Lj}\cos(t/L)^{L-j}(-i\sin(t/L))^j
 |j\rangle F_j\phi .
$$
A purification may be included. At $T=\pi L/2$ the clock is at $L$ with certainty. The data have undergone $U_N\cdots U_1$ up to the free phases. The specified diagonal observations are unchanged by those phases. There is no intervention at any earlier time in this version.

## 2 · Earlier reads and their back action

Suppose an observer copies the basis label of output $i$ once at a predetermined time $t_i$ into its own initially blank register using a unitary $M_i$. A controlled modular addition works. The copies have zero free energy. Earlier output ports and their copies never enter any later gate. Put
$$
 \mu(t)=L\sin^2(t/L),\qquad
 s_i+h/3\le\mu(t_i)\le s_i+2h/3,\qquad 0\le t_i\le T .
$$
These windows are ordered. Each has duration at least $h/3$ because $0\le\dot\mu\le1$. No phase resolution within a window is needed. The following bound compares the actual final joint state, with intervening copies, to first completing the uninterrupted process and then making the same copies.

Between copies let $M^{(i)}=M_i\cdots M_1$ and use $M^{(i)}\psi(t)$ as a comparison vector. At the next copy both actual and comparison vectors receive the same unitary. Between copies their distance increases by at most the integral of $`\|[A,M^{(i)}]\psi(t)\|`$. In fact $M^{(i)}$ commutes with $H_f$. All edges after $s_i$ commute with the accumulated copies because they use fresh ports. The commutator is supported on clock indices at most $s_i$ on the input side, including the reverse edge at $s_i$. Since $`\|A\|=1`$, for $t_i\le t\le T$,

```math
 \|[A,M^{(i)}]\psi(t)\|\le2\|\Pi_{\le s_i}\psi(t)\|
 \le2\exp(-h^2/(9L)).
```

The last inequality takes the square root of the binomial lower-tail bound at a distance at least $h/3$ below the mean. The bound uses the **unperturbed** clock law on the comparison vector. It never assumes that measuring the actual clock has no effect. Integration over disjoint intervals gives joint trace distance at most

```math
 \boxed{\min(1,\,2T\exp(-h^2/(9L)))} .
```

This also bounds the change of any statistic of the copies. The copying operations describe inspection. The unobserved machine runs on its own. The statement covers one scheduled basis copy per port, without feedback or arbitrary observations of the clock.

## 3 · Costs and limitations

Choose $h=\lceil54(N+1)\log(N+1)\rceil$. Then the exponential factor is at most $(N+1)^{-6}$ and $T=O(N^2\log N)$. Reading adds a vanishing error to the stream comparison. The clock adds $\log(L+1)=O(\log N)$ to log dimension, with zero free energy and zero free width. The interaction norm stays one even on unused states. The lower bounds of Stream still apply directly to the **uninspected** final state by global unitarity, the uniform inputs and exact conservation. The comparison transfers the promised readings to the inspected case.

Here the $N$ port systems are counted as specified inputs and outputs, not as private memory. Counting the entire world would include their $N\log d$ log dimension. The observer's additional copies are external record space and are unnecessary for the uninspected comparison. This construction gives a finite-time computation with a prepared initial clock position and a supplied ordering. The clock later reverses. The edges are neighbours in a clock basis, with no proof of spatially local many-body implementation. No persistent arrow of time, physical geometry or independent derivation of quantum dynamics follows.

## 4 · Numerical challenge

[clock.py](clock.py) uses swap gates between initially high source cells and independent uniform qubits. This example isolates inspection disturbance. It checks a direct Hamiltonian against the history representation and evolves the intervening copies coherently. The exact transfer and read bound are tested separately. This example uses more private space than the compressed implementation in Stream.

In the three-port calculation, the largest probability of an incorrect string among three schedules falls from 0.21243300 at spacing one to 0.00240422 at spacing 64. At spacing 16 reading half a spacing before each designated edge gives 0.86528421 error. These are tests of chosen schedules. The general bound is conservative and is vacuous for the smaller clocks. A one-port run at spacing 180 has vector discrepancy about $5.03\times10^{-6}$ against a bound of 0.05135. The larger clock estimates in the transcript evaluate formulas only.

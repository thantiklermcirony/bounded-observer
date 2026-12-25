# One excitation, two remote marks and the energy returned

[Local rule table](check.py) · [Results](check.txt) · [Delayed inspections](../Delay/README.md) · [Resource costs](../Limits/README.md)

A source can launch a pair, let each member write a mark far away, and recover the carrier energy without either receiver having to touch the source. A different question is whether two people who inspect those marks **at different times** can still combine them.

## 1. A static model on a graph

Use units $\hbar=1$. A central site has two arms of $d\ge1$ links each. Distances count hops. No embedding or continuum metric is needed. At the far end of each arm place a local three-state register with a blank and two signs. A conserved degenerate control at the centre has value $s=\pm1$. The two possible controls use the same initial preparation and are equally likely. Fix a shared convention for which mark means plus.

A pump excitation has carrier energy $\Omega=\omega_r+\omega_a$ with positive daughter energies. On conversion, the left carrier $r$ gets label $b$, and the right carrier $a$ gets $sb$, for $b=\pm1$ with equal amplitudes. This is the two-path vertex of R140 in balanced labels, restricted to one pair. The second design below modifies the input port. The two arms need not have identical lengths or clocks for the parity argument, but we use equal lengths here. Each free lane has empty, two outgoing and one unlabelled returning state per site. End registers have zero carrier energy. The source also has an initially empty mode for the recovered pump, optionally followed by $n-4d-5$ other degenerate storage modes. Here $n\ge4d+5$.

The Hamiltonian is the diagonal carrier energy plus **all** the following local transitions with their adjoints. Each rule acts as identity elsewhere. Numbers $j$ index configurations for analysis. No device reads $j$ or counts time to turn a transition on.

| Reachable index | Physical configuration after advancing from the preceding one |
|---|---|
| 0 | One input pump. Both files and both arms blank. |
| 1 | The two carriers are created at the source. The right one stays parked. |
| $1+d$ | The left carrier has moved out along its arm. |
| $\ell=d+2$ | A local swap sends its sign into the blank left file and changes its lane to unlabelled return. |
| $2d+2$ | Left carrier back at the centre, right carrier still parked. |
| $2d+3$ | A local change locks the left carrier at the centre and releases the right one. |
| $3d+3$ | Right carrier at its distant file. |
| $r=3d+4$ | The right file receives its sign by the same kind of swap. |
| $4d+4$ | Both carriers back at the centre. |
| $h=4d+5$ | The pair recombines into the output pump. Both marks remain. |
| $h+1,\ldots,n$ | The recovered excitation moves along a chain of storage modes at the source. |

The return lane carries energy even when its sign is gone. A swap is the reversible edge between an incoming labelled particle with a blank register and an outgoing unlabelled particle with that label stored. Its inverse removes the mark. At the centre, the parked, waiting, locked, returning and recombined configurations are distinct local states. The table uses one on-site or nearest-neighbour move at a time. Arm hopping is between a carrier and an empty lane slot. The centre transitions require the appropriate **local** occupation. This serial protocol uses the returning particle to enable the next launch. A simultaneous emission of two free partners would be a different Hamiltonian.

Every edge preserves the two charges counting pump plus left and pump plus right particles. Both are one. At and beyond $h$ the carrier energy is again entirely in pump modes. The input state of the source has **not** been restored. The recovery modes label progress. The interaction is always on, and extracting usable work or preserving two external copies indefinitely would require more dynamics.

## 2. Three entrance designs

Write $|j,b\rangle$ for the two configurations at $j\ge1$. The label is carried by the outgoing particle or the file, so these are distinct even after the pair has come back. Define $|j,\mathrm{e/o}\rangle=(|j,+\rangle\pm|j,-\rangle)/\sqrt2$. For every step $j\to j+1$ after emission take the same positive real amplitude $w_j$ for either label. Add arbitrary equal diagonal terms $v_j$ for both labels. Use zero diagonals in the calculations except for the shift specified below.

* **One port.** The unique pump at zero couples to each emitted configuration with amplitude $w_0/\sqrt2$.
* **Twins.** Use two degenerate entrance modes $|0,b\rangle$, each coupled to its own emitted configuration with amplitude $w_0$. Prepare the even superposition. The two modes together hold one quantum.
* **Split twins.** Add $\delta |0,\mathrm o\rangle\langle0,\mathrm o|$ on the input port. In the local entrance basis this is a diagonal shift and a mixing term. It leaves the prepared even state untouched.

These are time-independent, finite Hermitian systems. There is no separate cursor. A fixed pair of integers specifying charges selects a finite subspace, and its bare energy is scalar. On the reachable invariant subspace within those charges at fixed control $s$, a real symmetric tridiagonal matrix $H$ with diagonal $v_j$ and neighbouring entries $w_j$ describes all three even evolutions after removing the common carrier phase. The odd matrices are respectively $H$ with row and column zero removed, $H$ itself, and $H+\delta |0\rangle\langle0|$ in odd coordinates. This follows by taking sums and differences of the two branch equations. Only the even part is populated before an inspection. A coherent equal entrance is a resource. In the twins a conserved branch label can be initialized as a classical random bit for the same count statistics.

The underlying label exchange is a symmetry within a fixed sign branch. With $A,B$ denoting the actual two file values, at every equal time and for every initial $s$, $A=B=0$ below $\ell$, $(A,B)=(b,0)$ for $`\ell\le j<r`$ and $(A,B)=(b,sb)$ thereafter. Thus all three instruments agree on **every simultaneous file distribution**. There is no wrong product when both marks are present. Neither file alone identifies $s$. This claim does not include tests with other preparations, direct access to an unused entrance mode or an earlier measurement.

## 3. Independent construction check

The [program](check.py) builds local transitions on explicit configurations, closes their reachable set including backward moves and only then assigns graph distances. It checks the file values, spatial return and matrix evolution at 216 settings against the separate one-dimensional formula. A single-port graph has $2n+1$ basis states and twins $2n+2$. It also projects the first local file and evolves the resulting states before inspecting the other at $s=-1$. The [independent comparison](../Delay/check.py) uses $s=+1$. The [delay table](check.txt) uses a shaped path with $d=2,n=20$. The sign must be compared later by ordinary communication. Its delivery time and permanent storage outside the two files are not supplied.

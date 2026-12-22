[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Local/Shield.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When do separated return amplitudes factor?

[Layer simulation](../../collection/Inside-Local/counter.py) · [Numerical transcript](../../collection/Inside-Local/counter.txt) · [Earlier signalling experiment](../Inside-Reuse/Travel.md)

A local change can be too far away to affect Bob, while a later **joint** test for the exact starting configuration already shows correlations. A joint return asks about every hidden wire as well as both endpoints. This distinction matters when inferring a law of motion from observations.

## 1. A sufficient separation test

Use a finite graph of quantum systems. Let one period $W$ consist of $n\ge1$ layers of disjoint one-site and nearest-neighbour two-site unitary gates. The initial pure product state $\Omega$ is fixed by $W$. This follows if the clean 00 return amplitude equals 1. No condition on the state between layers is needed here.

Let clean states $|ij\rangle=X_iY_j\Omega$ be orthonormal, with $X_0=Y_0=I$ and local preparations $X_i,Y_j$ supported on regions separated by graph distance $d$. Define the amplitude matrix and two slices by

$$
F_t(ij,kl)=\langle ij|W^t|kl\rangle,\qquad L_t(i,k)=F_t(i0,k0),\quad R_t(j,l)=F_t(0j,0l).
$$

For $t\ge1$,

$$
\boxed{d>2n\lceil t/2\rceil\quad\Longrightarrow\quad F_t=L_t\otimes R_t.}
$$

Write $\alpha_m(X)=W^m XW^{-m}$ for integer $m$, including negative values. Both circuit directions enlarge support by at most $n$ links per period. Put $p=\lfloor t/2\rfloor$, $q=t-p$. Insert the cut between the two powers. Stationarity gives
$$
F_t(ij,kl)
=\langle\Omega|\alpha_{-p}(X_i^\dagger)\alpha_{-p}(Y_j^\dagger)
\alpha_q(X_k)\alpha_q(Y_l)|\Omega\rangle.
$$

Under the separation condition every left operator commutes with every right operator. Group the two left and two right factors. Their expectations in $\Omega$ factor by disjoint support and are precisely $L_t(i,k)$ and $R_t(j,l)$. This proof also works if only the vacuum reductions on the two relevant regions factor. With norm-one preparations, a bound $\epsilon$ on connected expectations of contractions on those regions gives at most $\epsilon$ error in each entry.

Two refinements matter.

* For **odd** $t$, equality $d=2nq$ suffices as well. Only the two forward supports could meet there. For $h=nq$ layers, the supports just before the last layer are at distance at least two. Disjoint two-site gates cannot join them or expand them onto a common site in that layer. This argument needs the gate matching assumption.
* If the vacuum evolving through the circuit is a product state at the halfway cut in **layers**, $d>nt$ suffices regardless of parity. Factor $W^t=VU$ with depths differing by at most one. At the cut the common state is $U\Omega=V^\dagger\Omega$. Conjugate the inputs forward by $U$ and outputs backward by $V$. The same argument works, including the disjoint final layer refinement when $nt$ is odd. Gates that preserve the vacuum separately are sufficient.

In particular $d>2n$ already forces factorization at pulse two under the first set of assumptions. This alone leaves the two local moments undetermined.

## 2. An odd pulse can beat the shorter proposed bound

For every odd $n=2s+1\ge3$, odd $t=2r+1\ge3$ and $0\le a,b<1$, a repeated circuit can realize

```math
d=(t+1)n-1>tn,\qquad
F_j=\mathrm{diag}(1,b,a,ab)\quad(1\le j<t),
```

$$
F_t=\mathrm{diag}(1,b,a,ab+(1-a)(1-b)).
$$

Thus the product law fails at $t$ even though a local message cannot have arrived. The odd-time bound above is sharp for these depths. The first clean block is exactly the desired product and the vacuum is fixed at period boundaries. The construction uses entanglement inside a period and places no constraint on the energy of its gates.

### Construction

Each side has a root $A$, a stationary flag beside it, two inner stations $B,C$, and three paths forming a cycle. The left and right sides are identical except for the selected input amplitudes. Each wire is a qubit, initially zero in the vacuum.

1. Paths $A$ to $B$ and $C$ to $A$ each have $rn$ edges. Divide each into $r$ successive sections of length $n$. On every section simultaneously, perform a forward sweep of adjacent swaps, one edge per layer. The section starts are vacated on layer one and filled from the preceding section on layer $n$.
2. The remaining path $B$ to $C$ has $2s$ edges. Sweep it once each period, pausing on the middle site $X$ in layer $s+1$. All paths have disjoint interiors.
3. Connect the left and right sites $X$ by an extra path of length $n$. In the first layer prepare $(|00\rangle+|11\rangle)/\sqrt2$ from the two central zeros with a two-site unitary. Move each half outward by $s-1$ swaps. In layer $s+1$ apply a controlled sign on each edge from $X$ to the adjacent half, negating only 11. Reverse the swaps and apply the inverse central preparation. This uses exactly $n$ layers concurrently with the other paths.

The shortest route from either root to its $X$ has $rn+s$ edges. The root distance is $2(rn+s)+n=(t+1)n-1$. Every gate has disjoint endpoints within its layer.

On the left encode clean 1 by the superposition $`\sqrt a\,|\mathrm{flag}\rangle+\sqrt{1-a}\,|A\rangle`$ where each term denotes one occupied wire. Clean 0 is the local vacuum. Use $b$ on the right. The flag remains untouched. The moving component reaches $B$ after $r$ periods, crosses $X$ on the next, and arrives back at $A$ after the last $r$ periods. Until then only stationary flags contribute to the clean return.

On the middle period, one moving component changes the Bell state to its orthogonal partner. Two moving components cancel each other's sign. Subsequent central circuits with empty controls act as the identity on the path interior, so an orthogonal partner cannot restore vacuum overlap during the remaining periods. Single moving histories therefore contribute zero to the clean return. The double moving history contributes $(1-a)(1-b)$. Left and right cycle occupations are preserved separately, excluding off-diagonal returns. This proves the stated matrices.

For the 3∶4 setting and $n=t=3$ the endpoints are eleven links apart and the experiment lasts nine layers. The 11 return amplitude is about 0.826925 while the product of the single return amplitudes is about 0.009158. No operation at the left can influence a right-local readout in those nine layers. Obtaining the joint amplitude requires access to a joint record.

The [script](../../collection/Inside-Local/counter.py) builds every layer, checks disjointness and graph distances, and evolves sparse state vectors without intermediate projection or reset. It also propagates the left support to check that the right endpoint is out of range. Replacing both controlled signs by identities restores a product return at the chosen pulse. The [transcript](../../collection/Inside-Local/counter.txt) includes six benchmark circuits and 72 further parameter and control cases.

## 3. When the first two local returns force independence forever

An additional **measurable equality on each individual excitation** changes the conclusion completely. Keep the same product vacuum and support hypotheses with $d>2n$. Write $x=|10\rangle$ and $y=|01\rangle$. Suppose
$$
\langle x|W|x\rangle=a,\qquad
\Re\langle x|W^2|x\rangle=2a^2-1,
$$
and likewise for $y,b$, where $a,b$ are real and strictly between $-1$ and 1. Both tests refer to the actual coupled apparatus with the other side prepared in its vacuum.

Then for **every** integer $k\ge0$,
$$
F_k=\mathrm{diag}(1,T_k(b),T_k(a),T_k(a)T_k(b)),\qquad
T_k(\cos\theta)=\cos(k\theta).
$$

Here is the proof. Expanding $`\|(W+W^\dagger)x-2ax\|^2`$ gives $2+2\Re\langle x|W^2|x\rangle-4a^2=0$. Thus $W^\dagger x=2ax-Wx$. On $`E=\mathrm{span}\{\Omega,x,Wx\}`$, $W$ preserves $E$ and acts by the usual two-step recurrence $W^2x=2aWx-x$. Define $H$ similarly with $\Omega,y,Wy$. All these vectors differ from vacuum only within the respective radius-$`n`$ regions. Identify a left vector $u$ and right vector $v$ with their local factors and write $u\boxtimes v$ for the product completed by vacuum elsewhere.

For any $v\in H$,
$$
W(x\boxtimes v)=(WX_1W^\dagger)Wv=Wx\boxtimes Wv.
$$
The conjugated preparation is confined to the left region, and $Wv$ is confined to the right. The same holds for $W(u\boxtimes y)$ with $u\in E$. Cases with a vacuum factor follow immediately. This already covers all spanning pairs except $Wx\boxtimes Wy$.

In the reverse direction the two conjugated preparations are also disjoint. Hence
$$
W^\dagger(x\boxtimes y)=W^\dagger x\boxtimes W^\dagger y
=(2ax-Wx)\boxtimes(2by-Wy).
$$
Applying $W$ gives $x\boxtimes y$. Since the product of the two restricted motions gives exactly the same answer on this vector and the only outstanding term has coefficient one, it gives the same answer on $Wx\boxtimes Wy$. By linearity $W$ acts independently on the entire invariant product space $E\boxtimes H$. Iteration gives the claimed moments. This only determines the motion on the prepared sector. Other inputs can still interact.

The same proof has a shorter many-lab form. In each radius-$`n`$ region use the span of the clean vectors and their **backward** images under $W^\dagger$. For any subset of labs the product of their backward images equals the backward image of the clean product, by disjoint inverse supports. On every remaining lab append a clean preparation. Applying $W$ now cancels the backward step on the subset, while the appended preparations are conjugated by $W$ and have disjoint forward supports outside that subset. Thus $W$ acts as the product on this entire input span even before requiring the single-label equalities. Those equalities then make it invariant, since each forward image equals twice the label amplitude times the clean vector minus the backward image. This proves the all-time result for any finite family of mutually separated labs and any number of clean labels satisfying their respective tests.

In particular the odd-time example above cannot pass these two individual second-return tests. Its moment at time two is $a$ on the left and $b$ on the right. For $0\le a,b<1$ both exceed the required minima. The distinction between an equality on the individual returns and an equality on the joint return is physically consequential.

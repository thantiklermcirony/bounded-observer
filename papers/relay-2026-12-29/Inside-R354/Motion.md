# One motion for the signal, the angular record and the return

**R354 · An autonomous pulse in a finite model**

[Triangulated surface](Surface.md) · [Test from the law](Test.md) · [Microscopic propagation](relay.py) · [Checked values](relay.txt)

Can the moving signal itself create the change of geometry? We also want the observer's decision to read the geometry to have a calculable effect on the motion.

[Lean proof of propagation](Relay.lean) · [A second design with the reader inside](Reader.md)

## 1. A single Hamiltonian with identical couplings

Use the oriented route through $L\ge1$ consecutive bands of [the surface](Surface.md) and $k\ge1$ identical layers. Each route marker initially points forward. Give the signal $L$ initially unused two-state tags. A forward hop may use **any** unused tag and **any** layer of that link. It marks that tag and exchanges the signal with the chosen marker's address. A backward hop frees any occupied tag and undoes the marker change on the link it traverses. All other route markers are unchanged. The off-route geometry is fixed.

The accessible basis consists precisely of pairs $(S,w)$ where $S$ is a subset of the tags and $w$ is a word of length $j=|S|$ over $k$ letters. The source is at $j$. The first $j$ cells have one changed marker each, in the indicated layers, and all others are in their starting states. Every such pair can be reached along allowed edges. At $j$ there are $j$ ways back and $k(L-j)$ ways forward. The reverse is always an allowed transition. The number of accessible configurations is

$$
D=\sum_{j=0}^L\binom Lj k^j=(1+k)^L.
$$

This basis describes the component from the declared launch, not a promise about other components. The Hamiltonian is the adjacency matrix of this component times one common positive coupling $g$. The route, extra tags and local exchange interaction are specified physical resources. The Hamiltonian has no changing schedule, discards no outcomes and uses no fresh clocks. Energy under this Hamiltonian is conserved. The position indicator is a source count. It is not the Hamiltonian energy density.

## 2. Solve before drawing a continuum

Set $\hbar=1$, $`c=\cos(g\sqrt{k}\,t)`$, $`s=-i\sin(g\sqrt{k}\,t)/\sqrt{k}`$. Starting at the empty pair, the amplitude at **each** microscopic configuration of length $j$ is

$$
a_j=c^{L-j}s^j .
$$

Indeed $c'=-igks$ and $s'=-igc$ give

```math
i a'_j=g\left(j a_{j-1}+k(L-j)a_{j+1}\right)
```

with the zero terms omitted at the endpoints. This is exactly the sum over neighbors. The initial value and uniqueness of the finite evolution prove the claim. The probability at $j$ is binomial with parameter $`\sin^2(g\sqrt{k}\,t)`$. The route crosses a particular cut with the corresponding binomial tail probability. Before arrival its expected signed angular change at that cut is the tail times $-\pi/(3k)$ in a chosen layer. Nothing acts instantaneously at all radii.

At $T=\pi/(2g\sqrt{k})$ the position is certainly $L$, all tags are occupied and the word is the coherent uniform sum of all $k^L$ possibilities up to a common phase. Thus distinct cuts have independent uniform changed-layer labels in a coordinate reading. At $2T$ the original state returns up to phase when untouched.

**No free speed.** The vector of positive entries $k^{-j/2}$ is an eigenvector of the adjacency with eigenvalue $L\sqrt k$. Conjugating by the diagonal of this vector gives constant row sum $L\sqrt k$, bounding every eigenvalue in modulus. The exact Hamiltonian operator norm is therefore $g L\sqrt k$. At fixed norm $B$ the first perfect arrival time is $\pi L/(2B)$. The reach grows with the time allowed. Keeping that time fixed instead spends growing bandwidth and extra tags.

The equal-amplitude shell chain has couplings $g\sqrt{k(j+1)(L-j)}$. The square-root transfer mechanism is familiar from [Christandl, Datta, Ekert and Landahl](https://arxiv.org/abs/quant-ph/0309131). Matter hopping accompanied by an edge variable changing is familiar in [quantum link models](https://arxiv.org/abs/1205.6366). Here the links are also realized as changes to actual triangular incidence, permitting two different surveys and an explicit return experiment. No priority claim is made.

## 3. Ask the geometry a question and measure the return cost

At $T$, let a probe interact with the angular record on $h$ distinct cuts. In coordinate branch $w$ the probe leaves in a unit vector $r_w$. No other operation is applied to that branch. Continue for another interval $T$ under the same Hamiltonian. Every return amplitude from a terminal word to the launch is the same, since this adjacency is real symmetric. Project onto the launch and ignore the probes. The exact probability is

```math
P_{\rm back}=\left\|k^{-L}\sum_w r_w\right\|^2 .
```

The formula follows by multiplying the two equal propagation amplitudes before summing. There is just one configuration at position zero, so measuring that position suffices. One may also use the exact inverse on the way back. The common phase changes, the probability does not. For separate probes, with the same rule used at each inspected cut, this factors into the $h$-th power of a one-cut probability.

| What the probe retains per cut | One-cut probability | After four cuts with two layers |
|---|---|---:|
| Nothing, no branch-dependent phase | $1$ | $1$ |
| Which layer changed, with orthogonal records | $1/k$ | $1/16$ |
| Whether one named layer changed, with orthogonal records | $p^2+(1-p)^2$ | $1/16$ |
| Direction rotated by the actual relative turn on one layer | $1-p(1-p)$ | $81/256$ |
| Only the sum of the turns across layers | $1$ | $1$ |

Here $p=1/k$. The direction experiment uses a real unit vector, rotated through zero or $\pi/3$ inside a two-dimensional quantum pointer. Its record overlap is $\cos(\pi/3)=1/2$. More generally, the one-layer expression is $1-2p(1-p)(1-\Re\langle r_0,r_1\rangle)$. A branch-dependent phase can also change this number, so lost return probability alone does not identify an observer or a stable record.

The joint sum of all layers detects the transported unit at each cut with certainty at arrival. It reveals no layer, so it can be copied without changing the return if the interaction is otherwise transparent. Recording **which** layer contains that same unit can erase nearly the entire return. With two layers, one fully distinguishing probe supplies a balanced answer and reduces return by one half. The launch and middle questions in this example differ. [R353](../Inside-R353/Inside.md) used the same binary question throughout.

## 4. What is and is not supplied

For the specified launch, no outside source of randomness or renewal is needed for the unobserved cycle. Restoring the launch coherently also removes the information written into the geometry. A permanent outside copy costs coherence or an operation that reverses the copy. Repeating the experiment with a fresh retained record each time still costs storage.

The pointer model assumes coherent controlled access to the specified turn while the position is at the end. No speed for reading a macroscopic loop is assumed. One implementation would have to freeze the propagation or store a snapshot, transport a reference, and account for the time and disturbance. An attachment that couples throughout the flight need not have the stated return law.

[The numerical test](relay.py) builds the full reachable adjacency with up to 3,125 configurations, evolves on that graph and checks each microscopic amplitude, the cut probabilities and all three nontrivial probe laws. These calculations concern a finite model. They do not identify fundamental space, derive a common matter coupling or replace a test on a real apparatus.

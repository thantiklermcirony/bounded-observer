# Which differences can a world record about itself?

**Daniel John Murray · Bounded Observer · R355 · 29 December 2026 · Research draft**

[Study guide](README.md) · [Main theorem](Bridge.lean) · [Clock fit](Pace.md) · [Verification](Checks.md)

## 1. Two waves with the same story

Imagine knowing where a wave could be, with exact probabilities, at every instant. You can even interrupt it, record what happened and choose the next reading from the previous answer. Does this tell you how much energy the wave carries?

**In the finite system here it can miss almost the entire available energy range.** We construct two preparations that give the same probabilities for every permitted history. Their energy difference can approach the full spectral width.

One extra phase control is enough to expose the difference. We show how to store the answer as a measurable change of distance. We then ask a different question. If every part of the system tried to use its own clock, what would stop those clocks from running independently?

The two calculations meet at a physical requirement. An observer can only make distinctions through the interactions available inside its world.

## 2. The invisible part of the motion

Take the finite wave from R354. Its hopping matrix $K$ is real. Every hop changes position $j$ by one. Multiplying a state by the sign $S=(-1)^j$ therefore reverses every hopping entry. Pair a state with its complex conjugate times that sign.

$$
SKS=-K,\qquad e^{-itK}S\bar\psi=S\overline{e^{-itK}\psi}.
$$

The two states have opposite mean hopping energies. Yet all coordinate probabilities match. A shared energy offset can make both full energies positive. Real diagonal measurement operators preserve the pairing at every branch, even if the next question depends on earlier answers.

On the uniform layers of a route of even length $L$, choose packets confined to the departure half. The transfer reflects them into the receiving half. The largest hidden difference for this class is a fraction $1-2/L$ of the entire spectral width. The calculation uses the largest eigenvalue odd under reflection. For 64 steps this is $31/32$.

A different input, starting at a single site, can hide the failure of a proposed proportionality between energy and position.

## 3. The same angles can hide two distances

A second example reverses the question. Can identical histories of local angle readings give different macroscopic distances?

Join tubes of triangles in a chain. A travelling source changes three marker positions in each cell. A fourth operation can exchange the onward connection with a nearby pocket. It preserves every vertex degree. One carried bit decides whether this happens.

At every tick the two histories agree on the labelled positions and on the angle deficits at every vertex. The connections themselves differ. At halfway along an even chain of $m$ cells the pole distance in links is $8+4m$ or $8+6m$.

Give every face the same equilateral ruler and allow shortcuts through interiors. Measure the fraction of the entire area inside a ball about one pole with radius half the pole separation. In the long-chain limit it is $2/3$ or $1/2$. The bounds already separate at 32 cells.

There is no embedding assumption. The changing part is a narrow chain whose width disappears under rescaling. The example leaves open a response in an extended space.

## 4. Let a clock choose the connection

Give the source internal energy with a known offset and half-width. Scale it to $x$ between $-1$ and $1$. A two-path clock gives one branch of the signal a relative delay $t$ in scaled units. Its binary contrast can have the form $c+a\cos(tx+\phi)$. Allow a mixture of such tests chosen independently of the input. Keep every result.

Require the contrast to equal $x$ on $2N+1$ equally spaced calibration points, including both ends. Saturation at the ends forces every contributing branch to give $\cos(t(1-x))$, with $t$ an odd multiple of $\pi/2$.

**The least costly plan is fixed.** For odd $n$ from 1 through $2N-1$ choose

$$
t_n=n\pi/2,\qquad w_n=\frac{1}{2N^2\sin^2(n\pi/(4N))}.
$$

These positive weights sum to one. The finite cosine expansion fixes the mass of every frequency class. Taking its shortest representative simultaneously minimizes the number of branches, the mean delay and the longest delay. This is proved in Lean within the specified clock class.

## 5. What the clock does to the wave

Make the pointer amplitudes the real cosine and sine of half the relative phase. Retain the answer, forget the delay label. On energies $x_i=1-2i/N$ the clock now has an exact second description.

Choose a threshold uniformly among the $N$ gaps between successive energies. Ask only which side of it the energy lies on, preserving coherence within either answer. Forget the threshold.

**The complete conditional states agree.** In the energy basis the two outcomes multiply entry $ij$ by

$$
1-\max(i,j)/N,\qquad \min(i,j)/N .
$$

For the clock this follows from the sum and difference of two phases. For the threshold it follows by counting. The result survives any attached reference system. The Lean proof joins the optimal plan and the two conditional maps.

Another instrument can give the same probabilities with less disturbance. Prepare an equal coherent sum of levels $-1/2$ and $1/2$. Ignore the answer, undo common phases and test the starting state. The threshold clock predicts $0.75$. A positive square-root measurement predicts about $0.933$.

## 6. The price of disagreeing clocks

Instead of supplying a network, start with a generator $H$ and a list of controllable parts. Each part requests a change of rate $q_i$. Seek one perturbation that comes closest to all the requested changes of the local observables. Give every site equal weight and average the squared errors with the normalized trace.

Separate $H$ into orthogonal terms $H_S$ acting nontrivially on exactly the sites of $S$. Each term is pulled towards a different rate by every participating site. The best single rate is their mean. Thus site $i$ receives energy operator $E_i$ and each pair acquires weight $w_{ij}$ given by

```math
E_i=\sum_{S\ni i}\frac{H_S}{|S|},\qquad
w_{ij}=\sum_{S\supseteq\{i,j\}}\frac{\|H_S\|_2^2}{|S|}.
```

The minimum error is the sum of $w_{ij}(q_i-q_j)^2$ over pairs. It vanishes only for equal rates within each connected component. The same energy share follows by opening access to the sites in random order and averaging what each new site reveals [1].

## 7. The field also belongs to the world

The comparison returns a weighted graph. It does not oblige nature to spend energy in proportion to its minimum error. Make that additional assumption and a static relative rate responds to the centered energy by an inverse graph Laplacian. A common inertia would give frequencies proportional to square roots of its eigenvalues.

There are finite realizations. On a star, two spins per site in a correlated preparation give both responses exactly to first order in coupling. A one-spin example gives the same normalized static gains and different frequencies. At a nonzero coupling, long-time bounds need spectral separation or restrictions on the material states.

Now include the interactions of the field itself in the graph comparison. Require the inferred edge weights to agree with those used to build the field. In one family the positive solution is unique. In the other there can be two solutions or none.

A star has diameter two. The test addresses internal consistency at finite size. No macroscopic spacetime follows from it.

## 8. What makes the two accounts different?

Take the paired packets on 64 steps as the carried internal system. Add the delay clock and let its answer control the surface exchange. The same two states that defeat all passive position tests now predict short routes with probabilities $63/64$ and $1/64$. The corresponding mean pole distances on 32 cells are 137 and 199 links. A single run yields either 136 or 200.

The clock is a designed detector. The field is a separate calculation of a response without selecting a detector outcome. The missing demonstration is that one mechanism can supply both, for the entire system including its own energy and the observers using it. These examples show why the answer cannot be inferred from consistent local records alone.

The study contains conditional proofs, simulations and tests that could fail. No new measurement of nature is claimed.

[1] L. S. Shapley, [A value for n-person games](https://doi.org/10.1017/CBO9780511528446.003). Operator allocation uses his random-order rule.

[2] Related methods include [single-qubit interferometry](https://arxiv.org/abs/1301.7021) and [short-time interaction comparisons](https://arxiv.org/abs/2212.14340).

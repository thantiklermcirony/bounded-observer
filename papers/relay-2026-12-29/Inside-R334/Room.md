# Which record supplied the answer?

[Guide](README.md) · [Fifteen-command test](Witness.md) · [Circuit simulation](room.py) · [Numerical audit](room.txt)

A reversible room can answer a question chosen after it has stored a record. A second room with exactly the same wires and the same record can secretly consult the source again. **Both give the same eight outcome distributions.** To distinguish them, change the source without changing the stored record, then do the converse in a separate trial.

These are models with specified gates. The experiment described below is simulated. No physical device has been tested.

## The task

A source $S$ contains two independent fair bits. Encode zero as $-3$ and one as $+3$, giving $x,y$. Start with three equal radii. A command naming a site multiplies the other two radii by eight. In the first nine ticks issue the following numbers of commands, grouped in alphabetical order.

$$
n_C=(9-x-y)/3,\qquad n_A=n_C+x,\qquad n_B=n_C+y.
$$

The triples for $00,01,10,11$ are $(2,2,5),(0,6,3),(6,0,3),(4,4,1)$. Only after these nine ticks is the reader allowed to use the independent fair query $Q$. If it is zero, ask about the first bit by appending three A commands and three C commands. If one, ask about the second by appending three B commands and three C commands. Read one letter after tick fifteen. Guess one exactly when that letter is the queried label.

For final command counts $n_i$ put $a_i=8^{n_i}$. The programmed angular law is

$$
p_i=\frac{2}{\pi}\arctan\frac{a_i}{\sqrt{a_Aa_B+a_Aa_C+a_Ba_C}} .
$$

The requested letter identifies a bit correctly with mean probability **0.975699207896** and minimum success across settings **0.960243603650**. These numbers follow from the specified angle formula and the eight equally weighted settings.

## One fixed tick

| Wire | Dimension | Launch |
| --- | --- | --- |
| Clock | 16 | 0 |
| Source $S$ | 4 | One of four orthogonal words |
| Query $Q$ | 2 | Independent bit held isolated, or zero until the intervention |
| Two counters $D_A,D_B$ | $31^2$ | $(0,0)$ |
| Pointer $P$ and second record $R$ | $3^2$ | $(0,0)$ |

The total Hilbert dimension is **1,107,072**. The counter hardware alone has dimension **961**. On this source ensemble the supported counter subspace after tick nine has dimension **four**. The source is still present in the full room. No erasure, fresh ancilla per tick or hidden free clock is assumed.

Use a single operator

$$
U=\sum_{t=0}^{15}|t+1\bmod 16\rangle\langle t|\otimes V_t .
$$

The clock controls the following operations, which are part of the same fixed $U$ for all eight preparations.

1. At $t=0,\ldots,8$, determine the command from $t,S$ by the encoding schedule. At $t=9,10,11$ use $Q$ for the command. At $t=12,13,14$ use C. In each case add $(1,0),(0,1)$ or $(-1,-1)$ for A, B or C respectively to the counters modulo 31. At $t=15$ the data operation is the identity.
2. At $t=14$ only, **after** the addition, decode the counters in $[-15,15]$. They give $D_A=n_A-n_C$ and $D_B=n_B-n_C$ with no aliasing through the deadline. Evaluate the programmed law using proportional weights $(8^{D_A},8^{D_B},1)$. Put $v=(\sqrt{p_A},\sqrt{p_B},\sqrt{p_C})^\top$, $w=e_0+v$ and apply the signed Householder reflection
   $H=ww^\top/(1+v_0)-I$ to $P$, controlled by the counters.
3. In the same final data operation add the pointer label to $R$ modulo three. Read $R$ once when the clock reaches fifteen.

Since $w^\top w=2(1+v_0)$, $H^2=I$ and $He_0=v$. The two records end in $\sum_i\sqrt{p_i}|i,i\rangle$. They agree in the letter basis. This copies an orthogonal label and generally produces entanglement. It gives one random outcome shared by the records. To reverse the unitary evolution before any measurement, decrement the clock, undo the label addition and reflection where present, then subtract the commanded increment. The clock wraps without clearing data. This device is specified for one fifteen-tick trial.

The angular response is a fixed controlled gate on up to 961 counter labels. It could be implemented by a preloaded table of reflections. The schedule, clock, angular gate, Born readout and letter interpretation are supplied. The dimension above counts the ideal wires, excluding a gate synthesis implementation or apparatus for preparation and intervention. The existence of this circuit gives no derivation of the angle law from unitarity.

## Where the information may travel

Call the boundary after nine ticks the cut. At this instant the counter pair is $(x,y)$ modulo 31, the pointer and second record are blank, and the clock is fixed. The writing operation acts as the identity on $Q$. For the next six ticks the genuine circuit acts as the identity on $S$ tensored with an operation on the remaining wires, restricted to this clock trajectory. No operation after the cut can consult the source before the read. The reader may use only the counters, independent query and fixed ancillary states. No previous entanglement between writer and reader, extra signal, setting-dependent timing or discarded trials are allowed. The one-way restriction applies to these controls and this time interval. It does not claim that a general reversible interaction enforces one-way communication.

There are two different query experiments. In autonomous replay prepare the independent bit at launch and leave it untouched until clock nine. For a **late intervention**, start the wire at zero, evolve nine ticks, then choose independently whether to apply the bit flip to that isolated wire. Continue with the same six ticks. This is one external intervention on the state. No command program or readout is replaced. Flipping a pre-existing query at the cut also switches the question. The simulator checks both query values from the same encoded state. An intervention on the source after three ticks is checked separately. It changes only the remaining writing commands, preserving the first three.

## A sharp bound on accessible memory

The general use of preparation and measurement statistics to bound dimension is described by [Gallego and colleagues](https://arxiv.org/abs/1010.5064). Here is a direct calculation for these two binary questions. It only assumes the stated one-way boundary and the eight uniform settings. Independent shared randomness can be conditioned on. Additional entangled side information is excluded.

Let the two binary guesses be described by Hermitian contractions $X,Y$, with the difference of the two answer effects as observable. For a given code, optimizing each observable is a linear optimization over contractions. Diagonalize its Hermitian coefficient and choose its eigenvalue signs, so one may assume $X^2=Y^2=I$. With bit signs $u,v=\pm1$ and the best possible encoding state for each pair, mean success is bounded by

$$
\frac12+\frac1{16}\sum_{u,v=\pm1}\lambda_{\max}(uX+vY).
$$

In dimension at most three, embed in dimension three. If the observables commute there are at most three distinct joint sign pairs. A missing pair contributes at most zero, so the sum is at most six. This gives the three-symbol classical ceiling $7/8$, attained by using three different answer pairs. Two symbols give at most $3/4$ by the same count. Otherwise each observable has a two-dimensional eigenspace and these intersect in a common eigenline. Relabel signs so both eigenvalues there are $+1$. On the complementary plane the restrictions are traceless involutions. Their sum has eigenvalues $\pm a$ and their difference $\pm b$ for $a,b\ge0$. Squaring and adding gives $a^2+b^2=4$. The common line contributes eigenvalues $2,0,0,-2$ for the four source sign pairs, so the sum of the four largest eigenvalues is

$$
2+a+2b\le2+2\sqrt5.
$$

Equality is attained on the plane with $X=\sigma_z$, $Y=(-3\sigma_z+4\sigma_x)/5$ and the common $+1$ line, using a largest-eigenvalue state for each word. Thus the sharp dimension-three ceiling is $(5+\sqrt5)/8=0.904508497187$. The angular mean exceeds it by **0.071190710709**. This is a gap in mean success. A physical test would need a lower confidence bound above the ceiling and an independently justified boundary.

Four accessible dimensions are sufficient because the four supported labels can be stored as orthogonal states. A classical four-symbol memory can also reproduce the eight angular distributions with a stochastic readout. In the **truth control**, keep the same circuit wires and replace the final reflection by a controlled cyclic pointer shift. The queried counter is unchanged by its six suffix commands. Shift to the queried letter if that signed counter is positive, otherwise to C. This reversible classical calculation answers every question correctly. The angular readout has no advantage for this bit task.

## A deliberately broken boundary

For a matched control keep the same clock, source, counters, query, copy and writing operation. Change only the control of the terminal reflection. Use $S,Q$ to supply the final differences $(x-3Q,y-3(1-Q))$ directly, ignoring the counters. This illegal bypass reproduces the whole ordinary output table. Even the record present at the cut is identical.

In separate trials score against the **original** bits and use the indicated fixed permutation at the cut. Neither permutation needs knowledge of the later query.

| Intervention at clock nine | Genuine reader | Reader with bypass |
| --- | ---: | ---: |
| None | 0.975699 | 0.975699 |
| Complement both source bits, leave counters unchanged | 0.975699 | 0.024301 |
| Negate both counters modulo 31, leave source unchanged | 0.024301 | 0.975699 |

The rows distinguish these specified circuits. A finite set of interventions cannot rule out every engineered side channel. In particular, a good ordinary score alone cannot certify that the stored record was causally used.

## Replay

Run `python room.py` using the standard library. The [saved output](room.txt) shows the three probabilities per setting and the audit residuals. The simulator keeps the five definite basis labels and the nine joint amplitudes of the pointer and copy. This compression is exact for the tested inputs up to floating-point roundoff. It checks the angular readout against a separate calculation using the actual radii, reverses all eight trajectories, tests each supported source and memory substitution, checks all 961 reflections and exercises forward and inverse ticks on a complex record state. It does not simulate every possible coherent launch. The gate algebra supplies the general unitarity argument.

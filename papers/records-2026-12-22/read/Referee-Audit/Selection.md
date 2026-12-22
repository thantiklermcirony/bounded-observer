[All studies](../../ORDER.md) · [Original source](../../collection/Referee-Audit/Selection.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When a surviving record is only a selected record

**21 December 2026 · [D] Instrument argument with [P] scalar checks**

[Audit](README.md) · [Persistence calculation](Persistence.md) · [Lean identities](../../collection/Referee-Audit/Selection.lean) · [Exact calculations](../../collection/Referee-Audit/selection.py) · [Output](../../collection/Referee-Audit/selection-results.txt)

Could the two-mode persistence result be the unconditional dynamics of one finite quantum record? There is a precise obstruction, and it matters for any explanation of the first observer. Keeping a record alive and keeping only trials where the record survived can look identical in a normalized table.

## The encoding we test

Use the three-level density matrix $`\rho(Z)=(1-\mathrm{tr}\,Z)\oplus Z`$ with $Z$ a real positive semidefinite two-by-two matrix of trace at most one. The first level is blank. The other two levels carry the moment matrix of the pattern. Activity is the probability of detecting either active level. The full matrix algebra with its ordinary trace satisfies the exchange law. This encoding, the state rule and the class of quantum instruments are extra modelling choices.

For sign $s$ and correlation fraction $q$, define the linear positive map

```math
 B(Z)=\sum_{z=\pm1}\frac{1+zq}{2}K_z Z K_z^T,\qquad
 K_z=\begin{pmatrix}1+z&sz\\dsz&dz\end{pmatrix}.
```

The factors are the first shear, a possible sign flip, the second shear and the second-mode loss. The unnormalized matrix is a Kraus sum. Write $`W=\mathrm{tr}\,B(Z)`$. The desired step, in lab coordinates, is

$$
 Z'=r^2 B(Z)/(1+W), \qquad r=3/5,\quad d=9/20.
$$

The original model uses real amplitudes and saturation. It never required this interpretation as a density matrix.

## 1. A lower bound that can be tested on just three inputs

Consider $`Z=t\,\mathrm{diag}(1,0)`$ and $q=1/2$. Here $W=\lambda t$ with $\lambda=1281/400$. The requested activity is $f(t)=r^2\lambda t/(1+\lambda t)$. For a fixed single-copy trace-preserving quantum process, including any ancillary devices prepared independently of $t$, the probability of the final activity measurement must be affine in $t$.

At $t=0,1/2,1$, the affine midpoint equals the average of the endpoints. The requested midpoint differs from that average. If all three absolute errors were at most $\delta$, the discrepancy could be at most $2\delta$. Therefore at least one error must be at least

$$
 \frac12\left(f(1/2)-\frac{f(0)+f(1)}2\right)
 =\frac{14768649}{349816100}=0.0422183\ldots .
$$

That is **4.22 percentage points**. The exact fraction comes from rational arithmetic. Lean verifies the weaker strict four-point obstruction. The same argument applies to a linear classical probability update on the same encoding.

No fixed finite number $N$ of independent copies gives exact agreement on the entire interval either. The probability of any outcome on $\rho(t)^{\otimes N}$ is a polynomial of degree at most $N$. If such a polynomial equalled $f$ throughout an interval, multiplying by $1+\lambda t$ would give a polynomial identity. Evaluating it at $-1/\lambda$ is impossible. This argument allows any fixed collective measurement independent of $t$. It excludes neither approximation nor a supply of additional information about the preparation.

## 2. The exact table is possible on successful trials

Define this trace-decreasing success operation on any input matrix $\rho$ with active block $Z$,

```math
 \mathcal S(\rho)=\frac17\big[(\mathrm{tr}\,\rho+(1-r^2)W)\ \oplus\ r^2 B(Z)\big].
```

The scalar block is a positive functional followed by preparation of a blank, and the matrix block is a Kraus map. Both are completely positive. Each $K_z$ has squared Frobenius norm at most $5+2d^2=5.405<6$. Consequently the success probability on normalized states is $(1+W)/7\le1$. A complementary failure flag completes the instrument. Normalizing successes gives exactly the desired state.

For $q=1/2$ from $Z=0.2I$, after 30 repeated signs the conditional activity is **0.101246811**. The probability of obtaining all 30 successes with this implementation is about **$2.02\times10^{-21}$**. With alternating signs it is about **$3.53\times10^{-25}$**. All three numbers were computed by exact rational iteration. Those probabilities are specific to this instrument.

## 3. A bound independent of the chosen success instrument

Suppose a fixed instrument works on **all** admissible inputs with positive success probability, and after success gives the required conditional activity. Let $p(Z)$ be its affine success probability, $p_0$ the value at the blank and $p_1$ the value at an arbitrary endpoint $Z$. The unnormalized probability of success and activity is also affine and vanishes at the blank. At the midpoint the condition therefore gives, for $W>0$,

$$
 (p_0+p_1)(1+W)=p_1(2+W),\qquad p_1=(1+W)p_0.
$$

Continuity extends the relation to zero. Let $x$ maximize $W$ on trace-one active inputs. Testing the first axis gives $x\ge 2+2q+d^2\ge2$. Thus $p_0\le1/(1+x)$. After the first successful step, activity never exceeds $9/25$. At each subsequent step the probability of success is bounded by

$$
 \frac{1+(9/25)x}{1+x}\le \frac{43}{75}.
$$

Hence the probability of 30 consecutive successes is at most $(43/75)^{29}<10^{-7}$. This universal bound applies to a sequence of locally valid all-input instruments, acting on the encoded record alone with fresh independent auxiliaries at each step. A persistent hidden side channel, a restricted set of known preparations or a different encoding changes the problem. Lean checks the scalar implication and the bound. The complete-positivity and probability arguments are on paper.

## 4. Paying for a retry

If independent fresh preparations of the input are available, the displayed instrument succeeds with probability at least $1/7$ per attempt. Repeating until success produces the exact output almost surely using at most seven input preparations on average for one step. There is no fixed worst-case bound. Capping retries at $N$ leaves failure probability at most $(6/7)^N$. Recursively generating fresh inputs for $m$ steps this way costs at most $7^m$ initial preparations in expectation. These must actually be prepared. They cannot be obtained by freely copying an arbitrary unknown state.

The lesson for the programme is practical. For any proposed physical reader, measure unconditional persistence, the accepted fraction and any fresh preparations separately. If the response requires an amplitude reservoir or a nonlinear medium, include that physics. The model demonstrates a need for an additional resource under the stated encoding. It does not disprove a driven physical amplitude model or quantum mechanics, and it does not derive life.

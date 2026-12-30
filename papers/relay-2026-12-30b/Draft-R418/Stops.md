# A stopping rule with no prior count of visible levels

**Daniel John Murray · Bounded Observer · R418 · 30 December 2026 · Written derivation**

[Guide](README.md) · [The signed bias](Static.md) · [End-to-end calculation](randomstop.py) · [Output](randomstop.txt)

Someone looking from inside the system does not start out knowing how many things there are to find. Could the data themselves tell that observer when looking for **more visible frequencies** has become unnecessary?

For a specified finite return experiment with exact averages the answer is yes. With noisy data the same method gives a limit on the strength of a missed signal in a chosen band. It does not count arbitrarily weak or completely invisible levels.

## 1. The only reading is a bit

Choose between two fixed dynamics $H$ and $H+gP$ as in [Static](Static.md), where $P$ is the projection onto the prepared state and $g$ is a known nonzero signed energy. Start afresh. An independent trigger ends the trial at an exponential waiting time of chosen rate $\sqrt{x}>0$. Read whether the system returned. The actual waiting time need never be recorded. Preparing a clock with a given statistical law is still a timing resource.

For one setting let $\nu$ be the distribution of $d=(E_i-E_j)^2$ when the two energies are independently drawn from its visible spectral measure. The ordinary return curve is $`\int \cos(t\sqrt d)\,d\nu(d)`$. The **failure** probability averaged over the trigger is

```math
 f(x)=\int \frac{d}{x+d}\,d\nu(d) .
```

This follows by integrating the cosine. The mass at zero is invisible to $f$ alone but is fixed by normalization once the other masses are known.

**Exact rule.** If there are $q$ distinct positive squared gaps, the following procedure stops after $2q+1$ distinct rate settings. It supplies its own check that *no additional positive gap of nonzero weight* is compatible with the exact data. A setting means a mean probability, not one trial.

## 2. How to tell when to stop

At stage $k=0,1,\ldots$ keep the previous settings and top up to $2k+1$ distinct positive $x_i$. Define $D(d)=\prod_i(d+x_i)$ and form

```math
 y_j=\sum_i\frac{(-x_i)^j f(x_i)}{\prod_{\ell\ne i}(x_\ell-x_i)}
     =\int\frac{d^{j+1}}{D(d)}\,d\nu(d),\qquad 0\le j\le2k .
```

The equality is partial fractions of $d^j/D(d)$ followed by integration. Test the square matrix $Y_{ab}=y_{a+b}$ for $0\le a,b\le k$. For a polynomial $p$ of degree at most $k$ and coefficient vector $v$,

```math
 v^\top Y v=\int \frac{d\,p(d)^2}{D(d)}\,d\nu(d)\ \ge0. \tag{1}
```

An indefinite matrix is a failure of the exact model or the supplied data. With valid data, continue if positive definite and stop if singular. Indeed, every nonzero polynomial of degree at most $k$ misses at least one support point when $`k<q`$. At $k=q$ the monic polynomial with the positive gaps as roots gives zero. At $q=0$ this polynomial is 1.

**Why a larger rival cannot hide.** The same measured probabilities give the same matrix. Every compatible nonnegative distribution has to put its entire positive support among the roots of the null polynomial. The tilted weights there are fixed by the first $q$ moments using the Vandermonde system. Undo the known factor $d/D(d)$ and recover the remaining zero mass. Even a rival with continuous positive support cannot reproduce that exact zero. This elementary argument uses the positivity principle behind the [truncated moment problem](https://cs.newpaltz.edu/~fialkowl/files/kmoment.pdf). It does not assume a bound on the width, an equally spaced grid or an absence of coincident gap values.

## 3. From two such records back to the measured system

Run the rule separately at bias zero and at the chosen $g$. Write $q_0,q_g$ for their stopping indices. The visible size $m$ is at most $q_0+1$ because gaps from the lowest visible level to each higher one are all distinct. The perturbation preserves the cyclic space. Each recovered gap distribution gives every even difference moment, so the [two-curve argument](Static.md) recovers the full visible distribution up to translation. In total this uses $2(q_0+q_g+1)$ mean probabilities. The bound is for this procedure. A smaller experiment may settle a restricted choice of candidates.

The [exact test](randomstop.py) implements both sides. The synthetic device computes matrix moments in the weighted basis and derives a rational response function. Only queried mean probabilities reach the decoder. It never sees a level count. It recovers the null polynomial by exact elimination, extends the tilted moments using that polynomial, then multiplies the measure by $D$ to reconstruct the required difference moments. The two six-level examples each need 62 settings for this unrestricted identification procedure. A single bias already separates the four specified candidates under [stronger prior information](Settings.md).

## 4. What a real error bar permits

Use any fixed candidate polynomial $p$ of degree at most $k$, including one fitted to the observations. Its nonnegative residual in (1) is exactly $\sum_i a_i f(x_i)$ with
$$
 a_i=\frac{p(-x_i)^2}{\prod_{\ell\ne i}(x_\ell-x_i)} .
$$
If the measured means $\hat f_i$ have simultaneous absolute error bounds $\epsilon_i$, then on any region $B$ where $`d\,p(d)^2/D(d)\ge c>0`$,
$$
 \nu(B)\le\frac{\sum_i a_i\hat f_i+\sum_i |a_i|\epsilon_i}{c}.
$$
A negative upper bound invalidates the stated data model or error budget. A bound above one adds nothing. A polynomial chosen from the same measurements is allowed because the simultaneous intervals control every linear combination. Unadjusted individual confidence statements do not guarantee that joint event.

For example take $x=1,2,3$ and the proposed single squared gap 1. Then $p(d)=d-1$ gives $a=(2,-9,8)$. On $d\ge4$ the integrand is at least $6/35$, its value at four, since the three nonnegative factors $d/(d+1),(d-1)/(d+2),(d-1)/(d+3)$ increase. A reported residual zero and joint errors at most $10^{-4}$ bound the mass there by $19(10^{-4})35/6<0.0111$. The conclusion is about the weight of separated **gaps**. It is silent about invisible levels and close splits. A tiny added visible weight changes every normalized return probability continuously. No positive measurement tolerance alone proves exact finite support.

[Lean](Stops.lean) checks the linear combination, the positive zero test and the implication for separated mass for finite sums. [Compiler](Stops-log.txt). Partial fractions, the kernel argument and the link to spectral measurements are written derivations.

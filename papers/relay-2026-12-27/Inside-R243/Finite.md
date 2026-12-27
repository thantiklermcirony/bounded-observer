# Can a finite observer actually run the test?

**Daniel John Murray · The Bounded Observer · R243 · Finite settings, no assumed generator bandwidth**

[Guide](README.md) · [Excursion theorem](Journeys.md) · [Certificate](finite.py) · [Results](finite.txt) · [Example](example.csv) · [Control](control.csv)

The exact theorem first used a continuously variable drive. That is a demanding assumption for a bounded observer. Here the experiment uses two fixed unitaries $U,V$, repetitions, reversals and the same preparation $\rho$. No logarithm of $U$, time continuum or known internal spectral gaps are needed. Access to the loop is still required. This is a dimension witness for the chosen record, not a measurement of the size of the universe.

## 1 · The shortest exact experiment in this analysis

Assume $r=|{\rm Tr}(\rho V)|\ge0.90$. Let $\theta=2\pi/7$, $`C_k=U^{-k}VU^kV^*`$. If

$$
 {\rm Tr}(\rho C_k)=e^{ik\theta},\qquad k=1,\ldots,6,
$$

then **at least seven dimensions** are needed. Seven suffice. This test does not require limiting the spectrum of $U$ to seventh roots of unity.

Suppose $d\le6$. For every vector $x$ in the support of $\rho$, unit visibility gives

```math
 U^k V^* x=e^{ik\theta}V^* U^k x .
```

This also holds at $k=0$. Comparing $k$ and $k+1$ proves $`U V^* y=e^{i\theta} V^* U y`$ on the span of $x,Ux,\ldots,U^{d-1}x$. By the characteristic polynomial this span is invariant under $U$. It contains each spectral component of $x$. Thus $`V^*`$ sends every occupied component of eigenvalue $\lambda$ to one with eigenvalue $e^{i\theta}\lambda$.

Each full orbit under multiplication by $e^{i\theta}$ has seven points. The spectrum contains at most six. It can contain only runs with a missing endpoint. The last site of every run is unoccupied. Consequently $\rho$ lives on at most five available dimensions. Within each run $`V^*`$ shifts every occupied component by one, so

$$
 |{\rm Tr}(\rho V)|\le \sum_i\sqrt{p_i p_{i+1}}\le\cos(\pi/6)=\sqrt{3}/2,
$$

where $p_i$ are the spectral populations, ordered on each run. The first inequality follows by Cauchy–Schwarz in a purification and the second by the top eigenvalue of the path matrix in [Cost §3](Cost.md). This contradicts 0.90. The seven-site clock and cyclic shift of [Observer](Observer.md) give the phase on every site at these integer powers. Its preparation can have radius 0.90, for example the state of [Cost §4](Cost.md). Even exact agreement at all integer powers cannot identify the continuous law between steps.

The same proof works for an assumed dimension ceiling $D$ with $D$ powers and target angle $2\pi/N$ for $N>D$. Demanding all shifts $-a,\ldots,b$ removes both ends of each run if that many levels fit. Shorter runs have no eligible sites. At most $D-a-b$ occupied sites remain in any run. This gives the visibility bound of [Journeys](Journeys.md) when the target order exceeds the candidate dimension. Alternatively each difference sequence of vectors in the displayed equality has at most $2d$ frequencies and obeys the recurrence of their combined characteristic polynomial. The Lean lemma **recurrence_window** checks this latter propagation from a longer exact initial segment given the recurrence. It does not bound conditioning when phases almost coincide.

## 2 · A finite experiment with bounded error

The next version uses more powers to tolerate known errors. Define nonnegative weights $\omega_k$ summing to one as in §4. If the **lower** bounds satisfy

```math
 r\ge0.90,\qquad \sum_{k=0}^{240}\omega_k\,\mathrm{Re}\big[e^{-ik\theta}{\rm Tr}(\rho C_k)\big]\ge0.99999 ,
```

the same dimension conclusion follows. The zero power is a normalization control. The readings are expectations, so any use with counts requires a simultaneous statistical or deterministic error treatment. Calibration of the target phase and implementation of the powers must be included. Neither a trusted spectrum nor a frequency cutoff has been assumed.

### A frequency representation used only in the proof

Take $X=\sqrt\rho$ and Hilbert–Schmidt norm. For $Y=X$ or $`Y=V^*X`$ define

```math
 F_Y(s)=\sum_{k=0}^{240}\sqrt{\omega_k}\,e^{iks}U^k Y .
```

We will choose nonnegative filter coefficients. If a signed set were used, the same consistent signs could be inserted in both functions. Integrals in $s$ use $ds/(2\pi)$ on the circle. Orthogonality gives $`\int\|F_Y\|^2=1`$ and

```math
 \int\|F_{V^*X}(s)-V^*F_X(s+\theta)\|^2\,ds/(2\pi)
 =2\left(1-\sum_k\omega_k\mathrm{Re}[e^{-ik\theta}{\rm Tr}(\rho C_k)]\right)=:e .
```

In particular $e\le0.00002$. The complex visibility score is

```math
 R=\sum_k\omega_k e^{-ik\theta}{\rm Tr}(\rho U^{-k}VU^k)
   =\int\langle F_X(s+\theta),V F_X(s)\rangle\,ds/(2\pi).
```

Moreover $r\le|R|+\sqrt e$. For each $k$, $U^{-k}VU^k=C_k V$. The state Cauchy–Schwarz inequality bounds the error from replacing $C_k$ by $e^{ik\theta}{\bf1}$ by $\sqrt{2(1-\mathrm{Re}(e^{-ik\theta}\mathrm{Tr}(\rho C_k)))}$. Average and use Cauchy–Schwarz again.

### Seven bins, at least one empty

Write the eigenvalues of $U$ as $e^{-i\lambda}$. For a putative $d\le6$, divide the angle circle into seven equal bins of width $\theta$. Choose a common offset so every eigenangle is at distance at least $\pi/42$ from every bin boundary. Indeed the at most six residues modulo $\theta$ leave a gap of length at least $\theta/6$. Use its midpoint. The offset is a mathematical choice for each rival. The data collector need not find it.

For either $Y$ the mass of $`\|F_Y\|^2`$ outside the bins containing eigenangles is at most $L<0.000037$ by §4. In the eigenbasis the norm square is a convex sum of translates of the same filter intensity. Denote by $p_i$ the bin masses for $X$ in cyclic order. Call bin $i$ good if it and bin $i-1$ both contain eigenangles. The total mass of the other bins is bounded by

$$
 B\le L+(\sqrt L+\sqrt e)^2.
$$

In fact $L$ bounds the mass in empty bins. To bound the mass in their successors, restrict the first integral identity to the empty bins and apply the triangle inequality in the square-integrable norm. The shift $s+\theta$ takes them to precisely those successors.

There are at most five good bins and they form one or more paths since at least one bin is empty. Applying Cauchy–Schwarz bin by bin to the integral for $R$,

$$
 |R|\le\sum_i\sqrt{p_i p_{i+1}}\le \sqrt3/2+2\sqrt B+B .
$$

The good-good term uses the five-site path bound. The two cross terms are at most $\sqrt B$ each and the bad-bad term is at most $B$. Using $\sqrt L\le0.0061$, $\sqrt e\le0.0045$, $B\le0.00015$ and $\sqrt B\le0.0123$ yields $r\le0.89625$. [Lean](Record.lean) checks this final contradiction from the integral and path inequalities as **seven_directions**.

## 3 · What must actually be trusted

The detector must implement powers of one drive and the same step and reversal, on one common state space, with the same preparation before each trial. Powers replaced by unrelated operations are outside the test. Extra apparatus participating coherently is part of the counted system. The claim applies to the chosen return algebra. Ordinary phase data alone do not give the complex four-operation expectations. The result is one-sided. Failure to pass the thresholds does not establish a small dimension.

## 4 · Reproduce the filter and test a table

The weights use a [Dolph–Chebyshev window](https://doi.org/10.1109/JRPROC.1946.225956). The normalization, leakage bound and return test are given here. Put $c=9994/10000$. On the unit circle choose the polynomial with value

$$
 P(e^{is})=e^{120is}T_{240}(\cos(s/2)/c).
$$

This is a polynomial of degree 240 in $e^{is}$ by the Chebyshev recurrence. Write its real coefficients as $a_k$. Use $\omega_k=a_k^2/\sum_j a_j^2$. For $|s|\ge\pi/42$ in the principal interval, $`|\cos(s/2)|\le \cos(\pi/84)<c`$. The last inequality follows from $\pi>3$ and the upper Taylor bound $1-x^2/2+x^4/24$ at $x=3/84$. Thus $|P|\le1$ there. The normalized squared filter is at most $L=1/\sum a_j^2$ outside that neighborhood, so its integrated mass there is also at most $L$.

For $a=9994$, $b=10000$ the integer polynomials $q_n=2a^n z^{n/2}T_n((z^{1/2}+z^{-1/2})/(2c))$ obey $q_0=2$, $q_1=b(1+z)$ and $q_{n+1}=b(1+z)q_n-a^2 z q_{n-1}$. The [script](finite.py) computes all coefficients by this recurrence and verifies nonnegativity and the leakage bound by integer comparisons. The separate quadrature is diagnostic.

~~~console
python -B finite.py
python -B finite.py example.csv
python -B finite.py control.csv
~~~

Use the [example format](example.csv) with exactly three columns. The first enumerates powers 0 to 240. The second gives lower bounds for the **real phase-aligned** return at each power. The last contains the lower bound for $r$ on the first row only. Supply decimals or rational fractions. [The control](control.csv) loosens the guarantees enough to make the witness inconclusive. Both tables are synthetic. The test never replaces a missing power with a model prediction.

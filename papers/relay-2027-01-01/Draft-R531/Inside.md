# Can three readers certify a common record from inside?

**R531 · One comparison and three levels of inference**  
[The count](Height.md) · [Quantum readers](Quantum.md) · [Allowance for noise](Extraction.md) · [What an intervention adds](Origin.md)

Nobody outside the experiment supplies a word to be recovered. We see signs from three readers and one small instrument. Can their pattern of agreement force a common object that each could actually read?

## One trial

Use $n\ge1$ and $0<\tau<1$. Reader $j$ has settings $0,1,\ldots,n$, each yielding one sign $A_{ji}$. A fixed instrument either returns the anchor $0$ with probability $\tau$ and sign $+$ on **every** state, or gives a unit index $i$ and sign $y$. For a unit outcome the instrument splits each effect equally among three roles. Each role has probability one third conditional on the outcome, even conditional on a pre-existing reader table. Send setting $i$ to that role and $0$ to the others. For the anchor send all zeros. Compare the product with $y$. No reader gets $y$ or any extra input. Count every attempt.

There are $3n+1$ setting patterns. The instrument and routing are trusted. Allow arbitrary joint preparation across the four systems. Once readout starts, allow only the prescribed messages. No independently supplied word, time reading or external pair of uniform masks is needed at comparison.

## Compatible records in a convex theory

First suppose each group has a jointly readable table of signs. Sampling the tables and retaining only the requested entries reproduces the test, including correlations with the instrument. Each table of positive weight supplies a legitimate conditional instrument state. Define

$$
z=\prod_{j=1}^3 A_{j0},\qquad d_{ji}=A_{j0}A_{ji}=(-1)^{x_{ji}}.
$$

Each group decodes its own word $x_j$ by ratios, regardless of the orientation of its signs. The product returned at role $j$, index $i$, is $z d_{ji}$.

Suppose every word has a calibrated state answering all unit questions correctly with positive probability on each, and the instrument has face height $n+1$. At zero population loss the anchor forces $z=+1$ on every possible table. Every role can occur on each unit outcome. The conditional instrument state therefore belongs to all three perfect faces $J_{x_j}$. By [the count](Height.md) each such face is a singleton and different words have different singletons. Hence

$$
x_1=x_2=x_3=X,\qquad
\text{conditional instrument state}=\text{calibrated state for }X.
$$

No original word was assumed. It has been defined from the records. Represent the conditional state in [Support.agreement](Support.lean) by its smallest containing face. The signs and settings are the physical premises for the inclusions. The conclusion holds for two compatible groups with equal role splitting. Three will matter when the local settings can be incompatible.

## A specified quantum instrument with compatible tables

Use basis $|0\rangle,\dots,|n\rangle$ and these effects, called the star measurement because each indexed direction is paired with the same central direction,

$$
E_{0,+}=\tau I,\quad E_{i,y}=(1-\tau)|f_{i,y}\rangle\langle f_{i,y}|,\qquad
f_{i,y}=|0\rangle/\sqrt{2n}+y|i\rangle/\sqrt2.
$$

The role split divides $E_{i,y}$ by three. The normalized perfect state is

$$
\psi_x=\left(|0\rangle+n^{-1/2}\sum_i(-1)^{x_i}|i\rangle\right)/\sqrt2 .
$$

The effects sum to identity. Correct unit outcomes each have probability $(1-\tau)/n$ on this state. Its dimension $n+1$ attains the lower bound.

Let $h$ count columns at which the three ratio bits disagree. At a fixed table put $\mu_i=z\sum_jd_{ji}/3$. The squared norm of $\mu$ is $n-8h/9$ since a split column has absolute mean $1/3$. Summing effects that pass gives

```math
\tau\,\mathbf 1_{z=+} I+\frac{1-\tau}{2}
\begin{pmatrix}1&\mu^\top/\sqrt n\\\mu/\sqrt n&I_n\end{pmatrix}.
```

The off-diagonal part has extremal eigenvalues $`\pm\|\mu\|/\sqrt n`$. Thus even an instrument prepared specifically for this table has minimum loss

```math
\boxed{\tau\,\mathbf 1_{z=-}+(1-\tau)c_h},\qquad
c_h=\frac{1-\sqrt{1-8h/(9n)}}2.
```

The normalized sum of the center and the unit vector in direction $\mu$ attains it. For population loss $\ell$,

$$
\Pr(z=-1\ \text{or}\ h>0)\le
\min(1,\ell/\gamma),\qquad
\gamma=\min(\tau,(1-\tau)c_1).
$$

Either an anchor error alone or one split column alone attains the smaller penalty. Mix that table and its best conditional state with a perfect table to attain the bound for $\ell\le\gamma$. The best anchor choice is $\tau=c_1/(1+c_1)$. At sixteen bits it gives $\gamma=0.01389164573$. Thus a loss rate of one in ten thousand permits at most about 0.720% bad tables.

If there is a known fresh $U$ as well, let $e$ be the sign error against its unit bits (zero on the anchor). Tables already counted as bad still cost at least $\gamma$ in combined loss. On a table with good anchor and common but incorrect $x$, the sum of test loss and sign error has minimum at least $(1-\tau)(1-\sqrt{1-1/n})$. Average the two target sign vectors. Every different bit removes one unit from the squared norm of the average. Use the same block matrix twice. This penalty is at least $\gamma$. Thus the probability that any reader decodes incorrectly is at most $(\ell+e)/\gamma$. The labels $U$ and tables must admit the indicated joint conditional states.

## Remove simultaneous readability

Quantum devices may offer one incompatible measurement per setting. For the specified instrument [Quantum.md](Quantum.md) proves exact agreement in the finite tensor-product model. [Extraction.md](Extraction.md) gives explicit local word readouts and a noise bound by a different route. [Faster.md](Faster.md) improves that bound. The latter guarantee is much weaker than the compatible-table bound.

## A possible statistical test

Fix the compatible-table contract and settings in advance. At trial $i$ let $p_i$ be conditional loss given the past, $B_i$ the corresponding conditional bad-table probability. Then $p_i\ge\gamma B_i$ even if the strategy changes with history. For loss indicator $L_i$, the product of $3^{-L_i}/(1-2p_i/3)$ has expectation one by conditional averaging. If mean $B_i\ge b$ while total losses are at most $k$ in $T$ trials, the product is at least $3^{-k}(1-2\gamma b/3)^{-T}$ by the arithmetic–geometric mean inequality. The probability of that joint event is at most $3^k(1-2\gamma b/3)^T$. With zero allowed losses use the stronger $(1-\gamma b)^T$ by the same argument with a factor zero on loss and $1/(1-p_i)$ on a win, defining the factor as zero when $p_i=1$. The expectation is then at most one.

[ports.py](ports.py) checks the spectra, extremizers, counts and sample plans. [Ports.lean](Ports.lean) checks the split-column arithmetic, finite sum, real spectral bound by Cauchy, anchor optimization inequality, averaging and the sixteen-bit interval. The measurement model, eigenvector, sharp examples and probability argument are on paper. No trials have been run.

A permanently fixed word with a matching instrument wins every trial. Three readers could also be programmed from the same random source at manufacture. Deciding whether the record tracks an event requires [a change in the experimental design](Origin.md).

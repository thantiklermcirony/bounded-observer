# How a finite noisy record can force a large clock

**Daniel John Murray · Bounded Observer R403 · 30 December 2026 · Written theorem**

[Exact cost](Ticks.md) · [A rotation produced by reading](Spin.md) · [Code](grid.py) · [Checks](grid.txt)

The exact $4q$ lower bound in Ticks uses indefinitely many steps or exact probability tables. Here a **fixed, positive error tolerance independent of the period** still forces $4q$ distinguishable classical states. The test may need long delays. Only eight real scores have to be estimated. Unlike a test of noninvasive readings, this allows arbitrary stochastic changes of the device on reading.

## 1. What is measured

Use the model and assumptions in [Ticks](Ticks.md). The four answers sit on a square. Write $\bar x$ for the answer opposite $x$. A neighbor differs in just one sign. Let $\Delta=\pi p/q$ with coprime positive integers $p,q$ and $q\ge4$. Put $z=e^{2i\Delta}$ and $H=1000 q^3$ in units of free steps. Here $H$ denotes a count, not the Hamiltonian. After the initial read $x$, choose an integer $n$ uniformly from $0$ through $H-1$, independently of the device. Wait for $n$ steps and read the answer $Y$. Do not supply $n$ to the device. For each of the eight ordered neighboring pairs $x,y$ form the conditional mean

```math
 S_{xy}=\mathbb E\left[\cos(2n\Delta)({\bf1}_{Y=x}-{\bf1}_{Y=y})-25{\bf1}_{Y=\bar x}\mid x\right].
```

**Theorem.** If all eight means are at least $0.370$, a classical realization of the kind in Ticks requires at least $4q$ states. The quantum example has $S_{xy}=3/8=0.375$ for every pair. A classical machine with $4q$ states reproduces it. These constants are sufficient with no claim of optimum sample size or tolerance.

Indeed in the target the difference in probabilities is $1/4+3\cos(2n\Delta)/4$ and the opposite never occurs. Averaging gives $3/8$ by the two vanishing geometric sums. For each initial answer, an average total variation distance at most $1/5200$ over the delays changes either score by at most $26/5200=0.005$, since the range has length at most 26. The test also works with simultaneous lower confidence bounds on the eight means. An observed sample mean alone is insufficient.

## 2. A prediction attached to each internal state

Let $P$ be the fixed stochastic step and $b_j$ the response column for answer $j$. Define the real and complex columns
$$
 M_j=\frac1H\sum_{n=0}^{H-1}P^n b_j,\qquad
 F_j=\frac1H\sum_{n=0}^{H-1}z^{-n}P^n b_j.
$$
These are mathematical predictions from each state. The machine need not store them explicitly. At each state $s$, $|F_j(s)|\le M_j(s)$ by nonnegativity. Also
$$
 |F_j(s)|\le 1/(2\sqrt2).
$$
Project onto the maximizing direction. Each coefficient $(P^nb_j)(s)$ lies between zero and one, so the result is at most the mean positive part of a cosine. That is half its mean absolute value by zero mean and at most half its root mean square. The mean square is $1/2$ since $z^2\ne1$.

Fix an ordered pair. Set $F=F_x-F_y$ and $M=M_{\bar x}$. For any unit complex $u$ and nonnegative integer $j$ write
$$
 h_j(u)=\max_s\big[\mathrm{Re}(\overline{z^ju}F(s))-25M(s)\big].
$$
Choose $u$ so $h_0(u)=r=\max_s(|F(s)|-25M(s))$. Then $r\ge S_{xy}$ since the observed mean is an average over the initial states after $x$ with direction one.

Shifting either finite sum by one step removes one endpoint and adds one. Hence $`\|PF-zF\|_\infty\le 2/H`$ and $`\|PM-M\|_\infty\le 1/H`$. Averaging the next objective over successors of a current maximizer proves $h_{j+1}\ge h_j-27/H$. For $`0\le j<q`$,
$$
 h_j\ge r-27q/H>0.368. \tag{1}
$$

## 3. Counting the necessary states

Choose one maximizing state at each of these $q$ directions. No state can be chosen twice for this pair. Otherwise its mean projection at the two directions is at most $|F(s)|\cos(\pi/q)$ since their circular separation is at least $2\pi/q$. Subtracting the same nonnegative penalty, the two objectives would average to at most

```math
 r-|F(s)|(1-\cos(\pi/q))
 \le r-0.368\,(2/q^2),
```

using $\sin x\ge2x/\pi$ on $[0,\pi/2]$ and (1). This contradicts (1) because $27q/H=0.027/q^2$.

Which other ordered pairs can use such a state? Since $1/(2\sqrt2)<0.354$, (1) gives
$$
 M_x(s),M_y(s)>0.368-0.354=0.014,\qquad
 M_{\bar x}(s)<(0.708-0.368)/25=0.0136 .
$$
Opposite origins cannot both use this state. If it serves just one origin, there are at most two possible destinations. If it serves two origins they are neighbors, and neither of their opposites can be a destination. Only the two directions between the origins remain. Thus a state serves at most two of the eight pairs. There are $8q$ choices counting occurrences and each state appears at most twice. This proves the lower bound.

## 4. Interpretation and cost

A slowly moving clock can be easy to mimic over a short window. The proof uses a long enough window that rotating the predicted correlations one step at a time cannot move the required phases onto fewer vertices. The two signs are essential to the fourfold count. The penalty excludes states that would have to retain mutually inconsistent information about their origins.

For $q=4$ the delay menu reaches 63,999 steps. This is a conservative theoretical design. For independent trials conditional on each initial word one can estimate both scores from the same data. For $m$ such trials per origin the probability any of the eight estimated means exceeds its true value by more than $\epsilon$ is at most $8\exp(-2m\epsilon^2/26^2)$ by the bounded-sample argument of [Tests](Tests.md). This bound can be extremely expensive. The theorem is about population means and finite waiting lengths. It makes no claim of a cheap experiment. The short period-two comparison in Ticks has separate assumptions on the three delay tables.

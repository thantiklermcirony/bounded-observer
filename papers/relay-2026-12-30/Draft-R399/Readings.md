# Can one starting point identify the whole network?

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Assumptions](Common.md) · [The cube criterion](Cube.md) · [Algebra in Lean](Gap.lean) · [Examples](readings.py) · [Output](readings.txt)

## 1. What can be queried in principle

A tracial preparation followed by the label measurement launches the required ensemble by conditioning. Relative frequencies of initially seeing the labels give their rank ratios. The quadratic coefficients of the directed responses identify the edges with ideal short-time information. The first return zero supplies a candidate clearance time. One must also check all nearer labels. [The Walsh example](common.txt) has the right returns everywhere but fails this check.

There is an ideal finite-query version of the frequency test, using the idea of [R397](../Draft-R397/Order.md). The normalized Hilbert–Schmidt vectors $P_x(t)/\sqrt{r_x}$ have Gram entries $p_{x|x}(t-u)$, where $P_x(t)=U(t)P_xU(t)^\dagger$. Starting at time zero, close a basis under forward translations by two positive steps of irrational ratio. A new vector is independent precisely when its inclusion raises the Gram rank. Test both translates of each newly accepted basis member. This terminates by finite dimension. At closure the two finite unitary translations preserve the span also backwards. Density and continuity give the full time orbit. Its complex dimension is one plus twice the positive frequency count, by the spectral expansion and linear independence of exponentials. The squared norm of the constant component is positive.

The joint eigenphases of the two translation matrices identify each frequency uniquely. In an exact-real idealization one can enumerate the integer lifts of the first phase and test the second one for equality. The label responses at the accepted times give the linear functionals needed to extrapolate cross probabilities and take their derivatives. These operations assume exact real answers including equality, trusted clocks and freely repeatable preparations. They do not provide finite precision guarantees or a computable uniform bound on the effort. A proposed clearance time can simply be tested. [Paths](Paths.md) gives a different approach with finite errors and additional access.

## 2. One midpoint distribution with a margin

Assume the uniform model of [Common](Common.md). Let $M=2^m$. From a particular $x$ let $p_y$ be the distribution at the midpoint of the first clearance interval. Write
$$
 w_y=M p_y=a_{yx},\qquad
 D=\sum_y w_y(1-w_y)=M-M^2\Pr(Y_1=Y_2),
$$
where $Y_1,Y_2$ are independent midpoint runs from $x$. This uses one distribution. It requires independent evidence for the following two resource bounds, which can involve other stations.

* Each label has rank at most $\rho r_x$ with $\rho\ge1$.
* Starting at $x$, every label can be reached by a directed path whose successive midpoint weights $a_{zy}$ from $y$ to $z$ are at least $\eta>0$.

Then
$$
 \boxed{ 2(\rho-1)+(4+2\eta)D<\eta
 \quad\Longrightarrow\quad n=M\ \text{and the cube conclusion holds}.}
$$
In particular, if $x$ has maximum rank, exact agreement $\Pr(Y_1=Y_2)=1/M$ suffices on any connected finite graph. Every edge has positive weight, so some positive $\eta$ exists. Only the noisy version needs a known lower bound.

**Proof.** Use the projections in [Common](Common.md). The following inequality is the physical input to [the Lean calculation](Gap.lean). For a permitted step $y\to z$,
$$
 \eta w_y\le2(\rho-w_y+w_z).
$$
Indeed $r_xw_y\le r_y$. The squared Hilbert–Schmidt norm of $\Pi_z\Pi_y$ is $r_y a_{zy}$. Insert $\Pi_x+(I-\Pi_x)$ in the middle and bound the squared norm by twice the sum of the squared norms. These are at most $r_xw_z$ and $r_y-r_xw_y$, respectively. Divide by $r_x$.

Call a label bright when $w_y\ge1/2$. If a permitted step left a bright label for a dark one, then
$$
 1-w_y+w_z\le 2D,\qquad
 \eta(1-2D)\le\eta w_y\le2(\rho-1)+4D.
$$
The first inequality follows by bounding each term by twice its own contribution to the defect. The second contradicts the hypothesis. Since $w_x=1$, reachability makes all labels bright. Thus $0\le n-M=\sum(1-w_y)\le2D<1$. Integrality and [Cube](Cube.md) finish the proof.

For an observed match fraction $\hat c$ from $N$ independent pairs the variance is at most $1/(4N)$. With failure probability at most $\alpha$, replace $D$ by the conservative upper bound $M-M^2(\hat c-1/(2\sqrt{N\alpha}))$ by Chebyshev's inequality. Use simultaneous valid bounds on $\rho,\eta$ if these too are estimated. A negative upper bound is evidence against the model or the error event. This margin controls only the additional cube test inside the exact model. Noise on the frequency and clearance premises requires a separate analysis.

## 3. Why each qualification matters

* **Hidden junction.** Place two independent copies of a square in direct sum. Identify a single vertex label of the two squares, giving that label rank two and the other six rank one. Distances within each square are unchanged. Every launch clears distance two and has the minimum two frequencies. From an ordinary vertex four midpoint outcomes are equally likely, with perfect match statistic $1/4$. Three other labels are invisible. The launch is below maximum rank. From the shared label the defect is $3/2$.
* **Weak links.** In [the signed example](Threshold.md) replace its two-by-two orthogonal matrix by a rotation through $\beta$ strictly between zero and $\pi/4$. The graph stays connected with eight labels. Each row has two unit weights, two weights $\cos^2\beta$, two $\sin^2\beta$ and two zeros. Thus $D=4\sin^2\beta\cos^2\beta$ tends to zero. All ranks are one. A fixed positive tolerance without a link condition cannot certify the cube.
* **Known complete list.** If all labels have already been enumerated with certainty, simply count them. The collision test quantifies what a local record can certify when size is unavailable but relative rank and reach have independent guarantees. It cannot establish that an entirely unseen sector does not exist.

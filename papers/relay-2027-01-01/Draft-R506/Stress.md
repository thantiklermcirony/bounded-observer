# Three tests of the missing orientation

[Guide](README.md) · [Calculation](stress.py) · [Output](stress.txt)

These examples distinguish three questions. Does the full internal record fix a one-system law? Does fixing that law fix every joint extension? Does an ambiguity at one instant survive the requirement of a common motion through time?

Write $I,X,Y,Z$ for the Hermitian Pauli basis, with $Y=iXZ$. Real symmetric matrices are spanned by the words with an even number of $Y$ letters. An odd word can be probed by adjoining a **protected** extra system carrying one additional $Y$. That changes the experiment.

At each event of one Poisson process of rate $\gamma$, apply the same channel $M$ to every slot in tensor product, or apply its complex conjugate to every slot, with a fair common choice. Thus the joint jump is
$$
J_n=(M^{\otimes n}+\overline M^{\otimes n})/2 .
$$
It has a real positive Choi matrix, hence real Kraus operators. The generator $\gamma(J_n-\mathrm{id})$ gives a continuous trace-preserving semigroup by summing over the possible event counts. A common draw makes the family permutation invariant, and trace preservation gives compatibility under discarding slots. A second common draw at each event may mix the two orientations below with probabilities $\theta$ and $1-\theta$.

The comparison assumes access to all records formed on these slots, with classical memory between calls. All slots retained through the call are exposed unless explicitly protected. When two laws agree on the real symmetric sector at every size, even adaptive real joint interventions confined to these slots cannot separate them. Induct on the conditional state after each recorded outcome. The Poisson event and its private labels are inaccessible.

## 1. The entire one-system rate interval can survive

Let $M_+$ mix the actions of $I,Y$ equally by conjugation. Let $M_-$ mix $X,Z$ equally. On $I,X,Y,Z$ the gains are $(1,0,\pm1,0)$. Their trace-one Choi matrices are partial transposes of each other with eigenvalues $0,0,1/2,1/2$. The action of $Y$ by conjugation can equally be implemented with the real matrix $XZ$.

Every word containing $X$ or $Z$ is erased at the first event. Every surviving word with an even count of $Y$ is unchanged under either orientation. Thus **all** internally observable evolutions agree for **all** sizes and durations. In particular two exposed slots always preserve $Y\otimes Y$. But the gain on one $Y$ after duration $t$ is
$$
\exp[-2\gamma(1-\theta)t].
$$
A repeatable comparison of $Y\otimes Y$ before and after exposing only the first system therefore changes sign with probability $(1-e^{-2\gamma(1-\theta)t})/2$.

**Why the interval is exact.** For a channel in a directing measure at time $t$ write $x,y,z$ for its three diagonal Pauli transfer coefficients and $q=(x+z)/2$. Then
$$
0\le1-y\le2(1-q).
$$
The first inequality follows by sending opposite $Y$ eigenstates through the channel. The second is positivity of the Choi expectation $(1-x+y-z)/4$ on the Bell state obtained from the maximally entangled state by acting with $Y$ on one side. In this example $\mathbb E q=e^{-\gamma t}$. Taking a right derivative gives $0\le\lambda\le2\gamma$ for the decay rate on one $Y$. The construction attains every point.

More generally put $f=(1-q)/2$. In a test using independently uniform $X$ or $Z$ eigenstates with fair signs on two slots, the probability that both signs change is $F(t)=\mathbb E f^2$. Conditional on a product channel the two tests are independent. With $m(t)=(1-\mathbb E y^2)/2$, the two-slot change probability for a tracial initial state and ideal projective $Y\otimes Y$ comparison, we have
$$
0\le 1-\mathbb E y-m(t)=\tfrac12\mathbb E(1-y)^2\le8F(t).
$$
Here $m'(0)=0$ and $F'(0)=\gamma/4$. The lower and upper derivative bounds are attained by $M_+$ and $M_-$ respectively. A single shared choice of event time defeats an argument based on many independently timed exposures.

## 2. One-system uniqueness still leaves a two-system ambiguity

Take $b=3/5,\ c=2/5$. Define unital maps by
$$
X\mapsto cY,\qquad Y\mapsto \pm bX,\qquad Z\mapsto0 .
$$
Precomposing with transpose reverses the displayed sign. The normalized Choi matrices have the form $(I\otimes I+cX\otimes Y\mp bY\otimes X)/4$. The two signed products commute and their four simultaneous eigenvalue pairs give $(1\pm c\pm b)/4$, with independent signs. Both maps are completely positive whenever $|b|+|c|\le1$.

Averaging with the common conjugate kills every term changing the parity of the $Y$ count. Each even input word uses the signed coefficient an even number of times. All visible actions again agree. **Both single-slot jumps are completely depolarizing after averaging.** Nevertheless, on the hidden span of $XY,YX$ the jump interchanges the two words with coefficient $(2\theta-1)bc$.

The one-system skew rate is fixed even among other compatible exchangeable completions. To see this, the derivatives at zero of $\mathbb E q^k$ for $k=1,2,3$, of $\mathbb E y^2$, and of $\mathbb E(qy^2)$ all equal $-\gamma$. These are visible tensor moments. Each starts at one, and its one-event diagonal contribution vanishes. Therefore
$$
\mathbb E(1-q)=O(t),\quad
\mathbb E[q^2(1-q)]=o(t),\quad
\mathbb E[y^2(1-q)]=o(t).
$$
Use $y-q=y(1-q)-q(1-y)$, $1-y\le2(1-q)$, and Cauchy–Schwarz on each term with weight $1-q$. This gives $\mathbb E(y-q)=o(t)$, fixing $\lambda=\gamma$.

For any compatible family let $B$ be the coefficient from $Y$ to $X$ and $C$ that from $X$ to $Y$ in the directing channel. Visible moments $\mathbb E B^2$ and $\mathbb E C^2$ have derivatives $\gamma b^2,\gamma c^2$ and zero initial values. By Cauchy–Schwarz the derivative of $\mathbb E BC$ lies in $[-\gamma bc,\gamma bc]$. This is precisely the generator entry from $XY$ to $YX$, and varying $\theta$ attains the full interval.

To distinguish these particular implementations, expose two slots and protect a third. Start with $(I+X\otimes Y\otimes Y)/8$ and read $Y\otimes X\otimes Y$ after the call. Both matrices are real symmetric. Exponentiating the two-word interchange gives the mean
$$
e^{-\gamma t}\sinh((2\theta-1)\gamma bct).
$$
For $\gamma t=1$ the endpoints give approximately $-0.0891411$ and $+0.0891411$. This measurement uses the extended ability to keep a spectator out of the common motion.

## 3. A late snapshot can mislead

Consider independent isotropic depolarization on all slots with gains $x=y=z=e^{-\gamma t}$. At the time when the gain is $1/4$, precomposing each slot with transpose gives an equally compatible real channel at that instant. Indeed the smallest eigenvalue of the transposed Choi matrix at gain $r$ is $(1-3r)/4$, and every visible word contains an even number of the reversed $Y$ letters.

Yet the gain at half that time is $1/2$, at which the transposed Choi matrix has a negative eigenvalue. More directly, a continuous one-slot real channel semigroup must have positive gain on its one-dimensional skew subspace, since it composes by multiplication and starts at one. Its magnitude here is also fixed. The two-slot data satisfy $F(t)=O(t^2)$ and $m'(0)=\gamma$, forcing $\lambda=\gamma$ by section 1. The reversed late snapshot is impossible within the full time history.

## Scope of the calculation

Run `python -B stress.py` with NumPy and SciPy. The script compares all visible Pauli words through six slots using exact rational coefficients. It independently constructs Choi matrices from matrix units, checks spectra and partial transposes numerically, exponentiates the small generators, tests the protected probes and enumerates 1,771 rational Bell-weight examples. The all-size conclusions come from the arguments above. These are synthetic examples and ideal predictions. No experiment or claim of priority is made.

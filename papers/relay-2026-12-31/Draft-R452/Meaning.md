# What does an observer actually learn about an event?

**Daniel John Murray · Bounded Observer R452 · 30 December 2026 · Written proof for review**

[Resources](Main.md) · [Source measurement](Stack.md) · [Literature](Context.md) · [Equal-law checks](meaning.py) · [Numbers](meaning.txt)

A good record of the effective law can still leave the source history undecided. Here are two sources with different numbers of nontrivial events. Every experiment on the laboratory alone gives the same answer in the ideal limit. Within a specified class there is nevertheless a smallest event rate, fixed by a measurement.

## Same evolution, different rate

Take the port noise generator $\mathcal L(\rho)=\lambda(Z\rho Z-\rho)$ with $\lambda>0$. For any $\gamma\ge\lambda$ choose $\theta\in(0,\pi]$ with
$$
 \gamma\sin^2(\theta/2)=\lambda .
$$
Use Poisson arrivals of rate $\gamma$. At each arrival choose either of $U_\pm=\exp(\pm i\theta Z/2)$ with equal probability. The jump channel is
$$
 \mathcal J(\rho)=\tfrac12\sum_{\pm}U_\pm\rho U_\pm^\dagger
 =\cos^2(\theta/2)\rho+\sin^2(\theta/2) Z\rho Z .
$$
Thus $\gamma(\mathcal J-I)=\mathcal L$. Each kick changes some inputs even at the larger rates. The equality holds as a superoperator on the port tensored with any finite memory. Adding any common laboratory Hamiltonian, commuting or otherwise, preserves equality. In a short interval the zero- and one-event terms give the generator and the probability of multiple jumps is quadratic. Independence of future increments and uniqueness of the finite linear evolution therefore give identical channels on every interval. Compose common interventions, including each outcome branch of an adaptive experiment, to obtain identical probabilities for every finite laboratory transcript. No experiment is allowed to inspect the source in this equivalence.

With $\gamma=2\lambda$ the kicks are opposite quarter turns of the Bloch sphere. At unit time and $\lambda=1$ the probability of no registered arrival is $e^{-2}$ instead of $e^{-1}$. A calibrated counter on the source can see this difference. An ideal laboratory probe cannot. The [literature note](Context.md) also gives a continuous noise representation.

## A minimum independent of the chosen jump description

Allow any fixed completely positive trace-preserving jump channel $\mathcal J$ at a state-independent Poisson rate $\gamma$, and a port Hamiltonian $H$ between events. Require equality on every input,
$$
 -i[H,\rho]+\gamma(\mathcal J(\rho)-\rho)=\mathcal L(\rho).
$$
Prepare the plus eigenstate of $X$ and measure the probability to be in minus. Its initial derivative is $\lambda$. A commutator contributes zero to this derivative. A jump reaches minus with probability at most one, so $\gamma\ge\lambda$.

Apply the same argument to the two $Z$ eigenstates. Both have zero departure probability at first order. The jump channel must fix each pure state, since a positive trace-one matrix supported on one ray is that state. Every Kraus operator must therefore be diagonal. The Hamiltonian must also be diagonal by the full generator identity on these two inputs. Write the complex multiplier for the off-diagonal matrix unit under the channel as $c$. Cauchy-Schwarz on the two lists of Kraus entries gives $|c|\le1$. Comparing the real parts of the coefficients on that matrix unit gives

```math
 \gamma(1-\mathrm{Re}\,c)=2\lambda.
```

At $\gamma=\lambda$ this forces $c=-1$. Thus the channel is conjugation by $Z$, and comparison of imaginary parts makes $H$ scalar. The minimal-rate jump channel is unique within this class. No physical principle here requires a real source to minimize the rate. The derivative refers to the effective law after taking the approximation limit. At fixed finite bandwidth the initial departure slope is zero.

## Two closed approximations

This ambiguity survives arbitrarily accurate finite simulation on bounded laboratories. In [Stack](Stack.md) give each slot two orthogonal labels. Use $g_\pm$ in those labels with the same profile at rate $\gamma/2$ each. Replace the interaction by

```math
 \sum_{\sigma=\pm}\left(U_\sigma\otimes L(g_\sigma)+U_\sigma^\dagger\otimes L(g_\sigma)^*\right).
```

The two ends of a contracted pair must carry the same label. In the collapsed series an internal pair contributes $U_\sigma^\dagger U_\sigma=I$, and a surviving pair contributes the conjugation by $U_\sigma$. Sum the labels to get exactly the stopped marked process with the chosen rate and fair signs. The same error proof applies with $\gamma$ replacing $\lambda$, since each unitary has norm one and interaction-picture variation at most $W$ under a fixed laboratory of width $W$. Choose the depth separately for each rate and increase the profile width. Both laboratory channels then approach the same effective dynamics uniformly. The probability that their respective source readouts show no arrival approaches different limits. There is no exact equality claim for finite devices.

A detector watching only the laboratory cannot count the underlying events uniquely, even with unlimited repetitions of the ideal effective experiment. The extra assumption that events use the least possible rate selects a particular representation. Success of the compact representation alone gives no evidence that nature chose that rule.

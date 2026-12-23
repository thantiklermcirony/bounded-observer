# The signal can survive at large volume

**R52 · One marginal distribution, two correlation patterns**  
[Four sites](README.md) · [Independent copies](Many.md) · [Rational bounds and integration](correlate.py) · [Output](correlate.txt)

The [independent replication test](Many.md) might suggest that the difference between gravity laws is solely a small-system effect. There is a counterexample. At fixed large volume, keep the probe, every individual environment state and the total mean energy the same. Change only the correlations between the other squares. In the expanding-branch model the probability at one corner changes from below 0.000003 to above 0.965. A model that uses only the unconditioned mean energy gives the same answer both times.

## 1. A matched pair of inputs

Take an **odd** number $n\ge100000001$ of ordinary squares. Use the loading, frequency and scale interval in [the previous calculation](Many.md). The probe starts at vertex zero independently of its environment. On each of the other $n-1$ squares choose fixed normalized energy eigenvectors at $E=0,2,4$, selecting the same vector in the degenerate level 2 throughout. Consider these two diagonal mixtures.

- **Independent.** Choose energies independently with probabilities $(1/4,1/2,1/4)$.
- **Correlated.** Draw one fair common bit. In one case assign half of the other squares energy 0 and the rest energy 2. In the other case assign half energy 2 and the rest energy 4. Randomize the placement uniformly.

Each environment square separately has exactly the same density matrix in the two mixtures. The probe and every one environment square also have the same joint state. The expected total energy in square units is $2n$ in both. Yet the mean exterior energy per square in an individual correlated component is exactly 1 or 3. The environmental sum has variance $(n-1)^2$ instead of $2(n-1)$. Neither entanglement nor an operation on the probe was used to prepare this difference.

The mean-source law here is specifically the deterministic law evaluated on the **unconditioned** density matrix. Conditioning first on a classical random preparation can give a different prediction for this nonlinear prescription.

## 2. Why the effect survives

The proof uses the same reduced generator and the same phase derivatives as the independent calculation. The latter uses only exterior energy probabilities, so it applies unchanged to the independent diagonal mixture. For each correlated component let $u=1$ or $3$. The mean square energy entering the derivative over the probe-energy interval $0\le E\le4$ is $u+(E-u)/n$. Its distance from $u$ is at most $3/n$. The Lipschitz estimate in [Many](Many.md) changes either integrated gap by at most $6\Omega Y/(31 n)<0.000001$ when this argument is replaced by $u$.

At the launch rates, both gaps with that replacement would accumulate the common phase
$$
 \Phi_u=\frac{2\Omega Y}{\sqrt{4+u/2}}
        =20\pi\sqrt{10/(8+u)}.
$$
The phase variation bound $0.0026$ from the [one-square proof](README.md) applies to the constant-$`u`$ derivative too. The phases $\Phi_1$ and $\Phi_3$ differ from $21\pi$ and $19\pi$ respectively by less than 0.258 radians. Thus both actual integrated gaps in either component are within 0.261 radians of an odd multiple of $\pi$.

In the opposite-site amplitude the two rotating contributions therefore have real parts at most $-1+0.261^2/2$. The remaining term is $-2$. Dividing the sum by four and squaring gives
$$
 P_{\rm correlated}\ \ge (1-0.261^2/4)^2>0.965 .
$$
This holds for each component separately. Mixing preserves it. Against the independent upper bound $0.000003$, the measured binary outcome distributions differ by more than 0.964997 in total variation. With equal priors the rule “guess correlated on a hit” succeeds with probability above 98.24%.

## 3. What this demands of a local theory

An alternative whose probe output depends only on the probe's initial state, individual environment marginals and the global energy mean has exactly the same output distribution in the two cases. By the triangle inequality it must miss at least one of these binary distributions by more than 0.48249 in total variation. The same argument applies to a causal model **if** both preparations induce identical data on the whole causal past of the measurement, including gravitational data.

That final premise is substantial. This calculation makes no such construction. The correlated input has macroscopic fluctuations in the energy and hence in the derived expansion rate. The clock is a single global scale shared by every square. A local constraint could place information in the initial metric, the clock or the causal past. A classical ensemble of backgrounds responding separately to the two exterior energies can also retain a large contrast. No faster-than-light communication, unique quantum signature, or evidence about actual cosmological initial conditions follows.

The result identifies a sharper target for the programme. Any proposed local completion predicting this contrast needs a physical route by which information about the distribution of total load reaches the reader. If that route is absent, this unrestricted use of a global clock fails the locality test.

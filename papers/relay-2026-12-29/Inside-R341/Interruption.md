# The price of looking halfway

**Daniel John Murray · Bounded Observer · R341 · A conditional prediction with no fitted rates**

[Guide](README.md) · [Change the time of the reading](writer.html) · [Speed proof](Speed.md) · [Matrix checks](watch.py) · [Results](watch.txt)

Consider a writer that can certainly move a label from one end of a chain of alternatives to the other in the **least time allowed by its full spectral width**. How much does it matter if something in that world also keeps a record of the journey? Under the assumptions below, the answer depends only on how many steps are needed and when the record is taken. No one has to look at that intermediate record.

## 1. Count steps using observations

Resolve the finite Hilbert space into orthogonal projections $P_a$ summing to identity. These may be degenerate. Take a static Hermitian $H$ and join two different labels when $P_aHP_b\ne0$. This [graph](Reach.md) uses no prior spatial coordinates. Fix distinct endpoints $a,b$ at finite graph distance $n$. At time zero let $\psi$ be a unit vector in $P_a$. At time $T$ let $\chi=\exp(-iTH)\psi$ lie in $P_b$. All auxiliary systems used along the way belong in this description.

For $`r<n`$, $P_b H^r P_a=0$. Apply the polynomial sign argument in [Speed §2](Speed.md) directly with this $n$, replacing the bound from score steps by graph distance. The spectral half-width $\Delta$ must satisfy $\Delta T\ge n\pi/2$. Assume **equality**. This is a testable tuning condition and a strong restriction.

## 2. The spectrum fixes the entire route on the observed layers

[The equality proof](Speed.md) gives the launch weights $2^{-n}\binom nj$ at $E_{\min}+j\pi/T$ for $0\le j\le n$. Match these to $n$ identical flips of strength $\pi/(2T)$, starting at the all-zero string, with an added scalar energy midpoint. The spectral weights match by expanding each zero in the two eigenvectors of a flip. Mapping normalized spectral components to their counterparts gives a unitary equivalence on the cyclic subspaces. This is a calculation on the accessible part of the space. It does not require that the hardware itself consist of $n$ qubits.

In the symmetric ladder let $v_j$ denote the normalized sum of weight-$`j`$ strings, brought back by that equivalence. Then $v_0=\psi$ and $v_n$ agrees with $\chi$ up to phase. The only off-diagonal entries in this basis couple successive weights with strength $(\pi/(2T))\sqrt{(j+1)(n-j)}$. Each is nonzero. Thus $v_j$ is a polynomial of degree $j$ in $H$ applied to $\psi$, and also one of degree $n-j$ applied to $\chi$, up to constant phases.

This gives a spatial conclusion in the graph of observations. The support of $v_j$ is within $j$ steps of $a$ and within $n-j$ steps of $b$. The triangle inequality forces both distances to be exact. All its labels lie on shortest routes. If $Q_j$ is the sum of the projections at distance $j$ from $a$, then $Q_jv_l=\delta_{jl}v_l$. All labels off the shortest routes have **zero probability at every time** in the undisturbed experiment, even if they are connected to the graph. The result fixes a whole layer's probability. It need not fix the split between its individual labels.

Consequently at time $t$,

$$
\boxed{\Pr(j)=p_j=\binom nj p^j(1-p)^{n-j},\qquad
p=\sin^2\left(\frac{\pi t}{2T}\right).}
$$

This includes the entire target probability $p^n$. For a score gain $m$ with maximum score jump $b_0$ and $n=\lceil m/b_0\rceil$, saturation of the score bound forces graph distance $n$ too. Layer $j$ is supported on the interval $`[m-(n-j)b_0,\,jb_0]`$ if the starting score is zero. Those intervals are disjoint. An optimal record writer can therefore be tested by coarse score measurements.

## 3. What an intermediate observation costs

Suppose an ideal device at the selected time resolves only these layers and leaves each layer unchanged. Concretely the map on the system after discarding the device is $\rho\mapsto\sum_j Q_j\rho Q_j$, adding a complementary outcome if needed. The original evolution then resumes for $T-t$. The measurement is an extra intervention in a comparison run. We do not assign it zero cost as an autonomous physical process.

By unitarity the contribution through layer $j$ to the amplitude for the original final state is

$$
\langle\chi|U(T-t)Q_j U(t)|\psi\rangle
=\langle\psi|U(t)^\dagger Q_j U(t)|\psi\rangle=p_j.
$$

Before the observation the amplitudes sum to one. Afterwards the probabilities add. In this case the projected branches stay inside the cyclic subspace, where $P_b$ is the rank-one projection onto $v_n$. Therefore the probability of success even for the whole target label is

$$
\boxed{\Pr(\text{target after recording})=\sum_{j=0}^n p_j^2 .}
$$

At $t=T/2$ this is $\binom{2n}{n}/4^n$ by taking the central coefficient in $(1+x)^{2n}$. For eight steps it is 19.6381%. For sixty steps it is about 7.27%. The number sixty here is an illustrative distance. The [sixty-qubit phase experiment](Experiment.md) is a different protocol and does not establish speed saturation or this prediction.

## 4. Partial records and the observer

Allow the device to attach a normalized state $e_j$ to each layer without otherwise changing that branch. Then

```math
F=\left\|\sum_j p_j e_j\right\|^2,\qquad
1-F=\sum_{i<j}p_i p_j\|e_i-e_j\|^2 .
```

This follows by expanding the square. The original perfect transfer survives at an interior time only if all device vectors coincide, including their relative phases. If the device stores the same ray with different phases it can still impede the transfer while conveying no information. Thus a loss of transfer alone does not prove a record was made.

With a perfect binary flag of a collection of layers of total mass $a$, the largest final success is $a^2+(1-a)^2$. The two groups must have orthogonal device supports, and equality is attained with one unchanged vector per group. A finer observation that disturbs states within a layer or couples back to the system is a different experiment. Uncomputing a record before the end can also remove its effect.

## 5. A falsification protocol

Fix the endpoint labels, generator width, distance, launch, timing and target measurement independently. Test undisturbed transfer and the proposed speed equality first. At several preselected times measure the entire layer histogram on fresh preparations. On further runs turn on a calibrated record of the layer, then read only the final target. Compare with the sum of squared layer weights predicted before those runs. An exact mismatch under the promises contradicts the model. Near saturation needs a separate stability analysis. One cannot license a precision claim by rounding a measured speed to equality.

The result combines a distance bound, a spectral equality case and the action of a measurement. Related perfect transfer constructions are given by [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0411020). The records in this argument are physical correlations. There is no assumption that a person learns or experiences them.

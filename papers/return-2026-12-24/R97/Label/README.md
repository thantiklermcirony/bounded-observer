# The record already in the apparatus

[Map](../README.md) · [Interactive example](../Demo/index.html) · [Original exchange](../../R96/Exchange/README.md) · [External reconstruction](../../R96/Lines/README.md) · [Lean](Label.lean) · [Log](Lean-log.txt) · [Code](check.py) · [Results](results.txt)

**Theorem.** In the R96 neutral preparations, ask first whether the mediator is occupied, then whether its arrival label changed. The second probability conditional on the first is constant at every time when it is defined. This yields the original comparison with all four external mass fractions. No stopping law is needed. The extra resource is access to an existing record in the occupied sector.

## 1 · Where the record comes from

Use two banks of $N=12$ registers, with $L=N(N-1)=132$ unordered edges in total. Each edge uses one of $D$ accepted modes of the maximally entangled swap reference. The R96 transition $V$ has three orthogonal output labels for each edge and mode. Their amplitudes are
$$
T_i^+-T_j^+,\qquad T_i^-,\qquad -T_j^-,
\qquad T^\pm=(T\pm RTR)/2 ,
$$
where $R$ is the local arrival involution. Denote the projector onto the last two labels by $\Pi$. The two changed paths are distinguishable. Their squared amplitudes add without cross terms. Thus on the empty register space

```math
V^\dagger\Pi V=(N-1)\sum_{i=1}^{2N}\left(D I-\sum_\alpha(T^+_{\alpha,i})^2\right).
```

Every site occurs on $N-1$ edges. The identity uses $\sum_\alpha(T_\alpha^2+RT_\alpha^2R)/2=DI$.

The retained self-squares sum to $4I$ on each real site and $\mathrm{diag}(5,5,2)$ on each complex site. For the latter, the central generator contributes $(1/2,1/2,2)$ and the three scaled Pauli matrices contribute $(9/2,9/2,0)$. For the former each of the four retained normalized generators squares to $I$. The [program](check.py) also contracts the original accepted swap matrices directly.

Opposite charges in the complex case fix the number of active sites to $4N/3=16$ across both banks, so the retained sum is $5(4N/3)+2(2N-4N/3)=8N$ there as well. On this neutral space,
$$
V^\dagger\Pi V=O I,\qquad O=2L(D-4)>0.
$$
Let $X=V^\dagger V$ on that space, which it preserves. Then $X\ge OI$ and $W=VX^{-1/2}$ is an isometry. The operator identity behind the experiment is
$$
\boxed{W^\dagger\Pi W=O X^{-1}} .
$$
In particular every normalized vector in a single eigenspace with strength $\xi_s$ gives the same probability, even with multiplicities. Conversely if every vector in the neutral space gives the same unnormalized changed weight, polarization forces the displayed scalar identity for $V^\dagger\Pi V$. Testing only four preparations is weaker.

## 2 · What an observer can read

Take $`H=M_* I+\left(\begin{smallmatrix}0&gV^\dagger\\gV&\Delta I\end{smallmatrix}\right)`$ and launch an empty eigenpreparation $s$ of $X$. Its motion stays in the span of that input and the occupied image $Ws$. Write $\Omega_s^2=\Delta^2+4g^2\xi_s$. At time $t$,

```math
p_s=\Pr(\mathrm{occupied})=\frac{4g^2\xi_s}{\Omega_s^2}\sin^2\frac{\Omega_s t}{2\hbar},
\qquad
\Pr(\mathrm{occupied,\ changed})=p_s\,O/\xi_s .
```

Observe once on each run. Averaging over times preserves the proportionality, even if the distribution differs between preparations. The statement extends to mixtures supported in the same two sectors with occupied part in the same image eigenspace. Prior monitoring that selects a tag, or injection into a dark mode, can violate it. A coherent mixture of strengths generally reweights the occupied population as time passes.

| Branch | $D$ | $O$ | $\xi_G,\xi_A,\xi_B,\xi_{AB}$ | Conditional $q_G,q_A,q_B,q_{AB}$ |
|---|---:|---:|---|---|
| Four real modes | 6 | 528 | 1672, 1648, 1656, 1632 | 6/19, 33/103, 22/69, 11/34 |
| Three complex modes | 8 | 1056 | 2172, 2064, 2148, 2040 | 88/181, 22/43, 88/179, 44/85 |

The strengths are the [R96 preparation values](../../R96/Exchange/README.md) for charges and twice-spins $(2,0),(4,0),(2,2),(4,2)$, respectively. Put $x=\xi_G$, $a=\xi_G-\xi_A$ and $b=\xi_G-\xi_B$. Then $\xi_{AB}=x-a-b$. A calibrated change detector gives
$$
q_s=O/\xi_s,\qquad
\frac{1/q_G-1/q_A}{1/q_G-1/q_B}=\frac ab .
$$

## 3 · Unknown losses and a second way to check the apparatus

Let $u,v$ be the probabilities of reporting an accepted positive on unchanged and changed occupied tags. Let $w,z$ be the corresponding probabilities of any accepted result. Require $0\le u\le w\le1$, $0\le v\le z\le1$ and $uz-vw\ne0$. Exclude blanks and use the same channel on every preparation. Among accepted records,
$$
y_s=\frac{u(\xi_s-O)+vO}{w(\xi_s-O)+zO}.
$$
This is fractional linear with determinant $O(uz-vw)$. The [Lean comparison](Label.lean) starts with four arbitrary positive occupancies and cancels them inside this detector model. With the original mass $m=M_G^->0$ and fractions $\rho_s^\pm=m/[m+(\Omega_G\pm\Omega_s)/2]$ set
$$
H_s=(1/\rho_s^--1)(1/\rho_s^+-1)=\frac{\Omega_G^2-\Omega_s^2}{4m^2}.
$$
Since $\Omega_G^2-\Omega_s^2=4g^2(\xi_G-\xi_s)$, for nonzero coupling

```math
\boxed{\frac{(y_G-y_A)(y_B-y_{AB})}{(y_G-y_B)(y_A-y_{AB})}
=\left(\frac{H_A}{H_B}\right)^2
=\left(\frac ab\right)^2
=\begin{cases}9/4& d=4,\\81/4&d=3.\end{cases}}
```

The raw cross ratio is meaningful only with positive acceptance and distinct readings in its denominator. The external reconstruction needs the same assigned levels, with the radiative and kinematic assumptions in [Lines](../../R96/Lines/README.md). These measurements can be made in separate repetitions. A sharp tag reading need not preserve energy or coherence.

This also removes the clock from the R96 equal-strength control. Keep odd channels fixed and vary squared central and spin gains $\eta_t,\eta_x>0$. In the real branch compare $(4,2)$ with $(0,4)$, in the complex branch $(4,0)$ with $(0,6)$. The differences of $\xi$ are $-32(\eta_t-\eta_x)$ and $-144(\eta_t-\eta_x)$ respectively. The conditional detector is injective. Within this family, equal conditional readings for the pair are therefore equivalent to equal gains even at different sampling times. See [Alias](../Alias/README.md) for a different repeat test.

## 4 · A physical cost and two failures

A zero yield gives no conditional estimate. With independent preparation and constant mean occupancy $p>0$, gathering $n$ occupied records takes $n/p$ attempts on average. At $p=0$ the protocol never finishes. Record every blank and report yield.

For a limited decision between the **two specified ideal devices**, the calibrated $G$ fractions differ by $88/181-6/19$. Classifying their sample mean at the midpoint gives worst-case one-sided error at most $\exp[-n(88/181-6/19)^2/2]$ by [Hoeffding's bound](https://doi.org/10.1080/01621459.1963.10500830). Thus 318 independent occupied records suffice for a 1% upper bound. This single-setting decision neither estimates the cross ratio nor tests the external comparison. The blind four-setting comparison can be poorly conditioned.

* Allow 1% of blanks to be counted as unchanged. With occupancies $1/5,2/5,3/5,4/5$ the measured cross ratios become 0.778 and 3.991. The invariant fails.
* Split the occupied energies for changed and unchanged channels. A three-state example at $g=0.02$ with detunings $1.12,1$ shifts the real $G$ fraction from 0.315 to 0.287 between times 0.5 and 2 in units with $\hbar=1$.

The finite calculation checks the local operators, sums and bright blocks. Lean checks scalar weight identities, conditioning and the cross-ratio link to mass fractions. The underlying Hamiltonian, neutral preparations, common record access and external model remain physical assumptions. The [stationary route](../Still/README.md) provides further constraints and the [finite response theorem](../Limit/README.md) explains why reading the right variable matters.

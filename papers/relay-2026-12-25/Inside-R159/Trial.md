# Six readings in a room of thirty sites

**R159 · Synthetic trial with full contact dynamics**

[Paper](README.md) · [Interactive comparison](index.html) · [Code](trial.py) · [Results](trial.txt)

Can an observer reject a proposed law using a clock whose rate might change from one momentum setting to another? In this example yes, provided two readings at each setting use the same clock and the phase branch is known.

## Build the test without assuming the answer

Two positions $x,y$ move on a 30-site ring. The target has two internal states. For each of two specimens labelled $m=1,2$, use the on-site matrix $mZ+X$ in Pauli notation and hopping $|x,0\rangle\to|x+1,1\rangle$ with amplitude $-1$ plus its adjoint. The spectator hops one step either way with amplitude $1/8$. At $x=y$ add $(4+m)Z$ to the target. This interaction would shift the two readings differently.

Prepare the spectator at $y=0$. Use the two equal-block packets of the [main paper](README.md) on $x=5,\ldots,22$, with the sign change after nine sites in the second packet. Use phases $k=n\pi/3$ for $n=0,1,2$. Each phase is a permitted label. Start the target spin and an idle tag in $(|00\rangle+|11\rangle)/\sqrt2$. After time $1/2$, project onto this same pair state, summing over both positions. Use $3/2$ of the first probability minus $1/2$ of the second.

Contact is at least five hops away. The target hopping pairs disjoint basis states, so $J_A=1$. The spectator adds at most $1/4$. Set $J=5/4$ and use order nine. The difference from the free probability at the desired phase is bounded by

$$
\frac{2(5/4)^{10}+1}{10!}<0.000005409 .
$$

The free target matrix and its half splitting are

```math
h_m(k)=\begin{pmatrix}m&1-e^{ik}\\1-e^{-ik}&-m\end{pmatrix},\qquad
E_m(k)=\sqrt{m^2+4\sin^2(k/2)} .
```

The return probability is $`|\mathrm{Tr}\, e^{-ith_m}/2|^2=\cos^2(t E_m)`$. Any scalar offset is invisible. The full calculation in [trial.py](trial.py) instead propagates through the contact region to verify the comparison. It uses integer powers of eight times the full Hamiltonian, amplitudes in the basis $1,z,i,iz$ with $z=e^{i\pi/3}$, and a rational enclosure of $\sqrt3$ on squaring. The largest absolute row sum of the Hamiltonian is at most 11. At order 44 the vector error is at most $e=(11/2)^{45}/45!$ by the unitary Taylor remainder. The probability allowance is $(2+e)e$. This computational error and the degree-nine physical transfer budget are separate.

## Put a rival law at risk

Let $p_{m,n}$ denote the free probabilities compatible with the combined readings and their total error. The law under test assumes two coherent doublets of the measured kind, a calibrated Bell return, and

$$
E_m(n)^2=a_m+\rho n^2,\qquad a_2>a_1>0.
$$

It can have different scalar energy centers. The duration $t_n$ can change by setting, provided it is shared between the specimens. On the independently established branch $0<2t_n E_m(n)<\pi$, form

$$
\alpha_{m,n}=\arccos(2p_{m,n}-1),\qquad
T_n=\frac{\alpha_{1,n}^2}{\alpha_{2,n}^2-\alpha_{1,n}^2}.
$$

Then $T_n=(a_1+\rho n^2)/(a_2-a_1)$, forcing $T_2-4T_1+3T_0=0$. In the constructed free example the three values are $1/3,2/3,4/3$ and the contrast is $-1/3$. Allowing a distinct clock per specimen, arbitrary phase wrapping or a different assignment of the additive step would change the question.

| Total absolute tolerance on each of six combined probabilities | Outward upper bound on the contrast |
|---|---|
| 0.005 | −0.087557 |
| 0.006 | −0.037937 |
| 0.007 | +0.011870 |

The code encloses squared phases by bisection using alternating rational bounds on cosine. For each interval it checks the denominator stays positive and uses monotonicity at the endpoints. The first two rows exclude zero. The last upper bound alone gives no exclusion. This tests one necessary relation.

**Sampling example.** The signed single-shot range has length two. At 500,000 independent randomized shots per combined setting, Hoeffding and a union bound give simultaneous error at most 0.0047 with failure probability at most $12\exp(-500000(0.0047)^2/2)<0.05$. Adding 0.001 for other bounded systematic error, the transfer bound and printed rounding stays within 0.006. A real exclusion would need to rerun the interval check around the actual estimates and justify those allowances for every eligible rival. This calculation gives coverage conditional on the assumptions. It does not guarantee the experiment will reject or establish statistical power. All inputs here are synthetic.

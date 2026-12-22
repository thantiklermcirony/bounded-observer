[All studies](../../ORDER.md) · [Original source](../../collection/Physical-Reader/Packets.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much energy must the receiver bring?

[Guide](README.md) · [Collector](Receiver.md) · [Calculation](../../collection/Physical-Reader/receiver.py) · [Output](../../collection/Physical-Reader/receiver.txt) · [Initial geometry](Load.md)

The two massive probes can attain the [joint reading limit](Joint.md). The vacuum of these probes is very far from that limit. Reaching it costs about **$`1.926\times10^8\,\hbar c/R`$** for this choice of fields, switch, averaging and gain. We give a construction and a lower bound that even allows non-Gaussian preparations and additional populated modes. These refer to **incoming** free probe energy above vacuum. A running device has a separate [work budget](Budget.md).

## 1. Two wave packets suffice to attain the variance

Use [the receiver's units](Receiver.md) with $R=c=\hbar=1$. For a real radial test $F$ define the one-particle vector

```math
 n_F(k)=\frac{k}{2\pi\sqrt{\omega}}\int e^{i\omega t}\widehat F(t,k)\,dt,\qquad
 \widehat F(t,k)=4\pi\int r^2\frac{\sin kr}{kr}F(t,r)\,dr,
 \qquad \omega=\sqrt{k^2+m^2}.
```

Use $k>0$, measure $dk$ and direct sum over species. With annihilation antilinear, $\phi(F)=a(n_F)+a^\dagger(n_F)$ has vacuum variance $`\|n_F\|^2`$. Its commutator with another test is $2i$ times the imaginary part of their inner product, conjugate-linear on the left.

Apply this to either ordered pair in equation (2) of [Receiver](Receiver.md). The signal has $m=0$ and test functions $f_j$. The probe pair uses $m=2/3$ and tests $\delta_{ij}H+g_i u_j$ for species $i$. Denote the commutator by $i\sigma C$, with $\sigma=+1$ for the signal, $-1$ for the probes and $C>0$. The spatial smoothness of the terminal test and the smooth compact interactions give finite frequency moments. Choose an orthonormal basis of the two packets so that
$$
 n_1=s e_1,\quad n_2=(\tau+i\sigma\delta)e_1+b e_2,\qquad
 s>0,\quad b\ge0,\quad \delta=C/(2s).
$$
In this basis the two observables are $`\sqrt2\,sQ_1`$ and $\sqrt2(\tau Q_1+\sigma\delta P_1+bQ_2)$, using $[Q_i,P_j]=i\delta_{ij}$. If $b=0$ a spectator mode can be used.

From vacuum quadratures with variance $1/2$ take

```math
 Q=D^{1/2}Q_0,\quad P=D^{-1/2}P_0+S Q,\qquad
 D=\mathrm{diag}\left(\frac{\delta}{s},\frac{\delta}{\sqrt{\delta^2+b^2}}\right),
 \quad S=-\frac{\sigma}{\delta}\begin{pmatrix}\tau&b\\b&0\end{pmatrix}.
```

This is canonical because $S$ is symmetric. In the second observable the position terms cancel. What remains is $`\sigma\sqrt{2s\delta}\,P_{01}`$, paired with $`\sqrt{2s\delta}\,Q_{01}`$. Both variances are $C/2$ with zero symmetrized cross covariance. For independent signal and probe preparations each **combined** record has variance $C$. The record pair commutes and has a joint Gaussian law. Independence between the two probe species is unnecessary.

A displacement of the two signal positions can set each output mean to either sign of $\sqrt C$ for the nondegenerate packets here. We use both positive for the [stress test](Load.md). Dividing the readout by $\sqrt C$ gives the one-standard-deviation alternatives used in [the memory calculation](Memory.md).

## 2. A lower bound without a Gaussian assumption

Take centred probe noises $N_1,N_2$ at the specified variance $C/2$ each. Write
$$
 A=(n_1+i n_2)/\sqrt{2C},\quad B_0=(n_1-i n_2)/\sqrt{2C},
 \quad d=(N_1-iN_2)/\sqrt{2C}=a(A)+a^\dagger(B_0).
$$
Then $[d,d^\dagger]=1$ and $\langle d^\dagger d\rangle=0$. On a purification $\Psi$, $d\Psi=0$ and $d^\dagger\Psi$ has norm one. Let $\langle a^\dagger(y)a(y)\rangle=y^\dagger\Gamma y$. Taking overlaps of $a(y)\Psi$ and $a^\dagger(y)\Psi$ with $d^\dagger\Psi$ and using their commutators with $d$ gives
$$
 \Gamma\succeq B_0 B_0^\dagger,\qquad \Gamma+I\succeq A A^\dagger .
$$
These inequalities also follow as quadratic forms by Cauchy–Schwarz with finite second moments. Choose $z=\omega A/\sqrt{A^\dagger\omega A}$. Then $zz^\dagger\preceq\omega$ by weighted Cauchy–Schwarz. In the trace against $\Gamma-B_0 B_0^\dagger\succeq0$, replace $\omega$ by $zz^\dagger$ for a lower bound, then apply the second inequality. The result is

```math
 \boxed{E=\mathrm{tr}(\omega\Gamma)
 \ \ge\ B_0^\dagger\omega B_0 + A^\dagger\omega A
         -|B_0^\dagger z|^2-\|z\|^2 .}
```

This covers the free Fock representation with finite excitation energy, even if other modes are correlated with the two packets. To see that the construction minimizes the **particle count** at saturation, use weight one in the same argument. The bound becomes $`2\|B_0\|^2-|B_0^\dagger A|^2/\|A\|^2`$. A stronger choice is to project the residual trace onto the positive eigenspace of $A A^\dagger-B_0 B_0^\dagger-I$ instead. Its single possible positive eigenvalue is $(\sqrt{1+b^2/\delta^2}-1)/2$. Adding $`\|B_0\|^2`$ gives the count below. The frequency-weighted minimum can differ.

## 3. Compare a prepared state with the bound

For this centred construction the matrix $n_{ij}=\langle a_i^\dagger a_j\rangle$ and energy are
$$
 n=\tfrac14(D+SDS+D^{-1}-2I+i(DS-SD)),\qquad
 E=\sum_{ij} W_{ij}n_{ij},\qquad W_{ij}=\langle e_i,\omega e_j\rangle.
$$
For displacement add $\overline{\alpha_i}\alpha_j$ to $n_{ij}$ with $\alpha=(\bar Q+i\bar P)/\sqrt2$, bars on quadratures denoting means. Other modes are in vacuum. The two-packet formulas give $`\mathrm{tr}\,n=\|B_0\|^2+(\sqrt{1+b^2/\delta^2}-1)/2`$ for the centred probes.

| Probe diagnostic on the 108 by 216 per-unit grid | Value |
|---|---:|
| Vacuum variance, first reading | 739372.10 |
| Added variance per reading after preparation | 0.03778984 |
| Mean incoming particle number | $1.9565\times10^7$ |
| Lower energy witness | 192604096.28 |
| Constructed energy | 192604098.98 |

The gap of 2.70 compares two calculations **on the same discretization**. Changing the grid in [the second replay](../../collection/Physical-Reader/loadtest.txt) changes the energy by more than that gap. There is no interval certification of the continuum energy here. For the signal, [Joint, section 6](Joint.md) instead minimizes energy with the packet frequencies included. Its 1.043002 value is for a centred input. The preparation used in the load test costs about 1.075 before adding the displacement and 2.747 after it.

The bound assumes exact noise saturation, the specified receiver and ordinary free incoming energies. Different controls, a different gain, allowance for bias or a different task can change the expense. The preparation can extend outside the collecting ball. Its production and delivery have yet to be modelled.

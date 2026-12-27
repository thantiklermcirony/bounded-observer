# What one reference orbital can distinguish

**Daniel John Murray · The Bounded Observer · R258 · Research draft**

[Guide](README.md) · [Code](Code.md) · [Extension](Extension.md) · [Calculation](probe.py)

At a special setting of three loops, a response can wind around a zero-energy particle level or around a cancellation in a gapped system. A local repulsion can even keep the ground record of the first model at all nearby regular settings while blocking charge transfer. Here one additional orbital distinguishes the first model from both rivals using a static energy difference. The combined particle number stays fixed. The price is access to a particular physical coupling.

## 1 · Energy drop at fixed total number

Add a zero-energy fermionic reference orbital $d$ next to one normalized host orbital $c$. Fix the joint number and take

$$
H(\lambda)=H_{\rm host}+\lambda V,\qquad V=d^\dagger c+c^\dagger d,\qquad
s=E(0)-E(\lambda).
$$

The host conserves number. The reference is decoupled at zero link strength. The same energy origin is used in both settings, including any cost of operating the link. Here $E$ is the lowest energy in the fixed joint sector. The operator $V$ only connects the two reference occupations, and its norm is at most one because $V^2$ projects onto single occupation of the two linked orbitals.

Let $\delta\geq0$ be the difference between the two uncoupled sector minima, higher minus lower. For a unit vector with component norms $a,b$ in that order of increasing energy, its energy above $E(0)$ is at least $\delta b^2-2|\lambda|ab$. Minimizing this two-dimensional form and testing an uncoupled ground vector gives

$$
0\le s\le\frac{\sqrt{\delta^2+4\lambda^2}-\delta}{2},
\qquad \delta\le\frac{\lambda^2}{s}-s\quad(s>0).
$$

This bound is independent of the size of the host. If a sequence of calibrated probes gives $s\geq b_0|\lambda|$ for a fixed $b_0>0$ as $|\lambda|\to0$, then $\delta\leq (1/b_0-b_0)|\lambda|$. Conversely, if the sectors tie and their ground vectors have link matrix element of magnitude $u$, the two-vector variational test gives $s\geq u|\lambda|$. A dark transition can evade the probe.

## 2 · Three explicit hosts

Use the undelayed sixteen-orbital matrices in [graph.py](graph.py), with each loop phase 0 or $\pi$. The reference couples to the first port orbital $U_1$. The total logical number is **two**. For clarity the seven-site Hamiltonians have one hub with pairs $U,V_{\rm hub}$ and three outer pairs of two-orbital sites. The following block formulas give the estimates directly.

Write $j=1,2,3$ for the axes $x,y,z$, $d_j=2,5,8$ respectively, $g_j^2=(d_j^2-1)/32$ and $b=15/16$. Use the two-dimensional identity for $I$. Set

```math
R_j=\begin{pmatrix}0&e^{i\phi_j}I\\ e^{-i\phi_j}I&0\end{pmatrix},\quad
D=\bigoplus_j(d_j I_4+R_j),\quad
W_{pj}=g_j[I,\ i(1-2p)\sigma_j],\quad W_p=[W_{p1},W_{p2},W_{p3}],
```

```math
h_p=\begin{pmatrix}pI&I&0\\ I&(b+p)I&W_p\\0&W_p^\dagger&D\end{pmatrix}.
```

At all eight corners $R_j^2=I_4$ and $W_{pj}R_j W_{pj}^\dagger=0$. Thus $D\ge I$ and $W_pD^{-1}W_p^\dagger=bI$. Eliminating $D$ leaves the hub matrix with rows $(pI,I)$ and $(I,pI)$.

**Pole host.** The free Hamiltonian $d\Gamma(h_1)$ has two one-particle zero modes and all other levels positive. A zero vector has components $(-v,v,-D^{-1}W_1^\dagger v)$. Its squared norm is $`\|v\|^2/w`$ where

$$
w=\left(2+\sum_j\frac{d_j^2+1}{16(d_j^2-1)}\right)^{-1}=0.447155373\ldots .
$$

The projection of $U_1$ into the kernel has squared norm $w$. Fill both zero modes. Moving one particle to the reference with $d^\dagger c$ produces a vector of norm $\sqrt w$ in the other ground space. Hence $s\geq\sqrt w|\lambda|$.

**Zero host.** For $d\Gamma(h_0)$ the hub matrix after elimination is its own inverse and has two negative levels. The full matrix has the same negative count by congruence. The inverse triangular factors in block elimination have norms at most $`1+\|W_0D^{-1}\|`$, with

```math
\|W_0D^{-1}\|^2\leq\sum_j\frac{d_j+1}{16(d_j-1)}<0.61^2 .
```

Therefore $`\|h_0^{-1}\|<(1.61)^2<3`$. Moving one particle from the two filled negative levels to the reference costs more than $1/3$. The drop obeys $s\leq3\lambda^2$.

**Repulsive host.** Take $d\Gamma(h_1)+n_{U_1}n_{U_2}-(N_{\rm host}-1)/64$. The chemical term counts the host only. With one reference particle the lowest energy is zero. With both particles on the host the free ground line is the wedge $\ell$ of the two zero modes. All other free two-particle levels are at least 1, since restricting $h_1$ to $v=0$ gives $I\oplus D\ge I$ and interlacing gives $e_3\ge1$. The repulsion is the projector onto the pair $f$ occupying both port orbitals. The determinant of the port projection gives $|\langle f,\ell\rangle|^2=w^2$. Before the chemical shift the operator is bounded below by $I-|\ell\rangle\langle\ell|+|f\rangle\langle f|$, whose minimum eigenvalue is $1-\sqrt{1-w^2}$. Hence $\delta\geq1-\sqrt{1-w^2}-1/64>1/64$ and $s\leq64\lambda^2$.

## 3 · A finite tolerance

At $|\lambda|=1/256$ the pole drop is at least $0.00261209$ and both rival drops are at most $0.0009765625$. Allow link magnitude error $1/4096$ and absolute error $0.0006$ on the **difference** of ground energies. Then

$$
64(17/4096)^2+0.0006
<0.0018<
\sqrt w(15/4096)-0.0006 .
$$

The threshold $0.0018$ separates the pole case from both rivals at every corner. The [program](probe.py) tests the nominal link and both extremes. It compares [exterior-square matrices](transfer.py) with a direct fermion occupation calculation on all 136 two-particle states and checks the free energies against the one-particle sums.

The bounds presume correct reference energy, model, twist setting and ground-state preparation. Any unaccounted energy offset can spoil the test. One finite reading does not certify a zero gap among arbitrary Hamiltonians.

## 4 · Can an apparatus implement the link?

In the [encoding](Code.md), a local occupation $m_i$ has auxiliary charge $p_i=3m_i$. Place the reference on a separate neighbouring vertex with one orbital, keeping the four-orbital hub intact. Encode it by the same rule. Moving one logical particle changes the two endpoint charges by three units each in opposite directions. The energy test survives an exact isometry if both link settings act as the specified logical Hamiltonians on the code and the measured ground energies are those of this subspace. Measuring the lowest energy in the entire physical system also requires control of competing states outside the code.

Suppose instead that every physical term changes each local **integer** charge by at most one unit, with no cyclic wrap. On the code no such term can change any occupation. There is a quantitative bound even during an excursion outside it. In units $\hbar=1$ put

```math
M_i=\left\lfloor\frac{p_i+1}{3}\right\rfloor,\qquad
D_i=\mathbf 1_{\{p_i\notin3\mathbb Z\}},\qquad
J_i(t)=\sum_{X\ni i}\|H_X(t)\|.
```

For $H=\sum_X H_X$ with Hermitian terms let $P_r$ project onto local charge $r$. A unit step changes $M_i$ only across $3m+1\leftrightarrow3m+2$. Define

$$
A_i=\sum_m P_{3m+2}H P_{3m+1}.
$$

The blocks have mutually orthogonal domains and ranges. Their collective domain and range are also orthogonal. Therefore $i[H,M_i]=i(A_i^\dagger-A_i)$ has norm $`\|A_i\|\leq J_i`$ and is supported on $D_i$ on both sides. For any unitary evolution generated by these terms,

```math
|\langle M_i\rangle_T-\langle M_i\rangle_0|
\leq\int_0^T\|A_i(t)\|\langle D_i\rangle_t\,dt
\leq\int_0^T J_i(t)\langle D_i\rangle_t\,dt .
```

This charges the actual time spent between the allowed multiples of three. For an exact transfer in time $T$ with $J_i(t)\le J$ the mean probability of those intermediate charges is at least $1/(JT)$. Extra errors that keep the charge divisible by three are invisible to $D_i$.

**Check.** Two sites have charges $(x,3-x)$ for $x=0,1,2,3$. Take a real hopping chain on these four states with off-diagonal entries $\sqrt3,2,\sqrt3$. Starting at zero, the distribution of $x$ is binomial with three trials and success probability $\sin^2 t$, by restricting three independent bit rotations to their permutation-symmetric subspace. At $\pi/2$ the transfer is complete. The defect probability is $3\sin^2 t\cos^2 t$ with integral $3\pi/16$. Here $`\|A_i\|=2`$, giving $1\le3\pi/8$. The instantaneous bound is attained at $\pi/4$ even though both endpoints are defect-free.

This is a restriction on available Hamiltonian matrix elements and their strength. Direct three-unit transfers bypass it. The examples establish consequences of specified apparatus assumptions. They do not establish which charges, transitions or particles occur in nature.

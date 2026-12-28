# Count all the oscillators

**Daniel John Murray · Bounded Observer · R317 · Numerical check**

[Guide](README.md) · [Coupled model](Coupled.md) · [Replay](spectrum.py) · [Results](spectrum.txt)

Changing the resonance can reverse the mixed response to a clock and a longitudinal squeeze. **It leaves the pure spatial response unchanged.** On the four-site-per-axis cube the longitudinal mixed coefficient moves from $0.31695341$ without the resonators to $0.06695341$ at $\Omega=1/2$ and $-0.68304659$ at $\Omega=2$. The shear coefficient stays at $-0.29570821$. The calculation retains every local oscillator, including those on faces where the lapse is constant.

## Direct frequency calculation

Let $V=L^3$ and vary a single amplitude $t$ along $(P,x,y,z)$, with $N=1+tPf$ and $a_i=1-tq_i f$ for $q=(x,y,z)$. Use $f=\sqrt2\cos(2\pi n_1/L)$ and repeat separately with $f=1$. For each link or face let $\ell_i=\bar a_i^2/\prod_j\bar a_j$ using arithmetic means on its vertices. Normalize the inverse vertex volumes on the cell to probabilities $p_v$ and put $\mu=\sum_v p_vN_v$. The bare multipliers are $\ell_i\mu$.

Build the real periodic curl $C$ by forward differences. Use its nonzero right singular vectors as columns of $W$ for **both** canonical link variables. Then $B=CW$ maps the $2(V-1)$ transverse coordinates to the $3V$ face variables. The bare kinetic and stiffness matrices are

```math
 T_b=W^\top\mathrm{diag}(\ell\mu)_{\rm links}W,\qquad
 K_b=B^\top\mathrm{diag}(\ell\mu)_{\rm faces}B .
```

At every face reflect the first basis vector to $\sqrt p$ with a Householder matrix $O$. Split $O^\top\mathrm{diag}(N_v)O$ into $\mu$, cross column $d$ and lower block $M$. The code checks the static identity $\mu-d^\top M^{-1}d=(\sum_v p_v/N_v)^{-1}$ but retains the dynamical modes in the spectrum.

Write $Y=\Omega Q$ and $Z=\Pi$ for canonical pairs $[Q_r,\Pi_s]=i\delta_{rs}$. With $\mathcal M$ the direct sum of the face blocks, the full matrices are

```math
 T=T_b\oplus\mathcal M,\qquad
 K=\begin{pmatrix}K_b&G^\top\\G&\Omega^2\mathcal M\end{pmatrix},
 \qquad G_{F,r;j}=\Omega\sqrt{\ell_F}\,d_{F,r} B_{F,j}.
```

For $T=RR^\top$ the frequencies are the positive square roots of the eigenvalues of $R^\top K R$. Half their sum divided by $V$ gives the absolute vacuum energy per vertex. At zero source the code checks the entire list against two copies of the nonzero lattice frequencies $\omega=2\sqrt{\sum_i\sin^2(\pi n_i/L)}$ and $9V$ further frequencies $\Omega$. The latter add $9\Omega/2$ per vertex. At $L=4,\Omega=2$ degeneracies occur between the two families.

## Two extractions of the response

First take Taylor coefficients of the **matrices** above. Write $S=(TK)^{1/2}$ with the positive spectrum branch, $S_0=\mathrm{diag}(\nu_i)$ in the flat singular basis. The trace gives the same sum of frequencies by similarity. Matching powers of $t$ in $S^2=TK$ gives

```math
 (S_1)_{ij}=\frac{(T_1)_{ij}\nu_j^2+(K_1)_{ij}}{\nu_i+\nu_j},
 \qquad
 (S_2)_{ii}=\frac{(T_2)_{ii}\nu_i^2+(K_2)_{ii}
 +(T_1 K_1-S_1^2)_{ii}}{2\nu_i}.
```

No division by a frequency difference occurs. In particular the face rotation depends on the squeeze. Its derivative enters the second-order block through $O_1^\top\mathrm{diag}(Pf_v)O_0$ and its transpose. Only diagonal entries of $T_2,K_2$ are required. Take $\Delta E_2$ as the wave value of $\mathrm{tr}(S_2)/(2V)$ minus its own uniform value in each model.

Second, diagonalize the finite-source matrices directly. If $F(t)$ is the absolute energy per vertex, use $D(h)=[F(h)+F(-h)-2F(0)]/(2h^2)$ and $[4D(h/2)-D(h)]/3$ with $h=1/128$. The separate wave, uniform and subtracted fits agree with their Taylor coefficients within $5\times10^{-8}$ for the four directions in the direct calculation. This tolerance is a numerical check, without a certified rounding bound.

## What was tested

The prediction is used only after extracting the two energies. For $g=\sin^2(\pi/L)$ it gives

$$
 \Delta E_2^{\rm full}-\Delta E_2^{\rm bare}
 =-g\left[\Omega P(x+y+z)+
 \frac{P^2}{3V}\sum_{n}\frac{\omega_n\Omega}{\omega_n+\Omega}\right].
$$

The momentum average includes zero. The four diagonal terms, six mixed terms and four combined directions pass with absolute tolerance $3\times10^{-11}$ at $L=3,4$ and $\Omega=1/2,2$. The largest calculation has 702 modes. The mixed coefficients use polarization by subtracting both single-direction values from the combined value, with no factor of one half.

In the log, **Piso** is the mixed term with $x=y=z$ and **P+iso** is the entire direction $(1,1,1,1)$. **Shear** uses $(0,0,1,-1)$ and **mix** uses $(3/4,-1/2,1/4,7/8)$. The direct tables show wave energies at $+1/128$ and fitted subtracted quadratic coefficients.

One consequence is that the combination of the longitudinal mixed coefficient minus one third of the isotropic mixed coefficient is independent of $\Omega$. It is about $-0.07535731$ on the four-site-per-axis cube. With $P=0$, the face matrix is the identity at every amplitude, so all added modes have constant energy and the spatial responses agree exactly. This tests a specified finite Hamiltonian. It provides no evidence that such resonators exist in nature.

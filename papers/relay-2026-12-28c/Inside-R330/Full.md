# Does the contrast survive the full fermion dynamics?

**R330 · Two-site calculation with all excited states retained**

[NumPy code](full.py) · [Saved output](full.txt)

A switch at one end of two chains can distinguish the two ground energies in this model. The probability of finding it in arm B is **0.00005627** with the natural energy difference and **0.99961452** after a compensating switch bias. The calculation evolves the full 200-dimensional state. It tests whether neglected excitations could undo the predicted contrast.

## Construct the fixed-number system

Set $\hbar=1$. For the two endpoint settings $`a,b\in\{0,1\}`$ use

```math
 L_{ab}=\begin{pmatrix}\sqrt{1+a}&0\\0&\sqrt{1+b}\\-1&1\end{pmatrix},
 \qquad
 h_{ab}=\begin{pmatrix}0&L_{ab}^\dagger\\L_{ab}&0\end{pmatrix},
 \qquad
 H_{ab}=\sum_{i,j}(h_{ab})_{ij}c_i^\dagger c_j .
```

There are five spinless fermion modes and exactly two particles per chain. The program enumerates the ten bit strings of weight two. For each hopping term it annihilates first, then creates, with the sign of each operation given by parity below its mode at that step. It diagonalizes the resulting matrix, checks all ten eigenvalues against pair sums of single-particle energies, and independently reconstructs the ground vector from Slater minors.

The one-body levels are the signed singular values of $L_{ab}$ and one zero. Filling both negatives gives a unique ground state in this number sector, with energy

```math
 E_{ab}=-\sqrt{4+a+b+2\sqrt{(2+a)(2+b)-1}} .
```

For independent copies use the Kronecker sum $H\boxplus G=H\otimes I+I\otimes G$. The two arms are $A=H_{00}\boxplus H_{11}$ and $B=H_{01}\boxplus H_{10}$. Both act on the same 100-dimensional space. The two copy numbers are conserved separately. No particle crosses between the copies. Denote the arm ground vectors by $u,v$.

| Quantity | Computed value |
| --- | ---: |
| $E_A$ | −6.146264369942 |
| $E_B$ | −6.155367074351 |
| $\Delta=E_A-E_B$ | 0.009102704409 |
| Absolute ground overlap $s$ | 0.987500080954 |
| Smaller excitation gap $\gamma$ | 1 |

## Put the switch at the right end

Use a fixed joint Hamiltonian during a run,

```math
 K_\delta=\begin{pmatrix} A-\delta I & gI\\ gI&B\end{pmatrix},\qquad
 g=\Delta/20,\qquad T=\pi/(2g).
```

The laboratory premise is that the two right ends and the switch are together. If $R$ is unit hopping between the right column mode and its on-site row mode, the matrices obey

```math
 B-A=(\sqrt 2-1)(R\otimes I-I\otimes R).
```

The Hamiltonian can be written as the common chain dynamics $I_2\otimes A$, the control $|B\rangle\langle B|\otimes(B-A)$, a switch flip and the local bias $-\delta|A\rangle\langle A|$. Thus the conditional coupling touches just the right hopping on each copy. The code checks this identity entry by entry and checks commutation of the difference with each left on-site hopping. Occupation-basis fermion signs are retained.

Prepare $|A\rangle\otimes u$ before turning on the coupling. Evolve without further control or intermediate readings. At $T=3451.273942987$ measure the switch alone. This includes every internal state in B. Leakage below means total probability outside the two-dimensional span of the two arm-labelled ground vectors. The last column shows what projecting onto that span **before** evolution would predict.

| Setting | Full probability in B | Leakage | Two-ground prediction |
| --- | ---: | ---: | ---: |
| Natural, $\delta=0$ | 0.000056271181 | $6.96\times10^{-9}$ | 0.000056264314 |
| Aligned, $\delta=\Delta$ | 0.999614519729 | $6.00\times10^{-9}$ | 0.999614523113 |
| Both left settings zero, no bias | 0.999649729113 | $6.29\times10^{-9}$ | 0.999649732571 |
| Incidence row switched off, no bias | 1 | below $10^{-28}$ | 1 |

The third run uses $H_{00}\boxplus H_{01}$ and $H_{01}\boxplus H_{00}$ with exactly the same right interaction. The fourth removes the link in both chains, leaving the zero mode in place. Each control uses the appropriate A ground state. The ground preparation and the long interrogation can both carry information from the left. This is not an instantaneous remote signalling protocol.

A separate check uses the smaller coupling $g=0.000078351841$ to the displayed precision and $T=20047.982370356$, obtained from a chain-length scale without inputting the exact contrast. With $\alpha=\mathrm{arcosh}(3/2)$ this choice is $g=0.8\exp(-4\alpha-1/\sinh\alpha)/(20\pi\sqrt 2)$. The natural and aligned probabilities are 0.000006660684 and 0.999614523008 respectively. Applying the aligning bias still requires knowing the contrast.

## Bounds that retain the excited states

In the natural run the distance of $E_A$ from the entire spectrum of B is $\Delta$, since the B excitation gap exceeds $2\Delta$. At every time the norm of $(K_0-E_A I)\psi$ equals its initial value $g$. Looking just at its B component and writing $p$ for the probability in B gives

```math
 \Delta\sqrt p\le g(1+\sqrt{1-p}).
```

Writing $\sqrt p=\sin\theta$ for $0\le\theta\le\pi/2$ gives $\tan(\theta/2)\le r=g/\Delta$. Thus $p\le(2r/(1+r^2))^2=0.00995019$ to the stated precision, for any read time at the first coupling.

In the aligned run let $P$ project onto the arm-labelled ground span and $Q=I-P$. The uncoupled operator shifted by the common ground energy has gap $\gamma$ on $Q$. Its action on the evolving state has norm at most $2g$, by the same conserved norm and removing the flip term. Thus $`\|Q\psi(t)\|\le2g/\gamma`$. The coupling from this complement into $P$ has norm $g\sqrt{1-s^2}$ because the two missed components lie in different arms. Integrating the projected Schrödinger equation, the norm error relative to evolution under $PK_\Delta P$ is at most $2Tg^2\sqrt{1-s^2}/\gamma$. In particular

```math
 p_B(T)\ \ge\
 \left[\max\left(0,\sin(\pi s/2)-\pi g\sqrt{1-s^2}/\gamma\right)\right]^2
 \ >\ 0.99916.
```

The bias changes the relative arm energy, which is observable under coherent transfer. Removing only a common energy origin changes neither probability. The program compares exponentiation with and without that common shift, checks state norms and conserved energy, and verifies both bounds.

Run **python -B full.py** with NumPy. The numbers are double-precision spectral calculations, with an exact finite Hamiltonian and no time stepping. Last digits can vary across numerical libraries. The model assumes a prepared fixed-number ground state, calibrated switch bias, ideal phase coherence and an accurate read time. It does not account for the work of preparation or demonstrate these conditions in a physical device.

The disconnected control gave residuals of 2.396 and 2.353 times $10^{-30}$ on different numerical runs. The replay checks that residual against $10^{-28}$ and reports the threshold for consistency. All other printed probabilities agreed.

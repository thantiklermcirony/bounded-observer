# A detector that decides when to stop

[R97 overview](../README.md) · [R96 exchange](../../R96/Exchange/README.md) · [R96 comparison](../../R96/Compare/README.md) · [Check](check.py) · [Replay](results.txt)

**An independent exponential timer is sufficient but unnecessary.** Two absorbing ports competing for a single excitation give the R96 ratio even when the system changes its own stopping rate. With two possible launches, three preparations of the exchange register suffice. Add two decaying reference bits and the same device can test a classical alternative and separate coherent coupling, detuning magnitude and dephasing, even with unknown fixed input and output label errors.

These statements concern exact ensemble probabilities in an autonomous open-system model. They require no time stamps. They do require physical state preparation, stable reservoirs and a way to latch a record.

## 1. From a first click to a fractional linear law

In one R96 sector let $\xi$ be the eigenvalue of $V^\dagger V$. The empty port $|0\rangle$ carries the chosen input $|s\rangle$ and the occupied port $|1\rangle$ carries $V|s\rangle/\sqrt{\xi}$. In frequency units with the common offset removed,

```math
H_\xi=\begin{pmatrix}0&g\sqrt{\xi}\\g\sqrt{\xi}&\delta\end{pmatrix}.
```

Here $\delta$ is the R96 detuning in frequency units. Put the two ports in a time-independent Markov environment with the following jump operators.

| Event | Operator |
|---|---|
| Latch the answer, then stop | $\sqrt{\alpha}\lvert D_0\rangle\langle 0\rvert,\quad\sqrt{\beta}\lvert D_1\rangle\langle 1\rvert$ |
| Unobserved switching | $\sqrt u\lvert1\rangle\langle0\rvert,\quad\sqrt d\lvert0\rangle\langle1\rvert$ |
| Pure dephasing | $`\sqrt{\phi/2}\,\sigma_z`$ on the active pair |

Use $\alpha,\beta>0$, $u,d,\phi\ge0$, and $g\ne0$. All rates are common across sectors. Each jump $L$ contributes $`L\rho L^\dagger-\{L^\dagger L,\rho\}/2`$. The sinks are orthogonal and absorbing. Even a single common latching jump equal to the sum of the two sink operators works, since the two recorded populations remain unchanged. The assumptions include preserving the sector label. The optional switches between ports act on the **normalized** image, requiring the partial isometry of $V$ rather than $V$ itself. Setting $u=d=0$ dispenses with that extra device.

Launch in one bare port. Before a latch the unnormalized populations $p_0,p_1$ have survival $S=p_0+p_1$ with

$$
-\dot S/S=(\alpha p_0+\beta p_1)/S,\qquad S(t)\le e^{-\min(\alpha,\beta)t}.
$$

Every trial eventually latches. For unequal rates, starting empty and developing any occupied population changes the hazard from its initial value $\alpha$. The waiting time is then genuinely nonexponential.

Optional references are two initially excited bits. Each relaxes to zero at unit rate independently while active. The latch freezes their values, and all rates below are in these units. Write $Y_z(j,i)$ for the **joint** probability of sink $j$ and the first $z$ named bits still excited on launch $i$, with $z=0,1,2$. There is no conditioning on survival of a bit. Omit both references to measure $Y_0$ alone. Independence until latching gives $`Y_z(j,i)=\kappa_j\int_0^\infty e^{-zt}p_j(t|i)\,dt`$ with $(\kappa_0,\kappa_1)=(\alpha,\beta)$.

Define

```math
K=\mathrm{diag}(\alpha,\beta),\quad
A=\begin{pmatrix}\alpha+u&-d\\-u&\beta+d\end{pmatrix},\quad
J=\begin{pmatrix}1&-1\\-1&1\end{pmatrix},\quad
\Gamma=\tfrac12(\alpha+\beta+u+d)+\phi .
```

The coherence obeys $\dot\rho_{01}=-(\Gamma-i\delta)\rho_{01}+ig\sqrt{\xi}(p_0-p_1)$. Its initial value is zero. The coherent flow into port 1 is $`2g\sqrt{\xi}\mathrm{Im}\,\rho_{01}`$. Taking the Laplace transform at real $z$ makes this flow $c_z\xi$ times the transformed population difference. The population equations therefore give

$$
\boxed{Y_z=K(A+zI+c_z\xi J)^{-1}},\qquad
c_z=\frac{2g^2(\Gamma+z)}{(\Gamma+z)^2+\delta^2}.
$$

In particular, the chance of latching 1 after an empty launch is

$$
p(\xi)=\frac{\beta(u+k)}{\alpha\beta+\alpha d+\beta u+(\alpha+\beta)k},\qquad k=c_0\xi .
$$

It increases, is flat, or decreases according to the sign of $\beta+d-u$. For $\alpha=\beta$ and $u=d=\phi=0$ this recovers independent exponential sampling. The fractional linear form persists far beyond that case because $J$ has rank one.

## 2. A statistic that survives even a flat empty-launch response

Use the R96 strengths $(\xi_G,\xi_A,\xi_B,\xi_{AB})=(x,x-a,x-b,x-a-b)$. For $u\ne\beta+d$, the usual four empty-launch readings give

$$
\frac{(p_G-p_A)(p_B-p_{AB})}{(p_G-p_B)(p_A-p_{AB})}=(a/b)^2
$$

by cancellation of the four denominators. A common affine response with nonzero gain preserves this equality.

**An alternative uses only three strengths.** Allow a second launch in the occupied bare port. Let $\widehat Y_z=D Y_z P$ with fixed invertible column-stochastic matrices $P,D$ for incoherent launch and sink confusion, respectively. They can be unknown. The reference bits are read faithfully. For each strength measure the signed change $q$ in the chance of reading 1 when switching nominal launch from 0 to 1. Since $\widehat Y_0$ has column sums one,

$$
q=\det\widehat Y_0,\qquad
q^{-1}=\frac{1+u/\alpha+d/\beta+(1/\alpha+1/\beta)c_0\xi}{\det D\det P}.
$$

Thus even if the first test is blind,

$$
\boxed{\frac{q_G^{-1}-q_A^{-1}}{q_G^{-1}-q_B^{-1}}=\frac ab},\qquad
q_G^{-1}+q_{AB}^{-1}=q_A^{-1}+q_B^{-1}.
$$

The predictions are $3/2$ and $9/2$ for the real and complex constructions, respectively. The fourth strength checks the rectangle. Each $q$ costs **two** launch settings. Preparing the normalized occupied state is a real extra requirement. If the same bare Hamiltonian governs the external measurement with readout couplings removed, the unsquared ratio also equals the R96 ratio of paired external gap products. A bath-induced shift that changes the sector dependence of that Hamiltonian needs a separate model.

## 3. What one reference can reveal

With calibrated sink labels, write $Z$ for the chance the first bit is still excited and $C$ for the chance of sink 1 **and** that bit still excited. Summing the two transformed population equations gives, for either launch,

$$
1=(1+1/\alpha)Z+(1/\beta-1/\alpha)C .
$$

For distinct values of $C$, the slope of $Z$ against $C$ vanishes exactly when $\alpha=\beta$. A stopping law independent of the preparation predicts constant $Z$. The nonzero slope is an observable sign of dependence if the reference really evolves independently. A constant $Z$ by itself cannot establish independence. In particular, using just one launch can leave $C$ constant.

## 4. Two reference bits separate a classical alternative

A time-homogeneous classical pair of active states with added symmetric switching rate $c_0\xi$ reproduces **every** unmarked count. It even reproduces the single-bit data if $\delta^2=\Gamma(\Gamma+1)$, since then $c_1=c_0$. For example $\Gamma=2$, $\delta^2=6$, $g^2=1/400$ gives $c_0=c_1=1/1000$ and $c_2=1/1100$.

More generally, consider the inverse matrices

$$
\widehat M_z(\xi)=\widehat Y_z(\xi)^{-1}
=P^{-1}(A+zI+c_z\xi J)K^{-1}D^{-1}
=O_z+\xi S_z .
$$

For **any** classical two-state time-homogeneous switching rates depending on $\xi$ but with common sink rates, the difference of the inverse matrices between two strengths is independent of $z$. The term $zP^{-1}K^{-1}D^{-1}$ cancels. Here that difference is proportional to $c_z$. Three distinct $z$ cannot give the same positive $c_z$, since fixing it gives a quadratic equation for $\Gamma+z$. Hence two bits distinguish these families without knowing the confusion matrices. Hidden classical states, nonstationary rates or coupled references lie outside this test. It is not a general witness of quantumness.

## 5. Recovering physical parameters without a clock dial

Now assume two distinct **known** strengths. Determine each slope $S_z$ and intercept $O_z$ by interpolation of the inverse matrices. Reserve the other strengths to check the fit. Put $L=O_1-O_0$ and require $O_2-O_0=2L$. The unknown input and output errors cancel in two traces because

$$
O_0 L^{-1}=P^{-1}AP,\qquad S_z L^{-1}=c_z P^{-1}JP.
$$

In particular $c_z=\mathrm{tr}(S_z L^{-1})/2$. Let $f_j=1/c_j$, $p=f_1-f_0$, $h=f_2-2f_1+f_0$. Then

$$
f_j=t(\Gamma+j)+v/(\Gamma+j),\quad
t=1/(2g^2)>0,\quad v=t\delta^2\ge0,\quad
h=\frac{2v}{\Gamma(\Gamma+1)(\Gamma+2)} .
$$

Eliminating $t,v$ gives

$$
2h\Gamma^2+(2p+5h)\Gamma+2h-2f_0=0 .
$$

Since $f_0>h$, for $h>0$ there is exactly one positive root. For $h=0$, $\Gamma=f_0/p$ with $p>0$. Recover

$$
t=p+h(\Gamma+2)/2,\quad v=h\Gamma(\Gamma+1)(\Gamma+2)/2,\quad
\phi=\Gamma-\tfrac12\mathrm{tr}(O_0 L^{-1}).
$$

This gives $g^2=1/(2t)$ and $\delta^2=v/t$ in reference units. The signs, absolute frequency scale and any common energy offset remain invisible. Positivity of recovered parameters and the full matrix equations must still be checked.

If the launches are calibrated ($P=I$), $L^{-1}=DK$. Its column sums recover $\alpha,\beta$, normalization recovers $D$, and $O_0L^{-1}=A$ gives $u,d$. With both errors unknown, the separate rates need not be identifiable. Take $(\alpha,\beta,u,d)=(2,1,1,1)$, $D=I$, $P$ symmetric with diagonal $4/5$ and off-diagonal $1/5$. Let $Q$ be symmetric with diagonal $9/10$ and off-diagonal $1/10$. Set

$$
A'=Q^{-1} A Q,\quad K'=\mathrm{diag}(19/10,11/10),\quad
P'=Q^{-1}P,\quad D'=K Q (K')^{-1}.
$$

The new errors are stochastic and invertible. The new rates are $(19/10,11/10,89/80,71/80)$. Because $Q$ commutes with $J$ and $`\mathrm{tr}\, A`$ is unchanged, every measured matrix agrees for every $\xi,z$ at the same $\phi,\delta^2,g^2$.

## 6. Failure controls and replay

[check.py](check.py) uses NumPy and SymPy. Run **python -B check.py** and compare with [results.txt](results.txt). It tests 30 exact fits, including a flat response and reversed detector gain, the two indistinguishable rate sets, and the classical alias. It separately integrates the full transient eight-state Lindblad generator by solving a 64-dimensional linear system for both launches at each R96 strength. The numerical test uses synthetic parameters in reference units.

For a failure control, replace each free reference jump by $\mathrm{diag}(1,2)\otimes |0\rangle\langle1|$ on the active port and that bit. The mark now acquires information about the port, feeding back on its coherence. A check for vanishing second differences of inverse column sums in $z$ still passes. The unmarked inverse rectangle fails, with maximum absolute row sum of the residual about $2.42\times10^{-5}$ in this example. A shared physical environment must implement the claimed jump structure. It does not guarantee independent reference bits.

This is an identifiability result, with potentially poor statistical conditioning. If each observed frequency is within $\epsilon$ of its population value, the reciprocal contrast error is at most $2\epsilon/(|q|(|q|-2\epsilon))$ when $|q|>2\epsilon$. Nearly singular confusion matrices, small changes between strengths and extrapolating to zero strength can make inversion costly. No experimental precision is claimed.

The process is autonomous **after launch**. A repeated apparatus could reset to fresh inputs after every completed latch and count answers per trial. Sampling the occupancy at arbitrary times can weight long trials differently. Preparing the reference bits, retaining the pointer, supplying a Markov reservoir and erasing the record are physical resources. This model establishes neither a closed finite perpetual clock nor a microscopic derivation of the reservoir.

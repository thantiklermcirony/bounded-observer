# A cheaper reading of a different physical effect

**Daniel John Murray · Bounded Observer · R383 · 29 December 2026**

[Lower bound](Volume.md) · [Fast field](Waves.md) · [Finite checks](turn.py) · [Output](turn.txt) · [Formal steps](Turn.lean) · [Axiom report](Turn-log.txt)

There are two ways to tell the fields apart. A balanced probe measures variations across the graph. An unbalanced one can also sense how easily the whole ordered background turns. For the original pin $h=2S/L^{11/2}$ that distinction changes the **optimal number of contacted sites** under the budgets in Volume. Balanced tests need order $L^3$. Unrestricted tests need order $L^{17/8}$, and we now attain it. This is a discriminator of the two prepared media. It is not evidence of wave propagation by itself.

## 1. The test

Use the fast and slow media of Parity, with $N=L^3$, $S=512$, $a=S(S+1)$ for the fast field. Choose **any** set of $M=\lceil L^{17/8}\rceil$ sites. For even $L\ge256$ set

$$
 b=90/L^3,\qquad T=L/2500,\qquad 0.9T\le t\le T.
$$

Prepare the two-word control superposition on those sites alone. Couple each chosen site by $-b Z_i^{\rm ctl} C_i$ and read the product of the control $X$ signs. Write $V=b\sum_{\rm chosen} C_i$. The negative parity probability is $`P_-=\|(\psi_+-\psi_-)/2\|^2`$ for the two evolutions with generators $H\mp V$. Both $b$ and $T$ are within the caps in Volume. There is no balanced-pattern assumption here.

In the slow field the covariance is bounded by $I/2$. Direct comparison with the unperturbed ground preparation gives $`P_-^{\rm slow}\le b^2T^2 M/2<2.7\,10^{-7}`$. For the fast field we show $P_-^{\rm fast}>0.02$. Thus in 230 independent runs one can decide fast on **one or more** negative parities. With ideal preparation and timing in the stated window, the two errors are respectively below $0.98^{230}<0.009594$ and $`230(2.7\,10^{-7})<0.000063`$. No individual trial is a certain identification.

## 2. Comparison to a collective rotation

Work in the fast medium with $K=H_h-E_0\ge0$. Use a purification $\Omega$ of the normalized ground projector. Write
$X_s=N^{-1/2}\sum\eta_iX_i$, $Z_s=N^{-1/2}\sum\eta_i Z_i$, $Y_u=N^{-1/2}\sum Y_i$. Put

$$
 \lambda=bM/\sqrt N,\qquad W=V-\lambda X_s,\qquad
 z_\pm(t)=e^{\pm i\lambda t X_s}\Omega .
$$

The weights in $W$ have zero sum and squared norm at most $b^2 M$. As $W$ commutes with $X_s$, the transverse bound in Volume gives
$`\|Wz_\pm(t)\|\le w=b\sqrt{231 LM}`$.
This bound uses only the variance on the original preparation. No estimate of the full operator norm of the omitted spatial variations is needed.

The energy in $\psi_\pm(t)=e^{-it(K\mp V)}\Omega$ satisfies $\langle K\rangle_{\psi_\pm}\le bMS$, since the initial driven mean is zero and the driven energy is conserved. Also $`\|[X_s,[K,X_s]]\|\le13a`$ by the bond calculation in Waves. The trial rotation has initial energy and energy derivative zero. Thus $\langle K\rangle_{z_\pm}\le13a(\lambda t)^2/2$ by Taylor's inequality.

For $`d(t)=\|\psi_\pm(t)-z_\pm(t)\|`$, differentiate the overlap. The $K$ term costs at most the geometric mean of these energies. In the $W$ term subtract $z_\pm$ from $\psi_\pm$ since the omitted expectation is real. At positive distance this gives

$$
 d(t)d'(t)\le A^2t+w d(t),\qquad
 A^2=\lambda\sqrt{13a/2}\sqrt{bMS}.
$$

Since $d(0)=0$, $d(t)\le(A+w)t$. Otherwise, after its last crossing of that line, its derivative would be at most $A+w$, a contradiction. This argument avoids differentiating the norm at a zero. It bounds both signs without assuming a spectral gap.

## 3. How different are the two ideal turns?

The uniform $Y_u$ susceptibility is at most $1/12$, by the reflection estimate on the staggered mode at eigenvalue 12. Its double commutator has expectation $h m$ because the exchange interaction commutes with the total $Y$ spin. The ground variance inequality and $m\le S$ give

```math
 \sigma=\|Y_u\Omega\|\le (h S/12)^{1/4}/\sqrt2
 \le 10.23 L^{-11/8}.
```

Take $\theta=\lambda t$ and $\alpha=\theta/\sqrt N$. Under the two rotations the $Y_u$ observables become $Y_u\cos\alpha\pm Z_s\sin\alpha$. Their means are $\pm m\sqrt N\sin\alpha$. The sum of the squared norms of $Y_u z_+$ and $Y_u z_-$ is at most $2(\sigma^2+S^2\theta^2)$ since cross terms cancel. Let $`r=\|z_+-z_-\|/2`$. Subtract the two expectations and apply Cauchy-Schwarz to obtain

```math
 2m\sqrt N\sin\alpha
 \le 2r\left(\|Y_u z_+\|+\|Y_u z_-\|\right)
 \le4 r\sqrt{\sigma^2+S^2\theta^2}.
```

The factor four matters. An earlier trial estimate lost a factor of two and failed a small-system test. The inequality above includes the full norm of the difference. With $m\ge0.99 S$ from Waves, $\sin\alpha/\alpha\ge0.999$ and $\theta\ge0.0324 L^{-11/8}$ this implies

$$
 r\ge\frac{0.99(0.999)S(0.0324)}
 {2\sqrt{10.23^2+S^2(0.0324)^2}}>0.42 .
$$

The angle estimate uses $\theta\le0.036(1.001)L^{-11/8}$, valid since $M\le1.001 L^{17/8}$. The control is weak but the initial uncertainty of the total $Y$ reading shrinks with the selecting field.

## 4. Finite threshold and interpretation

For $L\ge256$, substituting the same upper bound on $M$ gives $Tw<0.049$ and $TA<0.212$. The bounds decrease as $L^{-7/16}$ and $L^{-13/32}$ respectively, so checking the endpoint suffices. The slow bound decreases as $L^{-15/8}$. The triangle inequality gives

$$
 \sqrt{P_-^{\rm fast}}\ge r-T(w+A)>0.159 .
$$

At side 256 this uses 131,072 of 16,777,216 sites, exactly one in 128. The large example is an analytical guarantee. It was not simulated. The controls still require many coherently prepared sites, parity aggregation, calibration and an elapsed-time window. The smaller count is relative to the asymptotic volume cost of a balanced **fixed-contrast** test at the same caps. The bound is not a statement about the best finite prefactor at side 256.

The extra information comes from the constant component of the applied field. A balanced measurement removes it. The stronger pin in Volume also changes the answer. In the weakly pinned case the prepared orientation can be sensed even on times shorter than the characteristic time for the longest spatial pattern. There is no inference of an instantaneous communication channel or universal causal geometry. The initial state and the correlations of the controls are supplied.

The small-system checks compare actual controlled states, trial rotations, energy estimates, both signs, and 84 choices of time and contact set. The Lean module verifies the continuous comparison and the final threshold implication. The spin reduction, variance bounds and controlled readout remain written arguments.

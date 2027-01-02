# Can one contact spectrum predict motion at another momentum?

[Calculation](witness.py) · [Numerical record](witness.txt)

At one momentum, record the energies of a finite chain and how strongly the first site sees each one. If momentum changes only the first link, these data predict the contact response and the slopes of other energy levels at new momenta. A change one site deeper can evade every check of the first two moments while spoiling both predictions.

## What is held fixed

The wide-end chain has sites $d=1,\ldots,N$. At contact $d=1$ the diagonal is $v$. The first link is $H_{21}=a+m e^{-iK}$, its reverse is the complex conjugate, and later links are $a$. Put $r^2(K)=a^2+m^2+2am\cos K$. A change of phase on the contact site makes this link real and positive when $r>0$.

Let $T$ be the chain remaining after removing contact and $`t(z)=[(z-T)^{-1}]_{22}`$, using the original indices. Eliminate the tail coordinates from $(z-H)\psi=|1\rangle$. For nonreal $z$ the contact response $G_K(z)=\psi_1$ satisfies

$$
 G_K^{-1}=z-v-r^2(K)t(z).
$$

If $T$ is fixed and $r(K_0)>0$, then with $\rho=r^2(K)/r^2(K_0)$,

$$
 \frac1{G_K(z)}=(1-\rho)(z-v)+\frac{\rho}{G_{K_0}(z)} .
$$

One reference response at the same complex argument suffices for this prediction. Estimating a whole band requires more information.

## Predicting slopes before solving the new chain

For a normalized simple eigenstate $u$ at energy $E$, use the real positive first link. The first row gives $ru_2=(E-v)u_1$. Differentiating the eigenvalue gives

$$
 E'(K)=2r'(K)u_1u_2
      =\frac{2am\sin K}{r^2(K)}(v-E)|u_1|^2 .
$$

This uses a real eigenvector. The sign can differ between levels. For the linear example at $K=\pi/2$ the first two slopes are about $0.40958$ and $-0.30764$.

The script computes these forecasts from the **full reference spectrum**. In its eigenbasis let $D$ be the diagonal of reference energies and let $c$ contain the square roots of their contact weights, choosing eigenvector phases accordingly. Set $b=(D-vI)c$. Since $`c^*b=0`$, the contact-to-tail block and its adjoint sum to $`bc^*+cb^*`$. Thus the matrix

```math
 D+(\sqrt\rho-1)(bc^*+cb^*)
```

changes only that link in the physical basis. Its eigenvalues and squared overlaps with $c$ supply the slope formula. The finite tridiagonal chains here have nonzero links, so every eigenvector is visible at contact.

## A rival with identical calibration data

Add $\delta(K)=\tfrac12(1-\cos K)$ to the second diagonal entry. This leaves the entire reference at $K_0=0$ unchanged. At every $K$ the first two contact moments are still $v$ and $v^2+r^2(K)$. But the third moment rises by $r^2(K)\delta(K)$, exactly $17/8$ at $K=\pi/2$ for the parameters below. Three steps suffice to leave contact, use the altered diagonal and return.

The altered tail response is $t/(1-\delta t)$. Consequently the change in reciprocal contact response is $-r^2\delta t^2/(1-\delta t)$. The rival slope also has an extra term $`\tfrac12\sin K\,|u_2|^2`$ when evaluated with its own eigenstate. This term differs from the total forecast error because the rival's eigenstate and energy also change.

| Pull | Absolute response error | Extra term | Rival ground slope minus forecast |
|---|---:|---:|---:|
| $3d$ | 0.095820 | 0.104113 | 0.083546 |
| $7\log(1+d)$ | 0.096630 | 0.112745 | 0.093728 |
| $-14/(1+d)$ | 0.092611 | 0.136247 | 0.122207 |

The table uses $N=144$, $K=\pi/2$, $z=v+0.5i$, $a=2$ and $m=1/2$. The response error compares the complex values of $G$ directly.

## Replay

Run **python -B witness.py** with Python 3.11, NumPy and SciPy. The script generates reference predictions before evaluating six held-out momenta on chains of 16, 48 and 144 sites. Five nonreal arguments per momentum give 270 checks of both $G$ and $1/G$ against complex banded solves, each below $10^{-10}$ absolute error for the fixed tail. The lowest five levels give 270 independent five-point finite differences with step $0.001$. All reference slope predictions and all corrected rival slopes agree within $10^{-7}$.

These are deterministic finite-chain checks. The site cutoff limits separation. It does not cap the circumference of a folded ring. Neither a physical measurement nor a conclusion about infinite-time propagation follows from this calculation alone.

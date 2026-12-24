[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R102/Motion.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# What was the moving clock made of?

[Two tests for a clock](README.md) · [R101 calculation](https://github.com/thantiklermcirony/bounded-observer/blob/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101/Link/README.md) · [Numerical checks](../../../papers/observation-2026-12-24/Inside-R102/results.txt)

Two routes with opposite momentum meet at a detector. It records a port. Can a reader still tell the time? The preparation and the detector both matter.

## One cost for a previously written time

Suppose each recorded branch $r$ has one Kraus operator on the clock with diagonal effect, entries $p_{rj}$. Keep all the remaining state and the port flag. Within a branch different input levels still have orthogonal columns. The singular values of the first-moment operator are therefore $c_j\sqrt{p_{rj}p_{r,j+1}}$, with zero singular values added as needed. By the [score identity](README.md),

$$
S=\sum_j c_j\sum_r\sqrt{p_{rj}p_{r,j+1}}.
$$

Each adjacent pair pays its own loss of overlap between the two port distributions. With every weight positive, the best score survives exactly when the distributions are identical across all levels. The basis labels themselves are recoverable. A coherent exit with no irreversible flag would instead preserve the isometry and allow reversal. The record is part of the dynamics.

## Positive energy changes the result

R101 used the same spin component before evolving both momentum arms. Away from rest it contains both energy signs. In the corresponding two-component representation let $H_j^\pm=\pm k X + m_j Z$, $E_j=\sqrt{k^2+m_j^2}$ and $\mu_j=m_j/E_j$ with positive masses and $k>0$. Prepare the positive-energy spinors

```math
u_j^\pm=\begin{pmatrix}\sqrt{(1+\mu_j)/2}\\ \pm\sqrt{(1-\mu_j)/2}\end{pmatrix}.
```

Direct multiplication gives energy $E_j$ on both arms. The spinor overlap is $\mu_j$. Equal free propagation times give the same dynamical phase on each arm of a given mass. A balanced sum and difference readout with relative phase $\delta$ gives probabilities $(1\pm \mu_j\cos\delta)/2$. The previously written time is encoded in the **rest** ladder, and any known equal-arm propagation is included in the readout.

For $k^2=65/3$, the original R101 arm duration and the eight R101 weights, the [replay](../../../papers/observation-2026-12-24/Inside-R102/check.py) gives

| Preparation and readout | Mean cosine, eight levels | Success for two equally likely phase signs using masses 2 and 9 |
|---|---:|---:|
| R101 common upper component, real ports | 0.9014268323 | 69.73855% |
| Positive energy, real ports | 0.9140547636 | 97.07344% |
| Positive energy, quadrature ports | 0.9156464080 | 100% |

At quadrature $\delta=\pi/2$ all levels split equally. Each conditional map is proportional to an isometry. The clock is exactly recoverable in this readout model. The 69.74% example in R101 remains a result about its stated input. It cannot describe all moving positive-energy clocks.

## A separate cost for measuring elapsed laboratory time

Here the unknown time may be written during propagation by energies $h_j=E_j$. The unevenly spaced frequencies make the previous uniform phase score a different question. Consider local quantum Fisher information instead. Use a general spin-independent analyzer with orthonormal path columns $L,R$. Define

```math
a_r=(|L_r|^2+|R_r|^2)/2,\qquad b_r=\mathrm{Re}(L_r^* R_r),
\qquad p_{rj}=a_r+b_r\mu_j.
```

The probability of branch $r$ is $p_r=a_r+b_r\bar\mu$, with $\bar\mu=\sum w_j\mu_j$. It is independent of time. Skip zero rows. Conditioned on the branch, the state is pure with weights $w_jp_{rj}/p_r$. A pure phase family has information $4\mathrm{Var}(h)$, obtained by subtracting the squared projection on the state from the squared derivative norm and multiplying by four. For orthogonal known flags with constant probabilities the information averages over branches, since the symmetric logarithmic derivative acts blockwise. See the [estimation formulas](https://arxiv.org/abs/0804.2981).

The branch mean of $h$ differs from the input mean by $`b_r\mathrm{Cov}_w(h,\mu)/p_r`$. The law of total variance therefore gives the exact identity

```math
F_{\rm in}-F_{\rm out}
=4\mathrm{Cov}_w(h,\mu)^2 J,\qquad
J=\sum_r\frac{b_r^2}{a_r+b_r\bar\mu}
\le \frac{1}{1-\bar\mu^2}.
```

Here $J$ is the ordinary Fisher information of the port distribution about the parameter $\bar\mu$ with analyzer fixed. The inequality follows from $b_r^2\le a_r^2$, giving the termwise bound $(a_r-b_r\bar\mu)/(1-\bar\mu^2)$. Sum using $\sum a_r=1$ and $\sum b_r=0$. Balanced real ports attain it. In the eight-level example local timing information falls from 3.2036061082 to 3.1409990657. Balanced quadrature makes $J=0$.

## What hardware is being assumed?

The path readout is a detector isometry into a memory where both spin components can be stored. A bare mixer that resets momenta and keeps spinors unchanged cannot in general stay within the positive-energy sector of the same free particle. The positive spinor subspaces for opposite momenta at fixed mass have zero intersection. Subtract the two eigenvalue equations to obtain $2kX u=0$. An alternative mathematical realization is the positive square root instrument for the compressed port effects. It has the same probabilities and retained inner products. A fully specified local detector with its own energy, momentum and phase reference remains to be constructed.

This is a concrete limit on interpreting the one-bit propagation result. Protecting a useful clock at a chosen analyzer setting can coexist with several masses. Requiring protection at every allowed setting is a substantially stronger physical premise. For related work on overlaps and interference see [Bagan and colleagues](https://arxiv.org/abs/1509.04592).

# Exactly how much can hide in the currents?

**Daniel John Murray · Bounded Observer · R312 · Finite algebra**

[Guide](README.md) · [Ten formal statements](Residual.lean) · [Axiom report](Residual-log.txt) · [An explicit spin array](Spin.md)

We examine one term in the static response, the sum over transitions from the vacuum. A direct change of the Hamiltonian at second order gives an additional term. The [light example](Light.md) separates the two.

## 1. Three operations that look similar

At positive pitch $k$, take a finite list of positive excitation energies $E_i$ and complex transition amplitudes. We write one row without its index. A clock couples to energy density $\rho$ and an isotropic squeeze to the spatial trace $\sigma$. Let $T$ be longitudinal stress, $J$ the longitudinal energy flow and $\pi$ the momentum density along that direction. Take the conservation equations

$$
 E\rho=kJ,\qquad E\pi=kT .
$$

In a lattice application $k$ here is the positive magnitude of the **difference symbol**. The longitudinal components must use the same symbol. A signed wave number in continuum formulas and the phase advance per link can differ from this value. Common positive sampling weights can be absorbed into all amplitudes of a row by their square roots.

These are three different conditions.

1. **Equal currents** means $J=\pi$ in each row.
2. **Equal experiments** means rotating the pitch and sources produces the same reported cost.
3. **A matched trace** means the weighted real pairing of $T-\sigma/3$ with $\sigma$ is zero, as defined below.

For instance one could have one common table of energies and stresses and average its three diagonal entries while leaving the trace and energies fixed. Then condition 3 is automatic. Repeating an experiment at three different momenta can give three equal costs without that cancellation. The [spin system](Spin.md) satisfies conditions 1 and 2 and violates condition 3.

## 2. The sharp bound

Let the coefficient of the mixed response divided by squared pitch be

$$
 C=-2\sum_i\frac{\mathrm{Re}(\rho_i\overline{\sigma_i})}{k^2 E_i}.
$$

Use the real inner product $(u,v)=\sum_i\mathrm{Re}(u_i\overline{v_i})/E_i^3$ with norm $`\|u\|^2=(u,u)`$. Define

$$
 a=T-\sigma/3,\quad b=(E/k)(J-\pi),\quad d=a+b .
$$

Substitution gives $(E/k)^2\rho=\sigma/3+d$. Completing one square gives the exact identity

```math
 C=\frac32\|d\|^2-\frac23\|\sigma+\tfrac32d\|^2
 \ \le\ \frac32\|d\|^2.
```

Equality holds exactly when $\sigma=-3d/2$ on every row. A matched trace requires only $(a,\sigma)=0$. In this case the same identity holds with $d$ replaced throughout by $b$. Hence

$$
 C\le\frac32\sum_i\frac{|J_i-\pi_i|^2}{k^2 E_i}.
$$

One row with $k=E=1$, $\rho=J=-1$, $\pi=T=1$ and $\sigma=3$ gives $C=6$ and squared residual $4$. Thus the constant is sharp under the given algebraic conditions. This row demonstrates equality in an inequality. It does not supply a physical spectrum.

With matching and exact current equality the value is $`-2\|\sigma\|^2/3`$. With a current discrepancy, a positive measured intermediate contribution $C$ requires at least $2k^2 C/3$ in $\sum |J-\pi|^2/E$. The positive excess must vanish if that sum is $o(k^2)$. A discrepancy of order $k$ in amplitude can leave a finite positive response. The excitation weights and how many rows contribute matter in taking a limit.

## 3. When the cancellation is approximate

If only $|(a,\sigma)|\le\epsilon$ is known, the last upper bound gains $2\epsilon$. If $`\|\sigma\|=s`$ is measured, one can use the tighter estimate

```math
 C\le -2s^2/3+2s\|b\|+2\epsilon .
```

In particular $`s>3\|b\|`$ suffices for a strictly negative value under exact trace matching. This reasoning does not require matching eigenvectors at different momenta. [The long-wavelength argument](Regular.md) shows how a gap and quantitative locality can instead bound changes in the summed correlation, including when excited levels cross.

The [formal proof](Residual.lean) covers substitution, the split and unsplit squares, the matched case, equality and attainment. The measurement interpretation, operator construction and limit arguments remain on paper.

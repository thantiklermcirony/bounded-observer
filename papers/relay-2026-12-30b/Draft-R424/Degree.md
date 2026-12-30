# Removing the extra interaction

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Written construction for review**

[Five qubits](Five.md) · [Free comparison](Symmetry.md) · [Full test](degree.py) · [Transcript](degree.txt)

The symmetric [five-qubit construction](Five.md) has four incident terms at the signal site. **Two common terms and the signal suffice**, with better numerical margins. All sites are binary. This meets the three-term incidence bound, four-site arity and strength budget of [R423](../Draft-R423/Flow.md) at distance one. The dynamics still differs from the order-preserving free line. The result separates two mechanisms for answering the same question with equal reservoir densities.

## 1. Two controlled exchanges

Use the same preparation, flag and reading convention as in Five. Put $A_i=s_i^+s_0^-+s_0^+s_i^-$, $g=1/\sqrt{12}$. Choose $a=(1,0,1/2)$ in Five. The dimensionless generator is
$$
 H_d=d n_0+g X_f\big[(1-n_3)A_1+n_1 A_3/2\big]
 +g X_f\big[n_3 A_2+(1-n_2) A_3/2\big].
$$
The first common term touches $0,1,3,f$. The second touches $0,2,3,f$. Each control commutes with its own exchange. The sum of the two norms is at most $3g$. Use physical generator $(J/4)H_d$, with total incident strength at most $`(J/4)(9/8+3g)<J`$. The only signal slope acts on qubit zero. The flag counts net transfer exactly. Since the only active site on the left starts occupied, the flag equals one exactly when that site is empty. No permanent label tracking a particle's identity is needed.

Dropping the factor $g$ and the flag flip, the blocks towards zero empty are as follows.

| Initial number on the right | Nonzero squared singular values | Reason |
|---|---|---|
| 0 | $5/4$ | The column is $(1,0,1/2)$ |
| 1 | 1, 1, 1 | Initial sites 1, 2, 3 lead to pairs 13, 12, 23 respectively |
| 2 | $5/4$ | The row indexed by the missing site is $(0,1,1/2)$ |
| 3 | None | All sites are full |

With $`u=Jt/(4t_*)`$, $`t_*=\pi/(2g)`$ and $\rho_s^2=s+3d^2$, put
$$
 T_s=\frac{s}{\rho_s^2}\sin^2(\pi u\rho_s/2).
$$
Uniformity in each initial right sector gives the flag-one probability
$$
 P=w_1 T_1+w_2 T_{5/4},\qquad
 w_1=3p(1-p)^2,\quad w_2=(1-p)^3+p^2(1-p).
$$

## 2. The whole reading window

Take $`JT/(4t_*)=16/15`$. Hence $4/5\le u\le16/15$. By squaring the endpoints one obtains the following upper bounds, in column order $s=1,5/4$.

| Band and time | First mode | Second mode |
|---|---:|---:|
| Low, $\lvert u\rho_s-1\rvert$ at the start | 0.200 | 0.106 |
| Low, $\lvert u\rho_s-1\rvert$ at the end | 0.092 | 0.215 |
| High, $\lvert u\rho_s-2\rvert$ throughout | 0.55 | 0.50 |

On the low band use
$$
 T_s\ge\frac{s}{s+3/64}
     \left[1-(11/7)^2 (u\rho_s-1)^2\right].
$$
For each fixed $d$ the weighted sum of these lower bounds is concave in $u$, so its minimum occurs at an endpoint. On the high band use
$$
 T_s\le\frac{s}{s+147/64}(11/7)^2(u\rho_s-2)^2.
$$
Both use $|\sin y|\le |y|$ and $\pi<22/7$. The numerical results from these rational bounds are as follows.

| Equal density | Upper bound on either error | Free lower bound on low-band error |
|---|---:|---:|
| $1/4$ | 0.206 | 0.25 |
| $1/2$ | 0.443 | 0.50 |

[The test](degree.py) checks the inequalities with fractions and separately tests the formula against the full Hamiltonian. This rules out the free equilibrium floor as a consequence of the general size and strength budgets alone. It leaves open the best error for large bounded-degree devices with occupation-dependent motion and what happens when the readout is far away.

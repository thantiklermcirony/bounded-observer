[All studies](../../ORDER.md) · [Original source](../../collection/Charge/Field.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# An independent check from the energy of charge

[Guide](README.md) · [Field and scattering conventions](../Scattering/Source.md)

**The field calculation predicts that energy per unit charge grows without bound.** This gives a way to test a proposed scattering phase using any family of physical charged states, even if none is the ground state.

## The input from perturbation theory

Use the continuum bosonic $O(4)$ model on a line at zero temperature. Couple a chemical potential $h$ to one plane rotation through $H-hQ_{12}$. A positively charged vector has charge $+1$. In doublet notation one can choose the generator $J_L^3+J_R^3$, with eigenvalues $1,0,0,-1$. In units $\hbar=c=1$, $\rho=Q_{12}/L$ and $h$ have mass dimension one. Write $\epsilon(\rho)$ for the lowest energy **per length**, relative to the vacuum, at fixed density.

[Bajnok, Balog, Basso, Korchemsky and Palla, §3](https://arxiv.org/pdf/0809.4952#page=11) calculate the response directly from the $O(n)$ Lagrangian, despite the paper's focus on $O(6)$. Their [equations (3.16), (3.18) and (3.22)](https://arxiv.org/pdf/0809.4952#page=14) give $\beta_0=(n-2)/(4\pi)$, $\xi=1/(n-2)$ and $\epsilon=F(h)-F(0)+h\rho$. At $n=4$ the running coupling $a=\widetilde\alpha(\rho)$ and energy in [equations (3.24) and (3.26)](https://arxiv.org/pdf/0809.4952#page=15) become
$$
 \frac1a-\frac12\log a=\log\frac{\pi\rho}{\Lambda},\qquad
 \epsilon(\rho)=\frac{\pi\rho^2}{2}
 \left(a+\frac{a^2}{2}+\frac{a^3}{4}+O(a^4)\right),
 \qquad \Lambda=\Lambda_{\overline{\mathrm{MS}}}.
$$
No mass calibration from their equation (3.27) enters. In particular $\Lambda$ can be any fixed positive value in this convention. Setting $b=1/a$ gives $b+\tfrac12\log b=\log(\pi\rho/\Lambda)$, so $b/\log(\pi\rho/\Lambda)\to1$. Hence
$$
 \boxed{\displaystyle \frac{\epsilon(\rho)}{\rho}
 \sim \frac{\pi\rho}{2\log(\pi\rho/\Lambda)}
 \longrightarrow\infty .}
$$
This conclusion takes the leading high-density asymptotic as physical input. It requires no convergence of the perturbation series. A finite-order calculation alone supplies neither a rigorous remainder bound for the exact theory nor a density at which a particular numerical tolerance is assured.

## What a competing phase must supply

Let $E_L(Q)$ be a trial state's total energy above the vacuum at charge $Q>0$. For the same Hamiltonian the minimum per length is at most $E_L(Q)/L$. If trial states with $E_L(Q)/Q\le K+o(1)$ survive the thermodynamic limit at each of an unbounded sequence of fixed densities, with one finite $K$, they imply $\epsilon(\rho)/\rho\le K$ along that sequence. This contradicts the field input. The argument makes no assumption about how the true ground state distributes its momenta.

There is also a direct test for a joint sequence $L_j\to\infty$, $Q_j/L_j\to\infty$. Assume a finite thermodynamic grand potential per length at fixed $h>K$. Its finite-volume values obey

```math
 F_{L_j}(h)-F_{L_j}(0)
 \le \frac{E_{L_j}(Q_j)-hQ_j}{L_j}
 \le (K-h+o(1))\,\frac{Q_j}{L_j}\to-\infty .
```

Such states violate that stability assumption. At one fixed length the same sequence of increasing charges would instead make $H-hQ$ unbounded below in that box. A finite list of formal roots alone establishes neither conclusion. The states must exist in the stated regime and errors in converting their energies to physical energies must preserve the cap.

Comparing scattering thermodynamics with the field calculation has substantial precedent. [Hollowood, equations (3.1)–(3.3)](https://arxiv.org/pdf/hep-th/9402084#page=7) uses a highest-charge ground state and [discusses extra scalar factors after equation (3.12)](https://arxiv.org/pdf/hep-th/9402084#page=9). Here the comparison uses only the growth of the minimum and a variational upper bound. Its scope is the chosen flat quantum field theory.

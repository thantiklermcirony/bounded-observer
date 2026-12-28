# Two conserved spin systems with opposite signs

**Daniel John Murray · Bounded Observer · R312 · Constructive counterexample for review**

[Guide](README.md) · [The sign bound](Bound.md) · [Long wavelengths](Regular.md) · [Full spin calculation](spin.py) · [Output](spin.txt)

The energy that flows across a link can be exactly equal to the momentum assigned to it. The three axial experiments can agree exactly. Even then the mixed response of a clock and an isotropic change of length can have either sign at a finite wavelength. One can tune it to any prescribed value without changing the flat Hamiltonian, the clock density, the current, or the stress at zero momentum.

The sign refers throughout to the sum over excited intermediate states. All sources here couple linearly. The example is a finite quantum spin system with a chosen conserved stress, with no claim that it couples to real gravity.

## 1. A local Hamiltonian

Use a periodic cubic array of side $N\ge12$ with three two-level systems per site. Species $i$ hops only along axis $i$. Write $b_{xi}=|0\rangle\langle 1|$, $n_{xi}=b_{xi}^\dagger b_{xi}$ and use a positive gap parameter $m$. Set

$$
 H=\sum_{x,i}\left[m n_{xi}+
 (b_{x+e_i,i}-b_{xi})^\dagger (b_{x+e_i,i}-b_{xi})\right].
$$

Each term is positive, the all-zero product is the unique ground state and any orthogonal state costs at least $m$. The one-flip plane wave of species $i$ at momentum $k$ has energy $E_i=m+q_i^2$, where $q_i=2\sin(k_i/2)$. A uniform one-flip state attains the gap. The family is invariant under simultaneous permutations of the axes and species.

We need a local conserved energy density, flow, momentum and symmetric stress already for this Hamiltonian. Section 5 constructs these base operators explicitly. They conserve flip number and annihilate the vacuum. The following additions are the part that creates transitions.

## 2. A change that preserves both conservation laws

Write $D_i^+f(x)=f(x+e_i)-f(x)$, $D_i^-f(x)=f(x)-f(x-e_i)$, $L_i=-D_i^-D_i^+$ and $L=\sum_iL_i$. Put the density and diagonal stress at sites, the flow and momentum on positive links and the off-diagonal stresses at face centres. Define a symmetric tensor of difference operators by

$$
 Q_{ii}=L_i,\qquad Q_{ij}=-D_i^+ D_j^+ \quad(i\ne j).
$$

For the link component $i$ of the divergence use $D_i^+T_{ii}+\sum_{j\ne i}D_j^-T_{ij}$. Then $`\mathrm{div}\,Q=\mathrm{grad}\,L`$, so $LI-Q$ has zero divergence. Its trace is $2L$.

Let $X_x=\sum_i(b_{xi}+b_{xi}^\dagger)$, $\dot X=i[H,X]$. Add to the base operators

$$
 \Delta\rho=L X,\qquad
 \Delta J_i=\Delta\pi_i=D_i^+\dot X,\qquad
 \Delta T_{ij}=-\delta_{ij}\ddot X-c(\delta_{ij}L-Q_{ij})X .
$$

Here $c$ is an arbitrary real coupling. All additions have bounded spatial range. Summation over the array leaves the total energy and total momentum unchanged. The changes obey

```math
 \Delta\dot\rho+\sum_iD_i^-\Delta J_i=0,\qquad
 \Delta\dot\pi+\mathrm{div}\,\Delta T=0 .
```

The first equality follows from $L=-\sum_iD_i^-D_i^+$ and the second from zero divergence of the last term. They hold as operator identities. The entire $c$ dependence vanishes for uniform sources.

## 3. A finite counterexample

Use Fourier sums with positive exponent at each cell centre, divided by the square root of the volume. The differences from site to link and back have multiplier $-i q_i$. Put $t=\sum_i q_i^2>0$ and use $q/\sqrt t$ for the lattice longitudinal direction. The vacuum is connected only to the three one-flip states at this momentum. On the state of species $i$ the transition amplitudes are

$$
 \rho_i=t,\quad J_{a,i}=\pi_{a,i}=q_a E_i,\quad
 T_{ab,i}=\delta_{ab}E_i^2-c(t\delta_{ab}-q_a q_b).
$$

Thus the longitudinal stress is $E_i^2$ and the trace is $\sigma_i=3E_i^2-2ct$. These obey both conservation identities. The coefficient of the mixed source $PQ$, divided by $t$, is

```math
 C=-2\sum_i\frac{\mathrm{Re}(\rho_i^*\sigma_i)}{t E_i}
   =-6(3m+t)+4ct\sum_i E_i^{-1}.
```

Take $N=12$, $m=1$ and a pitch $\pi/3$ along any axis. Then $t=1$, the energies are $2,1,1$ and $C=-24+10c$. At $c=0$ the result is $-24$. At $c=3$ the result is **$+6$**. Every axis agrees. The stress entry parallel to the pitch differs from a third of its trace by $2ct/3$. Rotating the entire experiment rotates that discrepancy with it. Permuting three results cannot remove it.

The transverse change affects a physically testable matrix element. Treating distinct assignments of stress as the same theory would require an additional rule for coupling the source. For example the total momentum here is a conserved charge with one-particle symbol $2E(p)\sin p$. It does not generate arbitrary translations. The source additions can change flip number, and positivity of the Hamiltonian does not assert positivity of each local density. A specified metric coupling, a stronger momentum law or a requirement that the applied probes preserve flip number could exclude the example. None follows from the two conservation equations.

## 4. A second way to detect the fault

Let $A,C,D$ denote the coefficients of $P^2,PQ,Q^2$ after subtracting the homogeneous response and dividing by $t$. Use $P$ for the clock and $Q$ for isotropic squeeze, distinct from the tensor of difference operators in §2. Directly from the sum of negative squares,

$$
 A=-t\sum_i E_i^{-1},\qquad
 C(c)-C(0)=-4c A,\qquad
 D=-\frac{1}{t}\sum_i\frac{(3E_i^2-2ct)^2}{E_i}+\frac{27m^3}{t}.
$$

The last term removes the uniform squeeze response. The exact relation to $A$ gives a measurement of the sensitivity to the transverse freedom at every pitch. For a general trace change $-2ctX$ one has, by Cauchy–Schwarz,

```math
 |\Delta C|\le 4|c|\sqrt{(-A)\,t\sum_j |X_j|^2/E_j}
```

when $A=-\sum_j|\rho_j|^2/(tE_j)$, with the same normalization and vanishing vacuum transition of the total energy at zero pitch. Here $X_j$ denotes the relevant transition amplitude. A vanishing clock-square slope suppresses this ambiguity if the second factor stays bounded and $c$ is fixed. In this example $\rho_j=t X_j$ saturates the bound.

For fixed $m>0$ and $c$, the limit of $C$ as $t\to0$ is $-18m$. The finite reversal disappears. Now take the fundamental axial pitch on each array and choose **a changing Hamiltonian** with $m=t=4\sin^2(\pi/N)$. Each room still has a unique vacuum. The gap tends to zero and the energies at the sampled pitch are $2t,t,t$. Substitution gives

$$
 A=-5/2,\qquad C=10c-24t,\qquad D=-10c^2+48ct-63t^2.
$$

At $c=1/2$ the limiting mixed and squeeze coefficients are $5,-5/2$. Those would fit the proposed static Einstein ratio with a positive coefficient. But the clock-square coefficient is **$-5/2$**, where the proposed response requires zero. This example fails even within the two scalar controls if all three coefficients are measured. It illustrates a nonuniform limit. It says nothing about the sign of a fixed gapless theory.

## 5. Constructing the base operators

Here are details so no momentum law has to be assumed by analogy. Work first on the line for one species along its chain. For two locations $a,b$ relative to a site $x$, replace a one-body matrix unit $|x+a\rangle\langle x+b|$ by the spin operator

```math
 b^\dagger_{x+a}\left(\prod_{\min(a,b)<j<\max(a,b)}(1-2n_{x+j})\right)b_{x+b}.
```

Use $n_{x+a}$ for $a=b$. On any interval containing the sites, prefixing each lowering operator by the product of $1-2n$ strictly to its left gives operators $f$ satisfying $`\{f_j,f_l^\dagger\}=\delta_{jl}`$ and $`\{f_j,f_l\}=0`$. This follows by anticommuting the single overlapping parity factor for distinct sites and using $bb^\dagger+b^\dagger b=1$ on site. The displayed image is $f^\dagger_{x+a}f_{x+b}$. Its commutator with another such operator therefore has the matrix-unit rule. On a ring use the indicated short arc, including across the seam. Each commutator with the nearest-neighbour Hamiltonian lives in an interval shorter than the circumference. The local line calculation applies to that interval. No global choice of continuous momentum for the many-spin states is used.

To specify the short polynomials, write $u=(p'+p)/2$, $d=p'-p$, $v=2\sin u$, $h(p)=m+2-2\cos p$, $\bar h=(h(p')+h(p))/2$. The density, link flow, equal link momentum and diagonal stress have respective matrix symbols

$$
 \bar h,\qquad \bar h v,\qquad \bar h v,\qquad \bar h v^2 .
$$

Sum the densities over species. Each species contributes only along its own axis to the other entries. All base off-diagonal stresses vanish. A coefficient of $\exp(i l u+i j d/2)$ at offset $s$ from the site uses $a=(2s-j-l)/2$, $b=(2s-j+l)/2$. These are integers for $s=0$ on sites and $s=1/2$ on links in the assigned polynomials. The construction is finite, Hermitian and translation invariant. The density sums to the specified $H$ by setting $d=0$. The exact identity

$$
 h(p')-h(p)=2\sin(d/2)v
$$

gives both conservation equations with the link convention of §2. It is a polynomial identity in the translation variables. The preceding commutator rule lifts it to the spin operators. The arithmetic-mean density splits each hopping term equally between its two endpoints.

[The replay](spin.py) constructs all of these operators as sums of Pauli strings. It computes the time derivatives by commuting with the original hopping Hamiltonian, verifies vanishing of every string coefficient in the four conservation equations and projects the resulting operators on the vacuum. It compares 204 pitch and parameter choices with the formula, including non-axial directions, and checks 220 rational cases. The extra parameter $g$ in the code multiplies $LX$ and its conserved partners, with $g=1$ in this paper. These are algebraic and numerical checks within the example.

# How far apart must two emission sites be to hide a clock?

**Daniel John Murray · The Bounded Observer · R196 · Local lattice test**

[Guide](README.md) · [Moving clock](Carrier.md) · [Reading](Window.md) · [Continuum argument](Shell.md) · [Calculation](stencil.py) · [Results](stencil.txt)

Two paths can cancel the signal going one way. Can the same paths cancel it going the other way too? At the center of the band below, adjacent emission sites cannot. Leave one unused site between them and they can. **At the same coupling strength and frequency**, the best score with adjacent sites falls below 0.000008 at width 0.000001. The protected pair gives 0.80000014. This is a single-setting exclusion. We need to know the spatial range of the interaction, with no need for a second control on the clock.

## 1 · Count the waves

Use the scalar port in [Window](Window.md). In the outgoing state let $k$ be a relative momentum on a circle with measure $dk/(2\pi)$ and $K_0(k)$ the free energy. Suppose the port creates the pair only at relative separations among $L+1$ consecutive lattice sites. Its amplitude has the form

$$
 v(k)=e^{i n k}\sum_{j=0}^L c_j e^{ijk},\qquad c\ne0.
$$

An eigenstate at $E$ with nonzero port amplitude $\alpha$ requires a square-integrable bath component $y$ satisfying $(K_0-E)y=-v\alpha$. At each simple root $k_j$ of $K_0(k)=E$, the amplitude $v(k_j)$ must vanish. Otherwise $|y|^2$ diverges as the inverse square of the distance. With more than $L$ distinct simple roots the polynomial has too many zeros. No port energy can give such a line. With additional continuous variables, the argument applies on slices of positive measure where the root count holds and the coefficients are nonzero, by integrating the squared norm first over $k$.

The exclusion survives arbitrary Hermitian rescattering inside the same finite list of sites. Let $U$ send site coefficients to the wave above, $v=Uc$ and $K=K_0+U C U^\dagger$ with $C=C^\dagger$. Now the right side is $-U(c\alpha+C U^\dagger y)$. The same root count forces this coefficient vector to vanish. If the free level set has measure zero, then $(K_0-E)y=0$ gives $y=0$ and hence $c\alpha=0$, a contradiction. This version uses a single circle. Bounds on the source alone cannot justify a restriction on the rescattering range.

## 2 · Sharpness on the carrier lattice

At fixed total momentum $P$ put

$$
 K_0(k)=6-\cos(P-k)-\tfrac12\cos k=6-R\cos(k-\theta),
 \qquad R e^{i\theta}=\tfrac12+e^{iP}.
$$

For $E=6-R\cos\phi$ with $0<\phi<\pi$ there are two simple roots $\theta\pm\phi$. A single site and two adjacent sites are excluded. On the three positions $-1,0,1$ the only nonzero amplitude vanishing at both roots is proportional to $K_0-E$. Indeed after multiplication by $e^{ik}$ both are quadratics with the same roots.

Take $C=0$, $v=\lambda(K_0-E)$ with real $\lambda$ and set $e=E+\lambda^2(6-E)$. Direct substitution gives the eigenvector $(1,-\lambda)$ with constant bath component and port weight $1/(1+\lambda^2)$. This is exactly the construction in [Carrier](Carrier.md). At $E=6$ the middle coefficient vanishes. More generally, two occupied sites a distance $d$ apart can cancel both waves precisely when $d\phi$ is an integer multiple of $\pi$, since their relative phases must agree at the two roots. For the free cosine bath these zeros suffice after choosing the bare energy to solve the remaining scalar equation.

## 3 · How large could a finite reading be?

For two adjacent sites and $C=0$, summing the two contributions to the coupling density gives

```math
 \frac{d\nu}{dE}=
 \frac{\|c\|^2+2\cos\phi\,\mathrm{Re}(\bar c_0 c_1 e^{i\theta})}{\pi R\sin\phi}
 \ \ge\ \frac{\|c\|^2(1-|\cos\phi|)}{\pi R\sin\phi}.
```

Both extrema over the relative phase and magnitudes at fixed norm are attained with equal magnitudes. The lower bound loses strength at the edges, where the two roots merge.

At $E=6$ the response simplifies further. Put $z=6+i\eta$, $s=\sqrt{R^2+\eta^2}$ and $M=U^\dagger(z-K_0)^{-1}U$. The diagonal entries are $-i/s$. To see this, the real part cancels under translation by $\pi$, and integrating $1/(\eta^2+R^2\cos^2 k)$ by the tangent substitution gives average $1/(\eta s)$. The off-diagonal entries are $(1-\eta/s)e^{\pm i\theta}/R$ by replacing $R\cos(k-\theta)$ with $z-K_0-i\eta$ in the numerator. Thus $`\|M\|\le\sqrt{2}/R`$ and $`\|(z-K_0)^{-1}Ud\|^2=\|d\|^2/(\eta s)`$ for any two coefficients $d$.

For $y=(z-K)^{-1}Uc$ write $d=c+C U^\dagger y$. Then $y=(z-K_0)^{-1}Ud$ and $(I-CM)d=c$. The [response ceiling](Window.md) gives, at **every** bare setting,

```math
 A\le\frac{1}{1+X},\qquad X=\|y\|^2
 \ \ge\ \frac{\|c\|^2}{\eta s(1+\sqrt{2}\|C\|/R)^2}.
```

With $C=0$ the bound on $X$ is exact and tuning the real part of the inverse reading to zero attains the ceiling. For the protected pair at the band center, $X=\lambda^2(1-\eta/s)$ by integrating the same denominator with $R^2\cos^2(k-\theta)$ in the numerator. Symmetry makes the ceiling exact at $e=6$.

The opening comparison uses $P=\pi/2$, $\lambda=1/2$, $C=0$ and squared coupling norm $\lambda^2 R^2/2=5/32$ on both sides. [The replay](stencil.txt) checks the two-root test, finite matrix approximations to the rescattering formula at resolved widths, and the analytic center scores. The small-width limits use the infinite lattice first. A finite ring at arbitrarily fine resolution has discrete lines. No inference about universal limiting speeds follows from a periodic momentum variable alone.

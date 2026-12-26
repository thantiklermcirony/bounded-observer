# How an unequal-speed world can pass every test on a finite list

**Daniel John Murray · The Bounded Observer · R197 · Identifiability**

[Guide](README.md) · [Combined theorem](Common.md) · [Replay](imitate.py) · [Results](imitate.txt)

The exact conclusion has a sharp experimental limitation. In the regular charged model, keep the same current, source strength, free continua, positive energy and analytic dependence on total momentum. Allow the bare energy of the matter port to be an unknown function. For any finite list of subcritical matter momenta, a model with different limiting speeds can give the proposed energies **exactly** at every listed point. It can simultaneously come as close as desired throughout a compact low interval. This concerns line positions and permits a new bare law for each requested accuracy and list.

## 1 · A model with a fixed current

Use the [charged blocks](Common.md), mass and charge one, zero drift, matter speed parameter 2, radiation speed 1 and the linear current of [Current](Current.md). Put $P=|p|$, $h=P^2$, $E=\sqrt{1+4P^2}$, $k=ru$, and $W=E(p-k)+r$. Use the normalized transverse source $V$ with factor $r^{1/2}\exp(-r^2)$. The velocity reaches one at $`P_*=1/\sqrt{12}`$. In the reverse channel the radiation energy always lies strictly below the pair threshold. Give it the analytic bare correction of Current section 6 so that both radiation polarizations have their proposed line at every positive momentum.

For the matter block set

```math
 S_0(p)=\int\frac{|V|^2}{W}\,d^3k,\qquad
 S_1(p)=\int\frac{|V|^2}{W-E}\,d^3k\quad(P<P_*).
```

Here $S_0$ is real analytic for all real $p$, and $S_1$ up to the open subcritical ball. Every bare energy $B\ge E+S_0$ ensures positivity of the full block by completing the square with the strictly positive outgoing energy $W$. The precise low line requires $B=E+S_1$.

For the stated vertex the squared transverse current has the factor $16P^2(1-\cos^2\theta)/(E E(p-k))$. Thus $S_1-S_0=hD(h)$ where $D$ is positive, including its limiting value at zero. Rotational invariance and real analyticity make $D$ analytic in $h$ locally, including at zero by the even Taylor series. The same statements hold for its positive square root after multiplication by $\exp h$. Write $F(h)=\sqrt{\exp(h)D(h)}$.

## 2 · Interpolate, stay positive and stay close

Choose a compact interval $`0\le h\le H<P_*^2`$ and finitely many distinct squared momenta $h_i$ in it. Use a real polynomial $q$ and set

$$
 B=E+S_0+h\exp(-h)q(h)^2 .
$$

This is globally real analytic and positive in the required sense. Every interpolation $q(h_i)=F(h_i)$ gives the exact candidate energies and the same projected weights at the listed momenta. Repeated momentum magnitudes impose no further conditions. This is one law held fixed for all measurements on the list.

For a uniform approximation from below, take a Hermite interpolation polynomial $L$ agreeing with $F$ and its derivative at the points. The quotient $(F-L)/\omega$, with $\omega=\prod_i(h-h_i)^2$, extends continuously. Uniformly approximate this quotient by a polynomial and lower the polynomial by its maximum error. Calling the result $T$, set $q=L+\omega T$. Then $q\le F$ on the entire interval, with equality at the selected points. Uniform error can be made arbitrarily small. Since $F$ has a strictly positive minimum we can ensure $q>0$ throughout.

Let $\delta=E+S_1-B\ge0$. If $\delta>0$, the lower eigenvalue $E-x$ solves

```math
 \delta=x+x\int\frac{|V|^2}{(W-E)(W-E+x)}\,d^3k .
```

The right side is continuous, strictly increasing from zero and at least $x$. Hence there is a unique solution and $`0<x\le\delta`$. At $\delta=0$ the threshold eigenvector is normalizable by the subcritical infrared estimate. Thus uniform bare approximation really gives uniform approximation of spectral lines. The [numerical example](imitate.txt) checks finite lists and a separately fitted mesh. The uniform theorem is analytical.

This example uses the proposed dispersions as the specified free outputs of the two blocks. It does not prove that they are the exact dressed dispersions of asymptotically separated particles in a common local field theory. A requirement of that kind could exclude these imitations. The polynomial is unconstrained in complexity and size outside the calibration interval.

## 3 · Drop analyticity and even an open interval can be imitated

Take a smooth cutoff $\chi(P)$ equal to one through 0.20 and zero from 0.25 onward. Both lie below the contact at approximately 0.288675. Put $B=E+S_0+\chi(S_1-S_0)$ below 0.25 and use $E+S_0$ beyond. This stays positive, is smooth everywhere and gives the exact line on the entire lower ball. It violates analyticity across the patch. For either imitation the candidate line fails at the first ordinary supercritical openings with the specified charge.

The lesson for an experiment is concrete. Independently constrain the allowed bare response, measure another part of the spectrum, or obtain a bound such as [the finite ceiling](Reading.md). Increasing the number of fitted energies alone cannot certify the exact identity.

## 4 · Numerical convention for the soft calculation

[soft.py](soft.py) uses the same dispersion and current, with azimuth integrated out. The angular cosine at a pole is $(E+3r/2)/(4P)$, so the emitted radii extend through $2(4P-E)/3$ when this is positive. Changing angular variable to the recoil energy reduces the integral to a polynomial part and a difference of logarithms. The program checks the logarithms against 40 direct angular quadratures and compares continuation at $P+10^{-8}i$ with the surface contribution. [The output](soft.txt) lists the positive imaginary self-energy, which enters the scalar determinant with a minus sign. Both numerical programs truncate the Gaussian radial integral at 6 and use finite quadrature. They are illustrations without certified integration errors.

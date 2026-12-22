[All studies](../../ORDER.md) · [Original source](../../collection/Population/Errors.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which features survive the fast clock?

[Guide](README.md) · [Correlation comparison](Pairs.md) · [Arithmetic](../../collection/Population/shell.py) · [Results](../../collection/Population/shell.txt)

There is a distinction between the numerical peak at 0.992 today and a feature whose presence can be proved while keeping the original phase dynamics. Here are two results about the latter. Neither uses a flat spatial approximation.

## 1. Exact examples at the ruler epoch

At $y=1060$, excite one isotropic standing degree $n$ in the preparation of [Spectrum](Spectrum.md). Write $`x=(n+1)\sqrt w\,d`$ where $d$ is present arc separation in ruler units. Define the pure spatial shape
$$
 F_n(x)=\frac{\sum_{j>0} w_{nnj} B_{nnj}^2 Z_j(x/(n+1))}
                  {\sum_{j>0} w_{nnj} B_{nnj}^2}.
$$
The exact covariance also contains a temporal factor $\mathcal P_j[z_n^2]^2$ in each summand. Compare to the cold response $I$ using the **actual** marker history $z_n$. From [Forced §§3–5](../Structure/Forced.md) the response satisfies $`I>0.032\int z_n^2\,dN`$ and the absolute correction is below $`0.00009\int z_n^2\,dN`$. The lower bound follows from $0.4$ times more than $0.08$ of the drive, before subtracting the transfer error. It holds for every output since the cold comparison is independent of $j$.

Replacing each temporal square by $I^2$ costs at most $2\delta+\delta^2<0.0057$ relative to that common factor, with $\delta=0.00009/0.032$. Normalize the covariance by the positive **cold** value at zero separation. Since $|Z_j|\le1$, the exact scaled covariance then differs from $F_n$ by less than 0.0057 at each location. The choice of positive normalization does not move a maximum.

| Input degree | $F_n(2.84)$ | $F_n(3.66)$ | $F_n(4.40)$ | Arc interval containing a local maximum, rounded outward |
|---:|---:|---:|---:|---:|
| 11,575 | 0.178529 | 0.197838 | 0.152927 | (0.7758, 1.2020) |
| 23,000 | 0.178529 | 0.197838 | 0.152927 | (0.3904, 0.6050) |

In each row the middle value exceeds both endpoints by more than twice the error. Continuity gives an interior maximum. These are nonconstant finite trigonometric polynomials on this interval, so the maximum is locally strict. The table does not establish uniqueness, exact centres, or the absence of other maxima. It shows how choosing a starting wavelength can supply an apparent scale. As a separate counterexample, with only degree 2 at the start, degrees 2 and 4 alone contribute positively. The kernels $Z_2=(1+2\cos 2\xi)/3$ and $Z_4=(1+2\cos 2\xi+2\cos 4\xi)/5$ both decrease strictly for $0<\xi<\pi/4$. Thus no local maximum near one ruler is forced in the original oscillating model for arbitrary spectra.

**Arithmetic.** At fixed $n$ remove the common squared coupling denominator. The weight factor $j+1$ cancels its counterpart in $Z_j$. Compute the sines with the fixed-point rotation method of [Floor](Floor.md). Here the step is $x/(n+1)<0.001$. The elementary complex error is below $3\cdot10^{-42}$ and the double step error is below $9\cdot10^{-42}$. Each advance by two indices adds less than $12\cdot10^{-42}$, so the final error is below $10^{-35}$. The stored denominator sine exceeds $10^{-4}$. Nonnegative normalized weights and $|\sin((j+1)\xi)|\le(j+1)|\sin\xi|$ then give a ratio error below $10^{-30}$. The code includes a larger margin in the sign test.

## 2. General approximation bound

The curves in [Pairs](Pairs.md) also use the cold background to evolve marker waves. Here is an independent upper bound on that additional approximation for every allowed pair at every displayed epoch. Use $E(N)=4.4\cdot10^{-7}e^{-3N/2}$, so $|J/J_c-1|\le8E$ by [Bound §1](../Structure/Bound.md). Then $u=k/H$ differs from $u_c=k/H_c$ by at most $4.001 E u_c$, with $u_c\le0.54 b_n e^{N/2}$. The two-component marker propagator is a contraction by its energy identity, so integrating the change in its skew part gives
$$
 |z_n-z_{nc}|\le9.6\cdot10^{-7} b_n\le1.44\cdot10^{-5}.
$$
Both histories have $`\int z_n^2\,dN\le1/4`$. On the interval of length below 10, Cauchy–Schwarz therefore gives
$$
 |\mathcal P_j[z_n z_m]-I_{nm}|<
 0.00009/4+0.6(1.44\cdot10^{-5})\sqrt{10}<0.00005 .
$$
Use the same initial realization in the true and comparison responses. By [Spectrum §3](Spectrum.md), summing the variances of their difference with $\sum_j w_{nmj} B_{nmj}^2\le4/3+7.2/25$ gives an rms error below $0.000091 P_{\rm in}$ in the density multiplied by $a_f^2 e_f$. Thus if the comparison has scaled rms $s$, the absolute covariance error in these same squared units is at most $2s\epsilon+\epsilon^2$, with $\epsilon=0.000091 P_{\rm in}$.

This is a bound on changing the differential equations. It does not certify spatial sampling, numerical integration, catalog processing or the location of small local extremes of a normalized curve. The difference between two close local values can be smaller than this conservative bound. The amplitude inequalities in [Uniform](Uniform.md) bypass the shape approximation entirely.

# What happens when the signal is a tiny fraction of the source?

**R52 · Calibration and dilution of the four-site test**  
[One square](README.md) · [What changes with correlations](Correlations.md) · [Numerical replay](many.py) · [Output](many.txt)

The large contrast on one square requires a coherent contribution that is appreciable compared with the **total** gravitational source. The effect can disappear under independent replication. Here is a bound that includes correlations generated during evolution.

Use $n$ ordinary copies of the four-cycle from [the test](README.md), all initially at their own vertex zero. Each evolves with the same scalar $\Omega x$. Let the initial volume grow in proportion, so $\mathcal A=2n\Omega$. The same mean-sourced scale history follows for every $n$. In the expanding-branch law the generator on the joint energy eigenbasis is
$$
 G=4n\Omega x^{-3}\sqrt{(1+x^3)^2+x^4 \sum_j E_j/(2n)} .
$$
There is no measurement of total energy here. Trace out all but the first square. The result is a mixture of first-square pure states with phases obtained by fixing the energy sum of the other $n-1$ squares. Orthogonal exterior eigenvectors remove the cross terms. Each exterior energy has probabilities $1/4,1/2,1/4$ on $0,2,4$. Equivalently the sum is twice a binomial variable with $2(n-1)$ trials of probability one half. Write $d$ for the sum minus $2(n-1)$. Then $\mathbb E d^2=2(n-1)$.

Holding $d$ fixed, differentiate the generator with respect to the first energy. The result is
$$
 g'(E)=\frac{\Omega x}{\sqrt{(1+x^3)^2+x^4[2+(d+E-2)/n]/2}} .
$$
The mean-sourced energy derivative uses 2 in the square brackets. On $0\le y\le Y<0.000071$, the Lipschitz constant with respect to the bracketed variable is at most $\Omega/31$, since $1+x^3>1.9997$.

For either gap the difference in integrated phases is at most $2\Omega Y(|d|+2)/(31n)$. The two gap amplitudes each have coefficient $1/4$. The triangle inequality in root mean square therefore gives
$$
 \left|\sqrt{P_{2,n}}-\sqrt{P_{2,\mathrm{mean}}}\right|
 \le \frac{\Omega Y}{31n}\left(\sqrt{2(n-1)}+2\right).
$$
At $n=10^8$ the bound on this difference is below 0.000325. Even using the coarse mean amplitude bound 0.0013, the branch probability is then below 0.000003. The result concerns a single read at one specified time, with a product launch. It does not cover a collective measurement, correlated preparations, or times increasing with $n$.

**Timing.** For one square, changing the final log scale by at most $10^{-8}$ changes each phase gap by at most 0.011, since each gap is the integral of a derivative over a width two and $1+x^3>1.9997$ throughout. The ordinary-square amplitude thus changes by at most 0.0055. Throughout this interval the mean probability remains below 0.00005 and the expanding-branch probability above 0.93. These are absolute errors in log scale conditional on the calibrated frequency. A device reading a gravitating signal with order-one loading at this resolution is an additional physical problem.

The [script](many.py) sums the independent initial energy weights and integrates the phases at two resolutions. It tests the trend for finite populations. The very large population bound is analytic. Neither law is fitted to observations here.

# Six endpoint records can isolate a common hidden qubit

**R367 · AI-assisted calculation · Written proof and simulated counts only**

[Checks](stability.py) · [Recorded output](stability.txt)

Two probes can each point mostly at one hidden qubit while sharing only a weak third qubit. A nonzero commutator alone can then give a misleading answer. We give a threshold which excludes that explanation. Six types of record, with at most four reads each and one fixed nonzero wait, suffice in a calibrated model. The threshold is independent of the number of hidden qubits. The required control accuracy and number of shots are explicit.

## 1. Scope

Use the pairwise Pauli model of R366, *The first distance that can be hidden*. Choose two boundary Pauli coefficients. After subtracting their scalar parts, write

$$
A=\sum_j a_j\cdot\sigma_j,\qquad B=\sum_j b_j\cdot\sigma_j.
$$

Different $j$ denote distinct physical qubit factors in the assumed model. $A,B$ may be picked at the same accessible qubit or at opposite accessible qubits. Let $\tau$ denote normalized trace on the hidden factors. Each independent trial starts from the maximally mixed hidden state. All operations within a trial are on accessible qubits, and the conditional hidden state persists between reads. We need a known bound $M$ on both centered operator norms and a calibrated way to isolate their endpoint interactions up to a specified error. Section 4 gives a pulse construction.

**Meaning of a positive result.** In every compatible model, the largest squared coefficients of both probes occur at the same physical site. We also bound the two fractions of squared strength elsewhere and bound the separation of the directions on that site. External spatial labels, completely invisible spectator factors and an ability to operate the hidden site at will are not inferred.

## 2. The population threshold

Write $\alpha^2=\tau A^2>0$, $\beta^2=\tau B^2>0$, $p_j=|a_j|^2/\alpha^2$, $q_j=|b_j|^2/\beta^2$. Products on distinct sites commute and their traceless factors are orthogonal for $\tau$. Hence

$$
\delta_A=\frac{\tau A^4-\alpha^4}{2\alpha^4}=1-\sum_j p_j^2,\qquad
\mu=\frac{\tau [A,B]^\dagger[A,B]}{4\alpha^2\beta^2}
=\sum_j\frac{|a_j\times b_j|^2}{\alpha^2\beta^2}.
$$

Indeed $A^2-\alpha^2I$ is twice the sum of distinct-site pairs, and its squared normalized Hilbert–Schmidt norm is $`4\sum_{j<k}|a_j|^2|a_k|^2`$. For $B$ interchange the letters. In particular a nonzero centered coefficient has scalar square exactly when it is supported on one qubit. Two such coefficients which fail to commute act on the same qubit and generate its full two-by-two matrix algebra. Their normalized directions, orthogonalized within their span, give two Pauli axes. Their commutator gives the third.

Suppose $\delta_A\le d_A<1/2$. Since $\sum_j p_j^2\le\max_j p_j$, the largest entry exceeds $1/2$. Its tail $l_A=1-\max p_j$ obeys $\delta_A\ge2l_A(1-l_A)$, giving

$$
l_A\le L_A=\frac{1-\sqrt{1-2d_A}}2.
$$

Similarly define $l_B,L_B$. A sufficient certificate is

$$
\boxed{\quad \mu\ge m > L_A+L_B-2L_A L_B .\quad}
$$

To see this, if the dominant sites differ, $\mu\le p\cdot q\le l_A+l_B-2l_A l_B$. For fixed dominant weights the largest dot product occurs when each remaining tail is placed on the other dominant site. A bilinear maximum on the two tail simplices is attained at vertices, and putting both tails on a third site gives at most $l_A l_B$. The bound increases in each tail up to $1/2$.

When the certificate passes, let $\theta$ be the angle of the two dominant directions. Then

$$
\mu\le (1-l_A)(1-l_B)\sin^2\theta+l_A l_B.
$$

The threshold exceeds or equals $\max(l_A,l_B)$, so $l_A l_B\le m(l_A+l_B-l_A l_B)$. It follows that $\sin^2\theta\ge m$. On deleting the other sites, the relative normalized Hilbert–Schmidt errors are at most $\sqrt{L_A}$ and $\sqrt{L_B}$. An operator-norm tail bound would need more information.

## 3. Obtaining the certificate at finite time

An ideal A step evolves under $Z\otimes A$ for time $t$ with $`0<v=2tM<\pi/2`$. Prepare the selected endpoint with a random $X$ sign, measure $Y$, record the product of signs and reset the endpoints. The other endpoint is maximally mixed. Rotate axes as needed. Taking the signed sum of the unnormalized hidden branches gives the Hermitian-preserving map

$$
S_A(D)=\frac i2(e^{-itA}D e^{-itA}-e^{itA}D e^{itA}).
$$

It acts on the $ij$ entry in an eigenbasis of $A$ by multiplication by $\sin(t(\lambda_i+\lambda_j))$. It is self-adjoint in the Hilbert–Schmidt inner product. In particular $S_A(I)=\sin(2tA)$. The same definitions apply to B. A word is executed from left to right. Its statistic is the product of its recorded signs, without discarding any branch.

Take the six words **AA, AAAA, BB, BBBB, BBAA, BAAB**. Let $u_A,w_A$ be the means of the first two. They are $\tau\sin^2(2tA)$ and $\tau\sin^4(2tA)$, with the same expressions for B. Put $\mathrm{sinc}(x)=\sin(x)/x$, continued at zero, and $k=2t$. The function $g(x)=\sin^2(k\sqrt{x})$ on $[0,M^2]$ satisfies

$$
k^2\mathrm{sinc}(2v)\le g'(x)=k^2\mathrm{sinc}(2k\sqrt{x})\le k^2.
$$

Apply the lower slope bound to two independent draws of $A^2$ from its spectral distribution. Half the expected squared difference is the variance. Also $k^2\mathrm{sinc}^2(v)\alpha^2\le u_A\le k^2\alpha^2$. Therefore

```math
\delta_A\le\frac{w_A-u_A^2}{2\,\mathrm{sinc}^2(2v)\,u_A^2}.
```

For the last two words let $D$ be their mean difference in the stated order. Write $C=\sin(kB)$ and $h$ for the hidden dimension. Self-adjointness gives the two means as $\tau(\sin^2(kA)C^2)$ and $\tau(S_A(C)^2)$. Symmetrizing their difference in the A eigenbasis yields

$$
D=\frac1h\sum_{ij}|C_{ij}|^2\cos(2t(\lambda_i+\lambda_j))
                          \sin^2(t(\lambda_i-\lambda_j)).
$$

The cosine can be negative. Dropping it for an upper bound and bounding the sine gives $D\le t^2\tau([A,C]^\dagger[A,C])$. In the B eigenbasis the function $x\mapsto\sin(kx)$ is $k$-Lipschitz, hence $\tau([A,C]^\dagger[A,C])\le k^2\tau([A,B]^\dagger[A,B])$. Thus $D\le k^4\alpha^2\beta^2\mu$. As $t$ tends to zero this bound is exact to leading order.

If superscripts $-,+$ denote simultaneous lower and upper confidence limits for the ideal means, take

```math
d_A=\frac{w_A^+-(u_A^-)^2}{2\,\mathrm{sinc}^2(2v)(u_A^-)^2},
\qquad
m=\frac{\max(0,D^-)\mathrm{sinc}^4(v)}{u_A^+u_B^+}.
```

Subtract the upper BAAB limit from the lower BBAA limit to obtain $D^-$. Require positive lower second moments, consistent intervals and both $d$ values below $1/2$. Otherwise return inconclusive or flag inconsistent calibration. The test is sufficient only.

## 4. Making the controls and errors explicit

Assume an upper bound $R$ on the generator norm up to an irrelevant scalar. For $H=Z_L A+Z_R B$, an X pulse on the unused endpoint reverses its term. Run the two signs of that term in the order $+,-,+$ for fractions $1/4,1/2,1/4$ of a cycle, toggling solely by two endpoint pulses. The average generator isolates the chosen term even when $A,B$ do not commute.

More generally, conjugate by the eight products of $I,Z$ on the selected endpoint and $I,X,Y,Z$ on the other, using axes appropriate for the probe. Equal dwell times average the generator to $H_0+Z\otimes(A+a_0 I)$ with hidden drift $H_0$ and local scalar $a_0$. Run the list followed by its reverse with the same total time. Restore the endpoint frame at the end. A calibrated local rotation removes $a_0$, which commutes with the average. No pulse on a hidden qubit is assumed.

For $c$ identical palindromic cycles of length $t/c$ the operator error per probe relative to evolution under the average is at most

$$
e_{\rm pulse}=\frac{(Rt)^3 e^{Rt/c}}{3c^2}.
$$

The first Taylor term agrees by averaging. Time symmetry implies the cycle at negative duration is its inverse, fixing the quadratic term to half the square of the linear term. At order $j$ either series has coefficient contribution bounded by $(Rt/c)^j/j!$ by the multinomial formula. Sum both tails from order three and telescope over unitary cycles.

If $H_0$ commutes with both coefficients its evolution moves to the end and drops out of every recorded mean. More generally let $\kappa$ bound both commutator operator norms $`\|[H_0,A]\|,\|[H_0,B]\|`$. Splitting each step costs at most $t^2\kappa/2$ in operator norm and moving a hidden drift step past one later probe costs at most $t^2\kappa$. These follow by integrating the derivative of conjugation and using unitary norm preservation. Drift commutes with all instantaneous endpoint operations. For $n$ reads the total operator cost is at most $n^2t^2\kappa/2$. This may make the certificate inconclusive.

For $N$ independent trials per word, confidence $1-\eta$ over the six words, a conservative radius around each sample mean is

$$
r_n=\sqrt{2\log(12/\eta)/N}+2n e_{\rm pulse}+n^2t^2\kappa+e_{\rm other}.
$$

The first term follows from the two-sided bounded-sign Hoeffding inequality and a union bound. A unitary error $\epsilon$ changes any final bounded-sign expectation by at most $2\epsilon$, including intervening measurements and resets by trace-norm contractivity on recorded branches. Include in $e_{\rm other}$ any known trace-norm error of the initial hidden state, preparation, reset, timing, finite pulse and readout errors accumulated over the word. A local scalar uncertainty bounded by $\Delta$ contributes at most $2nt\Delta$. These calibration bounds must come from the apparatus model or separate tests. The six counts alone cannot verify them.

## 5. Reproducible stress test

Run **python -B stability.py** with NumPy. This is a seeded simulation of binomial counts from exact finite-pulse endpoint maps. It uses $M=1.10$, $R=2$, $t=.45$, $c=32$, $\eta=.01$, $N=300000$ per word, no drift and no other errors. The six records require 1.8 million trials and six million probe steps in this example. Each probe uses 64 ideal X pulses. The two- and four-read radii are .0078514 and .0088277. The confidence level applies to each six-word experiment separately.

| Model | Tail caps A, B | Lower witness | Different-site upper bound | Decision |
|---|---:|---:|---:|---|
| $A=X_1,\ B=Z_1$ | .050451, .082264 | .475293 | .124415 | Same dominant site |
| $A=.98X_1+.10Z_2,\ B=.96Z_1+.12Y_3$ | .088739, .107588 | .460596 | .177233 | Same dominant site |
| Both directions $X_1$ | .048513, .069098 | 0 | .110907 | Inconclusive |
| $A=.90X_1+.10X_3,\ B=.90Z_2+.10Z_3$ | .111077, .135639 | 0 | .216583 | Inconclusive |
| Two equal sites per probe | No unique dominant site | | | Inconclusive |

The separate-main-site control has a real commutator on site 3. It demonstrates the need for the quantitative threshold. The commuting control shares a site and still fails this particular test. Finally, at $2t=\pi/2$ the operator $.5Z_1+Z_2$ has squared eigenvalues $1/4,9/4$ while its squared sine is constant $1/2$. Violating the time window can fake perfect localization.

The pairwise premise is essential. If hidden strings were permitted, $X_1X_2$ and $Z_1X_2$ would square to identity and anticommute while acting on two physical sites. The mathematical certificate is conditional on a model of the substrate. No device, physical geometry or universal theory has been verified by the simulated records.

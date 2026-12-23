# Optimal comparison by exchanging a single excitation

[Experiment](README.md) · [Integer and matrix checks](check.py) · [Output](results.txt)

Keep the binomial array preparation fixed and allow any Hermitian contraction $W$ that preserves $s=i+j$ and connects only populations with $|\Delta i|=1$. The binary measurement has effects $(I\pm W)/2$. Its diagonal vanishes, so a completely incoherent input cannot answer through this measurement. Retain the product decision with the geometry sign. Within this class the sharp error is

```math
 \boxed{
 L_n=\frac1{2\cdot4^n}\sum_{r=0}^{n}
 \left[\binom{2n}{2r}-
 \sqrt{\binom{2n}{2r}^{\!2}-\binom nr^{\!2}}\right] .}
```

In particular,
$$\frac1{4\binom{2n}n}\le L_n\le\frac1{2\binom{2n}n}.$$

| Sites per array | First unequal pair, error | Optimum at fixed preparation, error |
|---:|---:|---:|
| 2 | 0.125 | 0.0732233 |
| 4 | 0.03125 | 0.00553123 |
| 8 | 0.001953125 | 0.0000270592 |
| 16 | 0.00000762939 | $5.32349\times10^{-10}$ |

The second column uses simple disjoint pairings of basis states. The last requires accurately weighted, generally collective operations. Neither column includes geometry error.

## Proof of the upper limit

In sector $s$ write $w_i=\binom ni\binom n{s-i}$ for $\max(0,s-n)\le i\le\min(s,n)$. Use normalized states uniform on each pair of population classes. The prepared amplitudes have absolute values $\sqrt{w_i}/2^n$ in this basis. Let $e,o$ be the sums of the $w_i$ of each parity. Since every admitted step changes parity, only the interference between the two parity vectors contributes. By Cauchy–Schwarz the absolute raw contribution to the sign expectation is at most $2\sqrt{eo}/4^n$. The same bound applies in the full degenerate space since the two input vectors have exactly these norms.

Now $e+o=Q_s=\binom{2n}s$ and $e-o=D_s$ is the coefficient of $z^s$ in $(1-z^2)^n$. The odd sectors can have unit contrast. The even sectors contribute $Q_s-\sqrt{Q_s^2-D_s^2}$ to the deficit before normalization. This yields the displayed loss if the norm bound can be attained for all $s$ at once.

## Attainment using only adjacent populations

For $e,o>0$ normalize the weights separately on even and odd indices to distributions $p_i$ and $q_j$. We need a nonnegative joint mass $T_{ij}$ with those marginals supported only on $|i-j|=1$. With such a mass, define the matrix
$$
 B_{ij}=T_{ij}/\sqrt{p_i q_j}.
$$
Then $B\sqrt q=\sqrt p$ and $B^\mathsf{T}\sqrt p=\sqrt q$. Its norm is one, since for any two unit vectors the bilinear sum is an expectation under $T$ of their components divided by the square roots of the corresponding marginals. Cauchy–Schwarz bounds this by one. Use $-B$ and $-B^\mathsf{T}$ for the two off-diagonal blocks of $W$ in the uniform population basis and zero elsewhere. Every adjacent pair has input phase ratio $(-1)^{s-1}$. Thus the minus sign gives exactly the correct geometry comparison, with no sign choice based on the source. At a singleton set $W=0$.

Here is why the required coupling exists. Extend the positive contiguous sequence $w$ by zeros. Its successive positive ratios
$$
 w_{i+1}/w_i=\frac{(n-i)(s-i)}{(i+1)(n-s+i+1)}
$$
decrease. On the even grid compare $w_i$ with $w_{i+1}$, the odd law shifted left by one. The latter has a decreasing likelihood ratio relative to the former, including any unmatched endpoint mass on the left. After normalization their difference changes sign at most once, positive first, so the shifted odd law is stochastically smaller. Likewise $w_{i-1}$, the odd law shifted right, is stochastically larger. Coupling the even and odd laws by the same uniform quantile therefore places the even value between the odd value minus one and plus one. Different parities make the distance exactly one. Equivalently, march from the lowest index and send to the next site the normalized mass left over at each site. The [code](check.py) checks these edge masses with rational arithmetic.

## Enclosure and limit on optimality

Rationalizing each summand bounds it between $D_s^2/(2Q_s)$ and $D_s^2/Q_s$. The remaining sum is
$$
 \sum_{r=0}^n \frac{\binom nr^2}{\binom{2n}{2r}}
 =\frac{\sum_r \binom{2r}r\binom{2n-2r}{n-r}}{\binom{2n}n}
 =\frac{4^n}{\binom{2n}n},
$$
using the coefficient of degree $n$ in the square of $(1-4z)^{-1/2}$. This proves the enclosure. The size of the exact, idealized effect can be very small. Floating-point evidence is unnecessary for the bound.

**Failed stronger conjecture.** Binomial weights do not give the best possible preparation. At $n=4$ use independent arrays with population probabilities $(629,2500,3742,2500,629)/10000$, retaining the same phases and uniformly populating each weight class coherently. These weights are log-concave, so their products on each sector still allow the adjacent coupling. The computed error drops from about 0.005531233 to 0.005530444. The theorem fixes the original preparation. Neither global optimality with arbitrary preparation nor a fundamental limit of observers is implied.

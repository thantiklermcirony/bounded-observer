[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/Fragment.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Which part of the record can a small reader see?

[Whole-block witness](Witness.md) · [Thermal dynamics and spectrum](Gap.md) · [Calculation](../../collection/Inside-Comparison/fragment.py) · [Results](../../collection/Inside-Comparison/fragment.txt)

Take eight sites from a 64-site block with overlap $v=0.8$. A reader choosing the best measurement for the question can tell which way the comparator was oriented with **99.29% success**. Asked instead whether the whole block has even or odd parity, a reader with the same eight sites achieves at most **50.00019% success**. Both tests here use equally likely alternatives. The distinction survives arbitrary collective measurements on those sites.

The same model gives a quantitative connection to dynamics. **The change in parity discrimination across three consecutive fragment sizes fixes the normalized relaxation gap.** This prediction requires the specific interaction and clock of [Gap](Gap.md).

## 1. Two questions for the same block

Use the [witness basis](Witness.md) and $m>n$. Set

```math
\ell=\log(m/n),\qquad v=\mathrm{sech}\,\ell=\frac{2mn}{n^2+m^2},
\qquad r=-\log v=\log\cosh\ell .
```

The two orientations give one-site states $`p,q=\sqrt{(1+v)/2}\,|0\rangle\ \pm\sqrt{(1-v)/2}\,|1\rangle`$ respectively. Write $P_j=p^{\otimes j}$ and $Q_j=q^{\otimes j}$. Their overlap is $v^j$. The full-block parity operator $Z^{\otimes k}$ exchanges $P_k$ and $Q_k$. Its normalized eigenvectors in the ground space are

$$
C_s^{(k)}=\frac{P_k+sQ_k}{\sqrt{2(1+s v^k)}},\quad s=\pm1 .
$$

In the orientation experiment a source chooses $P_k$ or $Q_k$. In the parity experiment it chooses $C_+^{(k)}$ or $C_-^{(k)}$. The reader has one block and any $j$ sites, with no access to the other $k-j$ sites or a prior history. All subsets of the same size are equivalent by permutation symmetry. Each experiment specifies the preparation. One cannot assign both hidden labels merely from a density matrix.

Use advantage $2P_{\rm success}-1$. At equal priors its optimal value is half the trace norm of the state difference, attained by measuring the positive and negative eigenspaces, by the [Holevo–Helstrom theorem](https://cs.uwaterloo.ca/~watrous/TQI/TQI.double.pdf#page=68). For ordinary probability distributions this reduces to total variation distance.

## 2. Exact fragment law

Set $u=v^j$, $w=v^{k-j}$ and $t=uw=v^k$. Then the optimal equal-prior advantages for orientation and parity are respectively

$$
\boxed{\displaystyle O_j=\sqrt{1-u^2},\qquad
F_j=\frac{w(1-u^2)}{1-t^2}=\frac{\sinh(jr)}{\sinh(kr)}.}
$$

**Classical parity.** Draw independent bits in the $Z$ basis with probabilities $(1+v)/2,(1-v)/2$. Condition the whole string on parity $s$. These are the two stationary sectors of [Gap](Gap.md). If a fragment string has parity $z$, its probability under that condition is its original product probability multiplied by $(1+szw)/(1+st)$. Thus the best equal-prior rule guesses $s=z$. The probabilities of fragment parity $z$ are

$$
L_s(z)=\frac{(1+zu)(1+szw)}{2(1+st)} .
$$

Their difference $L_+(+)-L_-(+)$ equals $F_j$. Even the full detailed fragment string gives no advantage over its parity alone.

**Quantum parity.** Tracing out the complement of $C_s^{(k)}$ gives the mixture of $C_z^{(j)}$ with weights $L_s(z)$. Indeed, complement strings paired with the two fragment parities have opposite parity and are orthogonal. Within each parity the amplitudes are proportional to those of $P_j$. The reduced states therefore commute and have trace distance $F_j$. Measuring individual $Z$ signs and multiplying them is optimal.

**Quantum orientation.** In the ordered fragment basis $C_+^{(j)},C_-^{(j)}$, the vectors $P_j,Q_j$ have coordinates $(\sqrt{(1+u)/2},\pm\sqrt{(1-u)/2})$. Their density difference is $O_j X$ in this effective two-dimensional space. The parity density difference above is $F_j Z$. The empty fragment gives zero advantage in both equal-prior tasks.

Measuring every site in the $Z$ basis gives **zero** orientation information. Even the classical time histories from identical initial occupation distributions and identical rates have identical laws. Conversely, individual comparator signs in the physical $X$ basis do carry orientation information. Their best advantage is the distance between the two binomial count laws with $j$ trials and probabilities $(1\pm\tanh\ell)/2$. It need not attain $O_j$. In the opening example the count alone gives 96.6656% success.

## 3. Two precise forms of complementarity

**One measurement, question revealed later.** Suppose the reader must convert the fragment to a classical outcome before learning which equal-prior task is being scored. Write $o,F$ for the respective achieved advantages with optimal processing. For $j>0$,

$$
\boxed{\displaystyle (o/O_j)^2+(F/F_j)^2\le1 .}
$$

Compress its measurement effects to the fragment span and write each as $\lambda_y(I+\mathbf b_y\cdot\boldsymbol\sigma)$ with $\sum_y\lambda_y=1$ and $|\mathbf b_y|\le1$. The two normalized advantages are $\sum_y\lambda_y|b_{yx}|$ and $\sum_y\lambda_y|b_{yz}|$. The bound follows from the triangle inequality. Measuring $X\sin\theta+Z\cos\theta$ in the effective fragment basis attains every point on the positive boundary. The restriction to classical storage before the question matters.

**Two complementary fragments, natural priors.** The [target mixture](Witness.md) has two decompositions

```math
\rho_*=\frac{|P_k\rangle\langle P_k|+|Q_k\rangle\langle Q_k|}{2}
=\sum_{s=\pm1}\frac{1+st}{2}\,|C_s^{(k)}\rangle\langle C_s^{(k)}| .
```

Use these natural parity weights instead of a balanced sector challenge. The weighted difference on fragment parity $z$ is $zw(1+zu)/2$, so its trace norm is $B_j=w$. Hence

$$
\boxed{O_j^2+B_{k-j}^2=1.}
$$

This identity includes information already in the prior. Even an empty fragment has $B_0=t$. The gain in success over always guessing even is $(B_j-t)/2$. The equality compares two preparation games on complementary sets, with a different prior convention from the ellipse. It is an explicit instance of [distinguishability and interference complementarity](https://www.nature.com/articles/ncomms6814).

## 4. From a fragment to the gap

The parity profile has $F_0=0,F_k=1$ and $F_{j-1}+F_{j+1}=2\cosh(r)F_j$. Since $`\mathrm{sech}\,r=2v/(1+v^2)`$, the [open-chain gap](Gap.md) obeys

```math
\boxed{\displaystyle \Delta_k=1-\frac{2F_j}{F_{j-1}+F_{j+1}}\cos(\pi/k),
\qquad 1\le j<k.}
```

One can estimate each $F_j$ by preparing known sectors equally often and scoring the parity rule. Each interior triple predicts the same gap without fitting $m,n$. Small denominators make early triples fragile. For fixed $v<1$ the distances are exponentially small far from the full block. A practical check should use late triples and compare to an independent rate measurement. Changing every rate by the same factor preserves all static distances. Absolute time needs a clock calibration. Different kinetics can also share the same equilibrium.

### A stable prediction from half the block

For even $k$, write $F=F_{k/2}=1/(2\cosh y)$ with $y=kr/2$. Then

```math
k^2\Delta_k=k^2\left[1-\cos(\pi/k)\mathrm{sech}
\left(\frac{2}{k}\mathrm{arcosh}\,\frac1{2F}\right)\right].
```

On the promised interval $0.4\le F\le0.5$ the absolute derivative with respect to $F$ is at most $4y/(F\tanh y)\le 4\log 2/(0.4\cdot0.6)<11.553$. This uses $\tanh(2y/k)\le2y/k$, $y\le\log 2$ and monotonicity of $y/\tanh y$, with its continuous limit at zero.

For independent fresh blocks, choose the true sector uniformly and score $+1$ for a correct fragment-parity guess and $-1$ otherwise. The mean score is $F$. Clip the sample mean to the promised interval. Each centered score has log moment generating function at most $s^2/2$ since its second derivative is a tilted sign variance bounded by one. The exponential tail bound on the mean is therefore $2\exp(-N\delta^2/2)$ for absolute error above $\delta$. With **100,000 independent blocks** the probability of predicting $k^2\Delta_k$ incorrectly by more than 0.1 is below 5%, uniformly in even $k$ under the promise. This budget counts preparations. The number of sites measured per block still grows. It also assumes the model and excludes error in any independent dynamical test.

## 5. Two limits

At fixed $v<1$ and fixed fraction $`0<j/k\to f<1`$, orientation becomes perfectly readable in the limit while parity becomes invisible. A different limit occurs if $\ell\to0$, $k\to\infty$, $k\ell^2\to A<\infty$ and $j/k\to f\in[0,1]$. Since $r=\ell^2/2+O(\ell^4)$,

$$
O_j\to\sqrt{1-e^{-Af}},\quad
F_j\to\frac{\sinh(Af/2)}{\sinh(A/2)},\quad
B_j\to e^{-A(1-f)/2},\quad
k^2\Delta_k\to\frac{\pi^2}{2}+\frac{A^2}{8}.
$$

The parity ratio tends to $f$ for $A=0$ by continuity from unequal sizes. At exactly equal sizes the odd vector defined above is singular. For individual $X$ signs the limiting advantage is $2\Phi(\sqrt{Af})-1$ with $\Phi$ the standard normal distribution function. The likelihood test is majority with random ties. Under the positive orientation the standardized mean displacement is $`\sqrt j\,\tanh\ell/\sqrt{1-\tanh^2\ell}\to\sqrt{Af}`$. The bounded summands obey the central limit theorem when $j\to\infty$. If $Af=0$, the upper bound $O_j\to0$ suffices.

For $m=n+1$, $k=n(n+1)$ and half the block, $A\to1$. The limiting success rates are 81.36% for optimal orientation, 76.02% for individual sign counts and 74.24% for balanced parity. The normalized gap times $k^2$ tends to 5.0598022.

Run **python3 fragment.py** with NumPy. The [checks](../../collection/Inside-Comparison/fragment.txt) independently trace out sites, condition classical strings, test the ellipse and complementary identity, and compare the gap predicted by each triple to the third eigenvalue of the full matrix. The results concern ideal states and a specified generator. They make no inference from a static histogram alone to the preparation mechanism.

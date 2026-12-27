# What the endpoint determines

**R272 · Inverse problem and limitations**

[Guide](README.md) · [Forward experiment](Port.md) · [Path simulation](chain.py) · [Results](chain.txt)

## 1 · Counting sites without seeing them

For the open path in [Port](Port.md), label the unknown positive link magnitudes $b_1,\ldots,b_{n-1}$. Denote the endpoint vector by $e_1$. The alternating sign symmetry of $h$ pairs eigenvalues at opposite signs with equal first-site weights. Consequently the complex diagonal return is real. The forward protocol gives

$$
f_j=f(j\delta)=\sum_{\alpha=1}^n w_\alpha z_\alpha^j,
\qquad z_\alpha=e^{-i\delta E_\alpha},\qquad w_\alpha=|\langle e_1,\psi_\alpha\rangle|^2.
$$

Every eigenvector has nonzero first entry. Otherwise the first row of the eigenvalue equation and successive nonzero links would make every entry vanish. The same argument applied to a linear combination rules out repeated eigenvalues. Thus every weight is positive. Require a calibrated step with $\delta\max |E_\alpha|<\pi$. Without this, a two-site chain sampled at integer times cannot distinguish link $0.7$ from $2\pi-0.7$.

From $f_0,\ldots,f_N$ with $N\ge n$ build the $(N+1)$-square matrix $T_{ij}=f_{|i-j|}$ starting at zero. This is a Vandermonde matrix times the diagonal of weights times the conjugate transpose. The rank is exactly $n$. For the leading $n$ rows compare columns $0,\ldots,n-1$ and $1,\ldots,n$. The second block uses the same factorization as the first with one extra diagonal of conjugated roots. The generalized eigenvalues are therefore $\overline{z_\alpha}$. Their principal arguments divided by $\delta$ give the energies. Solve the Vandermonde system for the weights. Positivity and normalization are model checks.

## 2 · The canonical sites

On the space of spectral values start with the unit vector of square-root weights. Apply the diagonal energy matrix, removing the components already constructed, and normalize the remainder. Repeat until the space is exhausted. Equivalently orthonormalize $1,E,\ldots,E^{n-1}$ against the weighted measure, with positive leading coefficients. Multiplication by $E$ has zero entries farther than one diagonal from the main one by orthogonality and symmetry. Reflection symmetry of the measure makes its diagonal zero. The successive remainder norms are positive and give the $b_i$.

On an actual positive path this recovers the sites in order. Indeed $h e_1=b_1 e_2$ and $h e_j=b_{j-1}e_{j-1}+b_j e_{j+1}$, so the normalized remainder at each step is the next site. This gives canonical vectors as polynomials in the generator applied to the port. It does not furnish independent physical actuators at those sites. If an external law specifies $b_j=1/\ell_j$ in chosen units, the $\ell_j$ follow. Time alone did not establish this length convention.

**Moment version.** Let $`m_k=(h^k)_{11}`$. Each contribution is a walk returning to the first site. At order $2j$ the only walk reaching site $j+1$ goes directly out and back. Hence

$$
m_{2j}=P_j(b_1,\ldots,b_{j-1})+\prod_{i=1}^j b_i^2.
$$

Compute $P_j$ on the already recovered prefix. A positive residual determines the next link. A zero residual at the next test terminates the connected path for exact data. A negative one rejects the premise. For example the first three even moments are $b_1^2$, $b_1^2(b_1^2+b_2^2)$ and $b_1^2(b_1^2+b_2^2)^2+b_1^2b_2^2b_3^2$. [Lean](Record.lean) checks selected scalar steps. The path counting argument is on paper.

## 3 · The ambiguity that survives

Let $W$ be any orthogonal transform fixing the port. The matrix $WhW^\mathsf T$ has exactly the same endpoint return at every time. It can couple the first site to every hidden coordinate. The [example](chain.py) changes one neighbor into five. The same freedom acts on the many-body model by second quantization. Conjugating the state and effect too leaves the entire set of endpoint experiments unchanged. A completely disconnected sector can be added without affecting the trace.

Hence the actual result is a **unique minimal path representative** with positive links, given the assumed path and port. With unrestricted network structure it is a canonical representation of the observable part of the dynamics, with many possible physical realizations. Recovering genuine spatial sites requires a further test of locality or more independent physical ports. Neither the 91-pair test nor the present inference supplies one by itself.

## 4 · Prior work

The endpoint inverse problem is classical. See [Gesztesy and Simon on inverse spectral analysis for Jacobi matrices](https://authors.library.caltech.edu/records/zvw7k-jcq35). [Burgarth, Maruyama and Nori](https://arxiv.org/abs/0810.2866) study coupling estimation from restricted spin-chain access, including counting spectral peaks. [Di Franco, Paternostro and Kim](https://arxiv.org/abs/0812.3510) study access without initializing the whole chain. [Sone and Cappellaro](https://arxiv.org/abs/1702.03280) connect probe dynamics and system dimension. [Hosseini Lapasar and colleagues](https://arxiv.org/abs/1111.1381) report a related end-spin experiment.

The question here is how a calibrated endpoint return can still be obtained **after an unknown common final filter**, with arbitrary repeated input and no physical backward propagation. The interference readout is related to [Ortiz and colleagues](https://arxiv.org/pdf/cond-mat/0012334#page=22). The evidence does not establish priority or an experimental demonstration of this particular protocol.

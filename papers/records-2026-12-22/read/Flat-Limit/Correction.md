[All studies](../../ORDER.md) · [Original source](../../collection/Flat-Limit/Correction.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A correction that can be priced before seeing the target

**Research result · 21 December 2026**  
[Guide](README.md) · [Reusable correction](../../collection/Flat-Limit/receiver.py) · [Source experiment](../../collection/Flat-Limit/cell_maps.py) · [Forecast receipt](../../collection/Flat-Limit/before.txt) · [Full comparisons](../../collection/Flat-Limit/cell_maps.txt) · [Lean](../../collection/Flat-Limit/Receiver.lean)

## The target and the modeller's restriction

The [Poincaré Maps paper](https://www.nature.com/articles/s41467-020-16822-4) builds a representation of similarities among observations. The pinned [data code](https://github.com/facebookresearch/PoincareMaps/blob/7ffa518cabe6e6424a875d480c4298bda3bd9678/data.py) uses a symmetric weighted neighbourhood graph, its unnormalized Laplacian $L$ and
$$T=(I+L)^{-1}.$$
For a connected graph the inverse is strictly positive. For example, it integrates the continuous-time transition kernel $e^{-sL}$ with weight $e^{-s}$ over positive $s$. The matrix is symmetric, and $L\mathbf 1=0$ implies each row and each column sums to one. Equivalently the target is the transition table at an independent exponentially distributed observation time on this mathematical graph.

The [training setup](https://github.com/facebookresearch/PoincareMaps/blob/7ffa518cabe6e6424a875d480c4298bda3bd9678/main.py) uses the [Laplace decoder](https://github.com/facebookresearch/PoincareMaps/blob/7ffa518cabe6e6424a875d480c4298bda3bd9678/model.py#L143) with symmetric distances, $K_{ij}=\exp(-\gamma d_{ij})$ and $P_{ij}=K_{ij}/Z_i$, where $Z_i=\sum_j K_{ij}$. Consequently
$$\boxed{\frac{P_{ij}}{P_{ji}}=\frac{P_{ii}}{P_{jj}}.}$$
An exact symmetric positive target would have to have a constant diagonal. This applies equally to symmetric distance kernels in a Euclidean or hyperbolic space whenever the self-kernel is constant. It is a limitation of this decoder. The published objective is approximate visualization and the authors need not claim exact fitting.

The diagonal ratios in our reconstructions are **6.02, 6.70 and 17.48** for Olsson, Moignard2015 and Paul. For any pair, if the four corresponding log probabilities are fitted within $b$, the identity forces $4b\ge|\log(T_{ii}/T_{jj})|$. For Paul the worst ratio implies at least a factor $17.48^{1/4}\simeq2.04$ somewhere among four entries. Such a guarantee can concern tiny probabilities and need not imply a large average loss.

## Add one weight per destination, without training a new embedding

For any fixed strictly positive symmetric $K$, choose $a_i>0$ such that $Q_{ij}=a_iK_{ij}a_j$ has row sums one. This is symmetric matrix scaling, also known as [Sinkhorn normalization](https://arxiv.org/abs/2006.00402). Existence and uniqueness here follow by minimizing
$$\tfrac12\sum_{ij}K_{ij}e^{b_i+b_j}-\sum_i b_i,\qquad a_i=e^{b_i}.$$
The positive diagonal terms give strict convexity and coercivity. Stationarity gives the required row sums. At inference the equivalent row-normalized decoder adds $\log a_j$ to the logit of destination $j$. The supplied function uses damped simultaneous scaling and verifies convergence. No cell labels or target feature vectors are needed.

Define $D(T\Vert P)=n^{-1}\sum T_{ij}\log(T_{ij}/P_{ij})$. For **every** doubly stochastic target,
$$\boxed{D(T\Vert P)-D(T\Vert Q)=D(Q\Vert P)=\frac1n\sum_i\log(a_i^2 Z_i)\ge0.}$$
Indeed $\log(Q_{ij}/P_{ij})=\log Z_i+\log a_i+\log a_j$. Row and column sums are sufficient to fix its average. This is the information-projection identity in this specific model. In fact $Q$ minimizes forward KL among all destination biases. Replacing $P$ by any such biased decoder still gives a row term plus a column term and the same proof. [Six formal statements](../../collection/Flat-Limit/Receiver-log.txt) include this separable identity and nonnegativity under their hypotheses. We claim no discovery of matrix scaling or information projection.

## An actual prediction from a saved map

After inspecting Olsson and Moignard we selected the publicly available Paul coordinates. The [forecast](../../collection/Flat-Limit/before.py) read those coordinates only, before downloading Paul.csv. We had already seen the public code, filenames and the first two outcomes. The forecast is local, without outside registration. Paul was already used to train its published coordinates. This is a test of an algebraic prediction on a further table, not an out-of-sample claim about cells.

The coordinate-only calculation gave a **0.015011684666 nat per row** drop in forward divergence. The measured difference on the separately reconstructed target was **0.015011684666**. The agreement is mathematically required up to precision, so the more informative empirical question was whether the project's symmetric loss also decreased. That direction was written in [the same receipt](../../collection/Flat-Limit/before.txt).

| Saved coordinates | Original symmetric KL | Simple bias from target diagonal | Balanced, coordinates only | Balanced reduction |
|---|---:|---:|---:|---:|
| Olsson, 382 | 0.350402 | 0.337252 | 0.310485 | 11.39% |
| Moignard2015, 3,934 | 0.745488 | 0.769646 | 0.709470 | 4.83% |
| Paul, 2,730 | 0.300806 | 0.308373 | 0.272800 | 9.31% |

The simple bias uses $a_i=\sqrt{T_{ii}}$ followed by row normalization. It worsened the last two fits. The balanced change improved all three, while [a three-point counterexample](../../collection/Flat-Limit/receiver.txt) makes the symmetric loss worse even when forward KL necessarily improves. The tested correction retains the saved coordinates and all pair distances. It changes the probabilities read from them.

## What was actually compared

The [local design](Plan.md) describes the first two comparisons. The later Paul calculation and further spectral tests were chosen afterward. We read the numeric features of each table in the pinned repository, omit the final label column, remove constant features, apply centred principal components when specified and form the union of nearest-neighbour edges. Edge weights are $\exp[-d/(\sigma p)]$ with feature count $p$ after preprocessing. We used $(k,\sigma,p)$ of $(15,1,20),(10,1,42),(15,2,20)$ respectively and $\gamma=2$ throughout, following the **saved filenames**. The README training example uses a different Moignard setting. All reconstructed graphs were connected and had no ties at the neighbour cutoff. Symmetric KL is the row mean of both KL directions combined with the source's logarithm floor.

These are independent double-precision reconstructions. Exact PCA by singular value decomposition can differ from randomized PCA used during training. We did not retrain the networks or assert bitwise agreement with the historical target. The guaranteed forward difference holds for any doubly stochastic reconstruction. The symmetric scores can depend on reconstruction settings. The computed agreement concerns the graph objective. Neither fate prediction nor clinical benefit was evaluated.

[What still fails even after reweighting](Spectrum.md) · [What happens when cells are grouped](Windows.md)

# Sources and scope

The ten issues below were already public. Credit for the reports and upstream proposals belongs to their authors. We checked default-branch source and discussion, then tested installed CPU packages. No pull request below was built for this study.

1. [scikit-learn #35754](https://github.com/scikit-learn/scikit-learn/issues/35754). The unweighted path casts integer cumulative counts to the floating score dtype. [#35751](https://github.com/scikit-learn/scikit-learn/pull/35751) concerns regression metrics. The issue explicitly asks contributors to wait. This is an independent binary ranking experiment.
2. [TensorFlow #130356](https://github.com/tensorflow/tensorflow/issues/130356). Squared norms are computed before the square root. Compare [#130357](https://github.com/tensorflow/tensorflow/pull/130357). Only dense global clipping is included.
3. [Optax #1821](https://github.com/google-deepmind/optax/issues/1821). Compare [#1822](https://github.com/google-deepmind/optax/pull/1822) and [#1899](https://github.com/google-deepmind/optax/pull/1899). A float32 sum of squares has a finite range too. The two-scale control explicitly uses a separate, deliberately naive rescaling formula.
4. [Hugging Face Transformers #52332](https://github.com/huggingface/transformers/issues/52332). Compare [#52356](https://github.com/huggingface/transformers/pull/52356). The two-entry test runs the installed ZayaQKNorm module with unit learned temperature and explicit half precision. No checkpoint or downstream text generation is involved.
5. [PyTorch #202948](https://github.com/pytorch/pytorch/issues/202948). The discussion already proposes normalization. Compare [the broader numerical tracker](https://github.com/pytorch/pytorch/issues/203520). The tested reference uses two independently rescaled vectors and includes the per-vector additive regularizer in scaled units.
6. [JAX #39899](https://github.com/jax-ml/jax/issues/39899). [#40819](https://github.com/jax-ml/jax/pull/40819) closed. The discussion includes a preference for explicit user-side promotion. Our function explicitly returns a wider value.
7. [Keras #24400](https://github.com/keras-team/keras/issues/24400). Compare [#24415](https://github.com/keras-team/keras/pull/24415) and [the separate gradient report](https://github.com/keras-team/keras/issues/23546). We test forward values on JAX only.
8. [Apple MLX #5226](https://github.com/ml-explore/mlx/issues/5226). Compare [#5338](https://github.com/ml-explore/mlx/pull/5338). This reference materializes float32 data and tests both mean and variance. Metal performance is unknown.
9. [SciPy #26113](https://github.com/scipy/scipy/issues/26113). Compare [#26135](https://github.com/scipy/scipy/pull/26135). Our reference handles a one-sample, two-sided test against zero and returns only statistic and probability. No general confidence-interval conversion.
10. [NumPy #19097](https://github.com/numpy/numpy/issues/19097) and [#32372](https://github.com/numpy/numpy/issues/32372). The earlier discussion and [#31927](https://github.com/numpy/numpy/pull/31927) cover scaling and finite-range failure. Here the scale is applied before squaring even for very small inputs.

## Relevant earlier methods

Safe scaling of Euclidean norms predates this project. See [LAPACK DNRM2](https://icl.utk.edu/users/mgates3/lapack/explore-html/d1/d2a/group__nrm2_gab5393665c8f0e7d5de9bd1dd2ff0d9d0.html) and Anderson, Algorithm 978, 2017. Score counts, ordered accumulation, rank statistics and histogram algorithms are established methods. [Tatti, Efficient estimation of AUC in a sliding window](https://ecmlpkdd-storage.s3.eu-central-1.amazonaws.com/former-websites/2018/wp-content/uploads/2018/09/250.pdf) discusses exact ordered methods and approximation in a different setting. Our implementation supports addition and merging only. We make no priority claim for the algorithm or the distinguishability argument.

## Source snapshot on 1 January 2027

Links track default branches. Git blob IDs identify the exact source files examined.

| Source | Git blob |
|---|---|
| [tensorflow/tensorflow](https://github.com/tensorflow/tensorflow/blob/master/tensorflow/python/ops/clip_ops.py#L296) | `6787e163b99224a033559bd41219d8f02918b5a1` |
| [google-deepmind/optax](https://github.com/google-deepmind/optax/blob/main/optax/transforms/_clipping.py#L97) | `4c376c2f1e618410688301fceb88440a3c56bdf0` |
| [pytorch/pytorch](https://github.com/pytorch/pytorch/blob/main/aten/src/ATen/native/Loss.cpp#L194) | `dbfca41b1804283a7ca4987acfe570659eacb495` |
| [keras-team/keras](https://github.com/keras-team/keras/blob/master/keras/src/ops/nn.py#L2680) | `452e7751af5f233092223acdeae6aeca9e8785bd` |
| [jax-ml/jax](https://github.com/jax-ml/jax/blob/main/jax/_src/numpy/linalg.py#L1285) | `92fe2e915b4afee3f29a15ece2c57baacfda1513` |
| [numpy/numpy](https://github.com/numpy/numpy/blob/main/numpy/linalg/_linalg.py#L2758) | `61d05169f2e78e2ad11f2aa6c1eb61e1c120e672` |
| [ml-explore/mlx](https://github.com/ml-explore/mlx/blob/main/mlx/ops.cpp#L2468) | `e9d7bbfb7b5070af030e0c17cbb96f00ebe61389` |
| [scipy/scipy](https://github.com/scipy/scipy/blob/main/scipy/stats/_stats_py.py#L6285) | `25a97cc51d67052506a3a2ae4376547b23f92ea2` |
| [huggingface/transformers](https://github.com/huggingface/transformers/blob/main/src/transformers/models/zaya/modeling_zaya.py#L261) | `5d1abc646901c8485a92c2dc2a32059b5d84b5c5` |
| [scikit-learn/scikit-learn](https://github.com/scikit-learn/scikit-learn/blob/main/sklearn/metrics/_ranking.py#L1062) | `42c290ed8d75c9ad336664929ecf5b465e48ff00` |

# R368 · Reconstructing a reverse response from forward readings

[Lean proof](Reciprocal.lean) · [Axiom report](Reciprocal-log.txt)

An axis $x$ evolves under an orthogonal map $U$ in a real inner-product space. The autocorrelations are $a_n=\langle x,U^n x\rangle$. For coefficients $c_0,\ldots,c_N$, set $w=(-1,c_0,\ldots,c_N)$. The proof identifies an observable scalar with a squared error.

```math
\sum_{i,j=0}^{N+1} w_i w_j a_{|i-j|}
=\left\|\sum_{k=0}^{N} c_k U^k x - U^{-1}x\right\|^2 .
```

When this score vanishes, the coefficients recover the inverse on this axis in **every** orthogonal realization matching the first $N+2$ readings. The competing space can have a different dimension. For any second axis $z$, the reversed response is then

$$
\langle x,Uz\rangle = \sum_{k=0}^{N} c_k \langle z,U^k x\rangle .
$$

The theorem `paired_error` also allows an estimated score at most $\delta$ and an absolute error at most $\epsilon$ on every autocorrelation used. For a unit second axis the squared response error is at most $\delta + \epsilon (\sum_i |w_i|)^2$, assuming exact forward cross readings. Large coefficients amplify measurement uncertainty.

The final scalar calibration step assumes $B=bt$, $C=ct$, $d=bc$, and nonzero $B,C$. It gives $b^2=dB/C$ and $c^2=dC/B$. Individual signs, access to these particular products, and the physical justification for a common factor $t$ require additional input. A finite matching record alone does not guarantee that the score vanishes.

Check in the pinned environment with `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Reciprocal.lean`.

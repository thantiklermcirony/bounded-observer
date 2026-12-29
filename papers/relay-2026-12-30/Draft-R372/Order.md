# R372 · What the order of a pulse and a wait can identify

[Lean proof](Order.lean) · [Axiom report](Order-log.txt)

Assume the generator $H$ is known and the order-sensitive data determine $[H,B]=HB-BH$. Let $P$ project onto the proposed local region. Take exterior seeds $v_i$ with $Pv_i=0$. The key hypothesis is

```math
\mathrm{span}_{\mathbb C}\{H^k v_i:i,\ k\ge0\}=\mathcal H .
```

If $B$ kills the seeds and commutes with $H$, then it kills their entire span. For self-adjoint $H,P$ the weaker condition $PB=B$ suffices. In that case the adjoint $B^\dagger$ kills the seeds and commutes with $H$. This proves that two operators with range in the region and identical commutator data must coincide. The usual support condition $PBP=B$ implies the range condition when $P^2=P$.

## Quantitative version

For a seed $v$ with $Bv=0$, telescoping the commutator yields

```math
BH^k v=-\sum_{j=0}^{k-1}H^{k-1-j}[H,B]H^j v,\qquad
\|BH^k v\|\le k\|H\|^{k-1}\|[H,B]\|\|v\|
```

for $k\ge1$, with zero gain at $k=0$. Suppose a finite list of powers admits a reconstruction $x=\sum_i T_i(x)H^{k_i}v_i$ with bounded linear coefficient functionals. Repeated seeds are allowed. Then two operators with range in $P$ satisfy

```math
\|B-D\|\le C\|[H,B]-[H,D]\|,\qquad
C=\sum_{i:k_i>0}\|T_i\| k_i\|H\|^{k_i-1}\|v_i\|.
```

The bound depends on the reconstruction. A large $C$ can make a formally unique answer hard to estimate. The proof assumes the seed span for exact recovery and the displayed reconstruction for the error bound. Access to the full commutator and a calibrated generator remain experimental assumptions.

Run `lake env lean -j3 -DwarningAsError=true /absolute/path/to/Order.lean` in the pinned environment.

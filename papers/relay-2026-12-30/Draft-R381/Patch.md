# What survives when the distant mass reading vanishes?

**Daniel John Murray · Bounded Observer · R381 local mathematical draft · 29 December 2026**

[Direct computation](cell.py) · [Recorded results](cell.txt) · [When a signal survives](Field.md)

A local insertion in a web can change many connections, yet increasingly long waves report less and less of what we might have called mass. Here is an explanation for a particular class of webs. It also predicts what can be read in the much smaller residual. All statements concern finite harmonic networks and limits of their responses. The physical interpretation is an open question.

## 1. Define what is being measured

Start with a connected infinite graph periodic under three independent translations, with finitely many vertices and finitely many positive undirected weighted edges per cell. One counts each edge once, including bonds crossing a cell boundary. All cells repeat. Give the vertex types positive weights $r_a$, with sum $R$ in one cell. Assign harmonic positions
$$
 X_{na}=n+x_a,\qquad \sum_j q_{ij}(X_j-X_i)=0.
$$
Here $n$ is a triple of cell indices. Solve for the offsets $x_a$ on the cell with prescribed translations. The cell Laplacian is invertible on the complement of constants, and the offset forcing sums to zero by edge reversal. This defines the positions up to translation. No assumption of isotropic lengths is required. A rank-three periodic background, a choice of conductance and a volume measure **are** assumptions.

Let $d_e$ be the lifted displacement of a bond and $A=\sum_{e\ {\rm per\ cell}} q_e d_e d_e^\top$. Connectivity on the infinite cover makes $A$ positive definite. A vanishing quadratic form would make a linear functional of the harmonic positions constant across every edge and hence across every period.

Take an $L^3$ supercell with periodic identification. Use lifted local displacements at every seam. For a nonzero wave $k=2\pi h/L$ tending to zero, with integer $h$, set

```math
 p(k)=k^\top A k/R,\qquad
 \Delta V(k)=\sum_{\rm new} r'_i e^{-ik^\top X'_i}
                   -\sum_{\rm old} r_i e^{-ik^\top X_i},
 \qquad M(k)=p(k)\Delta V(k)/8 .
```

The old sum is zero away from reciprocal cell modes. Positions use cell units, so in period-one coordinates the wave label is $2\pi h$ and the energy per volume carries $L^{-2}$. We compare the same winding on both systems. The factor eight specifies a convention, motivated by the programme's linearized conformal calibration. It does not independently identify physical mass. The complex phase retains location. Place the defect near the origin and take the real part if an in-phase reading is wanted.

## 2. A compact change cannot produce the needed pole

Allow a fixed finite change to edges and volumes in a bounded patch, including a finite insertion attached to old terminals. Require no new winding, a common bounded lift of the patch, and a connection to the old graph for every new component. Eliminate the inserted vertices by harmonic extension. Their Dirichlet block is invertible, so minimizing their energy gives a Schur complement on the terminals. Denote the **change** in terminal stiffness by $C$. It is real symmetric and kills constants. It need not be positive. Include in $C$ any local changes of old bonds. Assume the modified reduced form on periodic displacements is at least a fixed positive multiple of the old form, uniformly in $L$. A positive attachment with all old edges retained satisfies this immediately. A bounded change with replacement paths of uniformly bounded resistance for the affected edges also works.

Write $\Delta R$ for total volume change including new vertices. Write $\Delta E_L$ for the change in **total** harmonic energy tensor, new relaxed sum over all bonds minus $L^3 A$. Fix zero mean displacement on old sites. Then

```math
 \boxed{\displaystyle \Delta V(k)=\Delta R+
 R\,\frac{k^\top\Delta E_L k}{k^\top A k}+O(|k|).}
```

In particular $\Delta E_L=O(1)$, $\Delta V(k)=O(1)$ and $M(k)=O(|k|^2)$, uniformly along these small nonzero modes. Recomputing pitch from the new global energy and volume changes it by relative order $L^{-3}$ only. A source with the intended finite nonzero limiting reading would instead require a volume coefficient growing like $1/p$.

### Proof of the local source and its first moment

Let $\mathcal L$ denote the old positive graph Laplacian. On old vertices the displacement $u=X'-X$ satisfies, column by column,
$$
 \mathcal L u=f=-C(X+u).
$$
Here $C$ acts on the terminal list in its common local lift and results are extended by zero. Test the equation $(\mathcal L+C)u=-CX$ with $u$. Coercivity bounds its left side below by a constant times the old displacement energy. The right side is bounded by a constant times the square root of that energy because $CX$ has zero sum and terminal differences are controlled along fixed old paths. Thus the energy, terminal differences and $f$ are uniformly bounded. The forcing is supported near the defect and sums to zero.

The old position is stationary under periodic corrections. Expanding the relaxed energy and using the displacement equation gives
$$
 \Delta E_L=u^\top\mathcal L u+(X+u)^\top C(X+u)=-X^\top f .
$$
Only terminal values of $X$ enter the last two products. This is a signed identity. In particular the first moment is symmetric. The scalar quadratic calculation and zero-sum step are checked in [Signal.lean](Signal.lean).

### Proof of the Fourier estimate

Use the unnormalized transform $\widehat u_a(k)=\sum_n e^{-ik^\top X_{na}}u_{na}$, with vector values taken as columns. In this harmonic gauge the cell symbol $H(k)$ acts on a type amplitude $v$ by summing $q_{ij}(v_i-e^{ik^\top d_{ij}}v_j)$ at a representative of each type. The constant amplitude is denoted by $\mathbf1$. Direct Taylor expansion gives

```math
 H(k)\mathbf1=O(|k|^2),\qquad
 \mathbf1^* H(k)\mathbf1=k^\top A k+O(|k|^4).
```

The first-order terms in the first equation cancel by harmonicity. In the second, each unoriented edge contributes $2q_e(1-\cos(k^\top d_e))$. The block perpendicular to constants has a uniformly bounded inverse near zero by finite cell connectivity. Away from zero within a fundamental zone, a null amplitude would extend to a constant on the connected cover, impossible at a nontrivial character. Hence no other singularity occurs.

Write $\widehat u_a=v+w_a$ with $\sum_a w_a=0$. Eliminating $w$ changes the summed scalar denominator by $O(|k|^4)$ and its numerator by $O(|k|^2)$ for bounded forcing. The latter before elimination is
$$
 \sum_i e^{-ik^\top X_i}f_i=-i f^\top X k+O(|k|^2)
 =i\Delta E_L k+O(|k|^2).
$$
Consequently $v=i\Delta E_L k/(k^\top A k)+O(1)$ and $w=O(1)$. At zero use the mean-zero inverse on the optical block. Parseval now bounds $\sum_i|u_i|^2$ independently of $L$. Indeed the nonzero small-mode bound costs at most a constant times $L^{-3}\sum_{0<|h|\lesssim L} L^2/|h|^2=O(1)$ in three dimensions.

Inserted vertices have bounded lifted positions by the maximum principle, since old terminal displacements are now bounded absolutely. The changed weights and inserted sites therefore contribute $\Delta R+O(|k|)$. For the old weights expand the new phase to first order. The remainder costs at most $`\max_a r_a\, |k|^2\sum_i|u_i|^2/2`$. The linear contribution is $-i k^\top\sum_a r_a\widehat u_a$, giving exactly the displayed sign and coefficient.

## 3. What is still observable?

If total added volume is known, the leading directional values determine the symmetric change of the energy tensor up to the displayed errors. For example, use the three coordinate directions and their three pairwise sums. Multiply the corrected readings by $k^\top A k/R$ and use polarization. If added volume is unknown there is a precise ambiguity. Replacing $\Delta E_L$ by $\Delta E_L+cA$ and $\Delta R$ by $\Delta R-cR$ leaves every leading reading unchanged. Directional differences survive. This is a way to test a proposed explanation of a fading signal.

[The finite check](cell.txt) uses a deliberately anisotropic two-site cell with a new four-terminal star and two changed bonds. At $L=48$ the in-phase volume changes are 3.289122 and 1.858721, against predictions 3.291422 and 1.859890. The script reports a separate Euclidean label factor $|k|^2/8$ for scale comparison, and the last column uses the harmonic pitch $p(k)=k^\top A k/2.6$. The distinction matters for comparing directions. Neither convention changes the vanishing limit.

## 4. Limits and prior work

The theorem covers a stable finite perturbation of a fixed periodic solid. It does not automatically cover random media, changing cell structure, growing inclusions, a soft instability or a genuine new winding. A curved near region and a nonzero distant reading are different mathematical conditions.

Schur elimination is standard [Kron reduction](https://arxiv.org/abs/1102.2950). The use of lattice Green functions, acoustic modes and multipoles has close precedents in [Olson and Ortner on multilattices](https://arxiv.org/abs/1608.08930) and [Braun, Hudson and Ortner on far-field expansions](https://arxiv.org/abs/2108.04765). The calculation here specializes to the programme's harmonic volume observable and compares it to relaxed stiffness in finite periodic boxes. No claim of priority or physical validation is made.

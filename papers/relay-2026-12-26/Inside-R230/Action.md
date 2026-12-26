# What each curvature term contributes

**Daniel John Murray · The Bounded Observer · R230 · Technical note for review**

[Overview](README.md) · [Covariant implementation](response.py) · [Direct variation](action.py) · [Replay output](action.txt)

The inverse problem depends on identifying which combinations of gravitational derivatives have a measurable effect. An error in a normalization or a missing derivative here can survive a subsequent full-rank test. We therefore compute the same response twice, first by covariant variation and then by differentiating coordinate expressions for the action density.

## 1 · Conventions and chain rule

Use $+---$, the Levi-Civita connection, $\varepsilon^{0123}=1/v$ with $v=\sqrt{|\det g|}$, and

```math
R^a{}_{bcd}=\partial_c\Gamma^a_{db}-\partial_d\Gamma^a_{cb}
             +\Gamma^a_{ce}\Gamma^e_{db}-\Gamma^a_{de}\Gamma^e_{cb}.
```

Write $`S_{bd}=R^a{}_{bad}`$, $R=g^{bd}S_{bd}$ and take the four arguments $I=(R,P,G,Q)$ in that order, with

$$
P=\tfrac12\varepsilon^{abcd}R_{ab}{}^{ef}R_{cdef},\qquad
Q=S_{ab}S^{ab},\qquad G=R_{abcd}R^{abcd}-4Q+R^2 .
$$

Define the bulk response by $`\delta\int vF=\int v\mathcal E_{ij}(F)\,\delta g^{ij}`$ for compactly supported variations in the chart. A scalar weight $z$ is held fixed in $\mathcal E(zI_A)$. Put

$$
W_A(z)=\mathcal E(zI_A)-z\mathcal E(I_A).
$$

The variation of the density is exactly $\sum_A F_A\delta(vI_A)+(F-\sum_A F_A I_A)\delta v$ where $F_A=\partial F/\partial I_A$. Integrating the first term with its position-dependent weights gives

$$
\mathcal E(F)=-\tfrac12(F-\sum_A F_A I_A)g+
\sum_A\left[F_A\mathcal E(I_A)+W_A(F_A)\right].
$$

In the weighted variation one first treats the weight as independent, then evaluates it at $F_A$. This identity follows directly from the first variation, so it also holds for a singular Hessian of $F$. For general context on separating bulk and boundary variations see [Iyer and Wald, section 3](https://arxiv.org/pdf/gr-qc/9403028).

## 2 · Four local operators

**Scalar curvature.** The Palatini identity $\delta S_{ij}=\nabla_a\delta\Gamma^a_{ij}-\nabla_j\delta\Gamma^a_{ai}$ and two integrations by parts give

```math
\mathcal E(R)=S-\tfrac12 Rg,\qquad W_R(z)_{ij}=g_{ij}\Box z-\nabla_i\nabla_j z .
```

**Squared Ricci tensor.** Keep the order of the two derivatives in

```math
\mathcal D(X)_{ij}=\Box X_{ij}+g_{ij}\nabla_a\nabla_b X^{ab}
-\nabla_a\nabla_i X^a{}_j-\nabla_a\nabla_j X^a{}_i .
```

For $h_{ij}=\delta g_{ij}$ the connection variation gives

```math
2\delta S_{ab}=\nabla_c\nabla_a h_b{}^c+\nabla_c\nabla_b h_a{}^c
-\Box h_{ab}-\nabla_b\nabla_a h^c{}_c .
```

Contract with $z S^{ab}$, integrate twice and use $\delta g^{ij}=-h^{ij}$. The resulting contribution is $\mathcal D(zS)$. Varying the two inverse metrics and the volume gives the remaining terms, so

```math
\begin{aligned}
\mathcal E(Q)_{ij}&=2S_{ia}S^a{}_j-\tfrac12 Qg_{ij}+\mathcal D(S)_{ij},\\
W_Q(z)&=\mathcal D(zS)-z\mathcal D(S).
\end{aligned}
```

The difference retains both products of first derivatives, one on $z$ and one on $S$. Commuting derivatives without the associated curvature terms would alter the first equation.

**Euler density.** Set

$$
L_{abcd}=R_{abcd}-(g_{ac}S_{bd}-g_{ad}S_{bc}-g_{bc}S_{ad}+g_{bd}S_{ac})
+\tfrac12 R(g_{ac}g_{bd}-g_{ad}g_{bc}).
$$

At fixed metric the derivative of $G$ with respect to the curvature is $2L^{abcd}$ on tensors with the curvature symmetries, by expanding the three squares. Contracted Bianchi gives $\nabla^a L_{abcd}=0$, and the pair symmetries give the corresponding identity in each slot. The second-derivative part of $\delta R_{abcd}$ is

$$
\tfrac12(\nabla_c\nabla_b h_{ad}+\nabla_d\nabla_a h_{bc}
-\nabla_d\nabla_b h_{ac}-\nabla_c\nabla_a h_{bd}).
$$

Contract with $2zL^{abcd}$ and integrate twice. Only second derivatives of the weight remain from these terms. The residual unweighted Euler tensor vanishes in four dimensions. One way to see this is to expand $`G=\tfrac14\delta^{abcd}_{efgh}R^{ef}{}_{ab}R^{gh}{}_{cd}`$ with the determinant convention for the generalized delta. Varying the connection contributes a divergence by antisymmetry and Bianchi. The volume variation and the two inverse metric variations combine by expansion along the first row into $`-\tfrac18\delta^{iabcd}_{jefgh}R^{ef}{}_{ab}R^{gh}{}_{cd}`$, identically zero by antisymmetrization over five indices. Hence

```math
\mathcal E(G)=0,\qquad W_G(z)_{ij}=4 L_{icjd}\nabla^c\nabla^d z .
```

The dependence on derivatives of a Gauss–Bonnet coefficient is familiar in modified gravity. See [Nojiri and Odintsov, section 2](https://arxiv.org/pdf/hep-th/0508049).

**Pontryagin density.** Write $`vP=-[abcd]R^e{}_{fab}R^f{}_{ecd}/2`$ with the alternating symbol. Vary either curvature, integrate once and use Bianchi. The result is $`2v(\partial_a z)\varepsilon^{abcd}\delta\Gamma^e_{bf}R^f{}_{ecd}`$ in the integral. The connection contraction equals $`R^{fj}{}_{cd}\nabla_f h_{bj}`$ by antisymmetry of the raised curvature pair. Integrating once more gives $\mathcal E(P)=0$ and

```math
W_P(z)^{ij}=2\,\mathrm{Sym}_{ij}\left[
\varepsilon^{aicd}\left((\nabla_f\nabla_a z)R^{fj}{}_{cd}
+(\partial_a z)\nabla_f R^{fj}{}_{cd}\right)\right].
```

Symmetrization includes division by two. Lower both indices for comparison with the other tensors. In the code $`\nabla_f R^f{}_{jcd}=\nabla_c S_{jd}-\nabla_d S_{jc}`$. For the two-argument $F(R,P)$ field equations compare [Motohashi and Suyama, equation 5](https://arxiv.org/pdf/1107.3705).

These formulas concern local metric variations. They do not settle boundary or global topological observables.

## 3 · Count the columns

Each $W_A$ uses at most two derivatives of a weight and kills a constant. At a given event let $`I_*`$ be its fixed curvature tuple. For a multi-index $\alpha$ of total degree two or three, set $`H_\alpha=(I-I_*)^\alpha/\alpha!`$. Then

```math
\mathcal E(H_\alpha)\big|_*=
\sum_{A:\,\alpha_A>0}W_A(H_{\alpha-e_A})\big|_* .
```

The value of $H_\alpha$ and all its first partials vanish at the event. Higher degrees give zero even after differentiating each first partial twice. For a smooth $F$ the chain rule is therefore exhausted by its derivatives through third order. The isotropic term is a multiple of the metric and the unweighted $P,G$ responses vanish. This leaves the unweighted $R,Q$ responses, ten second derivatives and twenty third derivatives. Full rank of these 32 columns is a separate property of the records.

## 4 · A second calculation from the coordinate density

[The check](action.py) takes the fourth-order Taylor polynomial of the metric and reconstructs the all-lower curvature directly. With $u=g^{-1}$ and $\Gamma_{abc}$ the connection of the first kind,

$$
R_{abcd}=\tfrac12(g_{ad,bc}+g_{bc,ad}-g_{ac,bd}-g_{bd,ac})
+u^{ij}(\Gamma_{iad}\Gamma_{jbc}-\Gamma_{iac}\Gamma_{jbd}).
$$

On the six ordered choices $`a<b`$ of a pair form the matrices

$$
Y_{ab,cd}=R_{abcd},\quad D_{ab,cd}=u^{ac}u^{bd}-u^{ad}u^{bc},\quad J_{ab,cd}=[abcd].
$$

Restoring the two orientations of each pair yields

$$
R=2\mathrm{tr}(DY),\qquad K=4\mathrm{tr}(DYDY),\qquad
P=\frac4v\mathrm{tr}(JYDY),
$$

where $K=R_{abcd}R^{abcd}$. Reconstruct $S_{bd}=u^{ac}R_{abcd}$ independently and set $Q=\mathrm{tr}(uSuS)$, $G=K-4Q+R^2$.

For each independent symmetric metric entry and each unordered partial derivative $m$ of order zero, one or two, the code differentiates these expressions to obtain

$$
B_{A,m}=v\frac{\partial I_A}{\partial g_{ij,m}}.
$$

For example, $`\delta K=8\mathrm{tr}(\delta D\,YDY+\delta Y\,DYD)`$ and
$`v\delta P=4\mathrm{tr}(2J\delta Y\,DY+JY\delta D\,Y)-P\delta v`$. These follow from cyclicity of the trace and transpose symmetry. With $\delta u=-u h u$ one also has $`\delta Q=2\mathrm{tr}(\delta u\,SuS+\delta S\,uSu)`$. The code differentiates the second metric derivatives, both connections and their contracting inverse metric separately.

For a given action the coordinate Euler coefficient of $h_{ij}$ is

$$
F\frac{\partial v}{\partial g_{ij}}
+\sum_{m}(-1)^{|m|}\partial_m\left(\sum_A F_A B_{A,m}\right).
$$

The sum includes the empty derivative. Each mixed second derivative occurs once. The calculation keeps Taylor coefficients of $B_{A,m}$ only through degree $|m|$ and multiplies the coefficient of the appropriate monomial by its multi-index factorial. In the chosen frame $g(0)=\mathrm{diag}(s_i)$, $s=(1,-1,-1,-1)$, so $v(0)=1$. Divide the displayed coefficient by $-s_i s_j(2-\delta_{ij})$ to pass from the independent covariant variable to the inverse-metric tensor component $\mathcal E_{ij}$.

This route uses neither the weighted curvature operators of section 2 nor a topological cancellation in its calculation. They enter only as comparison targets.

## 5 · Audit and scope

Run `python -B action.py` with assertions enabled. The script checks each of the [four prepared events](patch.py) and one extra polynomial metric with all ten entries varying, including the time components. The latter tests a more general chart and carries no claim of being a matter solution. At each event the script compares

* all four invariants through degree two in the coordinates,
* all ten components of the four unshifted actions and the thirty centered actions of degrees two and three,
* all ten components of each $W_A(z)$ on a basis of fifteen scalar polynomials through degree two.

All comparisons agree in rational arithmetic. The 34 action terms include the unprojected, vanishing bulk responses of $P$ and $G$. The constant scalar weights check the defining subtraction. The two methods use the same input metric and polynomial arithmetic, so they cannot independently certify the matter solution, the observability of fourth derivatives or the underlying field assumptions.

**Correction retained.** The first implementation of the mixed-index contraction counted $K$ twice. In $`-2\sum D_{ab,cd}R^i{}_{jab}R^j{}_{icd}`$ the pairs $`a<b`$ and $`c<d`$ run through six choices each, while $i,j$ run independently through all four indices. The latter indices already include both orientations. A prefactor of $-4$ there was incorrect. The direct six-by-six calculation exposed this error. A further check now evaluates $K$ at the frame origin using all $4^4$ ordered terms with their signature signs. All four prepared nodes give

$$
K=\frac{15619}{64},\qquad
(R,P,G,Q)=\left(-\frac38,48,-\frac{2351}{6},\frac{30529}{192}\right).
$$

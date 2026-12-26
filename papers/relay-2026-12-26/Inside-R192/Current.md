# What can a detector that goes dark tell us about geometry?

**Daniel John Murray · Bounded Observer · R192 · 26 December 2026**

[Guide](README.md) · [Formal proof](CurrentLaw.lean) · [Dependency report](CurrentLaw-log.txt) · [Tests](current.py) · [Data check](CO.md) · [Internal components](Components.md)

Tune two routes to an outcome so they cancel. Try a weak bias, first one way, then the other. If the probability starts at zero, it cannot have a nonzero first derivative. Otherwise one way would give a negative probability.

**Can the same first derivative measure the flow that carries an interference pattern?** If it can, the flow measured on individual routes and the frequencies of all their beats must fit a single quadratic form. We derive this on the actual set of measured modes, without assigning distances or angles to their translation labels. The result concerns a signed flow. A positive local count faces a further restriction.

## 1 · Start from the comparison law

The original [exchange law and representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) concern complex echoes $W$ of composable routes with reversal $`*`$. The theorem supplies a finite matrix representation $Q$ preserving multiplication and reversal, with $`W(a)=\mathrm{tr}\, Q(a)`$. For two paths the comparison

```math
 P(a,b)=\mathrm{Re}[W(a^*a)-W(a^*b)-W(b^*a)+W(b^*b)]
       =\mathrm{tr}[(Q(a)-Q(b))^\dagger(Q(a)-Q(b))]
```

is nonnegative. This is an intensity. A probability interpretation needs a calibrated scale. If the paths depend on a signed parameter, $P(0)=0$ and the derivative exists on both sides, then $P'(0)=0$. The formal proof imports the original law, including the representation step. Only positivity of this comparison is needed downstream. Many models can supply it.

## 2 · The added physical premise

Let $V$ be a real vector space of phase labels $p_i$. Displacements $x$ and currents belong to $`V^*`$. Their natural pairing is written $x(p_i)$. This pairing does not supply a metric. The setting already assumes translations and coherent superposition. On a uniform patch take

$$
 z_i=c_i\exp[i(x(p_i)-e_i t)], \qquad D=\left|\sum_i z_i\right|^2.
$$

Here $t$ is the parameter conjugate to a second calibrated label $e$. It need not be an external master clock. A stationary version uses $e_i=0$ throughout and includes the temporal phase among the components of $p_i$. Assume a translation-covariant bilinear current with diagonal $v_i$, and denote the real part of each off-diagonal coefficient by $j_{ik}$. Test two requirements separately.

1. **Transport.** Require local balance $`\partial_t D+\mathrm{div}_x J=0`$ for every pair and relative phase. Equating the coefficient of $\bar z_k z_i$ gives

$$
 e_i-e_k=j_{ik}(p_i-p_k). \tag{1}
$$

Any imaginary part of the coefficient must annihilate that difference. No spatial norm enters a divergence in translation coordinates.

2. **One meter.** In a given direction $\xi\in V$, the same current is the first-order response of the port intensity to a two-sided bias, in calibrated units. The isolated slopes are $v_i(\xi)$ and $v_k(\xi)$. With opposite unit amplitudes the slope is $v_i(\xi)+v_k(\xi)-2j_{ik}(\xi)$. Both arms must reach precisely the same port at zero bias. By section 1,

$$
 2j_{ik}=v_i+v_k. \tag{2}
$$

For example one can multiply each amplitude by $\exp[\lambda v_i(\xi)/2]$ near zero, with an overall attenuation if needed. This builds the average in (2). It does **not** establish (1) for that reading. Calibrate the isolated slopes independently and compare their predictions with the transported beats. Estimating slopes by fitting the desired quadratic would destroy that test. The meter hypothesis at a dark point is already strong. Given positivity and cancellation, asking for a path with precisely that derivative is equivalent there to asking for (2).

Ordinary continuity alone permits $e=p^4$ on a line with $v=4p^3$ and secant current $j_{ik}=(e_i-e_k)/(p_i-p_k)$ for distinct labels. Between 0 and 1 the current at cancellation is $0+4-2=2$. It cannot be measured by the smooth derivative of that cancelled intensity. Compare [Wiseman's weak-velocity analysis](https://arxiv.org/abs/0706.2522) and [Struyve and Valentini on more general Hamiltonians](https://arxiv.org/abs/0808.0290). We make no claim of priority for the connection between quadratic dynamics and current readout.

## 3 · Finite reconstruction in both directions

**Theorem.** Fix an observed reference $o$. Put $q_i=p_i-p_o$ and $w_i=v_i-v_o$. Suppose the $q_i$ span $V$. The real current conditions (1) and (2) hold for some coefficients exactly when there is a symmetric linear map $`G:V\to V^*`$ such that

$$
 v_i=v_o+G q_i,\qquad
 e_i=e_o+v_o(q_i)+\tfrac12 G(q_i,q_i),\qquad
 G(x,y)=(Gx)(y). \tag{3}
$$

This map is unique. One can restrict to the observed span, restricting currents to it. Nothing determines behavior in other directions.

**Proof.** Substitute (2) in (1). Subtract the two reference equations from the pair equation with the corresponding signs. The result is $w_i(q_k)=w_k(q_i)$. A linear relation $\sum_i a_i q_i=0$ then gives $\sum_i a_i w_i(q_k)=0$ for every $k$. Coverage gives $\sum_i a_i w_i=0$, so $G q_i=w_i$ defines one linear map. The same reciprocity gives symmetry. The reference equations give the energy formula. Conversely use the average in (2), choose the imaginary part zero, and expand (3) to recover (1). This converse constructs coefficients. It does not manufacture the apparatus or the routes.

The Lean statements **lawToForm** and **converse** check these two implications at the indicated levels. They require no differentiable dispersion curve, continuum of modes, rotation group or postulated signature. The argument linking balance of physical waves to (1) is on paper.

## 4 · How little needs to be measured?

With $N$ modes spanning $d$ dimensions affinely, choose $d+1$ independent anchors. Check every pair of anchors and every other mode against those anchors. The anchors determine (3) by the theorem. At a new $p$, subtract the predicted energy and current from the candidate. The residuals satisfy $2\delta e=\delta v(p-p_a)$ for each anchor $a$. Subtracting two such equations kills $\delta v$ on a basis, hence also $\delta e=0$.

The count is exactly

$$
 (d+1)N-\frac{(d+1)(d+2)}2.
$$

It is minimal for testing arbitrary real energy and current tables by these pair equations. The consistent tables have dimension $(d+1)(d+2)/2$ because a symmetric quadratic, a linear term and a constant are recovered injectively from the values and slopes at the anchors. Each pair checks just one scalar linear equation. Extra pairs can be reserved for independent checks. Overlapping patches with common calibrated anchors have the same polynomial in a common coordinate system. Agreement confined to a hyperplane permits adding any multiple of the square of an affine function vanishing there, leaving both values and slopes there unchanged.

### A bound for imperfect data

If $P(0)\le\epsilon$ and $|P''|\le M$ up to bias $\pm h$, positivity and Taylor's bound on the adverse side give $|P'(0)|\le\epsilon/h+Mh/2$. A bound on the bias curvature is essential. For a pair, take $\xi=p_i-p_k$. If (1) has absolute error at most $\eta$, the absolute residual of $2(e_i-e_k)=(v_i+v_k)(\xi)$ is at most $2\eta+\epsilon/h+Mh/2$, plus independent meter calibration error.

For a joint measure of inconsistency, put the rows $U_i=(p_i,1)$ and $L_i=(v_i,2e_i-v_i(p_i))$ in dual coordinates. The entries of $D_0=UL^\top-LU^\top$ are the signed pair residuals up to sign. With equally weighted records set

```math
 \delta=\min_{S=S^\top}\|(L-US)U^\top\|_F.
```

This norm is on the measured table of pairings, independent of the spatial coordinate basis. For full column rank write $U=QT$ with orthonormal columns $Q$, put $Z=LT^\top=QA+R$ and $Q^\top R=0$. As $TST^\top$ ranges over symmetric matrices the best fit uses the symmetric part of $A$. Thus

```math
 \delta^2=\|\mathrm{skew}\, A\|_F^2+\|R\|_F^2,\qquad
 \|D_0\|_F^2=4\|\mathrm{skew}\, A\|_F^2+2\|R\|_F^2.
```

Consequently $`\|D_0\|_F/2\le\delta\le\|D_0\|_F/\sqrt{2}`$. Pure skew and pure transverse residuals attain the endpoints when available. This controls the table, with no guarantee of accurate coefficients in a nearly unobserved direction.

## 5 · Two physical readings of the same algebra

### A clock carried by matter

In a stationary window take one phase label $k$ conjugate to a volume or density coordinate, and let $e$ be the independently calibrated matter energy. Equation (3) reads

$$
 e=a+bk+ck^2/2,\qquad v=b+ck.
$$

Two distinct anchors fix $c$ from slopes. If $c>0$ and all $v>0$, define $`E_*=a-b^2/(2c)`$. Then on every tested branch

```math
 k=-b/c+\sqrt{2(e-E_*)/c}.
```

For a complete jointly resolved stationary eigenbasis this identifies the phase generator on its span, including degeneracies. In units with $c=2$ and $`E_*=0`$ it gives the positive square root up to a common scalar. This replaces an assumed differential calibration at every energy in [R185](https://github.com/thantiklermcirony/bounded-observer/blob/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/relay-2026-12-25/Inside-R185/Main.md) by a finite compatibility test. It costs a coherent scalar channel, a common stationary mode table, an energy reference, a current meter and branch selection. In particular $c=0$ with constant nonzero $v$ is consistent too, giving an affine law. Observe two distinct slopes to exclude it. A preparation-dependent rate can also evade the common-table premise. No step sets the energy zero, derives the gravitational action or controls a changing basis during a pulse. See [the comparison](Gravity.md) and [physical source costs](Material.md).

### When one direction is time

Instead set $e_i=0$ and include all space and time phases in $p_i$. If $G$ is nondegenerate in finite dimension, translate the phase origin to remove the linear term in (3). Explicitly $k_i=q_i+G^{-1}v_o$. Then $v_i=G k_i$ and $G(k_i,k_i)=m^2$ is common. Assume an observed rest mode $k_0$ with $m^2>0$. Transverse directions $q$ satisfy $G(k_0,q)=0$.

Add **rest stability and access**. In each transverse direction a nonzero kick $\lambda q$ is available on this shell with $k=u k_0+\lambda q$ and $u\ge1$. The factor $u=G(k_0,k)/m^2$ is energy in rest units. Thus

$$
 \lambda^2G(q,q)=(1-u^2)m^2\le0.
$$

So the transverse form is negative semidefinite. It has no radical because the whole form is nondegenerate and the rest line is positive. A null vector in a semidefinite form is in its radical, by testing the quadratic on all lines through it. Hence there is exactly one positive direction. Conversely this signature allows a positive-energy stable shell in every transverse direction. Defining $|q|^2=-G(q,q)$ there, the energy is $E=mu=\sqrt{m^2+|\lambda q|^2}$. The local expansion $E=m+|\lambda q|^2/(2m)+O(|\lambda q|^4/m^3)$ explains a familiar quadratic approximation. The rest-frame spatial metric is a valid positive geometry on that slice.

This argument needs actual access or an independent certificate of transverse sign. Stability along axes alone could miss a positive direction between axes. A sphere permits decreasing rest energy. An extra positive direction permits the same defect. The proof leaves null shells, degeneracy, the number of dimensions, a shared geometry across species, curvature dynamics and global continuation open.

## 6 · Why the two readings must be distinguished

Suppose a component of the signed current itself counts positive events. For two modes with readings $a,b$ its real off-diagonal entry would be $(a+b)/2$. The two-mode determinant is at most $ab-(a+b)^2/4=-(a-b)^2/4$. Unless the readings agree, some superposition gives a negative value. The original intensity stays positive throughout.

So a scalar signed current carrying a massive shell with different time components cannot simultaneously be that positive local count. A detector can resolve more components, use a different current, be nonlocal or have a restricted set of accessible superpositions. [The next calculation](Components.md) examines the first possibility. Connecting two distinct channels to the **same** phase spectrum is an empirical input. It would be circular to assume the desired shell in both channels and count that as two derivations.

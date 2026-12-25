# A finite apparatus and three copies

**R171 · Local exchange theorem** · [Overview](README.md) · [Formal scope](Checks.md) · [Compatible packets](Packets.md) · [One physical model](Rotor.md)

What would it take for a device inside the world to determine a wave law without measuring a wave speed? Try to move a signal reversibly between three otherwise independent copies. At the end of each run, put every cost of the transfer into the accounts.

The result below selects the common principal cone from a **specific symmetry of exchange** together with a calibrated energy-flow law. Many bounded observers may have no access to this symmetry. It is a testable extra premise.

## 1. Why three copies?

A permutation-symmetric operation on three copies preserves their common value and reverses differences. Its linear action is

$$
 M=2\mathbf1\mathbf1^T/3-I,\qquad
 M(x,0,0)=(-x/3,2x/3,2x/3).
$$

This reflection fixes all sums of linear labels. Orthogonality preserves the sum of any identical quadratic form, including each spatial momentum component. Two copies with both of these requirements allow only identity and swap among real orthogonal port matrices. Three allow a genuine split. The three-copy choice is especially simple to calibrate. It is the unique linear reversal on the difference space with the common component fixed. More generally a permutation-equivariant differentiable involution fixing the diagonal has a derivative on differences which squares to identity. If no nonzero difference direction is left fixed there, that derivative must be minus identity. These are measurable requirements on the response near zero.

We allow a **nonlinear** transfer $T$ away from the vacuum. The total input energy is $e(z)=\sum_{r=1}^3 H(z_r)$ and the output energy is $f=e\circ T$. Copies are independent at the two readings. A known free evolution between them may be removed in the calibration if doing so preserves the energy being tested.

## 2. What is supplied

Use fixed undifferentiated fields and a common calibrated frame. Use first derivative canonical scalar fields and, where present, source-free Abelian gauge increments. At a point let $q_A$ denote momentum per volume, $k_i^A$ scalar gradients and $V_i=(D_i,B_i)$ the vector entries for the gauge species. At this stage scalar field values and couplings are parameters. The local momentum is

```math
 j_i(z)=q_A k_i^A+\tfrac12\epsilon_{ijk}V_j^T J V_k,
 \qquad J=\begin{pmatrix}0&I\\-I&0\end{pmatrix}.
```

We sum over repeated entries and over copies for the total $j$. For unit $n$ let $\mathcal K_n$ be the symmetric matrix of the quadratic $j_n=n\cdot j$. Its image, the **active space**, consists of $q,k_n,D_\perp,B_\perp$. Its kernel consists of the remaining passive variables. On the active space $K_n$ exchanges $q,k_n$ and maps $(D,B)$ to $(B\times n,n\times D)$, so $K_n^2=I$ there. The canonical first derivative equations have active spatial matrix $`A=K_n H''_{\rm active}`$. This tests all longitudinal scalar and transverse gauge modes together.

We need three groups of assumptions.

1. **A common energy-flow identity.** The twice continuously differentiable, spatially rotation invariant energy obeys $j(\nabla H)=j(x)$ on the input and output domains. The vacuum is a stationary point with positive Hessian, normalized in the [earlier joint calculation](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Together.md). We subtract its energy. Use a compact nonnegative energy sublevel containing an open neighborhood of zero. A local component bounded strictly inside the coordinate patch works too by the same maximum argument. The [gravity and clock derivation](https://github.com/thantiklermcirony/bounded-observer/blob/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/records-2026-12-22/read/Common-Cone/Separation.md) is one conditional source of flux. It already has substantial metric, matter and consistency assumptions.
2. **A calibrated transfer.** $T$ is a twice continuously differentiable local involution fixing vacuum with derivative $M\otimes I$ there. It preserves summed momentum, and for every spatial direction its derivative obeys
$$
 DT(z)\mathcal K_n DT(z)^T=\mathcal K_n .
$$
Here and below the matrix on copies is block diagonal. This identity says that the transfer preserves the leading canonical response to conjugate disturbances. A local canonical field transformation has this property by comparing the coefficients of differentiated delta functions in its brackets. This tests a different thing from the energy. An alternative calibration is described in §4.
3. **A bounded energy account on rest inputs.** At every preparation with **zero summed momentum** in the sublevel, the positive part of the energy change cannot accumulate linearly on repeating the same transfer with fresh inputs. In the formal version, for this fixed input there is a finite $B$ such that
$$
 m[f(z)-e(z)]\le B\qquad\text{for every positive integer }m.
$$
The device can dissipate energy. It cannot use an uncounted external supply or a new charged auxiliary system each time. The premise would follow from energy conservation if the device could perform this operation repeatedly using a bounded reserve and the remaining outgoing energy were nonnegative. Couplers, clocks, restoration, hidden charges, radiation and changes in apparatus state must be included. Repetition and available input states are substantial assumptions. Merely having finite memory does not guarantee the ability to perform this transfer.

## 3. A one-sided test on stationary totals reaches moving loads

The derivative condition and input flux give

$$
 j(Df)=j(De(Tz))=j(Tz)=j(z)=j(De).
$$

Take a norm of the three components, a degree-two homogeneous functional on the derivative. Repetition gives $f\le e$ on its zero set. Then $f\le e$ on the entire sublevel. Indeed otherwise $f-(1+a)e$ has a positive maximum there for some small $a>0$. It must occur away from rest. Since $De\ne0$, the maximum condition gives $Df=(1+a+c)De$ with $c\ge0$. The common nonzero quadratic flux forbids that multiplier. [RestTest.bound](RestTest.lean) is the R170 proof included here.

Now $Tz$ remains in the sublevel. Apply the inequality there and use $T^2=I$. This gives **equality everywhere**, with no lower-bound orientation assumption. [Gate.equal](Gate.lean) verifies the chain. If a bounded budget $B$ covers only $m$ identical uses, put $d=B/m$ for a uniform budget. The same argument gives $f-e\le d$ throughout and $|f-e|\le d$ where $e\le R-d$ for a cap $R$. See Gate.budget. There is a genuine boundary margin.

## 4. How nonlinear can the operation be?

Fix a direction. From $DT\mathcal K DT^T=\mathcal K$ and invertibility, the image of the active subspace is that same subspace. Thus the passive outputs are fixed as active entries vary. The active derivative $B$ satisfies $B K B^T=K$ and hence $B^T K B=K$. Write $Y$ for the active output. The quantities

$$
 \Gamma_{ijk}=\langle \partial_i\partial_j Y,K\partial_kY\rangle
$$

are symmetric in the first two slots and skew in the last two by differentiating the constant metric identity. Interchanging the slots in turn gives $\Gamma=-\Gamma$, so all vanish. Nondegeneracy and invertibility give zero second derivatives. The output is affine on each active slice. Momentum preservation eliminates the offset since $B^T K$ is invertible. These statements are local. A term coupling active to passive variables is allowed.

Here is a different sufficient calibration. Require a pointwise device that maps compatible profiles to compatible profiles, preserves summed momentum pointwise, and whose individual output means are unchanged by a zero-mean sinusoidal modulation of the inputs in any active direction. The gradient and divergence restrictions force each passive output to stay constant along that modulation. Differentiating the mean condition twice in the amplitude at zero shows that each output has zero second variation on any active vector. Polarization gives affinity. Comparing the quadratic terms of momentum gives $B^T K B=K$. The mean requirement is independently falsifiable. Compatibility alone has not been shown to give it.

## 5. The key cancellation

Fix all passive data and vary just one input copy's active coordinates from $x$ to $y$. The two other input loads are identical in both preparations. In the inverse active map, two blocks in the chosen input row are invertible near vacuum because every entry of $M$ is nonzero. Pick two independent output ports. At the first choose an increment whose inverse gives $s u$ in our chosen input. At the second choose one giving $t v$ there. These choices are the same at $x$ and $y$ since the map on this slice is affine.

Subtract the two input energies after those changes. The other copies cancel. On the output side one port depends only on $s$, one only on $t$, and the third is constant. Energy equality therefore gives

$$
 F(x+s u+t v)-F(y+s u+t v)=L(s)+R(t),
$$

where $F$ is the chosen active restriction of $H$. Only sufficiently small changes are needed. A mixed derivative now gives $F''(x)[u,v]=F''(y)[u,v]$ for arbitrary $u,v$. [Moves.mixed](Moves.lean) verifies this without assuming smoothness of the separate $L,R$. The ability to realize the two isolated increments is the explicit access hypothesis in the formal result.

Thus $A(x)=K F''(x)$ is locally constant. Write $G=K\nabla F$. Differentiating the directional flux identity and using Hessian symmetry gives $A(x)G(x)=x$. Differentiating again, now with $A$ constant, gives

$$
 \boxed{A^2=I.}
$$

[Wave.common](Wave.lean) proves this from the bounded rest comparison, the two-port access and the active field assumptions. It applies around every load where those inputs hold. Both signs are diagonalizable. For a canonical wave profile each absolute principal speed is one in this calibrated frame. No supplied speed, prior hyperbolicity or limit to infinite load is used. $G=Ax$ also follows, so $F$ is exactly a quadratic plus a passive constant with no linear term on its slice.

At finite resolution take the four corners $(s,t),(s,0),(0,t),(0,0)$ and both baseline preparations. With $|f-e|\le d$ on the eight states, the two mixed energy differences disagree by at most $8d$. Division by $|st|$ can amplify errors. Extrapolation to a speed needs derivative and calibration controls.

## 6. What counts as the result

The exchange can involve only real, finite loads. The theorem still requires a whole open range of preparations, directional access, an exact local response and a condition on repeated uses. [Packets](Packets.md) gives a spatial version and [Form](Form.md) classifies the survivors. [Whole](Whole.md) shows why extending the demand to all configurations is too strong for the wider project.

The logical change from R170 is specific. We replace the universal paid stability condition on an unbounded load space by one reversible exchange symmetry on a neighborhood, tested for energy gain only at zero summed momentum. Neither premise follows from boundedness alone. The empirical question has become whether such a controlled exchange can be physically realized in the proposed sector.

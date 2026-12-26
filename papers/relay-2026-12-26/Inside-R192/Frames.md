# What a change of observer forces on a local wave

**Daniel John Murray · Bounded Observer · R192 · Main result**

[Guide](README.md) · [Positive port](Components.md) · [Why a further test is needed](Together.md) · [Numerical checks](frames.py)

A wave can copy the entire positive energy spectrum of a relativistic particle and all its single-beam velocities while carrying extra local components. One can detect the difference by asking how two observers compare the same **interfering** beams. The following criterion dispenses with a preassigned number of polarizations, a chosen mass and even a preassigned dispersion relation.

**Result.** In a finite, free, homogeneous wave sector with a positive local density, bounded bilinear fluxes and coherent continuity, one nontrivial local change of frame per spatial axis suffices to force a direct sum of free relativistic wave equations of Dirac type. The changes must transport the whole current as a spacetime vector and the phases dually, taking the sampled solutions to solutions of the same law. Only a spanning family of input waves is required. The boost law is a substantial input. A change of frame need not act on a finite local record in this way.

## 1 · What the experiment would supply

Use [the positive port reconstruction](Components.md) on a spanning list of plane-wave vectors $u_i$ in $\mathbb C^r$, in units with the characteristic speed set to one. The local density is $u^\dagger u$ and the spatial currents are $u^\dagger A_b u$. Continuity and a finite bound on each current relative to the density give Hermitian $A_b,B$ and the mode equations

$$
 L(E_i,p_i)u_i=B u_i,\qquad L(E,p)=EI-\sum_b p_b A_b.
$$

A direction basis and the frame changes still require physical justification. One possible calibration is an orthonormal rest frame of the Lorentzian form in [the phase experiment](Current.md). Its identification across the two detectors must be tested. One may also test the frame changes directly.

For each axis $a$ take a **single** relative motion with $c=\cosh t$, $h=\sinh t$, $t\ne0$. Its speed is $h/c$. The rates may differ from one axis to another. Transform the measured wave labels by

```math
 E'=cE+h p_a,\qquad p'_a=h E+c p_a,\qquad p'_b=p_b\quad(b\ne a).
```

Require the same transformation on density and longitudinal current, with transverse currents unchanged. The signs correspond to one choice of relative velocity. These rules are hypotheses about physical measurements. The two-dimensional matrix follows once a rest metric, preservation of phase pairing, and a proper future-preserving change on the time-axis plane fixing the transverse directions are given. Its first column has $c^2-h^2=1$, $c>0$, and orthogonality plus orientation fix the second column.

At a common event require that the new local amplitudes are $S u_i$ for a single complex linear matrix on the record, and that they solve the transformed mode equations with the same $B,A_b$. Require the current rule for every coherent combination of those waves. By polarization and spanning this gives

$$
 S^\dagger S=cI+hA_a,\qquad
 S^\dagger A_a S=hI+cA_a,\qquad
 S^\dagger A_b S=A_b\quad(b\ne a). \tag{1}
$$

The first two equations preclude any nonzero vector in the kernel of $S$ by taking $c$ times the first minus $h$ times the second. Thus $S$ is invertible.

**A separate check of locality.** There is no need to presume that a boost matrix is known. Let $U$ and $U'$ have the original and transformed mode columns, with matched phase conventions and amplitudes. Compare the density and flux Gram matrices in the two descriptions. If the current rule holds on all coherent combinations and both lists span their respective records, then $Uz=0$ implies that every original current on $z$ is zero, hence $`\|U'z\|^2=0`$. The inverse transformation gives the converse. Therefore $S(Uz)=U'z$ defines a unique linear bijection. To use the same matrices in both frames one needs a common identification of the local instruments. Momentum-dependent conventions must be included in matching the coherent combinations. Separately normalizing each boosted wave to unit intensity can erase the test.

## 2 · The finite spectrum argument

Write $A=A_a$. It follows from (1) that $cI+hA$ is positive definite. Multiplying the second equation by the inverse of the first gives

$$
 S^{-1} A S=(cI+hA)^{-1}(hI+cA)=f(A),\qquad
 f(x)=\frac{h+cx}{c+hx}.
$$

The denominator is strictly positive on the interval joining the extreme eigenvalues. The function is strictly increasing there, since $c^2-h^2=1$. The left side has precisely the spectrum of $A$. A strictly increasing map that permutes a finite ordered set fixes each member, starting with the smallest. The fixed point equation is $h(1-x^2)=0$. Therefore

$$
 A^2=I,\qquad AS=SA .
$$

This step is where **finite local dimension** matters. In an infinite-dimensional space an entire interval could be preserved by the fractional transformation. The argument concerns flux eigenvalues. It does not say a wave packet moves at light speed. The mean of two opposite unit readings can have any intermediate value.

## 3 · The rest matrix and different axes

By (1) and the paired phase transformation, $S^\dagger L(E',p') S=L(E,p)$. Apply the transformed mode equation on each measured vector and multiply by $S^\dagger$. Then

```math
 S^\dagger B S\,u_i=L(E_i,p_i)u_i=B u_i .
```

The list spans, so $S^\dagger B S=B$. This inference needs the same dynamics in the two frames. It uses no assumption about the mass or the sign of unmeasured frequencies.

Within the $\pm1$ eigenspaces of $A$, $S$ is $e^{\pm t/2}$ times a unitary by (1) and commutation. If $S^\dagger X S=X$, the norm of the corresponding diagonal block of $X$ equals $e^{\pm t}$ times itself. Both diagonal blocks vanish. Equivalently $AX+XA=0$. Apply this to $B$ and every transverse $A_b$. Carry out the argument once per axis. The result is

$$
 A_aA_b+A_bA_a=2\delta_{ab}I,\qquad A_aB+BA_a=0,\qquad
 H(p)^2=B^2+\sum_a p_a^2 I.
$$

The positive semidefinite matrix $B^2$ commutes with every coefficient. Its distinct eigenvalues $m^2$ split the record into invariant sectors. On each massive sector $B/m$ is another anticommuting Hermitian involution. The squared energies are $m^2+|p|^2$ at all momenta of the pencil. In a massive sector the two signs have equal multiplicity because $B$ and any one spatial matrix exchange each other's sign spaces, so $H(p)$ is traceless there. In three spatial dimensions each massive sector has dimension divisible by four as in [the spin argument](Components.md). A zero sector has $B=0$ and only the spatial Clifford relations are forced. No observed negative energy population follows from the algebra.

## 4 · Converse and limits

Given the Clifford relations, choose $S=\cosh(t/2)I+\sinh(t/2) A$. Direct multiplication gives (1) and $S^\dagger B S=B$. Thus the transformed mode solves the same equation. Additional common unitary symmetries can change how internal copies are identified. No unique microscopic boost operation follows.

For the [extra-component example](Components.md), the ordered spectrum of an axial current is $(-1,0,0,1)$. A frame change would send both zeros to $\tanh t$. No invertible $S$ can do this by similarity. Every positive frequency still exists in the moving frame. This is a test of the coherent current, including its cross terms. The example could describe a different kind of record, for instance one for which the counted quantity depends on the frame in another way.

With $r$ independent spanning waves the matrices of quadratic readings can be reconstructed at one event from $r$ individual settings and two phases per unordered pair, a total of $r^2$ ideal settings per frame if all components are observed together. Repeating after each frame change tests the Gram relations. The phase labels, identification of instruments, calibration of all gains and completeness of the record require independent checks. Real errors require [resolution bounds](FrameErrors.md).

This argument is conditional on the finite local positive record. It does not exclude scalar or higher-spin fields with other currents, constraints, derivatives or nonlocal observables. It leaves interactions, selection of sectors, absolute masses, speeds shared by different fields and spacetime dynamics open. The free equation itself is classical prior work in the sense of [Dirac's 1928 construction](https://mathweb.ucsd.edu/~nwallach/Dirac1928.pdf). No priority claim is made for a uniqueness theorem.

**Can the form of the boost itself be inferred?** [The uncalibrated comparison](Unknown.md) removes the supplied Lorentz matrix under a different set of hypotheses.

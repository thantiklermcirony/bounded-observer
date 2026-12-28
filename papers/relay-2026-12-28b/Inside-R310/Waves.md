# From one recorded step to long waves in an uneven array

**Daniel John Murray · R310 · Conditional result**

[Guide](README.md) · [One-step instrument](Origin.md) · [Spin rigidity](Rigidity.md) · [Clock](Clock.md) · [Finite checks](array_test.py)

Assume the origin and turn experiments identify the common channel as conjugation by $V$. This still leaves the spatial motion open. A live question is whether a device with irregular couplings and an unobserved environment can have the same long waves as a homogeneous walk. One extra reading suffices at leading order under a strict range condition.

## The extra reading

Send the all-uniform position $u$ with a maximally mixed spin. Project the **output position** back onto $u$. Require probability one without postselection. This is an interference experiment. A uniform histogram of sites would not suffice.

The zero-phase isometry already has the product form $W_0\psi=e\otimes V\psi$ with a fixed unit vector $e$ of position and environment. Indeed each pure spin output forces a product and linearity fixes the same other factor on superpositions. The new test says $e=u\otimes\eta$ for an environment vector $\eta$. From [the packet formula](Origin.md), the one-flight isometry agrees on every wave depending on just one coordinate with

```math
 W_{\rm ref}=\eta\otimes V S_1 S_2 S_3 ,
 \qquad S_i=\sum_{s=\pm1}P_{is}\otimes\text{shift}_i(s).
```

We suppress harmless tensor reorderings. In the Fourier convention with input wave $e^{ik\cdot x}$ the symbol of $S_i$ is $e^{-ik_i A_i}$. No operator order is selected by a single-axis test.

**Failure without interference.** Append an isometry $|y\rangle\mapsto |y\rangle|y\rangle$ after the reference walk. It is a position-dependent copy to a fresh environment. On discarding the position, this has exactly the same spin operation for every preparation in Origin, including every spin-only delay. The zero-mode return drops from one to $1/(N_1N_2N_3)$. Spatial coherence is lost in a single tick. Coherent propagation therefore needs some independent check.

## Estimate without spatial symmetry

Both $W$ and $W_{\rm ref}$ have displacements $`b\in\{-1,1\}^3`$. Let $D=W-W_{\rm ref}$ and write

$$
 (D\psi)(y)=\sum_b D_b(y)\psi(y-b).
$$

Each coefficient has operator norm at most two by compression. No constancy in $y$ is required. Agreement on arbitrary one-coordinate waves forces $\sum_{b:b_i=s}D_b(y)=0$ separately at every $y,i,s$. This is why distinct neighbours are required. The row sums and the three signed first moments therefore vanish exactly.

Let the input be a superposition of Fourier modes with $|k_i|\le hP_i$ on the periodic array. Expand each displacement multiplier $\prod_i(\cos k_i-i b_i\sin k_i)$. The empty and singleton terms cancel by the row identities. For every remaining subset of indices, the coefficient is multiplication by a matrix of norm at most 16 and the Fourier multiplier has norm at most the product of the corresponding $hP_i$. Hence

```math
 \|D\psi\|\le 16\big[h^2(P_1P_2+P_1P_3+P_2P_3)+h^3 P_1P_2P_3\big]\|\psi\| .
```

This estimate works for wave packets and arbitrary references. A pointwise estimate on individual modes alone would not justify a wave-packet bound in an inhomogeneous array. Spatially varying coefficients may scatter the result out of the band.

## Accumulation

For $n$ steps with fresh independent environments, telescope the product against the homogeneous reference. In each term the reference steps occur **first**. They preserve the band. Subsequent actual isometries preserve norms even after scattering. The total vector error in a common dilation is at most $n$ times the displayed one-step error. The trace distance of retained states, using half the trace norm, is bounded by that vector error. This argument also permits different environments at each tick if each tick passes the same calibration and has the same $V$. An environment returning with the previous spin record would require new tests.

Write $V=e^{-ihm_h G}$ up to scalar phase and a uniform relative change of basis between the two sectors, where $G=iH$ is Hermitian and anticommutes with the readers and $m_h=t_h/h$. The [waiting test](Clock.md) identifies this angle on the short-step branch. Within this four-state model the relative phase freedom is unobservable by the $A_i$. If comparing additional couplings or spatially varying frames, their calibration is extra.

Set $p_i=k_i/h$ and $L_h=m_h+\sum_i P_i$. The reference spin matrix and $\exp[-ih(m_hG+\sum_i p_i A_i)]$ have the same value and derivative at zero when their time parameter is varied with $m_h,p_i$ held fixed. Each has second derivative norm at most $L_h^2$ by differentiating the unitary factors. The difference after $n$ steps is at most $nh^2 L_h^2$. Replacing $m_h$ with $m$ costs at most $nh|m_h-m|$ by integrating the difference of the two evolutions.

Consequently for bounded $nh$ and fixed $P_i$, if $h\to0$ and $m_h\to m$, both estimates vanish uniformly. On the modes actually available the limiting generator has

$$
 (mG+\sum_i p_i A_i)^2=(m^2+\sum_i p_i^2)I .
$$

The common energy relation appears even though the microscopic device need not respect translations. The estimate concerns the low-momentum sector. A claim about all momenta on infinite space also needs an exhausting sequence of grids, for example $N_i h\to\infty$, plus a prescription for embedding states. A fixed finite array can lose every nonzero mode in this limit.

## Limits

Taking different orders of the three shifts produces different mixed terms already at order $h^2$. Exact finite evolution is underdetermined. For an explicitly uneven example implement the third shift first, then the first two in opposite orders on alternating layers of the third coordinate. Those remaining shifts do not change the layer. The walk is unitary and has the same action on one-coordinate inputs. The varying order can also be selected by a separate random variable discarded after each tick. The [calculation](array_test.py) compares that example with two uniform orders.

This is a conditional free-particle result. The three counters, the allowed displacements, the population equalities, environmental independence and the coherent preparations are explicit physical inputs. Establishing their necessity, commonality across different species, interactions and a gravitational equation requires more.

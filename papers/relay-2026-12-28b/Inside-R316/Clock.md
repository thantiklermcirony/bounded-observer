# What physical resource would a negative clock weight use?

**Daniel John Murray · The Bounded Observer · R316 · Conditional result for review**

[Guide](README.md) · [Speed and vacuum relation](Ledger.md) · [Offset bound and escape](Tilt.md) · [Calculation](clock.py) · [Results](clock.txt) · [Formal inequalities](Ledger.lean)

Suppose a local apparatus has to generate a unit of evolution using only access to unknown nearby clocks. It can visit them in superposition. What prevents it from assigning a negative weight to one of them?

**If one unit of access must produce a full unit of calibrated output, there is no time left for negative weights.** This conclusion requires a norm bound on the available clock coupling. Boundedness of an observer alone does not supply that bound.

## 1. Access and output

There are rates $N=(N_1,\ldots,N_m)$ close to a common value. The device starts with a spin and fixed auxiliary systems independent of the rates. It may control a larger system unitarily and discard subsystems at the end. The rate-dependent Hamiltonian is supplied for total charged duration $T$ and obeys

```math
 \|H(t,N)-H(t,M)\|_{\mathrm{op}}\le\|N-M\|_\infty
```

during charged time. At other times it is independent of the rates. This allows arbitrary rate-independent pulses. For example an address register controlling one clock at a time, with coupling $\sum_j |j\rangle\langle j|\otimes N_j Z$, obeys this bound. Here $Z$ has eigenvalues $+1,-1$. Using multiple copies in parallel can increase the norm and must be charged accordingly. The apparatus cannot receive a free program prepared from $N$.

The output requested on an arbitrary spin is conjugation by $\exp[-i w(N) Z]$. The real rate function is differentiable and calibrated on a neighbourhood of equal rates, $w(n,\ldots,n)=n$. This task fixes the same phase convention as the one-unit clock in R315. It adds a hypothesis if we identify this operational rate with an electric or magnetic coefficient in the field calculation. A coefficient is not automatically a spin gate.

## 2. Exact and approximate access bounds

Differentiate the product of one propagator's inverse and the other propagator. Integrating and using unitary invariance of the norm gives

```math
 \|U_N-U_M\|_{\mathrm{op}}\le T\|N-M\|_\infty.
```

The trace distance of outputs for one fixed input is at most the right hand side. Purify that input, bound the distance between pure states by the norm of the vector difference and then discard the auxiliary systems. On a balanced superposition of the two signs, the trace distance between the two ideal outputs is $|\sin(w(N)-w(M))|$. If the worst-case channel error in half diamond distance is $\epsilon$, the triangle inequality gives

```math
 \boxed{|\sin(w(N)-w(M))|\le T\|N-M\|_\infty+2\epsilon .}
```

For exact implementation set $M=N+\eta z$, divide by $|\eta|$ and pass to zero. Choosing $z$ to be the coordinate signs of the gradient gives $\sum_j|\partial_jw|\le T$. At equal rates the derivative along the uniform direction is one. Put $p_j=\partial_jw$ there. The negative mass $n_-=\sum_{p_j<0}|p_j|$ satisfies

$$
 \sum_j p_j=1,\qquad 1+2n_-=\sum_j |p_j|\le T.
$$

Thus at $T=1$ every derivative is nonnegative. This remains true when the calibrated output is exact only on an open neighbourhood of the uniform input. For nonzero fixed error one must use the finite comparison. Differentiating an error tolerance would be invalid.

For an affine rule $w(N)=\sum_j p_jN_j$ the lower bound is attained. Visit each clock for time $|p_j|$ and insert sign-reversing spin flips before and after a negative contribution. Since $XZX=-Z$ and all the resulting rotations commute, the total duration is exactly $\sum_j|p_j|$. This counts only charged access and idealizes switching. A rate kept connected to the apparatus is a different resource from a detached record.

## 3. A four-sample rule and a two-input test

At a midpoint with clock offsets $-3/2,-1/2,1/2,3/2$ choose the weights

$$
 (-1,9,9,-1)/16.
$$

Their sum is one. Their first, second and third moments are zero. The rate remains positive on the test interval $[3/4,5/4]$ for every input, even though its derivative in two coordinates is negative. The cost for an exact linear implementation is **$5/4$**.

This number is optimal for cancelling the second moment of that half-integer channel within radius $3/2$. At radius $D\ge1/2$ a positive mass $1+n_-$ contributes at least $(1+n_-)/4$ to the second moment. The negative part can subtract at most $D^2 n_-$. Setting the second moment to zero with $D>1/2$ therefore needs $T\ge1+2/(4D^2-1)$. An equal split over the nearest pair and an equal negative split over the furthest pair attain it for allowed half-integer radii. With $D=1/2$ the moment cannot be cancelled.

To avoid a derivative test, take the two input configurations

$$
 N=(3,5,5,3)/4,\qquad M=(5,3,3,5)/4.
$$

The target rates are $21/16$ and $11/16$. At $T=1$ the two-input bound gives

$$
 \epsilon\ge\frac{\sin(5/8)-1/2}{2}\simeq 0.04255 .
$$

At least one of these settings has that much error in the stated metric. This is a prediction for the specified controller task. A direct [circuit check](clock.txt) verifies 256 choices of four clock rates with the longer schedule.

## 4. What this tells us about the field model

With symmetric sampling of radius at most $3/2$ and maximum access time $T$ for each exact calibrated gate, the two magnetic tangential samplers have second moments at least $1/4-(T-1)$ each. The two electric tangential samplers have integer offsets within the radius, hence second moments at least $-(T-1)/2$ each. The [wave and energy combination](Tilt.md) for centred filters therefore has limiting coefficient at least

$$
 1/2-3(T-1).
$$

For that combination to vanish it is necessary that $T\ge7/6$. This is a necessary bound on the four contributions together. The figure $5/4$ answers the different question of cancelling a midpoint second moment individually. The four-point construction shows sufficiency for removing all the leading pure-lapse discrepancies with linear coefficients at $T=5/4$.

The unit-time premise would follow for a specific implementation with the normalized single-address access above. It cannot be inferred from passivity, positivity of the final Hamiltonian, a finite number of states, or a claim that all clocks tell the same time. In particular a material with its own independent local interactions need not implement each coupling via a timed query. No conclusion about longitudinal changes of the spatial ruler, shear or other sectors follows from passing this lapse-only test.

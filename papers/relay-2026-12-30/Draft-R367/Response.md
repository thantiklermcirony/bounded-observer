# What small changes can the observer miss?

**R367 · Companion to [the reconstruction paper](Port.pdf) · Written proof and numerical checks**

[Calculation](sensitivity.py) · [Output](sensitivity.txt)

A reconstruction can be unique and still have zero first response, as happens for the map $x\mapsto x^3$ at zero. The distinction matters when an observer is looking for the first small effect of a local change.

## A fixed-size result

Take a connected anchored network on $N\ge2$ qubits at a point satisfying the separation and rank conditions on page 6. Use two waits of ratio $r$ irrational at the base point, fix the first wait as time unit and take normalized trace comparisons. The root Pauli labels are fixed. Vary all local fields, all pair couplings **including initially absent edges** and $r$ smoothly. The number of qubits and two-body form stay fixed.

**Claim.** There is a finite list of history comparisons for which the nullspace of the differential consists precisely of an energy offset and infinitesimal changes of basis at the hidden sites. In particular the ratio cannot vary in such a direction. Writing only traceless Hamiltonian parameters and the ratio, the differential has rank

$$
3N+9\binom N2+1-3(N-1)=9\binom N2+4.
$$

This is a *local* statement. Ratios need not be inferred uniquely over remote branches. No lower bound uniform in system size or coupling strength is claimed.

## Proof

**1. Fix a matrix basis from the records.** At the base point the argument on page 6 makes the observed span the full $4^N$-dimensional complex matrix space. Choose that many independent words and all their one-letter extensions. Their finite Gram data give coordinates by solving with the invertible basis Gram matrix. Include the empty word. The same minor remains invertible on a neighbourhood. Products in those coordinates follow smoothly from the wait and control maps and their inverses as on page 3. For example right multiplication by a word is a product of conjugates of the switch right multiplications. All operations here use fixed lists and nonsingular inversions.

**2. Use a local branch of the generator.** Write $\alpha,\beta$ for the recovered shift matrices. They vary smoothly in these coordinates. At the base point distinct angular gaps give distinct joint phase pairs by irrationality. Choose a complex $z$ so that $\alpha+z\beta$ separates all these pairs. Only finitely many choices are forbidden. Use disjoint contours about the resulting eigenvalue clusters, allowing repeated equal gaps within a cluster. The projection for a contour $\Gamma$ is

```math
\frac{1}{2\pi i}\int_\Gamma (\lambda I-\alpha-z\beta)^{-1}\,d\lambda .
```

It is smooth while the contour avoids the spectrum, by matrix inversion. On each cluster choose the branch of $\log\alpha$ which gives the true base angular gap multiplied by $i$. Concretely choose a small disc around its first phase excluding zero, and use the analytic logarithm there on the cluster subspace. These choices for different clusters may differ even when their first phases coincide. Continuous dependence of Hermitian spectra keeps nearby actual gaps on those local branches even if repeated gaps split. Hence $\delta=i[H,\cdot]$ is a smooth function of the recorded maps on this neighbourhood. This local inverse uses knowledge of the base branch for the proof. It does not assert practical access to that branch from imprecise readings.

If all selected entries have zero derivative, both shift matrices and the recovered $\delta$ in word coordinates have zero derivative. Differentiating $\beta=\exp(r\delta)$ gives $`\dot\beta=\dot r\,\delta\beta`$ there. Since $\delta\ne0$ and $\beta$ is invertible, $\dot r=0$.

**3. Track the physical sites smoothly.** Fix a successful order of layers and fixed separating combinations $P,Q$ at each step as on page 6. Instead of changing the interpolation degree at a nearby point, isolate each old nonzero eigenvalue of the double bracket by a small contour on the *whole* algebra. The contour can exclude all other distinct eigenvalues. Applying its projector to the starting bracket $W$ retains precisely the desired term. In fact $W$ is a sum of single-site eigenvectors, and each old neighbour has a distinct nonzero squared strength on its term. Other eigenvectors of the same eigenvalue elsewhere in the matrix space do not enter $W$. Terms from newly appearing neighbours have strengths approaching zero. They lie outside the selected contours. Thus the same contour recipe recovers the same sites smoothly even when weak extra edges are switched on.

Normalize the isolated direction and its bracket with $P$ using the trace, and take their bracket to complete the frame. All denominators are nonzero at the base point. Continue through the original layers. These frames give a smooth choice of local coordinates. The reconstructed Hamiltonian in those frames is smooth up to an additive scalar. Indeed the linear map from traceless coefficients to the derivation is injective, so a fixed full-rank minor suffices locally.

**4. Count the invisible directions.** Zero data derivative gives zero derivative of all reconstructed coefficients in the chosen frames. Returning to the original coordinates allows just

$$
\dot H=cI+i\left[\sum_{j\ne0}K_j,H\right],
$$

with each $K_j$ a traceless single-qubit Hermitian matrix. The root frame is fixed. Conversely these changes preserve the tracial records to first order. No nonzero sum of hidden frame generators can commute with $H$ here. It would commute with the root switches too, hence with their entire orbit and the full matrix algebra. A scalar traceless sum is zero, forcing every $K_j=0$ by Pauli orthogonality. This gives exactly $3(N-1)$ frame directions.

## Where it fails

Attach an extra undetected qubit to the original system, initially independent and maximally mixed. Introduce a term $\lambda A\otimes Z$ with $A$ on a visible-network site. With no other term on the new qubit, conjugating it by $X$ reverses $\lambda$ while preserving every original operation. Every recorded comparison is even in $\lambda$. A new physical link can have zero first derivative in **every** record at zero coupling.

For a two-site illustration let $U=\exp(-i\lambda Z\otimes Z)$ and compare $XUX$ with $U$ using the root $X$. The normalized overlap is $\cos(2\lambda)$, with zero first derivative and second derivative $-4$. A smooth response argument must distinguish changing an existing connected system from coupling it to a previously invisible system.

## Check and interpretation

The [script](sensitivity.py) differentiates the actual forward products with matrix-exponential Fréchet derivatives. It independently checks directional differences and each hidden rotation. It uses 42 histories, each with six waits of each kind in varying orders and random switch words. The real and imaginary parts of the corresponding Gram entries are scored. The random design is a numerical test, independent of the existential basis choice in the proof.

| System | Traceless parameters plus ratio | Visible | Hidden rotations |
|---|---:|---:|---:|
| Pair | 16 | 13 | 3 |
| Three-site chain | 37 | 31 | 6 |
| Four-site chain | 67 | 58 | 9 |
| Four-site star | 67 | 58 | 9 |

This tests access to a physical change under a specified Hamiltonian description. Detecting the change in the full record would not imply a nonzero shift of one particular observable such as an optical travel time. It supplies no local balance equation for gravity. This is a written result with synthetic checks and has no Lean formalization.

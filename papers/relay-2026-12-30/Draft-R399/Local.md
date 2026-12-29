# Why flipping every bit can fail to carry a message

**Daniel John Murray · Bounded Observer R399 · 30 December 2026 · Written proof**

[Where the bits came from](Cube.md) · [Beyond a cube](Reach.md) · [A working two-way channel](Relay.md) · [Lean support](Local.lean) · [Matrix checks](local.py) · [Log](local.txt)

The graph in the first result joins **alternative configurations**. A physical contact graph instead joins **subsystems present at the same time**. Assuming that the recovered coordinates are the local readouts of actual subsystems gives a testable obstruction. The qualification is essential. A change of encoding can change what counts as a local intervention.

## 1. The observed bits have a strict range

Use the exact minimal case of [Cube](Cube.md). In the original basis let $Z_i$ be the measured sign of bit $i$. Suppose $Z_i$ is local to physical site $i$ in a specified tensor product. The local changes of basis in the cube proof can be completely nonlocal with respect to this product. The argument does not require physical access to those changes of basis.

Pulling the commuting flips back to the original basis gives

```math
 H=C+\sum_i A_i,\quad [H,A_i]=0,\quad A_i^2=g^2 I,
 \quad \{Z_i,A_i\}=0,\quad [Z_i,H-A_i]=0 .
```

The offset $C$ can carry its own dynamics. But $A_i=(H-Z_i H Z_i)/2$. For a decomposition of $H$ into physical interactions, only terms touching $i$ contribute to $A_i$. Since all other motion cancels in the evolution of $Z_i$,
$$
 e^{-itH}Z_i e^{itH}=\cos(2gt) Z_i-i\sin(2gt) A_i Z_i/g.
$$
Therefore **every intervention outside the union of the interactions touching $i$ commutes with this evolved sign for every wait**. Equivalently, a trace preserving local intervention there before free evolution cannot change the later bit statistics at $i$, for any initial state. For a local channel this follows by applying the adjoint channel to the observable with time reversed. This is an exact statement at all times. Repeated interventions during transit are a different task. The same conclusion for a set of bits follows by taking products, using the union of their neighbourhoods.

This test does not exclude signals in hidden degrees of freedom, time-dependent controls, failure of exact optimality or another physical encoding. It excludes interpreting perfect independent flips of local answers as a passive long-distance channel for those answers.

## 2. With actual qubits and only two-body terms, even the interactions are a matching

Now suppose the entire system is the $m$ qubits with the given product $Z$ basis, one state per word. Allow any Hermitian one- and two-qubit terms on any pairs. A label-preserving gauge is diagonal in this basis. The entire $H$ is therefore a scalar plus conjugated equal bit flips. Each transition flipping bit $i$ from zero to one has amplitude

```math
 f_i(z)=a_i+\sum_{j\ne i} b_{ij} z_j,\qquad z_j\in\{-1,+1\},\quad |f_i(z)|=g>0.
```

The affine form follows by taking matrix elements of the two-body decomposition, since every spectator contributes only a diagonal element on one qubit. The constant modulus makes all the coefficients within a row pairwise orthogonal as real two-vectors. Compare the coefficients of $z_j$ and $z_j z_k$ in $|f_i|^2$. Reverse flips use the complex conjugate. No independent diagonal interaction remains, since the diagonal of $H$ is constant.

Take an initially zero pair $i,j$ with $z_i=z_j=+1$. Write $u_i=f_i-b_{ij}z_j$ and $u_j=f_j-b_{ji}z_i$. Equality of the two orders of flips gives
$$
 (u_i+b_{ij})(u_j-b_{ji})=(u_j+b_{ji})(u_i-b_{ij}),
 \qquad b_{ij}u_j=b_{ji}u_i .
$$
Thus $b_{ij}$ is nonzero exactly when $b_{ji}$ is. A missing reverse coefficient would force the whole reverse row to vanish. Two incident edges force the third edge of their triangle by comparing the spectator coefficient.

No such triangle exists. Write $(a,b,c,d,e,f)=(b_{12},b_{13},b_{21},b_{23},b_{31},b_{32})$. The three identities read
$$
 ad=cb,\quad bf=ea,\quad de=fc .
$$
The first and third imply $af=be$ by cancelling $c$. Together with the second, $e(a^2-b^2)=0$. Hence $a=\pm b$, impossible for two nonzero real-orthogonal complex coefficients. The interaction graph is a matching.

Conversely on a matched pair the two rows are proportional by a unit phase from $b_{ij}a_j=b_{ji}a_i$ and their equal modulus. Write their two values as $f_i(z_j)=g\exp(i\phi_i+i\alpha_{ij}z_j)$ and similarly at $j$ with the same $\alpha_{ij}$. An isolated bit has a constant phase. All the allowed matrices, up to a scalar, are exactly
$$
 H=U\left(g\sum_i X_i\right) U^\dagger,\qquad
 U=\exp\left[-\frac i2\left(\sum_i\phi_i Z_i+
          \sum_{ij\ {\rm matched}}\alpha_{ij} Z_i Z_j\right)\right].
$$
The ratios of diagonal phases on each edge verify the statement, with a global phase undetermined. These devices factor into singletons and isolated pairs. They cannot carry **any** passive message between different components.

## 3. What a failed assumption looks like

For three qubits take $U=\exp[-i(\alpha Z_1 Z_2+\beta Z_2 Z_3)/2]$ with both angles generic. All configuration probabilities agree with independent flips. Now the amplitude for the middle flip contains $`-g\sin\alpha\sin\beta\,z_1z_3`$, a three-body term. The matching conclusion no longer applies. Alternatively [Relay](Relay.md) supplies two-body chains with communication but different motion of the measured bits. The observation of a genuine passive long-range message would rule out the conjunction above, without choosing which premise failed.

[Local.lean](Local.lean) checks the commutator identities, confinement of all nested commutators against a remote test and two coefficient arguments including the triangle contradiction. The tensor interpretation, extraction of the coefficients, trigonometric evolution and classification are written arguments. [Reach](Reach.md) gives a separate test with no optimality assumption.

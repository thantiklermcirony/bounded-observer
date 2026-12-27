# How many preparations can expose a hidden selection?

[Guide](README.md) · [Filter rule](Filter.md) · [Fixed-device counterexample](Joint.md) · [Sampling](Protocol.md)

Consider a **fixed** isometry from $k$ coherent, degenerate input rails, with one incoming excitation. In the ten-place example of R280 the output labels are six occupations of costs $1,1,3,3,5,5$. At energy $e\le14$ the unobserved multiplicity is $\mathrm{round}(2^{10(1-e/14)^2})$. There are 2,464 output dimensions after summing over all affordable occupations. The special lower sectors AA and empty have multiplicities one and two. The middle sector has one remaining state for each AB pair. The experiment now needs control of the inputs. This extends the earlier preparation that mixed two columns.

Let $L$ consist of the three rows for AA and the two empty alternatives, and $T$ the four AB rows. For a unit complex vector $x$ the measured data are the two lower probabilities $`|(Lx)_0|^2,\sum_{i=1,2}|(Lx)_i|^2`$ and the unnormalized AB matrix $(Tx)(Tx)^\dagger$. Define $`X=\|Lx\|^2`$ and $`r=\|Tx\|^2`$. The alternative may use a single fixed Gaussian instrument followed by an energy cutoff removing BB and full, keeping the lower and middle outcomes. Other failures are untested. All rail superpositions must be Gaussian inputs for this rival. Additional postselection within a retained block changes the problem.

## 1 · Cancel the lower outcomes

A direction in $\ker L$ cancels all lower outcomes. If $Tx$ reshaped to two by two has nonzero determinant, no positive common scaling of the data allows a Gaussian precursor, by the [zero-lower obstruction](Filter.md).

For an isometry drawn once from the invariant complex distribution the following ranks occur almost surely.

| Rails | Dimension of the middle image of the kernel | Consequence |
|---:|---:|---|
| 1–3 | 0 | No such cancellation |
| 4 | 1 | An entangled direction almost surely |
| 5 | 2 | Greater choice, generally no exact Bell direction |
| 6 | 3 | At least one Bell direction |
| 7 | 4 | Every prescribed middle ray |

The ranks follow by considering the first three and the first seven measured rows. For four rails the kernel ray depends only on $L$. Conditional on $L$, invariance under all rotations of the remaining output space makes its output uniform on the unit sphere there. The determinant-zero set of the four middle entries has measure zero.

For the Bell statements use the real four-plane of vectors

$$
 (a+ib,c+id,-c+id,a-ib),\qquad a,b,c,d\in\mathbb R.
$$

Every nonzero member gives a maximally entangled ray since the two rows are orthogonal and of equal norm. Conversely every such ray has a representative here by taking a two-by-two unitary to determinant one with a global phase. A complex three-plane in four dimensions meets this real plane in at least two real dimensions. A generic complex two-plane has zero intersection. Indeed in the basis where the real plane is $\mathbb R^4$, the four real and imaginary columns of a generic complex two-frame are independent, as witnessed by the span of $e_1+i e_2,e_3+i e_4$. Four independent complex directions allow arbitrary synthesis up to normalization.

The four-rail mean success rate is $4/(2464-3)$. Conditional on a successful middle event the direction is Haar on two qubits. The unordered reduced eigenvalue has density $3(2s-1)^2$ on the unit interval from the [induced measure of Życzkowski and Sommers](https://arxiv.org/abs/quant-ph/0012101). Integrating $C=2\sqrt{s(1-s)}$ gives $\Pr(C>c)=(1-c^2)^{3/2}$ and $\mathbb E C=3\pi/16$. Across [4,000 fixed-device draws](steer.txt) the mean success rate was 0.00161648 and the mean concurrence was 0.58034. These averages describe sampling over devices, never an averaging of their density matrices before testing.

## 2 · Find the input from counts

For each basis vector and each pair use the real and imaginary plus superpositions divided by $\sqrt2$. The diagonal probabilities give the diagonal of $L^\dagger L$. The real superposition probability minus the diagonal mean gives the real part of the off-diagonal entry. The mean minus the imaginary superposition probability gives the imaginary part. This costs $k^2$ population settings, 16 at four rails. Use the least eigenvector and lock it before validation. A near-zero eigenvalue inferred from finite counts is insufficient on its own.

A simple instance has $L=[I_3\ 0]/2$, with the only nonzero column of $T$ the last, $(1,0,0,1)^T/4$. Rotate both maps on the right by a normalized four-by-four Hadamard. The input with the correct four equal magnitudes and relative signs has $X=0$, $r=1/8$, $C=1$. The [calibration code](steer.py) recovers this input from the lower probabilities alone. Interference measurements remain necessary to check the pair.

## 3 · Why three generic rails can be imitated

For $k\le3$ assume $L$ has full column rank. One common Gaussian success instrument can reproduce the entire measured family up to **one positive multiplier**. Absolute success rates might still exclude it. Here is a construction.

Put $y=Lx$ and extend $T$ to $T=BL$. The determinant of reshaped $By$ is a complex quadratic. Separate all terms containing $y_0$ as $y_0 v(y)$. The remaining binary quadratic factors over the complex numbers, giving

$$
 \det(By)=y_0 v(y)-w(y)z(y).
$$

Normalize the row $w$ on the last two coordinates and transfer its scale to $z$. For a zero remainder use any unit row and $z=0$. Complete $w$ with an orthogonal unit row $w'$ on those coordinates. In the amplitude order empty, AA, AB, BB, full define maps

$$
 Fx=(w(y),y_0,Tx,v(y),z(y)),\qquad
 Gx=(w'(y),0,0,0,0).
$$

Both obey the Gaussian equation for every $x$. The two empty probabilities sum to the correct effect. The AA effect and the full AB subchannel also match. The upper outcomes can now be discarded.

**Physical implementation in the stated class.** For each nonzero map $B'$ among $F,G$, choose its branch with probability $`\eta\|B'\|_{\rm op}^2`$ and realize $`B'/\|B'\|_{\rm op}`$ on success. Use

```math
 \eta=\min\left(1,\frac{1}{\|F\|_{\rm op}^2+\|G\|_{\rm op}^2}\right).
```

Unused probability goes to a failure flag. Rotate the input modes by the right singular basis. Implement the singular attenuations by beam splitters with vacuum and require no particle in the loss outputs. Kernel directions cannot succeed. For the $s\le3$ nonzero singular directions add an occupied orbital so that the starting columns have a common occupied mode. They give a Hermitian orthonormal frame isotropic for the symmetric Gaussian form. The left singular columns have the same property by polarization of the Gaussian identity.

In a basis where the symmetric form is the identity, real and imaginary parts of either frame, scaled by $\sqrt2$, form $2s$ orthonormal real vectors in eight dimensions. A proper rotation relates the frames because there are at least two spare axes. The 28 quadratic Majorana generators span the real skew matrices in this basis, so the rotation is Gaussian. The [orbit proof](phase.py) details the generators. This step can use pairing and external energy control. It makes no promise of stationarity or passive number conservation.

[Common-instrument calculation](common.py) tests all input matrix units, singular frames of deficient rank and 450 random instances. This particular construction needed attenuation in seven of the 150 three-rail draws. It does not optimize that multiplier. If the lower map is deficient, even three rails can suffice to exclude the rival. [The fixed-device example](Joint.md) proves this with every single preparation still compatible at its absolute rate.

# Separating probe strength from phase gain

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [Proofs](Port.lean) · [Compiler](Lean-log.txt) · [Calculation](check.py) · [Results](results.txt)

[Try the experiment](../Demo/index.html) · [One-terminal theorem](../Inverse/README.md) · [Original bounded addition](../../R76/Bridge/BoundedObserver/Einstein.lean)

The measured angle might depend only on strength times gain. A weak instrument with a large gain can then imitate a strong instrument with a small gain. We give a finite-strength model where **every** frequency in one family fails to distinguish the pair. One change of control separates them. The original bounded addition law gives the inverse.

## 1. A six-state generator

Take the isolated $L,a,b$ end of the [relay](../../R76/Relay/README.md), with the final outgoing link disconnected. Each location carries a doublet with Pauli operators $X,Y,Z$. Its direction label is respectively $z,z,-z$, with $z=-1$ unless specified. $Z$ here acts on the doublet. Set gap units to one, $w=1/100$, $d=1-i/2$, $\Omega^2=|d|^2=5/4$. The known central phase in $d$ is a fixed part of this test circuit. For strength $`0<h<1`$, unknown gain $\lambda$, and $t=h\lambda$, set

```math
H=\begin{pmatrix}0&V&0\\V&-eZ&D\\0&D^\dagger&-eZ\end{pmatrix},\quad
V=wl(I+zhX),\qquad D=\bar d v(I-iztX).
```

| Implementation | $l$ | $v$ |
|---|---:|---:|
| Bare linear | $1$ | $1$ |
| Feedback | $1/(1-h^2)$ | $1/(1+t^2)$ |
| Balanced | $1/\sqrt{1-h^2}$ | $1/\sqrt{1+t^2}$ |

These are selectable laws. The balanced choice normalizes the idle determinant and active magnitude separately. It differs by common factors from the matched construction in [Refinement](../Refinement/README.md). We assume independent control of detunings on the hidden doublets with the same $h$ in both couplings. The shifts themselves are unprobed. At $h=1/2$, $\lambda=1$, $e\le3/4$ in the positive test range, the diagonal, central and outer norms sum to at most $(0.75+1.25+0.02)\Delta$ with $\Delta=10^{-4}$. This fits the [central reserve](../Refinement/README.md) for the isolated motif. Centered shifts and selected couplings are design inputs. The interferometer, preparation and reset remain external.

## 2. Opposite detunings measure a product

With both hidden doublets shifted by $-eZ$, eliminate $b$ and then $a$ at zero energy. For nonzero regular $e$ the intermediate block and effective port are
$$
B=\frac{[\Omega^2 v^2(1-t^2)-e^2]Z-2zt\Omega^2v^2Y}{e},\qquad
Q=-V B^{-1} V=q_z Z+q_y Y.
$$
Both $Y,Z$ anticommute with $X$. Therefore the complex number below is affine in $e^2$,
$$
L(e)=-\frac e{q_z+iq_y}=A-be^2
=\frac{\Omega^2v^2(1+izt)^2-e^2}{w^2l^2(1-h^2)} .
$$
Use $e=1/4,1/2$ to fit $A,b$. Require $b$ to be real and positive and reserve $e=3/4$ to test the prediction. The intercept has positive scale and determines

```math
t=\frac{z\,\mathrm{Im}\,A}{|A|+\mathrm{Re}\,A}.
```

A probe-off slope comparison gives $b_{\rm on}/b_{\rm off}=1/(1-h^2),1-h^2,1$ respectively. For the balanced choice the entire response depends on $h,\lambda$ only through $t$. Two different Hamiltonians at $(1/2,1)$ and $(1/4,2)$ produce the same $Q$ at every regular opposed detuning. More precision in this channel cannot decide.

### How to read the complex number

Let $P$ embed the terminal doublet. Specify a lossless one-port scattering rule with $\kappa=1/20000$,
$$
U=I-2i\kappa P^\dagger(H+i\kappa PP^\dagger)^{-1}P
=(Q-i\kappa I)(Q+i\kappa I)^{-1}.
$$
Hermiticity makes the latter unitary. In a balanced interferometer measure $`\|(I+cU)\psi/2\|^2`$ with $(\psi,c)=(+Z,1),(+Z,i),(+Y,i)$, where the sign denotes the positive eigenstate. Call the readings $p_0,p_z,p_y$. Since $Q^2=(q_z^2+q_y^2)I$, multiplication gives
$$
q_z+iq_y=\frac{\kappa[(2p_z-1)+i(2p_y-1)]}{2(1-p_0)} .
$$
The preparation and reference phases must be known. The numerical check solves all six coupled equations before using this inverse.

## 3. A common shift measures the strength

Replace both hidden detunings by $+\mu I$, with $\mu=1/2$. Keep $L$ unshifted. Because $DD^\dagger$ is scalar,
$$
Q_c=\frac{w^2 l^2\mu}{\Omega^2v^2(1+t^2)-\mu^2}(I+zhX)^2 .
$$
Measure at reference phase $c=1$ on the **minus** and **plus** eigenstates of $X$, calling the readings $p_-,p_+$. For an eigenvalue $q$ of $Q_c$ the probability is $q^2/(q^2+\kappa^2)$. At $z=-1$, put $p=p_-$, $q=p_+$. Then

```math
\frac{p(1-q)}{q(1-p)}=\left(\frac{1+h}{1-h}\right)^4,\quad
\frac{p-q}{p+q-2pq}=\tanh(4\mathrm{atanh}\,h).
```

The fourth root of the odds ratio is $r=(1+h)/(1-h)$. Thus $h=(r-1)/(r+1)$ and $\lambda=t/h$. Swap the state order at $z=+1$. The script prints **plus first**. The [Lean proof](Port.lean) imports the earlier composition theorem and applies bounded doubling twice. It proves uniqueness of both parameters given the common odds and opposed intercept equations. The fourth power comes from squaring a pair of amplitude factors. Its occurrence is a consequence of this apparatus.

| Balanced example | $t$ | Common $p_+$ | Common $p_-$ | Recovered gain |
|---|---:|---:|---:|---:|
| $h=1/2$ | 0.5 | 0.10000000 | 0.90000000 | 1 |
| $h=1/4$ | 0.5 | 0.26470588 | 0.73529412 | 2 |

## 4. A test that can fail

Use two opposed settings and the common shift for estimation. These require six opposed probabilities plus two common probabilities. Use the third opposed setting only for validation. Repeat with reversed orientation and a probe-off comparison to test the candidate normalizations. Reject a candidate that cannot fit within propagated errors. Exclude singular hidden blocks, zero strength, vanishing denominators and saturated common probabilities. Treat near-singular data as ill-conditioned.

The [script](check.py) performs 1,008 six-state solves including controls. It recovers both parameters in 168 joint inversions spanning three normalizations, both orientations, seven gains and four strengths. At the nominal point $h=1/2$, $\lambda=1$, $z=-1$, interval arithmetic around exact probabilities with radius $0.000010001$ gives $|\hat h-1/2|<0.001$, $|\hat\lambda-1|<0.003$ and a held-out relative line residual below $0.0012$ for each normalization. These are deterministic tolerances at the nominal point. A real data set would need its own error propagation, including calibration.

The six-state reduction, scattering design and implementation are written assumptions and derivations. Lean covers the scalar inference once the equations hold. The more general [inverse result](../Inverse/README.md) uses weak mixed measurements and different data. This experiment does not supply that entire table. Either protocol can be fooled by an unknown extra multiplier on the active channel. Neither establishes a gravitational origin for the measured gain.

# What a completed exchange says about two signals

**Bounded Observer · R340 · Conditional theorem on paper, with finite examples**

[Guide](README.md) · [Numerical check](catalyst.py) · [Results](catalyst.txt)

Two carriers can exchange excitations even when their energy gaps differ. A small battery can pay the difference. In fact a sixteen-level battery can make the exchange succeed **93.75%** of the time and return to exactly its initial state when averaged over the two launch directions.

There is a stricter test. Let the apparatus finish with certainty, then check whether the two directions of exchange preserve a relative phase. With a maximally mixed battery, **any nonzero reversed coherence forces the gaps to agree** in the model below. We can also bound a mismatch when a fraction of the launches fail to finish. The interaction can change bare carrier energy during transit.

## What the two marks promise

At one common control setting let the centred Hermitian signals on separate carriers satisfy $A^2=q_A I$ and $B^2=q_B I$. Write $a=\sqrt{q_A}>0$, $b=\sqrt{q_B}>0$. Choose one joint eigenvector $u$ with signs $(+,-)$ and one $v$ with signs $(-,+)$. On this pair the carrier energy is $e Z$, where $e=a-b$ and $Z=\mathrm{diag}(1,-1)$.

The entire finite device runs with one time-independent Hamiltonian $H$. Its ready and done marks specify two orthogonal subspaces $P_0,P_1$, each carrying the selected pair and a $D$-dimensional auxiliary. We also use $P_i$ for their projections. In the indicated bases assume

```math
H_i=P_iHP_i\big|_{\mathrm{ran}\,P_i}
=e Z\otimes I_D+I_2\otimes K_i,\qquad i=0,1.
```

The two auxiliary Hamiltonians may differ. This is an **endpoint assumption**. For example, a switch whose interaction only connects different marks has this property, with all idle auxiliary energies included in $K_i$. The assumption excludes a hidden term depending on the carrier sign inside either mark. Other states, including other carrier signs, are allowed between marks. We do not impose $[V,A+B]=0$ on the interaction $V$, or require either individual carrier energy to be conserved.

Prepare the auxiliary in $I_D/D$ at ready. At the same inspection time $t$ for both launches put $U=\exp(-itH)$ and write the ready-to-done amplitude as

```math
W=P_1UP_0=\begin{pmatrix} * &Y\\ X&*\end{pmatrix},
```

where $X$ sends $u$ to $v$ and $Y$ sends $v$ to $u$. Count every launch. Missing the done mark or the selected pair there counts as leakage. With equal launch weights the observed leakage and exchange probabilities are

```math
\ell=1-\frac{\|W\|_F^2}{2D},\qquad
r=\frac{\|X\|_F^2+\|Y\|_F^2}{2D}.
```

The subscript $F$ denotes the Frobenius norm. Counts alone suffice for these two numbers.

## A phase test with a sharp error bound

In separate runs add an idle reference bit with equal energies for both labels. Prepare $(|u,0\rangle+|v,1\rangle)/\sqrt2$ at ready. At done compare the two outcomes

```math
\frac{|v,0\rangle\ \pm\ z\,|u,1\rangle}{\sqrt2},
\qquad z=1\ \text{or}\ i .
```

The difference of their unconditional probabilities is $\mathrm{Re}(z\Gamma)$, where

$$
\Gamma=\frac{\mathrm{tr}(Y^\dagger X)}D .
$$

Indeed the two probabilities are $`\|X\pm\bar z Y\|_F^2/(4D)`$. This needs coherent preparation and readout of the two paths. No measurement of the battery is required.

Let $`c_i=\|(I-P_i)HP_i\|_{\rm op}`$ be the coupling strength out of mark $i$. Then

```math
\boxed{2|a-b|\,|\Gamma|\ \le\ (c_0+c_1)\sqrt{r\ell}.}
```

Thus zero leakage and $|\Gamma|>0$ force $q_A=q_B$. With finite data, use upper bounds for the right hand side and a positive lower bound for $|\Gamma|$. A zero signal by itself gives no conclusion.

**Proof.** The total evolution commutes with its own generator. Inserting the two projections in $HU=UH$ gives

$$
C=H_1W-WH_0
=P_1U(I-P_0)HP_0-P_1H(I-P_1)UP_0 .
$$

Both escape blocks $P_1U(I-P_0)$ and $(I-P_1)UP_0$ have squared Frobenius norm $2D\ell$ by unitarity and equal dimensions. Hence $`\|C\|_F\le(c_0+c_1)\sqrt{2D\ell}`$. The two reversing blocks are

$$
C_X=K_1X-XK_0-2eX,\qquad
C_Y=K_1Y-YK_0+2eY .
$$

Cyclicity cancels the unknown auxiliaries in $\mathrm{tr}(Y^\dagger C_X-C_Y^\dagger X)=-4eD\Gamma$. Cauchy–Schwarz bounds the absolute value by $`\sqrt{2Dr}\,\|C\|_F`$, as required.

**Sharpness and the danger of postselection.** Take $D=1$, identical diagonal blocks $eZ$, and a coupling $\kappa\sigma_x$ between marks, with $\kappa>0$. The square of the full Hamiltonian is $(e^2+\kappa^2)I$. At $t=\pi/(2\sqrt{e^2+\kappa^2})$ one gets

$$
|\Gamma|=r=\frac{\kappa^2}{e^2+\kappa^2},
\qquad \ell=1-r,\qquad c_0=c_1=\kappa .
$$

The bound is attained. Conditioning on arrival alone would report a perfect coherent exchange at every mismatch.

## What exact arrival buys

When $\ell=0$, $W$ is unitary between the marks and $H_1W=WH_0$. This relation is derived for the completed passage. It need not hold for the interaction along the way. It implies that the reduced pair channel, obtained by supplying $I_D/D$ and tracing out the battery, commutes with free evolution by $eZ$. The reason is that $W$ intertwines the two total endpoint evolutions, the input battery is stationary and the final battery rotation disappears under the trace. A channel with this symmetry preserves energy-difference sectors, as in [Lostaglio and colleagues](https://arxiv.org/abs/1410.4572). Here a reversed coherence would send $2e$ to $-2e$.

**A direct reset criterion.** Let $\sigma_u,\sigma_v$ be the final auxiliary states for the two separate sign launches. Subtract the total energy expectations at the endpoints. The common initial battery energy cancels, giving

$$
\mathrm{tr}\big[K_1(\sigma_u-\sigma_v)\big]=4er .
$$

For positive exchange and exact arrival, equality of the two final battery mean energies is **equivalent** to equality of the gaps. Returning the battery to the same state on both launches is sufficient. An averaged reset is much weaker. With equal launch weights the input is maximally mixed on the ready subspace, so the average output is automatically maximally mixed on done.

**A population threshold.** If $e\ne0$, then $r\le1-1/D$. To see this, the highest energy at either endpoint has the higher carrier sign and a top auxiliary eigenvector. Since the marked Hamiltonians are unitarily equivalent, an input in this highest sector cannot reverse its sign. The lowest sector similarly blocks the other sign. The two blocked states have total weight at least $1/D$. This is the finite reservoir obstruction familiar from [Scharlau and Müller, Lemma 8](https://arxiv.org/pdf/1605.06092), applied here after deriving the endpoint relation.

The bound is tight. Take $e>0$ and $K_0=K_1$ with levels $2ej$ for $j=0,\ldots,D-1$. Let $S$ swap $|u,j\rangle$ with $|v,j+1\rangle$ for $`j<D-1`$, leaving the two boundary states fixed. With coupling $S$ between marks, evolution for $\pi/2$ gives complete arrival since $S$ commutes with the common marked Hamiltonian. Every allowed step exchanges, so $r=1-1/D$ and $\Gamma=0$. A coherent initial battery can evade the phase test. With $e=1$, $D=5$ and the uniform pure superposition of the five levels, the same apparatus has $|\langle Y^\dagger X\rangle|=3/5$ despite the mismatch. The maximally mixed preparation is a substantive input.

## Even weak population exchange across settings can suffice

Assume in addition that the finite endpoint battery spectra are fixed across controls. At any exact arrival the two battery spectra coincide, including multiplicities. Indeed the marked spectra agree and their exponential traces factor as $`2\cosh(se)\mathrm{tr}\,\exp(sK_i)`$ for real $s$. Cancel the positive common factor and compare the largest exponential terms successively.

A nonzero transition block then requires $2|a-b|$ to be zero or one of at most $L=D(D-1)/2$ positive battery spacings, by the block equations with $C=0$. This gives two finite tests without a phase reference.

* For homogeneous linear signals on a ray, $a-b$ scales linearly with positive control magnitude. Exact arrival and any positive exchange at $L+1$ distinct positive magnitudes force equality on that ray.
* For affine signals on a line, suppose $q_A$ is a quadratic that is not a polynomial square there. Exact arrival and any positive exchange at $4L+3$ distinct points force $q_A=q_B$ along that line. Otherwise equality occurs at most twice. Each possible nonzero value $h$ of $|a-b|$ requires $(q_A-q_B+h^2)^2=4h^2 q_A$. This polynomial constraint has at most four roots since an identity would make $q_A$ a square.

For three controls, six lines through the origin in the coordinate directions and their pairwise sums determine all coefficients of a quadratic difference. The second test applies if the nonsquare condition holds on each line. These are exact statements. A positive signal in a selected subset of arriving runs does not establish exact arrival.

## A real intermediate energy change and a false positive

For a matched example take $a=b=1/2$, $D=1$. Connect $|u,\mathrm{ready}\rangle$ to $|v,\mathrm{done}\rangle$ through a separate bridge state of carrier signs $(+,+)$, and similarly for the opposite direction, using different bridge labels. Each three-state chain has energies $0,1,0$ and both couplings $\sqrt{3/8}$. The antisymmetric endpoint vector is stationary. The symmetric one couples to the bridge in a two-state block with eigenvalues $-1/2,3/2$. At $2\pi$ it returns with sign reversed. This yields $\ell=0$ and $r=|\Gamma|=1$ even though the coupling has a nonzero commutator with the bare carrier energy.

The endpoint assumption cannot simply be deleted. A static counterterm $-eZ$ inside both marks cancels a bare mismatch. With unit $\sigma_x$ coupling between marks the observed exchange is then exact at $\pi/2$ for arbitrary bare $e$. Knowing that a switch says “done” does not certify the absence of such a term.

These examples concern a chosen control setting. Equality by itself does not guarantee that one fixed device across all controls has the required preparation, arrival and readout. What the result removes is the need to assume bare conservation during the exchange. It still needs an independently justified identification of the two marked energies, and it establishes no physical data.

Run `python catalyst.py` with NumPy. The script checks the bridge, the tight leakage examples, finite ladders, the two false positives and 512 generated Hermitian devices. Floating-point checks supplement the paper proof.

# One protected part of the state, many possible readings

**R475 · [Guide](README.md) · [Main paper](Main.md) · [Integer calculation](finite.py) · [Results](finite.txt)**

## 1. Inputs

Use the exact [R474 double ring](../Draft-R474/Main.md) separately for the two initial detector patterns. Work in the conserved positive spin sector and use the [same coefficient recurrence, local norm and drift proof](../Draft-R474/Finite.md). The input is the normalized state defined by the integer arrays in [prepare.py](prepare.py). The real and imaginary components are rounded to a grid of scale $2^{37}$. Their integer values define the preparation, including the taper. The calculations require no bound on the distance from an ideal packet.

At taper half-width $n=256$, the physical ring size is $N=10n+37=2597$ and the doubled size is $m=2N$. Number sites from zero. The common packet centred on $3n$ is in a quiet lead. Each device begins at $d=5n$ with the source at $d+3$ and 32 mirror sites from $d+5$ onward. The [words and detector states](Main.md) specify the signs and relative amplitudes.

| Quantity | Single cell | Adjacent pair |
|---|---:|---:|
| Cosine used to generate the incident packet | −0.0353295857 | 0.8510192684 |
| Nominal wave number, radians | 1.6061332663 | 0.5528731083 |
| Centre tick $t$ | $90n=23040$ | $64n=16384$ |
| Guard $r$ | $n/2=128$ | $n/2=128$ |

The parameters were selected after exploring stationary scattering. They are design choices. The finite test is a verification of the selected examples, with no claim of a universal optimum or a held-out empirical prediction.

## 2. Evolution and integer error

For each word use $\Psi_t=VF_t+SVG_t$, $H=V^\dagger S V$, with
$$
 G_{t+2}=(1+H)G_{t+1}-G_t,\qquad F_t=iG_t-(1+i)G_{t+1}.
$$
The two-site stencil for $8H$ has components $d_z u_z+B_z v_z-v_{z+1}$ and $B_z u_z-d_z v_z-u_{z-1}$ for $G=(u,v)$, with $d_z=s_z\sqrt5/3$, $B_z=1+|s_z|/3$ on the doubled word. Write $P=51841,Q=23184$. Since $P^2-5Q^2=1$, using $P/Q$ for $\sqrt5$ changes $H$ in norm by at most $\epsilon=1/(96Q^2)$.

In unscaled integer units let $C=2^{45}$ and $\Delta=3(\lceil\sqrt m\rceil+\epsilon C)/2$. Each state after $t$ updates has error at most $t\Delta$. Indeed the local coefficient step rounds $4m$ real entries with at most half a unit error each. Reconstruction multiplies that error by $\sqrt2$. Unitarity then bounds accumulation by a sum. With $L,U$ lower and upper bounds on the common initial squared norm, the script checks

```math
 2(\lceil\sqrt U\rceil+t\Delta)^2<C^2,\qquad 10QC+24Q<2^{63}-1 .
```

The first comparison uses a possibly larger integer ceiling. The norm estimates in [R474](../Draft-R474/Finite.md) close the induction for both coefficient arrays. The second comparison and $5C<2^{63}-1$ keep the stencil and updates within signed 64-bit range. The large phase products below first convert to **unbounded** Python integers.

For any selected region, the physical mass at $z$ uses

```math
 \|F_z\|^2+\tfrac78\|G_z\|^2+
 \tfrac18(|u_{z-1}|^2+|v_{z+1}|^2)+
 2\mathrm{Re}\, F_z^\dagger(HG)_z .
```

The coefficient uncertainty in that expression costs at most $`\epsilon(\|F_z\|^2+\|G_z\|^2)`$. All scalar comparisons and the output rounding of the certified limits use rational arithmetic.

## 3. Combine amplitudes before squaring

Use the first-sheet interval $I=[r+1,d-r-1)$ at time $t$. On this interval the detector has its initial two basis patterns and all other signs agree between branches. In each branch the sitewise reconstruction of the carrier uses the same coefficients there. Let $A_+,A_-$ denote the full conditional waves restricted to this region, without the initial factor $1/\sqrt2$. For a source sign $\sigma$ the correctly projected wave has amplitude
$$
 (A_++\sigma\bar b_0 A_-)/2\quad\text{or}\quad
 (A_++\sigma A_-)/2
$$
respectively. In the second expression the initial minus sign of the singlet cancels on the antisymmetric projection. Squaring the branches individually first would discard the effect. The program combines the two coefficient pairs, uses the spatial mass formula only in $I$, and divides the result by the squared denominator. The norm error of the projected combination is at most $(t\Delta+t\Delta)/2=t\Delta$.

If $l$ is the certified integer lower bound on the approximate projected norm, the normalized probability of this guarded joint event is at least $(l-t\Delta)^2/U$ with $l>t\Delta$. For a tighter and different comparison, let $h_q$ be an upper integer bound for the approximate norm on the entire complement of $I$ in branch $q$, **before** the detector projection. The two complete branches are orthogonal there by their distinct basis configurations. Failure to lie in $I$ has probability at most
$$
 \frac{(h_++t\Delta)^2+(h_-+t\Delta)^2}{2L}.
$$
These comparisons exclude no failed trials.

| Design and sign | Joint success above | Outside guarded interval at most |
|---|---:|---:|
| Single, positive | 0.99837926 | 0.0000027800 |
| Single, negative | 0.99980067 | 0.0000027804 |
| Pair, positive | 0.99877666 | 0.0000035715 |
| Pair, negative | 0.99801183 | 0.0000032343 |

These are bounds at the centre on a smaller region. They yield the same bounds at the permitted times on the larger lead with the required signs restored, as proved next. With the narrower $n=64$ launch, the certified pair lower bounds fall to about 83.7% and 97.7%. The [transcript](finite.txt) includes all three widths.

## 4. The same lower bound covers a sequence of ideal reads

Both $W$ and $W^\dagger$ move the carrier by at most one site. For all offsets from $-r$ to $r$ the guarded vector stays within sites $1$ through $d-2$ on the incident side. There are no active bonds there. Therefore its detector state is unchanged and its source and mirror signs remain restored. This argument also works with the detector projection omitted, which gives the bound used in [the restricted-access argument](Main.md).

At the centre tick let $g$ be the orthogonal projection of the freely evolved state $\psi$ onto the joint guarded success subspace. In particular $`\langle g,\psi\rangle=\|g\|^2`$. Transport both vectors backwards to the beginning of the window. Their inner product is unchanged. At each chosen observation time let $P$ be the projector for the correct result and let $g'$ be the freely transported protected vector. It satisfies $P g'=g'$. For the current unnormalized state $y$ on the branch of all correct outcomes,
$$
 \langle g',P y\rangle=\langle P g',y\rangle=\langle g',y\rangle .
$$
Between reads both vectors evolve by the same unitary. Hence their overlap stays $`\|g\|^2`$ and $`\|y_{\rm final}\|^2\ge\|g\|^2`$ by Cauchy–Schwarz. This squared norm is the joint probability of observing only correct outcomes. The reasoning includes one read and all 257 reads, with no independence assumption. The proof also applies to a final check of the restored region. It requires ideal projective updates. It makes no assertion about repeated dissipative sampling or measurements before the specified interval.

[Repeat.lean](Repeat.lean) proves the overlap argument on real inner product spaces, applicable to a complex space with the real part of its inner product. The geometric guard and identification of its physical subspace are written proofs. The same reasoning extends the earlier [R474](../Draft-R474/Finite.md) one-read bounds to nondestructive projectors that fix the corresponding guarded states. That earlier archive is unchanged.

## 5. Independent numerical checks

[direct.py](direct.py) compares full physical amplitudes with the two lifted branches for 1,576 states in smaller rings. [access.py](access.py) performs twenty sequences of five ideal projections there and checks diagonal reduced states. Its separate floating-point replay of the large pair uses complex arrays and an unrounded recurrence. It collects the exact sign patterns present in that simulation before optimizing the decision. At the centre tick it gives about 99.8792% and 99.8024% success for the unrestricted exchange read. The [results](access.txt) are diagnostics. The rigorous numerical lower bounds use the integer calculation above.

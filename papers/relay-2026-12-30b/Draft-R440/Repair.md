# When approximate returns identify a laboratory

**Daniel John Murray · Bounded Observer R440 · Written theorem for review**

[Study guide](README.md) · [The exact calculation](../Draft-R439/Room.md) · [Sharp dimension threshold](Threshold.md) · [Operational consequences](Record.md)

A finite observer cannot verify exact algebraic identities to unlimited precision. We ask whether near agreement of a few return measurements actually implies nearby controls on a tensor factor. The answer depends on the norm, the size of the room and how that room is prepared.

## 1 · What the observer is given

Use the programme's full return law, so the representation theorem gives ordinary matrix trace on a room of dimension $N=W(1)>0$. For a linear combination $f=\sum_j c_j w_j$ of words we can calculate

```math
 \|Q(f)\|_F^2=\sum_{i,j}\bar c_i c_j\, W(w_i^* w_j).
```

Here $`\|A\|_F^2=\mathrm{Tr}(A^\dagger A)`$ is **unnormalized**. If each complex return comes with an absolute error bound $e_{ij}$, the error of the squared norm is at most $\sum_{ij}|c_i||c_j|e_{ij}$. Use upper bounds when certifying a repair. We assume a consistent representation exists. These few queries do not establish the full return law.

Take two reversible words with unitary representatives $U,Z$ and target size $d\ge2$. Write

```math
 \omega=e^{2\pi i/d},\qquad g=2\sin(\pi/d),\qquad
 E=\|ZU-\omega UZ\|_F,\quad p=\|Z^d-I\|_F,\quad q=\|U^d-I\|_F.
```

Define
$$
 z=\frac{\pi p}{2d},\qquad
 t=\left(\frac{E+2z}{g}\right)^2 .
$$

**Result.** Let $k=N\bmod d$. Then $\min(k,d-k)\le t$. In particular $t<1$ forces $d\mid N$. If $N\ge d$ there is a subspace $G$ of dimension $N-k$ identified with $\mathbb C^d\otimes\mathbb C^{\lfloor N/d\rfloor}$. There are unitaries $U_0,Z_0$ preserving $G$, acting on it as shift and phase on the first factor. For
$$
 a\le (d-1)\lfloor t\rfloor,\qquad B=\sqrt{2(t+2a)}
$$
where $a$ counts the initially unassigned dimensions below, we may take

```math
 \|Z-Z_0\|_F\le z+2\sqrt a,\qquad
 \|U-U_0\|_F\le (1+\pi/2)B+\frac{\pi q}{2d}.
```

One can use the upper bound on $a$ throughout. Nothing is required of commutation on $G^\perp$. If $t<1$ the repair uses $a=k=0$.

## 2 · Round one control and count missing dimensions

Round each spectral angle of $Z$ to the nearest multiple of $2\pi/d$, obtaining $Z_1$. For the angular correction $|\theta|\le\pi/d$,
$$
 |e^{i\theta}-1|\le|\theta|\le\frac{\pi}{2d}|e^{id\theta}-1|.
$$
Thus $`\|Z-Z_1\|_F\le z`$, and $`\|Z_1 U-\omega UZ_1\|_F\le E+2z`$. [The sharp threshold](Threshold.md) proves the claim about $k$.

Let $n_j$ count eigenvectors labelled by $\omega^j$ in a fixed orthonormal basis. Each entry of $U$ outside the blocks from label $j$ to $j+1$ costs at least $g^2$ times its squared modulus in the squared defect. The sum of squares outside those blocks is at most $t$. The columns starting at $j$ have squared mass $n_j$ and the target rows have capacity $n_{j+1}$. Hence

```math
 h=\sum_j (n_j-n_{j+1})_+\le t .
```

Following the cycle from any count to a smallest count $`m_*`$ gives $`n_j-m_*\le h`$. One summand is zero, so $`a=N-dm_*\le(d-1)h`$. [Counts.lean](Counts.lean) checks this argument on cyclic counts.

## 3 · Put the two controls on one factor

Reserve $`m_*`$ dimensions of each label. From the remaining $a$ basis vectors assign enough to bring each label up to $\lfloor N/d\rfloor$. These assigned and reserved vectors span $G$. Leave $k$ vectors outside it. Replace $Z_1$ by the phases for the new labels on $G$ and leave it untouched outside. This costs at most $2\sqrt a$.

Keep the successor blocks within $G$ and one square block on $G^\perp$. Squared mass of $U$ outside the retained blocks is at most $t+2a$. An entry that was previously a successor but now falls outside must touch an initially unassigned row or column. Each row or column has total squared mass one. Every retained block is a contraction. Replace it by a unitary between its two spaces by changing its singular values to one in a full singular value decomposition. This works also at rank deficiency. The extra squared cost is at most the omitted squared mass since $(1-s)^2\le1-s^2$ on $[0,1]$. Call the result $V$. Thus $`\|V-U\|_F\le B`$.

Now $V^d$ preserves each recovered label space and the remaining block. Define $U_0=V(V^d)^{-1/d}$ by principal spectral arguments, with a consistent choice at $-1$. The correction commutes with $V$ and preserves each label space on $G$. Therefore $U_0^d=I$, the desired twisted relation holds on $G$ and

```math
 \|U_0-V\|_F\le\frac\pi{2d}\|V^d-I\|_F
 \le\frac\pi{2d}(q+dB).
```

Together with the [exact identification](../Draft-R439/Room.md) this proves the result.

## Where it fits

[Gowers and Hatami](https://arxiv.org/abs/1510.04085) treat approximate representations of finite groups and the possible change of dimension. [Chubb and Flammia](https://christopherchubb.com/Approximate_Symmetries/Paper.pdf#page=4) obtain sharp dimension bounds for the twisted relation without the two period tests. Here a few word residuals give an explicit repair on the largest possible multiple of the specified size in the same ambient room. The quantitative bounds on distance can be loose. The construction uses exact unitarity as a premise. Approximate knowledge of the three residuals differs from verified reversibility of the words.

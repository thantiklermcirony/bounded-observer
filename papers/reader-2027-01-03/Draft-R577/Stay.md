# A local rest experiment selects the hidden rule

**R577 · Independent test of the spectral selection**  
[Definitions and spectral proof](Partner.md) · [Calculation](partner.py) · [Results](partner.txt)

The hidden matrix $D$ is invisible to untwisted port monitoring on the three-ring. Two other measurements can identify the reference choice $D=I$ without assuming where another cone lies. The first resolves all three displacement marks as physical coordinates. The second tests a rest term anywhere in the full allowed local family.

## 1. Resolve the site

Take the finite lattice of triples of common parity, with coordinates modulo a common multiple $L$ of four. Each shift $r=(i,j,k)$ has signs $i,j,k=\pm1$. Throughout, $\mathrm i$ denotes the imaginary unit. With the record identity suppressed, put $V=UC_D$ as in [the spectral proof](Partner.md). Its edge coefficients are $V_r=U_r C_D$ with

```math
 U_r=\begin{pmatrix}0&T_r\\T_r^\dagger&0\end{pmatrix},\qquad
 T_r=P_i^X P_j^Y P_k^Z,\qquad P_i^X=(I+iX)/2.
```

Apply two ticks without an intermediate measurement. In the plus/minus branch basis the site-return block is

```math
 (V^2)_{vv}=\mathrm{diag}(H_0,-H_0D),\qquad
 H_0=\frac{\mathrm{adj}(D)-I}{4}.
```

To see this, the plus/minus symbol is $`\left(\begin{smallmatrix}A&BD\\-B&-AD\end{smallmatrix}\right)`$ in the notation of the spectral proof. Write $c_x=\cos x$, $s_x=\sin x$ and use the same convention for other coordinates. Then

$$
 A=c_x c_y c_z I+\mathrm i(s_x c_y c_z X+c_x s_y c_z Y+c_x c_y s_z Z),
$$
$$
 B=-s_x s_y s_z I+\mathrm i(c_x s_y s_z X-s_x c_y s_z Y+s_x s_y c_z Z).
$$

The eight products of sines and cosines are mutually orthogonal with mean square $1/8$. The constant Fourier coefficient gives exactly the site block because two signs cannot sum to a nonzero multiple of $L$. Mixed $A,B$ products have zero constant term, even with a constant matrix inserted. For $T=A,B$ the mean of $TDT$ is $(D-\sum_j\sigma_jD\sigma_j)/8=-\mathrm{adj}(D)/4$ by the Pauli identity. This gives the formula.

Set $\tau=\mathrm{tr}(D)/2$ and $`p=(1-\mathrm{Re}\,\tau)/2`$, the quarter-turn three-site return from R576. For the same Bell launch on spin and record in the plus branch, the full-site return probability with no inserted phase is

$$
 p_{\rm site}=\mathrm{tr}(H_0^\dagger H_0)/2=p/4.
$$

In particular it vanishes exactly at $D=I$. The $`75\%`$ case on the ring gives $`18.75\%`$ at a fully resolved site. The two experiments have different position registers. This change of resolution is an extra physical resource. It cannot be obtained by simply summing probabilities after discarding two coherent coordinates. With spin-resolved complex amplitudes the inverse is $D=\mathrm{adj}(I+4 H_0)$.

## 2. A moving and resting wave

Specify a nontrivial local stay-plus-travel step $W=aV+\mathrm i b M$ with $a,b>0$, $a^2+b^2=1$ and $M$ site-local, conserving the same full record algebra. Require $W$ unitary. The travel blocks have no self edges, so the diagonal of $W^\dagger W$ forces $M$ unitary. If the travel multiplier were allowed to depend on departure site, a normalized trace of $WW^\dagger$ would make its square equal the mean of the eight neighbouring squares. Connectivity and a maximum make it constant. All edge probabilities in the normalized trace equal $1/8$ because right multiplication by $C_D$ leaves those weights unchanged.

For either step $T$ prepare the uniform mixture of sites and internal basis states and compare $T^2$ coherently with doing nothing. The probability of the plus output is

```math
 r(T)=\tfrac12(1+\mathrm{Re}\,\mathrm{tr}(T^2)/N)
```

where $N$ is the total dimension. Then with $`\|A\|_n^2=\mathrm{tr}(A^\dagger A)/n`$ for an $n$-dimensional operator, define

```math
 \delta=r(W)-a^2r(V)=\frac{b^2}{4}\mu,\qquad
 \mu=\|M-M^\dagger\|_N^2 .
```

Indeed the terms containing one stay and one displacement have no diagonal site blocks, and $`\mu=2-2\mathrm{Re}\,\mathrm{tr}(M^2)/N`$. Measure the baseline $r(V)$ separately. Its value $`1/2-\mathrm{Re}\,\det(D-I)/16`$ follows from section 1 and can differ from $1/2$. Reusing the reference baseline for every candidate could lead to a false conclusion.

**Selection and stability.** Every such unitary satisfies

```math
 \boxed{\quad \mu\ \ge\ 1-\rho+\rho^2-\rho c
 \ \ge\ (1-c)-(1-c)^2/4,\qquad
 \rho=|\tau|,\quad c=|\mathrm{Re}\,\tau|=|1-2p|.\quad}
```

Zero excess forces $D=I$ or $-I$. Both are achievable. The latter doubles the number of zero modes at the origin, so fixing the original multiplicity selects precisely $I$. Unitarity of the added rest channel by itself permits every $D$.

## 3. Proof for arbitrary site dependence

Set $N_v=M_v C_D^\dagger$ locally and write $N_{\rm loc}$ for their direct sum. Factoring out $C_D$ on the right shows that the sole condition besides their unitarity is

$$
 U^\dagger N_{\rm loc}=N_{\rm loc}^\dagger U.
$$

This is the same local equation as in R576, Mass, section 3. Here are the details used below. The reference solution $`A_v^0=s_v\,\mathrm{diag}(Y,X)`$ with $s_v=(-1)^{(v_x+v_y)/2}$ obeys $A^0 U=U^\dagger A^0$ by moving the Pauli factors through the edge projectors and using $s_{v+r}/s_v=-ij$. Write $N_v=A_v^0 C_v$. The edge equation implies

$$
 U_r C_v=A_{v+r}^0 C_{v+r}^\dagger A_{v+r}^0 U_r.
$$

Squaring in the sense of the adjoint product shows that $C_v$ commutes with $U_r^\dagger U_r=\mathrm{diag}(P_i^X,P_k^Z)/4$ for every choice of $i,k$. Thus it has phases on the separate upper $X$ and lower $Z$ lines. Call them $t(v,i)$ and $q(v,k)$. Conjugation by $A^0$ flips the signs on both sets of lines. The edge identities become

$$
 t(v,i)=\overline{q(v+r,-k)},\qquad
 q(v,k)=\overline{t(v+r,-i)}.
$$

The first label has index $(v_x+i,v_z)$, the second $(v_x,v_z+k)$. On a fixed upper index, two steps can change the upper sign freely and the middle coordinate by $0$ or $\pm2$. Thus each index has one free phase $f$, independent of the middle coordinate. Conversely every such choice works, proving that every $D$ permits a unitary rest implementation. With $v=(x,y,z)$ and periodic indices,

$$
 N_v=\mathrm{diag}(A_v,B_v),\quad
 A_v=s_vY\sum_i f(x+i,z)P_i^X,\qquad
 B_v=s_vX\sum_k \overline{f(x,z+k)}P_k^Z .
$$

Both matrices are unitary and traceless. Crucially, their normalized trace inner product **averages to zero**. Only their $Y$ coefficients overlap. Up to constant factors and conjugation the sum is

$$
 \sum_{x,z\ {\rm same\ parity}}
 (f(x+1,z)+f(x-1,z))(f(x,z+1)-f(x,z-1))=0.
$$

Each term cancels its reversed pair under $(x,z,i,k)\mapsto(x+i,z+k,-i,-k)$. The uniform number of middle coordinates for each pair is immaterial.

Set $H=(A_v+B_v)/2$ and $K=(A_v-B_v)/2$ at each site. Both are traceless. Their mean squared norms are each $1/2$ in the normalized two-dimensional norm. In the plus/minus basis $`M_v=\left(\begin{smallmatrix}H&KD\\K&HD\end{smallmatrix}\right)`$. The contribution of this site to the uniformly averaged discrepancy is

```math
 \|M_v-M_v^\dagger\|_4^2
 =\|KD-K^\dagger\|_2^2+
 \tfrac12\big(\|H-H^\dagger\|_2^2+\|HD-D^\dagger H^\dagger\|_2^2\big).
```

For the first term $K^2$ is scalar, hence the cross trace is $`\tau\,\mathrm{tr}(K^2)/2`$ before taking the real part. Its modulus is at most $`\rho\|K\|_2^2`$. This gives the lower bound $`2(1-\rho)\|K\|_2^2`$.

For the second term write $D=e^{\mathrm i\phi}(\rho I+\mathrm i w\cdot\sigma)$ with $w$ real and $|w|^2=1-\rho^2$. Expand $H=h\cdot\sigma$ for a complex vector $h$. In an orthonormal frame with $w$ in the last direction, the sum of the two cross traces before taking the real part is

$$
 \frac{\mathrm{tr}(H^2+HDHD)}{2}
 =(1+e^{2\mathrm i\phi})(h_1^2+h_2^2)
 +\big(1+(2\rho^2-1)e^{2\mathrm i\phi}\big)h_3^2 .
$$

The second coefficient has modulus at most $2(\rho^2|\cos\phi|+1-\rho^2)$ by writing it as a convex combination of $1+e^{2\mathrm i\phi}$ and $1-e^{2\mathrm i\phi}$. The same bound holds for the first coefficient. Since $\rho|\cos\phi|=c$, the second contribution is at least $`2(\rho^2-\rho c)\|H\|_2^2`$. Averaging the two contributions proves the first inequality. For the second, $(1-\rho)(\rho-c)\le(1-c)^2/4$.

## 4. Exact optimum along an entire family

For $D=e^{\mathrm i\theta X}$ one has $\rho=c=|\cos\theta|$. The first bound becomes $1-|\cos\theta|$. It is sharp with the following phases for every period divisible by four.

* If $\cos\theta\ge0$ take $f(h,l)=\mathrm i^{h+l}$. Since $h,l$ have opposite parity, the two site matrices are real signed copies of $Z,Y$ respectively. Thus $H,K$ are Hermitian, $H$ anticommutes with $X$, and $HD$ is Hermitian. The first contribution is $`2(1-\cos\theta)\|K\|_2^2`$.
* If $\cos\theta\le0$ take $f(h,l)=(-\mathrm i)^l$. Then $A_v=s_v(-\mathrm i)^zY$ and $B_v=A_v^\dagger$. Again $H$ and $HD$ are Hermitian, but $K$ is anti-Hermitian. The first contribution is $`2(1+\cos\theta)\|K\|_2^2`$.

Consequently the exact optimum is

$$
 \min_M\delta=\frac{b^2}{4}(1-|\cos\theta|)
 =\frac{b^2}{2}\min(p,1-p).
$$

For the [three isospectral candidates with an opposite cone](Partner.md), $D=I$ admits zero excess. Each of the other two has $\cos\theta=-1/2$. At $a=0.8$, $b=0.6$ they must have excess **at least 0.045**, whatever the local phases. This is a prediction for calibrated measurements of the two baselines. A true reference walk can also have positive excess for a poorly chosen rest channel.

## 5. Finite errors and scope

With $u$ a calibrated upper bound on $4\delta/b^2$ and $u<3/4$, the inequality implies $\min(p,1-p)\le1-\sqrt{1-u}$. If the hidden phases of $-D$ at zero momentum have a separately established angular gap $\gamma>0$ from one, then $1-p\ge\sin^2(\gamma/2)$. An upper bound below that threshold leaves $p\le1-\sqrt{1-u}$. Without a known gap the near-$`-I`$ alternative remains.

For example, if the two measured probabilities have simultaneous errors at most $e$ and $a,b$ are known exactly, use $\delta\le\widehat\delta+(1+a^2)e$. At the numerical values above and $e=0.01$, the resulting absolute error in the excess is at most $0.0164$. This is an error budget, not a report of experimental precision.

The experiment assumes access to a fully resolved lattice, or to a uniform mixture and coherent comparisons on that lattice. A reference arm, an externally controlled rest term and calibration of the travelling coefficients remain physical inputs. The tests do not set the magnitude of a mass, establish that an internal observer can realize the controls, or identify any of these unitaries with a particle in nature.

Run **python -B partner.py** with NumPy and assertions enabled. The [transcript](partner.txt) covers the two site detectors, saturation, the exact optimum on sampled rotations, local edge equations and full finite-matrix tests. The classification and inequalities are written proofs.

# Six identical terms copy the bit. A zero three-rate bound takes 351.

[Selection theorem](../Selection/README.md) · [R83 calibration](../../R83/Calibration/README.md) · [Integer replay](check.py) · [Results](results.txt)

Suppose every edge in the radial model is built by adding identical terms $2T_{ij}=I+P_{ij}$. All terms act in the **same** angular operator $M$. Count the copies of that elementary term. Six suffice for exact copying. Requiring the additional phase agreement tested by $D=0$ raises the minimum to **351**. A gap of three between the active indices beats every gap-one design. The [two-group measurement](../Read/README.md) avoids this extra requirement and measures the error sum directly.

| Objective | Count $s$ | Multiplicities $(n_{12},n_{13},n_{14},n_{23},n_{24},n_{34})$ | Active gap | Spectator gap |
|---|---:|---|---:|---:|
| Perfect sector copying | 6 | $(1,2,0,2,0,1)$ | 1 | 1 |
| $D=0$ | 351 | $(116,71,23,71,23,47)$ | 3 | 6 |
| $D=0$ subject to active gap one | 946 | $(541,95,67,95,67,81)$ | 1 | 6 |

Each row is the unique minimum for its objective up to exchanging blank sites 3 and 4. The [Selection](../Selection/README.md) weights are $w_{ij}=2n_{ij}$, so total weights are 12, 702 and 1,892 respectively. The count is dimensionless. These are fixed sums of operators, with no timed pulse sequence and no independent scalar offset.

## All integer copies

Retain the radial scattering map $U=\exp[-i\pi(I+\sqrt{M+I/4})]$, the floor $M\ge3I/4$, the initial singlet on 34 and the original output pairs. Use the coordinates $d,e,f,x,y,z$ in Selection. Perfect transfer $B\to Z$ conserves the first two moments of $M$, giving $f=d$ and $x^2=2y^2$. Since the coordinates are rational, $x=y=0$. Now $d=f$ is an integer, and so is $z$. Exchange 3 and 4 if necessary to make $z>0$. Zero coupling $z=0$ cannot transfer.

Every remaining candidate has the form

$$
(n_{12},n_{13},n_{14},n_{23},n_{24},n_{34})
=(e,d+z,d-z,d+z,d-z,d),\qquad d\ge z>0,\quad e\ge0.
$$

The singlet input returns automatically. Put $a=3d+e$ and $s=5d+e=a+2d$. The active $B,Z$ block has diagonal $2a$ and off-diagonal $2\sqrt2 z$. Its indices $`p<q`$ obey

$$
p^2=2a+\tfrac14-2\sqrt2 z,\qquad q^2=2a+\tfrac14+2\sqrt2 z .
$$

Perfect transfer requires and suffices for $h=q-p$ to be a positive odd integer. Then $h(q+p)=4\sqrt2 z$ and $32z^2=h^2(8a+1-h^2)$. Since $h$ is odd, $h$ divides $z$. With $k=z/h$ the complete list is

$$
a=4k^2+(h^2-1)/8,\qquad
kh\le d\le\lfloor a/3\rfloor,\qquad
p,q=2\sqrt2 k\mp h/2,\qquad
k\ge1,\quad 1\le h<2k,\quad h\ \text{odd}.
$$

To verify the upper bound on $h$, positivity of $p$ gives $h<6k$, while $a\ge3kh$ implies $h(24k-h)\le32k^2-1$. If $h\ge2k$ the left side exceeds $36k^2$, a contradiction. Conversely the listed conditions give $p>1$ and all remaining eigenvalues $6d,8d,4d+2e,2s$ satisfy the floor. Therefore $s\ge4k^2+2kh\ge6$ with equality attained only in the first row.

## The extra phase is an integer constraint

For these copies the only surviving contribution to $D$ is the phase mismatch between spin two and the two-triplet total singlet $R_0$. Define

```math
Q=\sqrt{2s+1/4},\qquad P=\sqrt{2(s-3d)+1/4},\qquad
D=\frac43\sin^2\!\left(\frac\pi2(Q-P)\right).
```

The six-term copy has $Q-P=1$, hence $D=4/3$ despite perfect output labels. For $D=0$, $Q-P$ is positive and even. Since $Q^2-P^2=6d$, the sum is rational too. Each of $2Q,2P$ is rational with odd integer square and thus an odd integer.

Writing $Q=u+1/2,\ P=v+1/2$ and $T(j)=j(j+1)/2$, the necessary and sufficient spectator conditions are

```math
s=T(u),\quad s-3d=T(v),\quad
1\le v<u,\quad u-v\ \text{even},\quad
3\mid T(u)-T(v),\quad 5T(v)\ge2T(u).
```

The last inequality says $e\ge0$. These equations determine $d,e$ before checking the active gap.

## Finite exclusion of all smaller designs

At $s\le351$ the active list needs only $1\le k\le9$, odd $h<2k$, and $kh\le d\le\min(\lfloor a/3\rfloor,\lfloor(351-a)/2\rfloor)$. The spectator list needs only $u\le26$. Their possible values of $a=s-2d$ are small enough to compare directly.

```text
Active
4 16 36 37 64 65 67 100 101 103 106 144 145 147 150
196 197 199 202 206 256 257 259 324

Spectator
9 26 50 52 82 84 87 95 109 124 127 131 140 157 172
175 179 184 194 214 231 235 240 246 257 317
```

Only **257** occurs in both. The active parameters are $k=8,h=3$. The spectator parameters $u=26,v=20$ force $d=47,e=116$ and $z=24$ is admissible. Thus $Q=53/2$, $P=41/2$ and $p,q=16\sqrt2\mp3/2$. Restricting to $h=1$ and raising the cap to 946 uses the same loops with $k\le15,u\le43$ and produces only the third row.

## Exact equality versus a small measured bound

Among perfect copies, 24 terms already give $D\approx0.001562$ with $(d,e,z)=(4,4,2)$. At 319 terms, $(31,164,24)$ gives $D\approx0.00002156$. These are the first counts below $1/500$ and $1/40000$ respectively. If $\delta$ is the distance from $Q-P$ to the nearest even integer, then $4\delta^2/3\le D\le10\delta^2/3$ by the sine chord and tangent bounds. Exact integer square-root intervals separate these thresholds. This comparison assumes a perfect copy throughout. It does not optimize arbitrary near-copies or establish a measured experimental precision.

Run `python check.py` with ordinary Python 3, assertions enabled. In addition to the two lists, the script independently tests 290,745 admissible triples $(d,e,z)$ through 351 by squared-gap identities. It finds 449 perfect copies and one with $D=0$, identifying the two signs of $z$. Only decimal display values use floating-point arithmetic.

# A finite pulse with an integer certificate

**R336 · Exact arithmetic for one calibrated example**

[Guide](README.md) · [Standard-library replay](finite.py) · [Saved intervals](finite.txt)

On a periodic $3\times3$ triangular grid, four coherent averages of length 18 suffice to bound the long-wave face-to-vertex speed ratio within **one percent relative interval width**. The longest branch uses 136 walk steps. The calculation uses finite-duration probabilities, incidence measurements and known stationary sector dimensions. It requires neither a lower bound on the nonzero frequencies nor equal stationary weights across sites.

| Terms per average | Averages | Longest branch | Absolute probability tolerance | Certified speed interval |
|---:|---:|---:|---:|---:|
| 18 | 4 | 136 | 0 | [0.407250020139, 0.408780908923] |
| 16 | 6 | 180 | 0 | [0.407962718590, 0.408400779485] |
| 32 | 6 | 372 | 0 | [0.408247056562, 0.408248949478] |
| 18 | 4 | 136 | $10^{-6}$ | [0.406731946990, 0.409113611539] |
| 32 | 6 | 372 | $10^{-6}$ | [0.407729464745, 0.408582469287] |

The simulation counts a maximum coherent evolution time per pulse. An experiment would also need state preparation, clock controls, all required ports and enough independent repetitions to obtain simultaneous probability enclosures. The tolerance rows are sensitivity tests around exact model values. They carry no claim of experimental precision.

## 1. Choose the device

Use the grid modulo three with edges along $(1,0),(0,1),(1,1)$ and two consistently oriented triangles per square. Write $B,D$ for its signed edge-by-vertex and edge-by-face incidence matrices. The real symmetric matrix on vertices, faces and edges is

```math
H=\begin{pmatrix}
0&0&B^\top\\
0&0&D^\top\\
B&D&0
\end{pmatrix},
\qquad T=H/8.
```

The absolute row sums of $H$ are $6,3,4$ in the three sectors. The division by eight is a common clock calibration chosen for exact integer arithmetic. It differs from the floating-point demonstration's normalization. The script checks both graph connectivities and $B^\top D=0$. Thus the nullities on the vertex and face sectors are one each. The dimension of the remaining edge kernel is $27-(9-1)-(18-1)=2$. This gives the three sector traces of the zero-mode projector.

## 2. Turn the finite walk into integers

For completeness, take an isometry $A$ and a Hermitian involution $S$ with $`A^*SA=T`$. One construction allocates an outgoing slot for each directed incidence. At input $i$ put amplitude $\sqrt{|T_{ij}|}$ on slot $ij$ and the remaining squared norm on a private slot. The involution swaps $ij$ with $ji$ using the sign of $T_{ij}$, and exchanges each private slot with an unused partner. Define $`U=S(2AA^*-1)`$.

Then $UA=SA$ and $U^2 A=2UAT-A$. Multiplication by further powers and compression give

```math
A^* U^k A=\mathcal T_k(T),\qquad
Q_k=8^k\mathcal T_k(T),\qquad
Q_0=1,\quad Q_1=H,\quad Q_{k+1}=2H Q_k-64 Q_{k-1},
```

where $\mathcal T_k$ is the Chebyshev polynomial of the first kind and the matrix 1 is the identity. The replay runs this integer recurrence separately from each of the 54 basis inputs.

For input $i$ let $r_i$ be the squared norm after applying

$$
\left(\frac1N\sum_{j=0}^{N-1}(-U^2)^j\right)^s
$$

to $A|i\rangle$. This can be measured by preparing uniform clock superpositions, applying the signed controlled powers, then testing all clocks for return to their initial superpositions. Count the joint success probability over all launches. The longest branch takes $2s(N-1)$ walk steps.

If $w_a$ is the coefficient of $x^a$ in $(1+x+\cdots+x^{N-1})^s$, expanding the squared norm gives

```math
r_i=\frac{1}{N^{2s}}\sum_{a,b}w_aw_b(-1)^{a-b}
\frac{(Q_{2|a-b|})_{ii}}{8^{2|a-b|}} .
```

Negative powers have the same diagonal after compression by adjunction. The script groups terms by $|a-b|$ and uses a common integer denominator.

## 3. Bound the unseen stationary weights

Write $h_i$ for the diagonal of the zero-mode projector of $T$, which is the spectral weight at zero in input $i$. In the spectral expansion of $r_i$ each eigenvalue $\lambda$ is weighted by

$$
\left|\frac1N\sum_{j=0}^{N-1}(-e^{2\mathrm i\arccos\lambda})^j\right|^{2s}.
$$

This follows directly from $\mathcal T_k(\lambda)=\cos(k\arccos\lambda)$. The factor lies in $[0,1]$ and equals one at zero. Thus $h_i\le r_i$. For any valid upper bounds $y_i\ge r_i$, capped at one, the sector trace $d$ gives

$$
\max\left(0,y_i-\left(\sum_{j\text{ in sector}}y_j-d\right)\right)
\le h_i\le y_i.
$$

The subtraction charges a single input for all possible excess in its sector. This uses no symmetry of the individual weights. If the resulting lower bounds vanish, this implementation reports an undecided test.

## 4. Propagate the intervals

Use the R336 area identity. For each edge $e$, denote its zero weight by $p_e$. The quantities $a_e=h_i|T_{ei}|^2$ and $b_e=h_f|T_{ef}|^2$ are independent of the chosen endpoint $i$ and incident face $f$, respectively. Intersect the intervals from both ends and both faces. The one-step transition probability on each incidence in this example is $1/64$. The tolerance test widens each of these probabilities as well as the pulse probabilities. Bounds on the squared edge lengths follow from

$$
x_e=p_e\sqrt{b_e/a_e}.
$$

For a face with squared lengths $x,y,z$, sixteen times its area squared equals $2(xy+yz+zx)-(x^2+y^2+z^2)$. Use lower bounds in the positive terms and upper bounds in the subtracted terms for the lower enclosure, then reverse the choices for the upper enclosure. Clamp a negative lower endpoint to zero. Sum face areas. Each radical is enclosed using integer square roots on a grid of spacing $10^{-20}$. The printed endpoints are rounded out again.

As an independent check, the unit triangular lattice has winding matrix with rows $(2,1),(1,2)$, determinant three, and twice as many faces as vertices. The resulting face-to-vertex speed ratio is $1/\sqrt6$. **Only after** constructing the bounds $[a,b]$ does the script check $6a^2\le1\le6b^2$. The width test is $`100(b-a)<a`$.

## 5. Scope of the short deadline

Run `python -B finite.py` with assertions enabled. The check exhausts all 300 integer pairs $N\ge2$, $s\ge1$ with $2s(N-1)\le136$. Only $(18,4)$ passes this particular one-percent interval test at zero tolerance. This is an after-the-fact search within one family of equal-length averages and one enclosure rule. It gives no universal lower bound on observation time. The wider scientific inference remains conditional on the incidence model, clock and area identity.

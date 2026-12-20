# Reconstructing geometry on an open box

**Result.** In the released linearized model on $\mathbb Z^4$, every real symmetric table $T$ with signed forward divergence zero agrees with the geometric Einstein table $G(h)$ on any prescribed finite box, for some finitely supported symmetric step field $h$. The time row and column of $h$ can be zero everywhere. Without a bound or support requirement, a single $h$ exists on all of $\mathbb Z^4$.

This is a mathematical proof with an independent arithmetic check. The target $T$ here is a prescribed geometric table. Its origin is unrestricted.

## Reduction

Write $\Delta_a f(x)=f(x+e_a)-f(x)$, with $\sigma=(-1,1,1,1)$ and $g=\mathrm{diag}(\sigma)$. Time has index 0. Spatial indices $i,j,k$ run from 1 to 3. Signed conservation means
$$
\Delta_0 T_{0b}=\sum_i\Delta_i T_{ib},\qquad b=0,1,2,3 .
$$

Use the gap-free turns, faces and contractions of InsideKernel/Balls.lean given in [the local calculation](Reach.md). For symmetric steps they read
$$
u_{acb}=\Delta_b h_{ac}-\Delta_c h_{ab},\quad
K_{abcd}=\Delta_a u_{bcd}-\Delta_b u_{acd},\quad
R_{bd}=\sum_{a=0}^3\sigma_a K_{abad},\quad
G_{bd}=R_{bd}-\tfrac12 g_{bd}\sum_{a=0}^3\sigma_a R_{aa}.
$$
Choose $h_{0b}=h_{b0}=0$, $h_{ij}=A_{ij}=A_{ji}$. Put $`\tau=\mathrm{tr}\, A`$, $B=A-\tau I$, so $`A=B-\tfrac12(\mathrm{tr}\,B)I`$. Define
$$
v_j=\sum_i\Delta_i A_{ij},\quad
w_j=\sum_i\Delta_i B_{ij}=v_j-\Delta_j\tau,\quad
L=\sum_i\Delta_i^2 .
$$
All second differences are forward twice. Substituting gives $R_{00}=-\Delta_0^2\tau$ and $\sum_a\sigma_a R_{aa}=2(\Delta_0^2\tau+\sum_k\Delta_k v_k-L\tau)$. Thus

```math
\begin{aligned}
G_{00}&=\sum_i\Delta_i w_i,&
G_{0j}=G_{j0}&=\Delta_0 w_j,\\
G_{ij}&=\Delta_0^2 B_{ij}+P_{ij}(A),\\
P_{ij}(A)&=\Delta_i v_j+\Delta_j v_i-L A_{ij}-\Delta_i\Delta_j\tau
-\delta_{ij}\left(\sum_k\Delta_k v_k-L\tau\right).
\end{aligned}
```

Commuting differences gives $\sum_i\Delta_i P_{ij}=0$. These formulas show that $G$ always satisfies signed conservation.

## Construction

Translate the first time slice of the box to $t=0$. Work initially on the full spatial lattice for $t\geq0$. Let $I_i f$ be the spatial sum along coordinate $i$ from 0 through $x_i-1$ with other coordinates held fixed. For $x_i<0$ take the negative of the sum from $x_i$ through $-1$. Then $\Delta_i I_i f=f$.

Set every entry of $B(0)$ to zero except $B_{11}(0)=I_1^2 T_{00}(0)$. Choose the first time difference diagonal, with
$$
(\Delta_0 B_{ii})(0)=I_i T_{0i}(0)
$$
for each $i$ separately. Taking spatial differences shows $G_{00}(0)=T_{00}(0)$ and $G_{0i}(0)=T_{0i}(0)$. The first two slices of $B$ are now fixed. Advance them by
$$
B_{ij}(t+2)=2B_{ij}(t+1)-B_{ij}(t)+T_{ij}(t)-P_{ij}(A(t)).
$$
This realizes the six spatial entries exactly. For $E=G-T$, conservation gives $\Delta_0 E_{0j}=\sum_i\Delta_i E_{ij}=0$ for spatial $j$. The initial values vanish, so $E_{0j}=E_{j0}=0$. Then $\Delta_0 E_{00}=\sum_i\Delta_i E_{i0}=0$ gives $E_{00}=0$ as well.

For a finite box $F$, retain $h$ on $F$ and all sites reached from $F$ by one or two forward increments, allowing repeated directions. Set it to zero elsewhere. Each face at a point of $F$ uses only these sites. This proves the finite statement. Only finitely many target entries are used, potentially outside $F$. Values of $G$ beyond $F$ may change when $h$ is cut off.

## All integer times

Treat each scalar equation $G_{ab}(x)=T_{ab}(x)$ as a finitely supported row of coefficients in the independent spatial step entries. Every finite subsystem is solvable by the box construction. Hence every finite linear dependence among the rows also holds among the corresponding target values. Assigning each row its target value defines a linear functional on the row span. Extend it to all finitely supported coefficient vectors by enumerating the unit vectors and assigning zero to each one that lies outside the span built so far. Its values on the unit vectors give one simultaneous solution. This algebraic argument provides no growth control.

## Check and limits

Run `python -B box.py` with Python 3. The [checker](box.py) reconstructs $h$ and independently evaluates the original gap, turn, face and signed contractions. The [recorded run](box.txt) matches all 16 ordered entries at 120 sites for each of three conserved inputs, including the constant table $\mathrm{diag}(6,2,2,2)$. Arithmetic is rational throughout.

The hypothesis gives $T$ on the whole lattice. Arbitrary isolated boundary data have no guarantee of a conserved extension from this proof. Periodic steps would force the mean of $G$ to vanish by telescoping. Open edges remove that obstruction. The construction establishes which geometric tables are available within these linear equations. It supplies neither a matter law selecting a table nor a reason that an actual observer can prepare these steps. Large steps, nonlocal spatial sums and growth in time remain possible.

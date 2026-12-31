# How many measurements attain the minimum?

**Bounded Observer R531 · Mathematical draft for review**  
[Matrix checks](character.py) · Companion to [When the size of the verifier forces independence](Small.md)

At the smallest possible quantum dimension, exact calibration fixes the purity of every record. Does it also fix the apparatus? Only for one or two bits. Over the reals every minimal apparatus comes from a tree. The star in the original construction and a long path give the same calibration data and very different sensitivities to errors. Complex amplitudes allow still other behaviours.

## 1. Scope and statement

For each binary word $x$ of length $n\ge1$ a state on $D=n+1$ dimensions is prepared. The same measurement is used for every word. Assume the zero-mask effect is $\tau I$ with the plus sign, $0\le\tau<1$, and the zero-mask minus effect vanishes. Remove this independent coin by dividing the other effects by $1-\tau$. The remaining effects $E_{i,b}$ sum to identity and give probability $1/n$ at $(i,x_i)$ and zero at $(i,1-x_i)$, where $b=0,1$ encodes sign $(-1)^b$. In the small menu $\tau=1/(n+1)$.

Define the error operator and its smallest positive eigenvalue by

$$
M_x=\sum_i E_{i,1-x_i},\qquad g_x=\lambda_{\min}^+(M_x).
$$

All results below are for exactly calibrated apparatus. We prove the following.

* There is a finite necessary and sufficient test on an $n$ by $n$ phase matrix for a minimal complex apparatus. It gives every solution up to a unitary change of basis. For $n\ge3$ there is a continuum of inequivalent solutions.
* If all the effects can be made real in one basis, the solutions are exactly measurements on trees with $n$ labelled edges. The sharp bound for every such apparatus and word is $g_x\ge\sin^2(\pi/(2n))$. A path attains equality.
* The real bound fails over the complex numbers already at $n=3$. The general bound $g_x\ge 1/(1+(n-1)^2)$ still holds.

These eigenvalues have a direct use. Once the apparatus is fixed, a new preparation $\rho$ on that space giving total wrong-sign probability $\epsilon$ including the independent coin has

$$
1-\langle\psi_x|\rho|\psi_x\rangle
\ \le\ \frac{\epsilon}{(1-\tau)g_x},
$$

where $\psi_x$ is the ideal state. Indeed $M_x\ge g_x(I-|\psi_x\rangle\langle\psi_x|)$ by the one-dimensional kernel proved below. This use requires the same measurement. For a measurement known only through approximate calibration see [the separate stability argument](Small.md).

## 2. Every minimal solution in coordinates

Fix $x$. Every wrong effect annihilates the support of the state at $x$ by positivity. For each $i$, choose a vector in the support at $x+e_i$ on which the $`i`$th wrong effect acts nontrivially. All other wrong effects annihilate that vector. Applying the effects one by one proves that the $n$ chosen vectors are independent modulo the common kernel. At dimension $n+1$ the kernel is therefore a line and the state is pure, say $|\psi_x\rangle\langle\psi_x|$. Each effect also has rank one. Indeed choose $x$ where that effect is wrong. It annihilates $\psi_x$ and the $n-1$ independent neighbour vectors for changes at other indices, and is nonzero.

Write $E_{i,b}=|f_{i,b}\rangle\langle f_{i,b}|$. The map $`W\psi=(\langle f_{i,b}|\psi\rangle)_{i,b}`$ is an isometry by completeness of the measurement. On its image $H\subset\mathbb C^{2n}$ the measurement is the compression of the coordinate projections. Order all the $b=0$ entries first, followed by $b=1$. The vectors $`y_x=\sqrt n\,W\psi_x`$ have one unit-modulus entry in each pair, at $b=x_i$, with the other entry zero.

Choose phases of the coordinate rows and states so that, with $\mathbf1$ the column of ones,

$$
y_0=(\mathbf1,0),\qquad y_{e_i}=(P_{\cdot i},e_i).
$$

Here $P_{ii}=0$ and $|P_{ji}|=1$ for $j\ne i$. These $n+1$ vectors are independent and span

```math
H_P=\{(c\mathbf1+Pd,d): c\in\mathbb C,\ d\in\mathbb C^n\}.
```

**Exact test.** For every nonempty subset $X$ of indices, put $d_j=0$ outside $X$. The system in $c,d_X$

$$
c\mathbf1_X+P_{XX}d_X=0
$$

must have a one-dimensional nullspace. For a nonzero solution, all entries $d_i$ for $i\in X$ and $`c+(Pd)_j`$ for $j\notin X$ must have the same strictly positive modulus.

The nullspace is the common kernel for the word with support $X$. Calibration and the preceding rank argument prove necessity. Conversely rescale each solution to unit modulus on its occupied entries, divide the resulting vector by $\sqrt n$, and measure by compressed coordinates on $H_P$. This proves sufficiency. The empty subset uses $y_0$.

For fixed outcome labels two admissible matrices describe unitarily equivalent apparatus exactly when they differ by independent column phases. A unitary equivalence carries each rank-one effect vector to its counterpart up to phase, hence changes the output image by diagonal row phases. The line of $y_0$ forces the first $n$ phases to agree. Normalising each last-block coordinate of $y_{e_i}$ back to one leaves only a column phase. Conversely such phases are implemented by rephasing the last $n$ output coordinates. For $n=1,2$ the columns have at most one occupied entry, so the solution is unique up to unitary equivalence.

**Exact gap formula.** Set $`J=I-\mathbf1\mathbf1^*/n`$. In $H_P$ the orthogonal complement of $y_0$ consists precisely of $(JPd,d)$. The error probability there is the squared norm of the second block divided by the total squared norm. Consequently

```math
g_0=\frac1{1+\|JP\|_{\rm op}^2}\ \ge\ \frac1{1+(n-1)^2}.
```

The bound follows by Cauchy–Schwarz in each row of $P$, since each column also has $n-1$ occupied entries. Any word can be made the origin by swapping the two labels at its occupied indices and redoing the phase normalisation. Thus the bound holds at every word.

## 3. Why the star is not forced

Use coordinate vectors $|i,b\rangle$ in the output space. For arbitrary phases $|p_j|=1$ put

$$
y_x=|1,x_1\rangle+\sum_{j>1} p_j^{x_1}|j,x_j\rangle .
$$

Their span contains the $n-1$ difference directions $|j,0\rangle-|j,1\rangle$ for $j>1$. Its remaining two dimensions are spanned by the independent vectors

$$
a_b=|1,b\rangle+\tfrac12\sum_{j>1}p_j^b(|j,0\rangle+|j,1\rangle),\quad b=0,1.
$$

These are the averages at fixed $x_1=b$ and are orthogonal to all the difference directions. Thus the span has dimension $n+1$ and coordinate compression works. The squared length of the projection of $|1,b\rangle$ onto this span is the corresponding diagonal entry of the inverse Gram matrix of $a_0,a_1$. The Gram diagonal is $(n+1)/2$ and the off-diagonal has modulus $|\sum_{j>1}p_j|/2$. Hence

```math
\mathrm{tr}\, E_{1,b}=\frac{2(n+1)}{(n+1)^2-|\sum_{j>1}p_j|^2}.
```

Every star effect in [the original construction](Small.md) has trace $(n+1)/(2n)$. The displayed value is strictly smaller whenever the phases are not all equal. Even real signs suffice at $n=3$. Varying one phase for $n\ge3$ gives a continuum of traces, hence a continuum of equivalence classes even allowing finite relabellings.

## 4. All real solutions are trees

If the effects are real, rank one lets us choose real effect vectors. Each state line is a common kernel of real matrices and admits a real unit representative. Thus $P$ can be chosen with entries $\pm1$ off the diagonal.

For two indices $i,k$, the subset test with $`X=\{i,k\}`$ allows $c=-1$ and gives $d_i=P_{ki}, d_k=P_{ik}$. Each third index $j$ must satisfy

$$
|-1+P_{ji}P_{ki}+P_{jk}P_{ik}|=1.
$$

Both products cannot be negative. Say that a column splits two other indices if its entries on their rows differ. Applying the condition with each of three indices as the third index shows that in any triple at most one column splits the other two.

Construct an edge $i$ of the binary cube for each index $i$. The endpoints have $`i`$th coordinate free and their other coordinates obey $(-1)^{v_\ell}=P_{i\ell}$ for $\ell\ne i$. Take only the endpoints of these edges as vertices. This graph has no cycle, since a cycle must toggle each coordinate an even number of times and each direction occurs just once.

To prove connectivity define

```math
B(i,k)=\{\ell\notin\{i,k\}:P_{i\ell}\ne P_{k\ell}\}.
```

If $B(i,k)$ is empty the two edges meet. Otherwise choose $j\in B(i,k)$. The triple rule gives $k\notin B(i,j)$ and $i\notin B(j,k)$. For $\ell$ outside this triple, suppose $P_{i\ell}=P_{k\ell}\ne P_{j\ell}$. Column $\ell$ then splits both pairs $i,j$ and $j,k$. The triple rule on these pairs with $\ell$ forces $P_{ij}=P_{\ell j}=P_{kj}$, a contradiction. Thus both $B(i,j)$ and $B(j,k)$ are contained in $`B(i,k)\setminus\{j\}`$. Induction on the set size connects $i$ to $j$ and $j$ to $k$. The graph is a tree on $n+1$ vertices.

For each edge $i$ let $v_i$ denote its endpoint with $`i`$th coordinate zero, and put $\chi_v(x)=(-1)^{v\cdot x}$. Consider the output vectors

```math
\widetilde y_x(i,b)=\mathbf1_{\{b=x_i\}}\chi_{v_i}(x).
```

They agree with $y_x$ at the origin and all its one-bit neighbours by construction. Applying the two-coordinate Hadamard transform to each pair produces $\chi_{v_i}(x)/\sqrt2$ and $\chi_{v_i+e_i}(x)/\sqrt2$. All entries corresponding to the same vertex agree, so their span has dimension at most $n+1$. The origin and neighbours already span that dimension. Thus the original output image is exactly the span of these vectors. Kernel uniqueness fixes each state line.

Use as a basis the uniform unit vector on the incident entries for each vertex $v$, whose degree is $d_v$. The states and effect vectors in this basis are

```math
|\psi_x\rangle=\frac1{\sqrt{2n}}\sum_v\sqrt{d_v}\,\chi_v(x)|v\rangle,\qquad
|f_{i,\pm}\rangle=\frac{|v\rangle}{\sqrt{2d_v}}\ \pm\ \frac{|w\rangle}{\sqrt{2d_w}},
```

where $v,w$ are the endpoints of edge $i$. Conversely any tree with $n$ labelled edges admits this construction. Assign one vertex the zero string and toggle bit $i$ along edge $i$ to label the rest. The two effect projectors on each edge sum to the endpoint projections divided by their respective degrees. Summing over the tree gives identity. The two amplitudes are $(\chi_v(x)\pm\chi_w(x))/(2\sqrt n)$, giving the required law. A star with its centre at zero recovers the original construction.

### The sharp gap over real apparatus

Diagonal multiplication by the vertex characters carries $M_0$ to $M_x$. At zero use vectors with components $`\sqrt{d_v}\,h_v`$ orthogonal to $\psi_0$. Then

```math
g_x=g_0=
\min_{\sum_v d_v h_v=0,\ h\ne0}
\frac{\sum_{\{v,w\}\ {\rm edge}} |h_v-h_w|^2}
{2\sum_v d_v|h_v|^2}.
```

Walk around the tree in a closed tour traversing every edge once in each direction, for example by returning along each branch after visiting its descendants. Lift $h$ to the sequence $a_0,\ldots,a_{2n-1}$ of values at the successive departure vertices. Each vertex occurs $d_v$ times, so the sequence has zero mean. The cyclic energy $\sum_t |a_{t+1}-a_t|^2$ is twice the tree numerator and its squared norm equals $\sum_v d_v|h_v|^2$. The displayed quotient is therefore one quarter of the cyclic energy divided by squared norm. The Fourier modes $e^{2\pi i kt/(2n)}$ diagonalise that energy with eigenvalues $4\sin^2(\pi k/(2n))$. The zero mode is absent. This proves

```math
g_x\ge \sin^2\!\left(\frac{\pi}{2n}\right).
```

For the path $0,\ldots,n$ take $h_j=\cos(\pi j/n)$. The out-and-back tour gives precisely a first harmonic, proving sharpness. A branching vertex would repeat one value at least three times, impossible for a nonconstant real first harmonic. A real minimiser exists by symmetry of the real quadratic forms. Thus only paths attain this bound. For a star and $n\ge2$, $P$ may be chosen with all off-diagonal entries one, giving $JP=-J$ and gap $1/2$. For $n=16$ the path gap is about $0.00961$, over fifty times smaller than the star gap at identical ideal calibration.

## 5. A complex solution outside the real class

Take $n=3$ and

```math
P=\begin{pmatrix}
0&1&1\\
1&0&i\\
i&-i&0
\end{pmatrix},\qquad i^2=-1.
```

For pairs of indices $a,b$ take $c=-1$, $d_a=1/P_{ba}$ and $d_b=1/P_{ab}$. The remaining first-block entry is $-1$ in each case. For the full subset take $d=(1,i,1)^T$ and $c=-1-i$. The nullspaces have dimension one since the pair submatrices and $P$ are invertible. Singletons pass directly. Thus this is a calibrated minimum.

The matrix $`PP^*`$ has diagonal two, entries $-i$ around the directed cycle $1,2,3,1$ and conjugates in reverse. Its constant eigenvector has eigenvalue two and its other eigenvalues are $2\pm\sqrt3$ by the two nonconstant Fourier modes. Consequently

$$
g_0=\frac{1}{3+\sqrt3}<\frac14=\sin^2(\pi/6).
$$

No common real basis can realise these effects. The real tree bound therefore cannot be used without a realness assumption. The sharp gap for general complex solutions is left open.

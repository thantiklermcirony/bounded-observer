# When separate clocks can belong to one world

**Daniel John Murray · Bounded Observer R582 · Research draft**  
[Lean theorem](Common.lean) · [Compiler log](Common-log.txt) · [Exact reconstruction](common.py) · [Output](common.txt) · [Local duration](Duration.md) · [Record-weight test](Weights.md)

Two observers have their own calibrated sequences of questions. No ratio between their clocks, common time origin, geometry, spatial dimension, interaction law or list of particles is given. Can one fixed motion account for both sequences, including their relative changes of basis? Isolated clock tests cannot answer this. In a finite block a **linear system in the unknown clock rates** is necessary and sufficient.

There are two different questions here. The first is whether one motion exists for the observations. The second is whether the preparation weights generate it. A positive record law alone allows these answers to differ.

## 1. Input and meaning of agreement

Use one finite complex matrix block $M_D$ for the accessible records. Assume a faithful positive weight $W(X)=\mathrm{tr}(\rho X)$ and access to the complex return values of products, including adjoints and linear combinations. All observers' records live in this **same operational algebra**. These assumptions are consequential. A list of frequencies or separate photographs of each clock is insufficient.

Each lab $i$ records Hermitian questions $X_{ia}(s)$ in its own oriented coordinate $s$. On an open interval take a finite frequency expansion

$$
 X_{ia}(s)=\sum_\omega e^{i\omega s}G_{ia\omega},
 \qquad G_{ia,-\omega}=G_{ia\omega}^\dagger .
$$

The local [duration theorem](Duration.md) supplies this for labelled frames under small-window reproducibility. Questions measured together must share that lab's coordinate. Alternatively the finite frequency list can be a stated model. A nonconstant finite unitary orbit has constant nonzero speed in matrix norm, so an increasing coordinate making that orbit homogeneous is unique up to origin and scale. A finite collection of arbitrary samples does not identify the entire frequency list without further restrictions. The theorem concerns the identified frequencies and exact tables.

Call each nonzero coefficient a letter $G_k$. It has a lab $i(k)$ and a signed frequency $\omega_k$. The letters are obtainable as linear combinations of finitely many settings once the distinct frequencies are known, by inverting an exponential evaluation matrix on a sufficiently fine grid. They need not be single physical operations. Suppose together they generate the full block. The representation is fixed only up to an overall basis choice.

Seek $v_i>0$ and a Hermitian $H$ such that, for every observed question,

$$
 X_{ia}(s+v_i t)=e^{itH}X_{ia}(s)e^{-itH}.
$$

This fixes a comparison of **intervals**. Translating an origin multiplies each coefficient by a phase and changes no conclusion. No simultaneous present is inferred. Independent exponentials give the equivalent finite conditions $[H,G_k]=v_{i(k)}\omega_k G_k$.

## 2. The multiplication test

Start with the empty word $B_1=I$. Extend by left multiplication with letters. Retain a word exactly when it increases the span. Stop when the span closes. Closure gives all words by induction. For a full block the result is $D^2$ words of length at most $D^2-1$. A smaller result must be treated in its actual generated algebra. Give a word the vector $q_j$ obtained by adding the frequencies in it separately at each lab. Put $a_k=\omega_k e_{i(k)}$.

Measure the positive Gram matrix $M_{\ell j}=W(B_\ell^\dagger B_j)$ and the mixed columns $W(B_\ell^\dagger G_kB_j)$. Solve with $M$ for $c_{kjl}$ in $G_kB_j=\sum_l c_{kjl} B_l$. Faithfulness makes the retained Gram matrix invertible. No matrix element longer than $2D^2-1$ letters is needed. When the weight is the ordinary trace, this includes the tracial version of the programme's return comparisons. A general faithful weight need not be invariant under the answer.

**Theorem.** The entire set of compatible rates is the strictly positive part of the kernel of the real rows

$$
 (q_l-q_j-a_k)\cdot v=0 \quad\text{whenever }c_{kjl}\ne0 .
$$

For each compatible vector there is a unique traceless Hermitian generator.

**Necessity.** The commutator with a candidate obeys the product rule, hence acts on $B_j$ by multiplication by $q_j\cdot v$. Expanding its action on $G_k B_j$ in the independent basis gives the rows.

**Sufficiency.** Define the linear map $D_0(B_j)=(q_j\cdot v)B_j$. The rows say that for every matrix $Y$,

$$
 D_0(G_kY)-G_kD_0(Y)=(a_k\cdot v)G_kY .
$$

Choose any fixed unit column $e$. Define a single matrix $K$ by its action $Kx=D_0(xe^\dagger)e$. Apply the displayed identity to $Y=xe^\dagger$ and then to $e$. This gives $[K,G_k]=(a_k\cdot v)G_k$. The partner letter has opposite real degree, so taking its adjoint proves the same equation with $K^\dagger$. Take their Hermitian average and remove its trace divided by $D$ times the identity. The difference between any two solutions commutes with every letter and therefore with every matrix. This proves uniqueness after centering. Exponentiation gives the desired simultaneous motion.

[CommonTime.fromTable](Common.lean) proves the support condition implies a Hermitian implementer for a full matrix basis and adjoint-paired real degrees. It includes the column construction. The extraction of frequencies, operational assumptions and necessity argument are written mathematics.

If only the multiplication table is at hand, one may recover $H$ as coordinates by solving the commutator equations in that same algebra. Taking adjoints reverses words and replaces each letter by its partner. The normalized trace of an element is the normalized trace of its left multiplication matrix. No laboratory needs to have named the matrix units used in the proof.

The word basis can change the list of equations but never their solution set. With a positive solution and $m$ labs, rank $m-1$ is necessary and sufficient for one overall scale to remain. If the kernel is larger, perturb a positive solution a little along an independent kernel vector. If orientations are unavailable, test the possible signs too. Allowing zero rates would falsely accept stationary explanations for changing records.

## 3. When interactions fix the rates

Assume a solution exists, and that at one chosen joint reference each lab's questions commute with the others. Put an edge between two labs when **some** two questions at possibly different readings fail to commute. This uses only order comparisons, for example the nonnegative weight of the squared difference of two ordered products. There is no distance in this construction.

**Then exactly one overall unit per connected component is free.** Suppose $H,v$ and $H',v'$ work. For lab $i$, $H'-(v_i'/v_i)H$ commutes with every question in its history. If lab $j$ has a different rate ratio, the same matrix advances every question of $j$ at a nonzero speed. Starting with the commuting reference questions, conjugate by this matrix to get commutation of the first reference lab with the entire second history. Simultaneously translate by $H$ to obtain commutation at every pair of readings. Finite exponential continuation justifies arbitrary shifts beyond the observed interval. Hence a link forces equal relative scaling.

Conversely different components generate commuting star algebras. Their centers commute with the whole block, hence are scalar. The components are therefore full matrix factors, and their product representation is a tensor factorization since it generates $M_D$ and a tensor product of matrix factors is simple. The derivation preserves each component. Within each factor the column argument gives a Hermitian implementer. Their sum implements the joint motion and their coefficients can be rescaled independently. This derives a particular factorization conditional on the supplied observable partition and full generation. Locality and a universal speed have not been derived.

An edge also fixes the candidate ratio directly. Put $`C(s,t)=\|[X_i(s),X_j(t)]\|_F^2`$ for a witnessing pair, with origins at commuting settings. Then $C$ depends only on $s/v_i-t/v_j$. Its leading nonzero powers on the axes must have the same even order $2m$. If their coefficients are $c_i,c_j$, then $v_i/v_j=(c_j/c_i)^{1/(2m)}$. This is a necessary shortcut, insufficient for existence as the next example shows.

## 4. A comparison that reverses certainty

Take two qubits and the exchange matrix $J$. In the first model lab A advances its Pauli questions by conjugation with $e^{isJ}$, B by $e^{itJ/2}$. In a second model leave B alone but use $J+(Z_A+Z_B)/2$ at A. The simultaneous rotation commutes with $J$. At $t=2s$ the two labs commute in both models. Each lab separately has a fixed generator.

For the evolved A question $X_A(s)$ average the squared commutator with the four evolved B Paulis including identity, using half the normalized squared Hilbert–Schmidt norm. In **both** models the answer is

$$
 C(s,t)=1-\cos^4(s-t/2).
$$

Indeed the Pauli average removes all terms with identity at B from the squared commutator cost. Undo B's common exchange evolution. Partial exchange of an A Pauli leaves an A-only coefficient $\cos^2(s-t/2)$ by expanding $`e^{iuJ}=\cos u\,I+i\sin u\,J`$. The local rotation changes no norm.

The signed comparison $\mathrm{tr}(X_A(s)X_B(t))/4$ equals $\sin^2(s-t/2)$ in the first model and $`\cos s\,\sin^2(s-t/2)`$ in the second. The transferred B-only coefficient is $\sin^2(s-t/2)$ and the extra rotation projects onto $X$ by $\cos s$. This comparison is also the mean product of two sequential projective readings from a maximally mixed preparation. It needs access to both specified questions.

| A and B readings | Averaged order test | First signed score | Second signed score |
|---|---:|---:|---:|
| $0,\pi$ | 1 | 1 | 1 |
| $\pi,3\pi$ | 1 | 1 | −1 |

The order test forces the putative ratio $1:2$. These rows then have identical lag. The second model changes perfect agreement to perfect disagreement. No fixed common generator works. A time-dependent generator is possible, since on the matched slice the actual joint unitary can be taken as $e^{isJ}e^{isZ_A/2}$.

The [rational calculation](common.txt) uses matrix units, a faithful nonstationary weight and frequencies in half-units. With 24 labelled coefficients it builds 16 basis words of length at most two. It finds rank one and recovers $J-I/2$ in the first case, rank two in the second. No experimental data were fitted.

## 5. Why short comparisons can be misleading

Without the reference commutation assumption take a cyclic list of $n\ge3$ levels. Lab $j$ sees $e^{is}|j\rangle\langle j+1|$ and its adjoint, accessible via Hermitian quadratures. Each has its own unitary evolution. In a normalized trace return only closed walks contribute. Every closed walk of length less than $n$ has zero winding and uses each edge as often forwards as backwards. All such mixed returns are invariant under arbitrary separate shifts. At length $n$ one traversal of the ring would require $\sum_i v_i=0$. No positive rates work. The obstruction is invisible to any prescribed shorter word length for sufficiently large $n$.

## 6. What remains

In the programme, R355 *Pace* assumed a generator and varied local clock rates. R389 *Motion* began with a common order and a joint replay symmetry. Here each lab supplies its own ordered family. Exact mixed product data decide whether a common motion exists. The proof does not presume a common elapsed time or stationarity of the preparation. This differs in inputs from [learning a local Hamiltonian from local measurements](https://arxiv.org/abs/1807.04564), which uses locality and a stationary state.

Nonzero coefficients arbitrarily close to zero present a sharp statistical difficulty. The exact kernel can jump when one disappears. Do not read rank from rounded data without uncertainty bounds. Finite access, the physical origin of the lab partition and why the universe should realize any specific allowable table remain substantive assumptions or questions.

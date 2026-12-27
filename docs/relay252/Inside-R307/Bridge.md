[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Bridge.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# Which later readings preserve an earlier record?

Daniel John Murray · Bounded Observer · R307 · 27 December 2026 UTC · [Guide](README.md) · [Calculation](../../../papers/relay-2026-12-28/Inside-R307/bridge.py) · [Results](../../../papers/relay-2026-12-28/Inside-R307/bridge.txt)

A laboratory keeps its answer and sends a helper onward. Can an interior description be changed so that the helper sees an undisturbed pair without changing a result already stored outside?

**A sharp restriction applies to the proposed pair of Bell readings.** If the laboratory would get one particular Bell answer more than half the time, every informative later reading of the form below changes the predicted earlier frequencies. A complete later reading assigns all four earlier answers probability $1/4$. A different linear map applied to the interior after those two projections cannot repair this by itself.

There is also a positive result. For other preparations a restricted later question can work exactly. We give a test for every choice of which systems reach the helper, and an example where the helper reads one bit while the laboratory keeps its qubit and record. Matching the four frequencies alone can miss an obstruction to this construction.

## 1 · The rule under examination

Use the following finite experiment.

* $B$ is a recently emitted qubit. $D$ is a prospective partner extracted from older radiation. The laboratory makes a full Bell measurement $P_i$ of $BD$ and keeps its answer in an untouched register. It can also omit this measurement.
* The proposed interior state is $\Psi=|\Phi\rangle_{BN}\otimes\xi$ with $\Phi=(|00\rangle+|11\rangle)/\sqrt2$. The proposed partner $N$ is an interior label. The remaining state $\xi$ includes $D$. Allow a family of inputs by regarding $\Psi$ as a linear map on a source space.
* A fixed linear map $T$ acts on the interior including $N$ and acts as identity on $B,D$ and the records. The exterior preparation $X=T\Psi$ satisfies $X^\dagger X=I$ on the source space. There is no isometry assumption on $T$ elsewhere.
* Before applying $T$, the interior prescription couples the Bell projectors $Q_j$ of $BN$ to unit vectors $\alpha_j$ of a pointer by $\sum_j Q_j\otimes|\alpha_j\rangle$. The pointer can include the entire unread apparatus. Equal vectors make no reading. Orthogonal ones give a full record. The operation leaves each Bell state unchanged with its corresponding tag. It includes coherent partial readings.

We ask whether the amplitudes obtained **after** applying $T$ could be produced by an ordinary later operation on the exterior system. This is an order test. The complete physical operation must preserve an earlier record irrespective of the helper's later choice. Each alternative is tested on the same launch. Dividing each earlier branch by its own final weight would change the probability rule.

The physical question goes back to [Almheiri, Marolf, Polchinski and Sully](https://arxiv.org/abs/1207.3123). [Lloyd and Preskill, §6.4](https://arxiv.org/pdf/1308.4209#page=18) explicitly obtained uniform earlier answers for two complete Bell measurements in their ideal final-state example. See also [Kim and Preskill](https://arxiv.org/abs/2212.00194) on conditions for approximate unitarity with restricted agents. The full-record amplitude test appeared in R278 Code §2. Here we allow arbitrary tag strength, determine the exact change in the earlier distribution and test access to specified systems.

## 2 · The change in the laboratory distribution

Label Bell states by $0,Z,X,Y$, with $\Phi_i=(\sigma_i\otimes I)\Phi$ for the corresponding Pauli matrices and $\sigma_0=I$. Label addition $\oplus$ ignores Pauli phases. Define $`U_j=\sigma_j^B\otimes\overline{\sigma_j}^{\,D}`$. Then

```math
 U_j=\sum_i\chi_{ji}P_i,\qquad
 \chi=\begin{pmatrix}
 1&1&1&1\\1&1&-1&-1\\1&-1&1&-1\\1&-1&-1&1
 \end{pmatrix}.
```

These are commuting involutions. The columns of $\chi$ multiply according to $\oplus$ and $\chi^T\chi=4I$. The same $U_j$ acting before $T$ takes $Q_0$ to $Q_j$ by conjugation. On the interior preparation $Q_0\Psi=\Psi$. Also $Q_0P_iQ_0=Q_0/4$ because compressing the $B$ half of $P_i$ against the pair traces $B$ with weight $1/2$ and $`\mathrm{tr}_B P_i=I_D/2`$. Consequently

$$
 Q_j P_i\Psi=\frac{\chi_{ji}}4 U_j\Psi,\qquad
 TQ_jP_i\Psi=\frac{\chi_{ji}}4 U_j X .
$$

A full reading therefore assigns **every ordered pair** $(i,j)$ weight $1/16$ on every unit input. Moreover, for fixed $j$ the four input columns for different $i$ differ only by signs. Even replacing $T$ by a separate common linear map for each $j$ leaves every column of probabilities constant in $i$, provided the later answers stay distinct, the map does not use the early pointer and there is no other copy of $i$ in its input. Any common positive normalization still gives the uniform first marginal. This obstruction also holds for arbitrary maps after the projection that act on identical density matrices. A change before the projection that abandons the ideal $BN$ pair, or a supplied first label, is a different model.

For a general pointer put

```math
 Y_i=P_i X,\quad F_i=Y_i^\dagger Y_i,\quad
 f_a=\tfrac14\sum_j\chi_{ja}\alpha_j,\quad \mu_a=\|f_a\|^2 .
```

Then $\sum_a\mu_a=1$. The proposed output column for the earlier result $i$ is

$$
 Z_i=\tfrac14\sum_j\chi_{ji} U_j X\otimes\alpha_j
     =\sum_z Y_z\otimes f_{i\oplus z}.
$$

The $Y_z$ have mutually orthogonal ranges, so

$$
 \boxed{Z_i^\dagger Z_i=\sum_a\mu_a F_{i\oplus a}.}
$$

Total weight is already one. Omitting the early measurement gives $\sum_i Z_i=X\otimes\alpha_0$. On a fixed input with true Bell probabilities $p_i$, the proposed probabilities are $q_i=\sum_a\mu_a p_{i\oplus a}$.

**Exact agreement.** The four probabilities agree if and only if $p_{i\oplus a}=p_i$ for every $i$ and every $a$ with $\mu_a>0$. Indeed

$$
 \sum_i p_i(p_i-q_i)=\tfrac12\sum_{i,a}\mu_a(p_i-p_{i\oplus a})^2 .
$$

For all inputs use the same test with $F_i$ in place of $p_i$, taking a trace and squared Hilbert–Schmidt norms. In particular a unique largest probability forces $\mu_0=1$. Inverting the transform then makes all four tags identical. The condition $p_0>1/2$ in the introduction is sufficient.

## 3 · How weak would a later reading have to be?

Define $g$ as the best chance of identifying $j$ from $\alpha_j$ when testing the proposed apparatus with the four Bell inputs equally likely. This is a calibration of the tags. It does not assume that such inputs occur equally often in the actual history.

For any tag vectors with the specified $\mu$,

$$
 \boxed{g\ \le\ \tfrac14\left(\sum_a\sqrt{\mu_a}\right)^2 .}
$$

For a measurement with effects $M_j$ put $\alpha_j=\sum_a\chi_{ja} f_a$. Take the direct sum over $j$ of the vectors $\sqrt{M_j}\alpha_j$. Its squared norm is four times the score. The triangle inequality bounds its norm by $`\sum_a(\sum_j\|\sqrt{M_j}f_a\|^2)^{1/2}=\sum_a\sqrt{\mu_a}`$. Equality is possible for every $\mu$. Take $f_a=\sqrt{\mu_a}|a\rangle$ and measure in the orthonormal basis with rows $\chi_{ja}/2$.

Suppose $p_0$ is largest with gap $\Delta=p_0-\max_{i\ne0}p_i>0$. Then

$$
 \mathrm{TV}(p,q)\ge p_0-q_0\ge \Delta(1-\mu_0).
$$

If the allowed change is $\epsilon$, set $u=\max(1/4,1-\epsilon/\Delta)$. Cauchy–Schwarz on the other three terms and monotonicity for $\mu_0\ge 1/4$ give

$$
 g\le\frac{(\sqrt u+\sqrt{3(1-u)})^2}{4}.
$$

For $p=(p_0,t,t,t)$ with $p_0>t$ this is sharp for the **distribution comparison**. Set $\mu_0=u$ and use equal remaining weights in the construction above. The only decrease is at the first position, exactly $\Delta(1-u)$. For $(0.95,1/60,1/60,1/60)$, permitting a change of 0.01 gives $g\le 0.344518$. A complete reading needs a change of 0.70. A nonzero change is still a failure of exact causality. This frontier describes the proposed amplitudes and does not make the altered distribution physically admissible.

## 4 · Which qubits reach the helper?

Write the exterior Hilbert space as $L\otimes E$ after the early measurement, excluding its pointer. The helper may operate on $L$ and attach fresh apparatus. The laboratory keeps $E$ and the pointer. Require **one** isometry on $L$ taking each $Y_i$ to the specified $Z_i$ on the entire input space, with the identity on $E$. This stronger demand preserves coherent amplitudes, external references and the omitted measurement. If only classical frequencies are prescribed, §2 is the corresponding marginal test.

For each $j$ compute the subspace of $L$

```math
 S_j=\mathrm{ran}\left(\mathrm{tr}_E U_j XX^\dagger U_j^\dagger\right).
```

Join two labels whenever their subspaces are not orthogonal. Then

**A common local implementation exists exactly when the tags are identical throughout each connected component.** The largest number of distinct perfectly distinguishable tags is the number of components, and the best uniform calibration score among exact implementations is that number divided by four.

To prove this, take the signed sum over $i$ with coefficients $\chi_{ji}$. The source columns become $U_j X$ and the proposed targets become $U_j X\otimes\alpha_j$. This change of columns is invertible. Contracting the untouched $E$ with every bra and ranging over all inputs spans $S_j$. Thus the isometry must send every $v\in S_j$ to $v\otimes\alpha_j$ in a fixed output order. For $v\in S_j$ and $w\in S_k$, preservation of inner products gives

$$
 (1-\langle\alpha_j,\alpha_k\rangle)\langle v,w\rangle=0 .
$$

One nonzero overlap forces equality of the unit vectors, including phase. Conversely, sums of the spaces in distinct components are mutually orthogonal. Attach the common tag on each sum and extend on the unused orthogonal complement. Unitary implementation with a fresh tag register follows by extending orthonormal bases. Orthogonal tags for distinct components attain the stated counts and score. The same criterion applies to a trace-preserving map if its required output on all coherent superpositions is the specified pure isometric action. The proof itself requires the displayed target amplitudes.

Several cases clarify the geometry of the test.

* **Both qubits stay outside.** If $B,D$ are in $E$, all $S_j$ coincide because every $U_j$ acts only on $E$. No informative tag is possible, irrespective of the early probabilities.
* **All systems except the pointer are available.** Now $S_j=\mathrm{ran}(U_jX)$. Orthogonality of $S_j,S_k$ means $X^\dagger U_{j\oplus k} X=0$. All four tags are possible exactly for $F_i=I/4$ for every $i$, recovering the unrestricted R278 criterion.
* **The laboratory keeps $D$, the helper can use $B$.** Allow $E$ to include further systems. Orthogonality is equivalent to $X^\dagger U_j^\dagger(I_L\otimes O_E)U_k X=0$ for all $O_E$, by taking matrix units on $E$. As $O_E$ varies, its left and right Pauli factors on $D$ can be absorbed. The condition reduces to

```math
 X^\dagger(\sigma_{j\oplus k}^{B}\otimes O'_E)X=0
 \quad\text{for every }O'_E ,
```

with identities on the other accessible systems. Four tags require this for all three nonidentity Paulis. In other words, tracing out the remaining accessible systems must leave $B$ maximally mixed and independent of $E$ together with an arbitrary input reference. Expand the reduced matrix in the four Pauli matrices and take matrix elements between input vectors to obtain both directions. For a single state this says $\rho_{BE}=(I_B/2)\otimes\rho_E$.

## 5 · A working repair and a failed one

Use three exterior qubits $B,D,R$ in that order. The helper receives $B,R$ and the laboratory keeps $D$ in addition to its answer.

**One surviving question.** Prepare $(|000\rangle+|111\rangle)/\sqrt2$. The early Bell probabilities are $(1/2,1/2,0,0)$. For $j=0,Z$ the accessible space $S_j$ has even computational parity on $BR$. For $j=X,Y$ it has odd parity. In each case both basis vectors of the stated parity occur. There are two components. The helper can copy the parity of $BR$ to one fresh qubit. This realizes the proposed late tags $\alpha_0=\alpha_Z=|0\rangle$ and $\alpha_X=\alpha_Y=|1\rangle$ on every branch. The record outside is untouched. The price is that only the parity bit of the proposed Bell question survives. The phase bit cannot be added. The [replay](../../../papers/relay-2026-12-28/Inside-R307/bridge.py) compares all the complex output columns.

**A misleadingly perfect histogram.** Prepare a pure $B$ with Bloch vector $(1,1,1)/\sqrt3$ and a Bell pair $DR$. Every early Bell probability is $1/4$. All four tags would work with access to $D$ as well. When $D$ stays outside, each nonidentity Pauli on $B$ has nonzero expectation even taking $`O'_E=I`$. All labels are connected and no informative tag survives. For comparison, a pair $BR$ and an independent pure $D$ have the same uniform early probabilities and allow all four tags with $D$ outside.

These examples fit the initial linear model. Given arbitrary exterior amplitudes $X_{bdr,\ell}$, start from pairs $BN$ and $DA$ with interior $N,A$ and input $\ell$. Take $T_{r,na\ell}=2 X_{nar,\ell}$. Contraction gives the desired $X$. The linear map can fail to preserve norms on other states, which is precisely why physical consistency must be tested.

## 6 · Where this leaves the two observers

Changing coordinates on an inaccessible space cannot alter the outside register. With an ideal initial interior pair and a complete later Bell projection, changing the final interior map alone cannot accommodate any nonuniform earlier distribution. Partial readings have an exact cost and in some cases a causal implementation. Choosing a different later experiment, making a first record available to it, or changing the assumed pair can evade the premise. Each would need its own comparison with the same exterior preparation.

The result grants a helper arbitrary joint access to the stated systems and an initially blank tag. It gives no estimate of travel time, the difficulty of extracting $D$, the energy of the apparatus or the location of an actual horizon. It does not exclude all possible descriptions of an interior. It tests a specific proposed continuation of a record already made.

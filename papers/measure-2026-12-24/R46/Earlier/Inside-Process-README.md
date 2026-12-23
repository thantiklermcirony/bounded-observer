Earlier programme note · Inside-Process/README.md · Links to omitted assets shown as archive paths.

# A finite record that predicts every later visible experiment

**Bounded Observer · R45 · 23 December 2026 · Working research**

Four-setting prediction with error bars (archive file `Prediction.md`) · Direct reconstruction (archive file `process.py`) · Results (archive file `results.txt`) · Autonomous records (archive file `../Inside-Flags/README.md`) · Equilibrium comparison (archive file `../Inside-DynamicsAudit/README.md`)

An observer has two visible qubits. The rest of the device is hidden. How much of that hidden world must the observer reconstruct to predict the effect of changing their own future actions?

For the interaction below, a **single preparation and a single constant field**, used on fresh copies at several times, determine the probabilities of all later visible experiments, even when the later observer keeps the memory and acts on earlier outcomes. The answer includes a stopping test that needs no prior dimension bound. It identifies a class of indistinguishable physical devices. It leaves invisible copies and many details of the underlying hardware undetermined.

This is an exact finite quantum model. In this paper a sample means the exact value of a probability or coherence, which can require many trials. Timing and the ability to prepare identical copies are resources. The clock-free reader in R44 addresses a different, binary question.

## 1. The law and what can be measured

Assume two hidden Hermitian involutions $S,T$ on an unknown finite-dimensional space. A fresh preparation has hidden state $\rho$ independent of two visible qubits in $|++\rangle$ in the $X$ basis. Any retained purification stays inaccessible. Use

$$
 P=(S+T)/4,\quad Q=(S-T)/4,\quad
 H=Z_1P+Z_2Q+aX_1,\quad a=1/4,\quad
 U(t)=e^{i\tau H},\quad \tau=2\pi t.
$$

This is the R43 interaction with a field on just one site. The relations $PQ=-QP$ and $P^2+Q^2=I/4$ imply that $Q^2$ commutes with both operators. The earlier central angle is $x=1-8q$ on $Q^2=q$. Write $\phi(A)=\mathrm{Tr}(\rho A)$ and $\Pi_q$ for its spectral projectors.

At $t=j/4$ record the following three real numbers, obtainable by ordinary visible state tomography.

1. Condition on $Z_2=+1$. Record the probability $F_j$ of the first $X$ sign flipping. The conditioning event always has probability one half because $Z_2$ is conserved.
2. In this same conditional first-qubit state record $`I_j=\mathrm{Im}\,\rho^{(1)}_{-,+}`$ in the $X$ basis.
3. At $j=1$ alone, without conditioning on the second qubit, record $`J=2\mathrm{Im}\,\rho^{(2)}_{0,1}`$ in the $Z$ basis.

Measurements needing different bases can use independent preparations. No hidden control, switched reference arm or mid-run interruption is involved in learning.

## 2. What a single flip reveals

On $Z_2=+1$ the square of the generator is $1/4+a^2+2aX_1 Q$. Define
$\lambda_y=\sqrt{1/4+a^2+2ay}$,
$C(y)=\cos(\tau\lambda_y)$ and $G(y)=\sin(\tau\lambda_y)/\lambda_y$.
Starting from the first plus sign, the hidden operators for the two output signs are exactly

$$K_+=C(Q)+i(a+Q)G(Q),\qquad K_-=iP G(Q).$$

Let $\nu_y$ be the spectral probability of the **signed** eigenvalue $y$ of $Q$. Squaring $K_-$ gives

$$
 F_j=\sum_{|y|<1/2}\frac{(1/4-y^2)\nu_y}{2\lambda_y^2}
 [1-T_j(z_y)],\qquad z_y=\cos(\pi\lambda_y),
$$

where $T_j$ is the Chebyshev polynomial. Because $1/4\le\lambda_y\le3/4$, the nodes distinguish every signed $y$. The two endpoints drop out.

Let $d$ be the number of occupied signed values strictly inside the interval. Tilt the weights in the last display by $1-z_y$. They remain positive. The polynomials $(1-T_j(z))/(1-z)$ have consecutive degrees $j-1$ with nonzero leading coefficient. Thus $F_1,\ldots,F_{2d+1}$ give all moments $m_0,\ldots,m_{2d}$ of this tilted positive measure by triangular elimination.

**How to stop.** Enlarge the Hankel matrix $`(m_{i+j})_{0\le i,j\le l}`$ until it is singular. Its quadratic form is the weighted sum of a polynomial's squares at the nodes. At $`l<d`$ no nonzero such polynomial can vanish on all nodes. At $l=d$ the monic null polynomial is exactly their product of linear factors. The argument also forces any positive measure sharing these moments to live on these roots. Recover weights by a Vandermonde solve, then undo the tilt and the prefactor. For $d=0$ the first flip probability is zero. The test relies on exact rank.

## 3. The phase of the hidden state

For each recovered $q=y^2<1/4$ we already know the mass and $\phi(\Pi_q Q)$. Two missing real numbers are

$$A_q=\phi(\Pi_q P),\quad B_q=\phi(\Pi_q(-iPQ)).$$

Put $H_q(\tau)=G(\sqrt q)G(-\sqrt q)$. Since $f(Q)P=Pf(-Q)$, the conditional coherence is the expectation of

$$K_+^\dagger K_-=P[iC(-Q)G(Q)+(a-Q)G(-Q)G(Q)].$$

Products of $P$ with even real functions of $Q$ are Hermitian, those with odd functions are anti-Hermitian. Taking the imaginary part therefore gives

```math
 I_j=\sum_q [A_q H'_q(\tau)/2 - B_q H_q(\tau)]_{\tau=\pi j/2}.
```

For $\lambda_\pm=\lambda_{\pm\sqrt q}$,

$$H_q=\frac{\cos((\lambda_+-\lambda_-)\tau)-\cos((\lambda_++\lambda_-)\tau)}
 {2\lambda_+\lambda_-}.$$

The sum frequencies lie in $[1,\sqrt5/2]$ and the differences in $[0,1/2]$. The sum is strictly decreasing in $q$, as seen by squaring it to obtain $2(1/4+a^2)+2\sqrt{(1/4+a^2)^2-4a^2q}$. Each sum therefore identifies a unique sector. Its sine coefficient gives $A_q$ and its cosine coefficient gives $B_q$. At $q=0$ the latter must vanish.

These are already known frequencies. There are at most $4d$ distinct complex exponentials including negative frequencies and any constant. The map from frequency $\omega$ to $e^{i\pi\omega/2}$ is injective across the full signed range. A Vandermonde solve at consecutive indices $0,\ldots,4d-1$ suffices after merging equal frequencies. In particular the wait indices through $\max(1,4d)$ suffice for the entire reconstruction, with $j=0$ known by preparation.

## 4. The last two endpoints and the observable world

The missing mass is the total on $q=1/4$. There $P=0$ and $Q=\pm1/2$. All contributions of the other sectors to $J$ are known from the preceding four expectation values per sector, using the algebra reduction below. Subtract them. The normalized second-qubit coherence in either endpoint sector is $e^{\pm i\tau}$ after multiplying the off-diagonal entry by two. At $j=1$ the residual imaginary part is exactly the signed mass difference. This recovers both endpoint weights, including the case $d=0$.

**Why no allowed later intervention can find a missing parameter.** On a fixed $q$, every polynomial in $P,Q$ reduces to a linear combination of $I,P,Q,-iPQ$ by swapping factors and replacing their squares. The same holds for matrix exponentials by finite dimensionality. Every visible block of a controlled evolution, Kraus operation on visible systems, or finite adaptive history therefore has hidden entries in this algebra. The Born probability is a sum of expectations of products of such entries and their adjoints. The four recovered numbers per sector determine every one. Coherences between different $q$ sectors do not contribute. An unoccupied sector has no hidden cross contribution by positivity.

This proves both directions of an operational equivalence. Agreement in the learning observations implies agreement for every visible-only history, and the learning observations are themselves among those histories. The permitted histories use the same hidden pair, its fixed coupling to the visible device, fresh independent visible auxiliaries and arbitrary visible operations. Changing the hidden law, accessing a purifying reference or starting with unknown correlations is outside the theorem.

For a concrete realization on each interior $`0<q<1/4`$, choose $P=\sqrt{1/4-q}X$, $Q=\sqrt q Z$ and the qubit state with these three normalized Pauli expectations and the observed mass. Positivity follows from the original state's restriction to this matrix algebra. At either boundary use one scalar sector per occupied sign of the surviving operator. This attains the minimum dimension. Each interior sector requires at least two dimensions by anticommutation of invertible operators. Distinct $q$ require orthogonal subspaces, and the two scalar signs at a boundary are distinct eigenspaces. Invisible multiplicities remain arbitrary.

## 5. Checks and a failure to keep

Run `python -B process.py` with NumPy. The code constructs rotated hidden operators and mixed states, learns from the visible output, then compares the result with direct evolution on new histories. The sample includes repeated sectors, both endpoints, and complex states. The future tests include visible controls and unequal-probability filters with the hidden state retained. The measured errors are numerical checks, separate from the proof.

An early implementation rounded $q$ to seven decimals and silently merged $0.24999999$ with $1/4$. It lost almost all the mass in an adversarial check. The verifier now refuses that instance, checks normalization and replays the observations. It is a demonstration on separated examples. No floating-point rank threshold can certify all hidden dimensions or recover arbitrary small weights from noisy frequencies. An interval for a future prediction over all compatible models is a more defensible experimental target than counting all invisible sectors.

The standard ingredients include the moment problem, trigonometric interpolation and finite quantum dynamics. The claim presented here is the explicit reduction for this fixed interaction. No priority, hardware or full Lean verification claim is made. The result does not identify the law outside this model.

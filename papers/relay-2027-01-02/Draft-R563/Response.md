# The observer's waiting time is set by the same action

**R563 · Two-site theorem · Written derivation**  
[Apparatus](Inside.md) · [Microscopic model and measure](../Draft-R560/Microscopic.md) · [Direct checks](rings.py) · [Numbers](rings.txt)

The five doors of R560 connect just two sites. The same matrices that determine their equilibrium weight can transport a reader's carrier. In this particular model the reader can measure the ring part of that weight by its earliest possible alarm. At high consistency the chance of that early signal falls on the scale $1/\beta$. Persistent operation can recover an order-one response on the shorter time scale $\sqrt\beta$. Here $\beta$ multiplies the **entire** ring sum. A step is an apparatus pulse opportunity, with no conversion to seconds assumed.

## 1. Measure the action at home

Let $U_i$ carry the far site to home, and set $A_{ij}=U_i U_j^\dagger$. The R560 ring is

```math
 S=\sum_{i<j<k} s_{ijk},\qquad
 s_{ijk}=q-\mathrm{Re}\,\mathrm{tr}(U_iU_j^\dagger U_kU_i^\dagger U_jU_k^\dagger)
 =\tfrac12\|[A_{ij},A_{kj}]\|_F^2.
```

Allow only a triple of doors, each with unconditional pulse probability $\nu$, the same as launch, pair exchange and readout. Use $\nu\le1/12$. The earliest signal takes seven pulses. The only contributing strings launch, make a two-step return, exchange pairs, make another two-step return, and read out. A return with repeated door has identity transport. Two returns using the same unordered pair commute. For a triple, the remaining strings use two distinct unordered pairs with one shared door. There are $3\cdot2\cdot2^2=24$ choices. Reversing either return preserves the commutator norm by unitary invariance. Orient each so the common index is on the right, which gives $s_{ijk}$ by cyclicity and taking real parts. Consequently, with the initial launch probability included,

```math
 p_7(i,j,k)=\frac{24\nu^7}{q^7}s_{ijk},\qquad
 S=\frac{q^7}{24\nu^7}\sum_{i<j<k}p_7(i,j,k).
```

This measurement requires selective access, repeated preparations, fixed doors during measurement and a seven-step read time. It does not measure the determinant. The universal presence test of Inside requires none of the triple selection. With all five doors enabled at rate $\nu\le1/16$ the corresponding coefficient $q^7p_7/\nu^7$ lies between $24S$ and $120S$. The lower bound keeps the shared-door terms. For the upper bound write $A_{kl}=A_{kj}A_{lj}^\dagger$, expand the commutator, and bound the squared norm of the sum by twice the sum of squares. Summing over $i,j,k,l$ leaves two ordered triple sums, each with one free index and coefficient two. Each ordered triple sum is $6S$.

It follows from the R560 fixed-height equilibrium theorem for $q\ge3$ that $\beta q^7\sum p_7/(24\nu^7)$ converges in law to Gamma with shape $q^2-1$ and rate one. This is the distribution of **conditional probabilities over configurations**. A single binary observation cannot yield a Gamma variate. A useful apparatus check is to disable the exchange pulse. The response should disappear. Changing local frames should leave it unchanged.

## 2. A lower bound on the waiting time

Enable all five doors with fixed positive weights $\nu_i$, alongside the three gates of Inside with fixed positive weights and at least half idle. Fix $q,m$. Choose far coordinates so $U_5=I$. Form a projection B equal to identity at s, Q at both ordinary sites, zero at the bank. Then $S_0\le B$ and $W\le I-B$. With Hilbert–Schmidt inner product,

$$
 D p_k\le\mathrm{tr}((I-B)T^k(B))
 =\langle B,(I-T^k)B\rangle
 \le k\langle B,(I-T)B\rangle
 =2k\sum_i \nu_i(1-|\mathrm{tr} U_i/q|^2).
$$

The inequalities use positivity of the channel and $1-x^k\le k(1-x)$ on its spectrum. All pulses except links fix B. The squared overlap of e with its transported version is $|\mathrm{tr} U_i/q|^2$. This is an all-times bound for each fixed configuration.

Let $U_i=e^{i\phi_i}\exp(i\eta Y_i)$ with fixed traceless Hermitian generators and $Y_5=0$. The right hand side is $O(k\eta^2)$. No sequence of times with $k\eta^2\to0$ gives an appreciable alarm.

## 3. A matching upper bound from the spectral gap

Suppose the joint commutant of the $Y_i$ consists only of scalars. Then for sufficiently small $\eta>0$ the only fixed field of T is constant scalar, and the gap on the orthogonal complement of identity is at least $c(Y)\eta^2$, with $c(Y)>0$.

Otherwise take a sequence of unit traceless operator fields with energy $\langle X,(I-T)X\rangle=o(\eta^2)$. Use gap eigenvectors, which are in the range of $\mathcal D$ since their eigenvalues tend to one. After a subsequence they tend to a unit field. By the positive sum of squared pulse differences every pulse changes each field by $o(\eta)$ in norm. The identity door makes the ordinary blocks equal to this accuracy. For each other link, subtract that equality and divide by $\eta$. The common limiting block must commute with every $Y_i$ on carrier one. Expanding in matrix units on the other factors makes it identity on that carrier tensored with an arbitrary operator. The pair exchange at home forces identity also on the second carrier. Only a matrix on the two references remains.

The conditional launch exchange forces this block to act on e by the scalar at s. Across the grouping of carriers versus references, e has full Schmidt rank. Hence the reference operator equals the same scalar times identity. The nonzero readout subspace forces the same scalar at the bank. This contradicts tracelessness and unit norm. The same proof works for varying generators tending to a tuple with scalar commutant. Conversely B minus its scalar part gives a gap upper bound $O(\eta^2)$ by its Rayleigh quotient.

The limiting occupation at fixed sufficiently small nonzero $\eta$ is then $m/(m+3)$. The error is at most $`\sqrt m\,\exp(-c(Y)k\eta^2)`$. The limits in time and door separation **do not commute**. Setting $\eta=0$ first gives zero occupation forever. Taking infinite time first and then letting $\eta$ vanish gives $m/(m+3)$.

## 4. Return to the original equilibrium law

For fixed $q\ge3$ and fixed positive finite stack height, R560 gives $\eta=\beta^{-1/4}$ and rescaled traceless generators converging to an absolutely continuous law proportional to $\exp(-P(Y))$, where P here is the R560 quartic action. Almost every tuple has scalar commutant. A generic first matrix has simple spectrum and a generic second matrix has all off-diagonal entries nonzero in that basis. Take compact sets of such tuples of arbitrarily high limiting probability with null boundary. The subsequence proof gives uniform gap constants there and the leakage bound is uniform there as well. Consequently for a configuration drawn once and held fixed,

$$
 k/\sqrt\beta\to0\ \Longrightarrow\ p_k\to0,\qquad
 k/\sqrt\beta\to\infty\ \Longrightarrow\ p_k\to m/(m+3)
$$

in probability over configurations and also in mean by boundedness. The same conclusion holds in the R560 regime of total variation convergence to the pure ring. There is no uniform guarantee over every tuple, and this argument gives no universal coefficient at intermediate times. Redrawing the network at each step changes the model.

This is a quantitative instance of a finite observer losing access to a distinction while the mathematical distinction still exists. It is conditional on the microscopic ensemble and the readout. It does not require geometry. Neither a choice of this ensemble by nature nor an ability to build the specified gates follows from the calculation.

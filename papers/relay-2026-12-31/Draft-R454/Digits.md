# Change the encoding and the cost changes

**Daniel John Murray · Bounded Observer R454 · 30 December 2026 · Written proof for review**

[Source](SiteSource.md) · [Main](Main.md) · [Checks](digits.py) · [Output](digits.txt)

The one-chain lower bound in [SiteSource](SiteSource.md) fixes particular matrix elements. Here shorter chains reproduce the entire finite evolution on a differently encoded space. Each chain carries one digit of a frequency. The addition of four numbers has only four possible carries at any position. Keeping track of those carries lets the digits evolve independently.

## 1 · Factor the positive spectral weights

Fix a digit count $t\ge2$. Choose radices $m_i\ge2$ whose values may grow. Set $u_0=1$, $u_{i+1}=u_i m_i$ and $M=u_t$. Write $C_b(n)$ for the number of quadruples of digits in $`\{0,\ldots,b-1\}`$ summing to $n$, zero outside the range. With $n=j+2(M-1)$, complementation of the two subtracted digits in the Laurent polynomial gives
$$
 b_j=C_M(n)/M^4,\qquad
 g_j=C_M(n)/(2C_M(2(M-1))).
$$
We need the weights $g_j^2/\gamma^2$ with $`\gamma=\|g\|`$.

Write $n=\sum_{i=0}^{t-1}u_i l_i$, using ordinary digits $`0\le l_i<m_i`$ except for $0\le l_{t-1}<4m_{t-1}$ at the top. The top digit absorbs any overflow. In adding four numbers let $r_0=r_t=0$ and $`r_i\in\{0,1,2,3\}`$ be the internal carries. For each path $r$ put
$$
 A_i^r(l)=C_{m_i}(l+m_i r_{i+1}-r_i).
$$
A path fixes the required sum separately at every digit. Each quadruple has exactly one path, since even the maximum sum $4(m_i-1)+3$ has outgoing carry at most three. Squaring the resulting count gives
$$
 C_M(n)^2=\sum_{r,r'}\prod_i A_i^r(l_i)A_i^{r'}(l_i).
$$
The unused high outputs have zero weight. Keep the mixed terms with $r\ne r'$. For each pair $p=(r,r')$ normalize each factor on its positive support to a probability $w_{p,i}$. If a factor vanishes identically drop this pair. Divide the product of normalizers by $\sum_n C_M(n)^2$ to obtain $\lambda_p$. This is a mixture of at most $16^{t-1}$ products. Its implementation below uses coherent amplitudes.

## 2 · Intertwine both directions of the interaction

For each pair $p$ and digit $i$ use a distinct chain with endpoint weights $w_{p,i}(l)$ and energies
$$
 E_i(l)=(\pi/2)u_i(l-2(m_i-1)).
$$
Their sum is exactly $D_j$ because $\sum_i u_i(m_i-1)=M-1$. Orthogonal polynomials give a tridiagonal matrix on each support. Use the exchange rule of SiteSource and include diagonal entries as on-site occupation energies. Vacant sites have energy zero. Store the jump label only on the top digit.

For one slot, the head operator $T_a$ is the outer product of a normalized launch vector and the all-empty head bra. For label $a$ the launch is the sum over $p$ with amplitudes $\sqrt{\lambda_p}$ of one excitation at the first site of **each** digit chain of $p$, all other heads empty. The top digit has label $a$. These vectors are orthonormal across labels. The operator is identity behind the heads. Group sites of equal distance across digits, pairs and the fixed number of slots. Shorter chains may be padded with idle states. The grouped site dimension is independent of $M$ at fixed $t$, depth and label count.

Let $v_a=T_a|{\rm empty}\rangle$ and let $P_j$ be the slot free spectral projection at $D_j$. The different branch occupations and labels are conserved under free motion. Thus
$$
 \langle v_a,P_jv_{a'}\rangle=\delta_{aa'}g_j^2/\gamma^2 .
$$
The map $|a,j\rangle\mapsto(\gamma/g_j)P_jv_a$ is an isometry. It intertwines the free generator and sends the creation profile $|a\rangle\otimes g$ to $\gamma v_a$. Energy degeneracies cause no ambiguity.

For contraction, each occupied branch has one excitation in each of its digit chains and no others. Every excitation must be at its head for $T_a^\dagger$ to act. Then there is nothing behind the heads. The result is exactly the empty slot times the overlap with $v_a$. This proves the adjoint statement on the encoded space, which equality of return probabilities alone would leave unsettled.

Use a bank per slot and the depth and offset registers from SiteSource. The same creation and contraction equations now hold on encoded words. They intertwine the entire finite Hamiltonian, including arbitrary additive laboratory motion. The launch and terminal measurements transfer by isometry. The coupling uses only the origin and one grouped neighbour.

## 3 · Count all the spins

Each chain has at most $4m_i$ sites. Its one-particle energies are $O(u_{i+1})$, hence each diagonal and hopping term has that norm bound even on the full spin space. For fixed $t$, depth, label count and offset discretization, the full source satisfies
$$
 \text{sites}=O_t\left(\sum_i m_i\right),\quad
 K=O_t\left(\sqrt M+\sum_i m_i u_{i+1}\right),\quad
 b_s=O_t(M),\quad g=O(\sqrt M).
$$
For the contact estimate retain only terms incident on the heads. The coupling estimate follows from the common empty-head input and orthogonal launch vectors. The logarithm of the full dimension is bounded by a constant times the number of sites.

For sufficient resolution $M_0$ proportional to $1+W$ from [Speed](Speed.md), two choices illustrate the tradeoff.

* **Equal digits.** Choose $m_i=\lceil M_0^{1/t}\rceil$. This gives $O_t(W^{1/t})$ sites and $O_t(W^{1+1/t})$ width.
* **More levels in the slow digits.** Choose $m_i=b^{2^{t-1-i}}$ with $b=\lceil M_0^{1/(2^t-1)}\rceil$. Then $M=b^{2^t-1}$ and every $m_i u_{i+1}=b^{2^t}$. This gives
$$
 \boxed{K=O_t(W^{1+1/(2^t-1)}),\qquad
 \text{sites}=O_t(W^{2^{t-1}/(2^t-1)}).}
$$

Both round upward with $M=O_t(M_0)$. For two digits the width exponent can therefore fall from 2 to $4/3$ at a site exponent $2/3$. For three it can reach $8/7$ at site exponent $4/7$. For every fixed positive $\delta$ a fixed arrangement gives exponent at most $1+\delta$. The constants and site dimension can grow rapidly with $t$. We cannot let $t$ grow while claiming a fixed site size. Linear full width at fixed site size remains open.

The unequal choice exactly minimizes the largest **cost estimate** $m_i u_{i+1}$ when its radices are integral at the prescribed resolution. Indeed
$$
 \prod_{i=0}^{t-1}(m_i u_{i+1})^{2^i}=M^{2^t}
$$
by telescoping $m_i u_{i+1}=u_{i+1}^2/u_i$. Since the exponents sum to $2^t-1$, the largest estimate is at least $M^{2^t/(2^t-1)}$. Equalizing all estimates attains this value. The [Lean identity](Local.lean) covers any digit count. This optimization is internal to the estimate. It furnishes no universal hardware lower bound.

## 4 · Finite overhead

The [tests](digits.txt) check the exact integer identity and numerical isometry, launch and free-motion equations. A two-label depth-two example checks the forward and reverse blocks. The free width per chain for one label is the sum of absolute one-particle energies, since the many-body energies are subset sums. Small examples are also diagonalized directly.

For equal digits at $M=64$, the two-digit full free width is $13092\pi$ per slot against $8001\pi$ for the original. At $M=256$ it is $117320\pi$ against $130305\pi$, while the embedded width in both is only $510\pi$. The comparison includes all free spin states. It shows why a better exponent does not guarantee a smaller practical device.

At that same $M=64$, changing the digit sizes to $16,4$ lowers the full free width from $13092\pi$ to $7496\pi$ and uses 423 ungrouped sites in place of 551. This also beats the original $8001\pi$ in width, although the original uses only 253 sites. At $M=125$, the $25,5$ version uses $19912.5\pi$ versus the original $30876\pi$. These numbers include vacant and multiply occupied states. They exclude the separate interaction and registers. The widths in the table are full spans, while $K$ in Main is a half-width.

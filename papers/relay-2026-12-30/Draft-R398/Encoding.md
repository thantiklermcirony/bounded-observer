# What counts as a blank memory?

**Daniel John Murray · Bounded Observer R398 · 30 December 2026**

[Model and representation](../Draft-R397/Spectrum.md) · [Six-read criterion](../Draft-R397/Order.md) · [Matrix checks](encoding.py)

An observer in one of the R397 models can copy an unknown classical bit perfectly into a blank parity of two signs. If the same two signs start in a fixed known word in one irreducible block, reading either or both will give no information about the bit. The distinction is coherence inside the blank.

## 1. What a sharp blank forbids

Assume condition (C) of R397 for a fixed family of simultaneous binary signs under a fixed finite Hamiltonian. Work in one irreducible block. Let $B$ be the labels available for recording. All source and memory degrees of freedom belong to this same system.

**Theorem.** Suppose the initial state is block diagonal in the joint answer spaces of $B$. The law of any finite transcript obtained by reading signs in $B$ depends on this state only through its initial probabilities for the $B$ words. One may choose the next label and delay using earlier transcript answers, and include unread individual measurements anywhere. All reads are Lüders measurements of the original signs. The protocol cannot use an outside answer, input-dependent schedule or added control to deliver the message.

In particular an initially certain $B$ word permits no transmission to that transcript from any other degree of freedom. Any decoding, including majority vote, has success at most one half on a balanced bit. Hidden mixtures with different block weights need separate treatment.

**Proof.** Compute a transcript effect backwards from identity along its branch. Use the representation $q_j(t)=\Gamma(g_j(t))\otimes\eta_j$ of [Spectrum](../Draft-R397/Spectrum.md), restricting to the physical reducing image at the end. Order an orthonormal basis beginning with the initial vectors for $B$. Write $\Gamma_K$ for an ordered product of distinct basis letters with indices $K$, and $\eta_J$ for the analogous product of index letters. The effect always belongs to the span of
$$
 \Gamma_K\otimes\eta_J,\qquad J\subseteq B,\quad |K|=|J|.
$$
Indeed, for a current sign $q$, the unread map is $D(X)=(X+qXq)/2$ and a specified answer has map $(D\pm L)/2$ with $L(X)=(qX+Xq)/2$. Conjugation by a Clifford vector acts by an orthogonal reflection on the vector space, preserving the length of antisymmetrized words. The index factor changes only by a sign. For $L$ at label $j\in B$, expand its vector in the basis. Each basis letter either inserts an index or removes one. The two orders of multiplication cancel unless the new length agrees with $`|J\mathbin{\triangle}\{j\}|`$, since moving a letter past a word of length $k$ costs $k$ sign changes if absent and $k-1$ if present. Thus the span is preserved.

Dephase the resulting effect in the initial $B$ signs. Conjugation by an initial label $b$ contributes a minus sign exactly when $b$ occurs in just one of $K,J$. Survival requires $K\cap B=J$. Equal lengths force $K=J$. Each surviving term is the product of those initial physical signs, proving the claim. The initial dephasing leaves the assumed state unchanged.

## 2. The exact price of an imperfect blank

For two equiprobable input states let the same blank word have probability at least $1-\epsilon$ in each, with $0\le\epsilon\le1/2$. Allow arbitrary coherence. For every protocol above,
$$
 p_{\rm correct}\ \le\ \tfrac12+\sqrt{\epsilon(1-\epsilon)} .
$$
Project a purification of each input onto the blank and normalize. Its overlap with the original is at least $\sqrt{1-\epsilon}$. The projected states give the same transcript law by section 1. By Cauchy–Schwarz on each outcome effect, the overlap of square roots of classical probability vectors bounds the absolute purification overlap from above. Thus the two original square-root vectors are each within angle $\arcsin\sqrt\epsilon$ of the same unit vector. Total variation is at most the sine of their mutual angle, by factoring differences of squares and using Cauchy–Schwarz. The optimal balanced success is one half plus half the total variation.

**Attainment.** Use $Q_j=Z_j$ and
$$
 H=\frac{\pi}{2\sqrt2}(-Y_1-Z_1Z_2+2X_1X_2-2Y_2).
$$
Then $Q_1(1)=Y_1Z_2$ and $Q_2(1)=Z_2$. Give qubit one the state $\sqrt{1-\epsilon}|0\rangle+i\sqrt\epsilon|1\rangle$ independently of the unknown $Z_2=x$. Reading sign one at time one attains the bound and keeps the source sign.

To verify (C), use the five anticommuting signs $W=(Z_1,Y_1X_2,Y_1Z_2,X_1,-Y_1Y_2)$. Here $Q_1=W_1,Q_2=iW_2W_5$. The generator rotates the planes $((W_1-W_3)/\sqrt2,W_4)$ and $((W_1+W_3)/\sqrt2,W_2)$ at rates $\pi,2\pi$ respectively, fixing $W_5$. This is the rooted representation of [R397](../Draft-R397/Quadratic.md). In both examples the joint words are nondegenerate and the nonzero entries of $H$ connect them, giving one irreducible block.

## 3. Perfect reusable copying into a logical blank

Use three signs $Q_j=Z_j$ and
$$
 H=\frac\pi4(Y_1X_2-X_1+Y_2 Z_3+Z_1Z_2Z_3)
   +\frac{\pi}{\sqrt2}(Y_1Z_2X_3-Y_3).
$$
With $P=Z_1Z_2$, direct evolution gives
$$
 Q_1(1)=-X_1Z_2Z_3,\quad Q_2(1)=Z_1Y_2,\quad Q_3(1)=Z_3,\quad
 P(1)=Y_1X_2Z_3,\qquad e^{-2iH}=-I .
$$
Prepare the first two bits in $(|00\rangle+i|11\rangle)/\sqrt2$ independently of the classical source $Z_3=x$. Both $P$ and $Y_1X_2$ initially have value $+1$. At time one the parity equals $x$ while the source still equals $x$. A parity-only measurement is certain and leaves this state intact. At time two the system is ready again for that same input. Dephasing the two individual signs before launch instead reduces parity success to one half.

The parity instrument is an extra operation if one wants to read the copy and still reverse the evolution. Reading both signs individually at time one also reveals the parity, but can disturb the return. The construction supplies neither a fresh input stream nor an independent permanent log.

**Verification.** To represent the three-qubit space, append a fourth bit equal to the parity of the first three in the computational basis. Write $`\alpha_j=Z_{<j}X_j,\ \beta_j=-Z_{<j}Y_j`$ for $1\le j\le4$, with $`Z_{<j}=\prod_{k<j}Z_k`$, and rename $\beta_4$ as $\alpha_5$. The first three signs are $i\alpha_j\beta_j$. Rotate the planes
$$
 ((\alpha_1-\alpha_4)/\sqrt2,(\alpha_2-\alpha_5)/\sqrt2),\qquad
 ((\alpha_1+\alpha_4)/\sqrt2,\alpha_3)
$$
at rates $\pi,2\pi$. A plane $(A,B)$ contributes $i\omega AB/2$ at rate $\omega$. These even products preserve total parity and restrict to the displayed $H$. For (C), same-label anticommutators are scalar. Distinct-label commutators are multiples of $\beta_i\beta_j$, commuting with all other labels and anticommuting with these two. This is exactly (C) after cancellation of the auxiliary letters. The fourth bit adds no independent state.

## 4. An obstruction to changing the questions

If (C) holds for **every invertible binary linear relabeling** of $m\ge3$ signs under the same $H$, every sign is stationary. Indeed, [Spectrum section 4](../Draft-R397/Spectrum.md) gives probability $O(t^3)$ that any specified three signs all change by small time $t$, by taking a three-row principal determinant of $(I-G(t))/2$. The estimate also holds for finite mixtures. If $\Pi_y H\Pi_x\ne0$ between two distinct word spaces, some unit vector $v$ in word $x$ reaches $y$ with probability $`t^2\|\Pi_y Hv\|^2+O(t^3)`$. An invertible linear change over the binary field can send the nonzero difference to a word of weight at least three. This contradicts the bound. Thus $H$ preserves every word space.

For example, the three-qubit generator connects 000 directly to 010. In the labels $(Z_1Z_2,Z_2,Z_2Z_3)$ this reverses all three answers. The complete joint measurement has identical projections under relabeling. Measuring only one recoded bit can implement a different instrument. The physical choice of elementary questions therefore matters.

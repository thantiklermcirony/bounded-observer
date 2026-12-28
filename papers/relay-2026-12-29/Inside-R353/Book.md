# Eight choices from a single bond

**R353 · A setting register on the incidence wave**

[The wave in R351](../Inside-R351/Read.md) · [Eight readouts](../Source-R352/Late.md) · [One private bit](Reach.md) · [Replay](book.py) · [Results](book.txt)

Can a signal choose among eight settings even if someone else knows which copy of the apparatus is active? On a book graph, yes. The two ends of the spine drive each common neighbour with opposite signs. The amplitudes cancel there, even when that neighbour is wired into a bigger system. The eight spokes keep equal intensities.

## 1. Three directions suffice

Use the finite incidence Hamiltonian in bond then site order,

```math
H=\begin{pmatrix}0&B\\B^\ast&0\end{pmatrix},\qquad
U(t)=\exp(-itH).
```

A bond of conductance $g$ from $u$ to $v$ has row $\sqrt g(\langle u|-\langle v|)$ in $B$. Use unit conductance except where stated and set $\hbar=1$. The spine $e$ joins $a$ to $b$ with conductance $w>0$. Both ends have the same $m$ other neighbours, with unit spokes oriented from the ends towards the neighbours. No other bonds touch $a,b$. The neighbours can have arbitrary further connections.

Write $z=(a-b)/\sqrt2$ and $s=\sum_{j=1}^m(e_{aj}-e_{bj})/\sqrt{2m}$ for unit vectors. Direct multiplication gives

```math
He=\sqrt{2w}\,z,\qquad Hs=\sqrt m\,z,\qquad
Hz=\sqrt{2w}\,e+\sqrt m\,s .
```

In $Hs$ the two contributions to each neighbour cancel. Thus even the rest of a connected graph cannot disturb these three directions under this Hamiltonian. Many books with distinct spines, endpoints and individual spoke addresses can share the same neighbours. Each three-dimensional space stays invariant, with identical dynamics when $m,w$ agree.

Set $\lambda=m+2w$. On this space $H^3=\lambda H$, so summing the exponential yields

```math
U(t)e=e-i\frac{\sin(\sqrt\lambda\,t)}{\sqrt\lambda}He
+\frac{\cos(\sqrt\lambda\,t)-1}{\lambda}H^2e .
```

The amplitude on a spoke is $`\pm\sqrt w(\cos(\sqrt\lambda\,t)-1)/\lambda`$. The probability of reaching any spoke is

```math
p(t)=\frac{2mw}{(m+2w)^2}\big(1-\cos(\sqrt{m+2w}\,t)\big)^2 .
```

## 2. Independence includes a reference

Launch entirely on the spine subspace. Allow an arbitrary purified input $\sum_r e_r\otimes\xi_r$, where $r$ names the book and $`\sum_r\|\xi_r\|^2=1`$. A reference can carry any information in the vectors $\xi_r$. Identify spoke addresses with pairs of label and book index. Projecting onto all spokes gives the unnormalized vector

```math
\frac{\sqrt w(\cos(\sqrt\lambda\,t)-1)}{\lambda}
\left(\sum_{j=1}^m (|a,j\rangle-|b,j\rangle)\right)
\otimes\left(\sum_r |r\rangle\otimes\xi_r\right).
```

Consequently at **any** fixed time with $p(t)>0$, reading the label on success gives a uniform choice among $2m$ labels, independent of the residual book index and reference together. This statement includes mixed inputs by discarding the purifying system. The book index is retained, while the known launch direction within each book supplies the preparation resource.

At the first peak $\tau=\pi/\sqrt\lambda$ write $U=U(\tau)$,

```math
Ue=q e-\sqrt p\,s,\qquad
q=\frac{m-2w}{m+2w},\qquad
p=\frac{8mw}{(m+2w)^2}=1-q^2 .
```

After each wait $\tau$ check the single projection onto all spokes without resolving the book. On a miss the surviving state is exactly the original launch up to a common phase. Stop at the first success. Missing all $N$ checks has probability $(1-p)^N$. The label remains uniform even given the successful check number. Timing errors may change the retry law since a missed shot away from the peak can leave amplitude on $z$.

With $m=4,w=1$ every bond may be unweighted. Eight choices arrive with probability $8/9$ per attempt, leaving a timeout probability of $1/531441$ after six attempts. With $m=4,w=2$ the first check succeeds with certainty. A different unweighted option is $m=2,w=1$, giving four labels with certainty.

**Eight choices with unit weights and no timeout.** Supply two separately evolving signal factors with $m=2,w=1$ each. At $\tau=\pi/2$ read all four labels on the first and only the side on the second. Applying the factorization twice gives eight uniform pairs even if both book indices and the reference began entangled. This costs a second launch and tensor product evolution. A single signal spread over a direct sum of two books would supply only one active label.

## 3. Record the middle and the return changes

Use two peak waits. Without interruption $U^2e=e$ for each spine, since the three frequencies are $0,\pm\sqrt\lambda$. No recurrence is required elsewhere. Let $P$ project onto all spines and $Q=I-P$. After the first wait retain an orthogonal record of $P$ versus $Q$ without recording which book. After the second wait keep outcome $Q$. The two surviving branches have amplitudes

```math
QUPUe=-q\sqrt p\,s,\qquad QUQUe=+q\sqrt p\,s.
```

The first identity uses $PUe=qe$. The second follows because the sum vanishes. Reading the two distinct middle records in their recording basis now gives a fair bit on success. Together with the final spoke it gives $4m$ equally likely pairs, independent of the residual book and reference. Keeping distinct records is essential. Erasing their distinction coherently before the return can restore cancellation.

The success probability $2p(1-p)$ is $16/81$ for the unweighted four-page book. The perfect one-wait device with $w=2$ never succeeds in this second protocol. A certain middle answer leaves no useful alternative.

## 4. Perfect counts can hide a leak

Give both spokes meeting neighbour $j$ conductance $g_j$. The reduction still works with $m$ replaced in the couplings by $G=\sum_jg_j$ and $s$ weighted by $\sqrt{g_j}$ with normalization $\sqrt{2G}$. Each side of neighbour $j$ now has conditional probability $g_j/(2G)$.

Take four equally likely books with their indices known to the reference. In book $r$ give neighbour $r$ conductance 3 and all others 1, with $w=1$. All have $G=6$ and peak success $3/4$. The eight label frequencies averaged over books are exactly uniform. Yet the reference can predict the neighbour with probability $1/2$ instead of $1/4$. The joint total variation distance from independent uniform labels and books is $1/4$, obtained by summing the absolute deviations of the four neighbour probabilities and dividing by two. **The side bit survives.** At every neighbour the two side amplitudes are opposite, even for a coherent superposition over books. The side factors out and remains fair and independent of neighbour, book and reference. That bit alone suffices for the paired test in [Reach](Reach.md).

## 5. Physical scope and checks

The apparatus needs a prepared launch subspace, a timer, a trusted coarse projection on retries, a specified readout and protected routing after the choice. The middle-record version also needs a blank record and coherent evolution within each recorded branch. Declare a timeout rule before collecting data. Independence here concerns the reference at generation. Later leakage, extra access to the label and selecting trials by their eventual hits can defeat an experiment.

[The code](book.py) diagonalizes a 59-coordinate incidence matrix with four books sharing all four neighbours and an asymmetric exterior. It checks the full maps from the spine subspace, repeated misses, both return branches and the hidden leak. [The numerical checks](book.txt) accompany a paper proof. They are model calculations.

For related theory of antisymmetric states see [Chen and Godsil on Laplacian pair transfer](https://arxiv.org/abs/1906.01591) and [Pal and Mohapatra on isomorphic branches](https://arxiv.org/abs/2402.07078). The calculation here uses the bond-and-site incidence Hamiltonian and specified records.

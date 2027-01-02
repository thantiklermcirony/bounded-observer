# A letter can carry its own reference

**R563 · Finite conditional theorem · Written proof for review**  
[Exact checks](clock.py) · [Transcript](clock.txt)

Take the [R562 setting](../Draft-R562/Route.md). Assume the full timed alphabet works. In coordinated site bases every edge sends $|a\rangle$ to a phase times $|\sigma a\rangle$, where $\sigma$ has $s$ swaps and $f=q-2s$ fixed points. Each swap joins distinct joint characters of the even return group. A receiver sees just the endpoint. One carrier alone transmits at most $q-s$ letters without error.

**Result.** If $s>0$, exactly one extra passive copy of the same carrier suffices and is necessary to recover all $q$ classical letters on a shared route. Its input can be completely unknown, even maximally mixed. This requires a joint reversible encoding and a joint endpoint measurement. The extra carrier has the same edge dynamics as the first, with no clock updates, initialization signal or observations during the walk. The cost includes a second distinguishable carrier, the ability to route the two together, basis calibration and the endpoint operations. If $s=0$ the original carrier suffices.

## 1. Where the clock sits

Choose any exchanged pair $c_0,c_1$. In the site bases its span is transported edge by edge, with a flip on every step. A carrier started at $c_0$ reads out parity exactly. Two active auxiliary levels are minimal for this task since opposite parities return to the same site and require orthogonal reports. A one-dimensional passive factor also cannot restore the full alphabet, since multiplying single-carrier transports by scalars leaves their invariant subspaces unchanged.

Even an unknown state confined to that pair suffices. Use the reversible operation

$$
|a,c_j\rangle \mapsto |\sigma^j a,c_j\rangle
$$

both before and after the journey in the local bases. If the two paths have parities $p,t$, the output letter is $\sigma^{p+t} a$ for either $j$, so also for a superposition or mixture. Equal parity suffices here. With a uniform input independent of paths the error is exactly $(2s/q)\Pr[p\ne t]$. For the maximally mixed pair the second carrier by itself reports no parity. The comparison does the work.

Restriction to this pair costs preparation when $q>2$. We can remove that restriction.

**Price of a separately readable clock.** Suppose instead that the auxiliary alone must report parity for every journey from a fixed source. For $s>0$ let $A$ be one odd return. On each fixed joint eigenspace $F$ of even returns, $A^2$ is scalar. Divide $`A|_F`$ by a square root of that scalar and denote the multiplicities of its signs by $m_F^+,m_F^-$. The largest possible rank of an initial clock state is

$$
t_{\max}=s+\sum_F\min(m_F^+,m_F^-)\le q/2.
$$

Indeed the span $K$ of the even return images of its support must satisfy $K\perp AK$. This condition suffices by comparison with a tree path. The space $K$ decomposes across even joint eigenspaces. On each exchanged pair of dimension $m+m$ at most $m$ dimensions fit, attained by using one side. On a fixed space both sign projections must be injective on $K\cap F$, since a vector with only one sign cannot be orthogonal to its own image. Equal superpositions of disjoint opposite-sign pairs attain the smaller multiplicity. The largest attainable entropy of such an initial clock is therefore $\log_2 t_{\max}$ bits, at least one bit below the fully mixed entropy. A reference used only for comparison can avoid this preparation cost.

## 2. The resource counted

Start with one of $q$ orthogonal letters and an arbitrary $b$-dimensional auxiliary state. Apply a fixed unitary on both. No additional storage travels. All allowed path pairs start and finish together and admit concatenation and reversal at the source. A route to each site can be travelled by both.

**Packing criterion.** Exact endpoint recovery for any auxiliary input is equivalent to a decomposition into $q$ orthogonal subspaces of dimension $b$ invariant under the joint return group. Indeed a maximally mixed auxiliary gives rank $b$ for each encoded letter. At the root the spans of its supports after all returns must be mutually orthogonal by perfect discrimination. The empty walk already fills $qb$ dimensions, so every such span is exactly its initial support. Conversely rotate the standard letter sectors onto these subspaces. Undo a chosen common tree transport at each endpoint, then undo the encoding and read the letter. Every relative transport is a joint return. This works for every auxiliary state and places no requirement on its final state.

Equivalently, pack irreducible dimensions with multiplicities into $q$ bins of size $b$. Finite unitary actions split orthogonally by taking invariant complements. Multiplicities are intrinsic since the dimension of intertwiners from any irreducible counts its copies by Schur's lemma.

## 3. Shared route, arbitrary second carrier

Set $b=q$, with both copies taking every edge together. Group the product basis at each site as follows.

* Each fixed letter $a$ gets its whole row $|a,b'\rangle$.
* For each exchanged pair $u,v$, the two rows split into $q$ planes spanned by $|u,b'\rangle,|v,\sigma b'\rangle$. Each plane travels intact. For even $q$, give half the planes to each letter.
* For odd $q$, split the plane with $b'=v$ into the two rays $|u,v\rangle\pm|v,u\rangle$. Both terms acquire exactly the same phase product on each edge and exchange places. Each ray therefore travels intact. Give each letter one ray and half the remaining planes.

Every sector now has dimension $q$. This proves the result by the packing criterion. The prescription works from any starting site. When $q$ is odd and $`f^2<q`$, a basis permutation alone cannot work in these coordinates. There are only $f^2$ fixed product labels under the simultaneous odd exchange, and every odd-sized invariant set needs at least one. The coherent split bypasses this obstruction.

## 4. What if paths can differ?

Keep the full unknown second carrier and allow every pair of paths to the same endpoint under the indicated rule. Route choices are classical. Neither path is revealed.

| Path rule | Necessary and sufficient for all $q$ letters |
|---|---|
| Identical path | Always under the timed premise |
| Arbitrary equal lengths, or equal parity | $f^2\ge q(q\bmod 2)$ |
| Arbitrary lengths independently | $f^2\ge q(q\bmod 2)$ and $s^2\le q\lfloor q/4\rfloor$ |

For equal parity the even returns act independently on both coordinates. A simultaneous odd return then exchanges each nonfixed ordered pair with its partner. Each such plane is irreducible since at least one exchanged coordinate has distinct even characters, isolating both lines, and the odd return transposes them. The $f^2$ remaining lines are invariant. Equal lengths generate precisely the same return action by padding with backtracks. Thus each odd bin needs a line and all other spaces fit in pairs. If there are no odd returns, $s=0$ and all lines work.

Independent lengths allow the two odd exchanges separately. The same character argument isolates all lines in each orbit and transitivity forces irreducibility. There are $f^2$ lines, $2fs$ planes and $s^2$ four-dimensional blocks. Each bin can take at most $\lfloor q/4\rfloor$ large blocks. Distribute these first if possible. The remaining number of two-dimensional slots is $(q^2-4s^2-q(q\bmod2))/2$, enough for $2fs$ planes exactly when the line bound holds. Fill the remainder with lines.

For $q=3,s=1$, append one trivial level to the two-letter triangle example of R562. The same route succeeds while equal lengths alone fail with the unrestricted auxiliary. For $q=4,s=2$ even independent lengths work. For $q=6,s=3$ they fail. These are exact statements about classical readability under specified control resources. They establish neither quantum state protection nor the physical availability of common routing or a mechanism selecting the timed premise.

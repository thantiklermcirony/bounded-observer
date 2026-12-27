# Can short records determine the whole stationary emitter?

R287 · 27 December 2026 UTC · Conditional internal classification · [Guide](README.md) · [Output-only argument](Records.md)

The R286 return theorem assumed one internal state per charge and equal amplitudes on all short walks with matching endpoints. Here is a route to replace both by tests on released cells. This concerns what a device sends. No blank-emission test identifies its response to arbitrary incoming fields. See the 11-phase counterexample in R286.

## Model and accessible comparisons

Assume a fixed finite-dimensional isometry per contact, from the store to the store and one emitted cell. It conserves charge given the fresh unit input. No hidden environment leaves. Call the four store matrices H, J, A and B for the letters h=01, k=10, u=00, d=11. The first two preserve store charge, A raises by one, B lowers by one. Each charge may have arbitrarily large finite degeneracy. The charge diameter is at most the integer S. Let the source be in a stationary density matrix. Allow initial charge coherence. For this proof dephase the stationary density in charge. Covariance makes the result stationary, and all the tests preserve charge. Positivity implies its support contains the original support.

For two words v,w of equal length and charge measure the projector onto $(|v\rangle-|w\rangle)/\sqrt{2}$ on the released cells. This uses coherence inside a single sector. Test the following pairs, in physical time order.

* h versus k.
* hu versus uh, and hd versus dh.
* For j from 1 through S, compare $u^j d^j u$ with $u^j d^{j-1}hh$. Also do the reflected pair with u and d exchanged.

There are $2S+3$ rejection probabilities, on at most $2S+1$ cells. Each pair has equal net displacement and the same running extrema. A wall can never remove only one of them. All vanish on every stationary sine ladder of width at most S. The claim is the converse for the observed process.

## Conclusion under these implementation assumptions

If all tests vanish, on the charge-graded support of that dephased state the isometry is an orthogonal sum of the sine ladders from R286, with sizes $s\le S$, level translations and common phases on each summand. The stationary output is a mixture of their entire word states. No observable access to the summand index is assumed. One further number, the stationary probability of h, is at least $1/(4\lambda_S)$, where $\lambda_s=\cos^2(\pi/(2(s+2)))$. Equality selects the full width S output law at every length. Width zero has its usual two equal holding letters.

## Proof

Restrict to this dephased stationary support. The image of this support under each Kraus matrix stays there, by positivity of the sum in the stationarity identity. It is graded by charge and the stationary density $\rho$ is faithful there. A zero measured probability is the squared Hilbert-Schmidt norm of $(M_v-M_w)\sqrt{\rho}$ divided by two. Thus $J=H$, both shifts commute with H and
$$
 A B^j A^j=H^2 B^{j-1}A^j,\qquad
 B A^j B^j=H^2 A^{j-1}B^j .
$$
Word matrices multiply in reverse time order. This converts the observable tests into exact operator identities without a lower bound on the smallest stationary weight when errors are zero.

H commutes with every Kraus operator K. Hence the unital map $T(X)=\sum_K K^\dagger X K$ fixes H and its adjoint. Expanding $\sum_K(H^\dagger K-K H^\dagger)^\dagger(H^\dagger K-K H^\dagger)$ gives $T(H H^\dagger)-H H^\dagger$. Its stationary trace is zero, hence it vanishes by faithfulness. In particular H is normal and its eigenspaces reduce the other operators. Work on an eigenspace $H=tI$. The eigenprojections commute with charge. The compressed stationary state remains faithful and stationary.

Take the largest s such that $A^s$ or $B^s$ is nonzero on this block. Such s exists, with the zeroth power identity and higher powers vanishing past S. Reflect directions if necessary. Pick a normalized vector $v_0$ of definite charge in the image of $A^s$, so $A v_0=0$. Right multiplying each displayed relation by $A^{s-j}$ gives
$$
 A B^j v_0=t^2 B^{j-1}v_0,\qquad 1\le j\le s .
$$
If t were zero then A would annihilate every $B^j v_0$ through s and the isometry would preserve the norm under every B step. This contradicts $B^{s+1}=0$. Thus t is nonzero. All $v_j=t^{-j} B^j v_0$ for $0\le j\le s$ are nonzero by induction with the relation. They lie at different charges, hence are orthogonal. Each shift takes these vectors to t times its neighbor, or zero at a wall. The isometry applied to each gives

```math
 (|t|^{-2}-2)\|v_j\|^2=\|v_{j-1}\|^2+\|v_{j+1}\|^2
```

with zero exterior. Strict positivity forces the squared norms to be a multiple of the first sine vector. After normalizing each basis vector the columns are precisely those of R286, up to a single common phase.

The span is invariant under every K. For its orthogonal projection P, $T(P)-P$ is positive since $0\le T(P)\le I$ and it equals the identity on the range of P before subtracting P. Its stationary trace is zero, so there is no cross feed from the orthogonal complement. All K reduce the span. Repeat on its complement. This terminates in finite dimension.

Cross terms between different summands vanish when tracing out the store. Return now to the original stationary state. Its compression on any reducing summand is stationary since all store matrices reduce that summand. On a single ladder the density update is similar to the transfer $T$ in [Forecast](Forecast.md) by the invertible map $X\mapsto D X D$ with $D=\mathrm{diag}(\sqrt{v_i})$. The unique eigenvector at eigenvalue one before conjugation represents $\mathrm{diag}(v_i)$. After conjugation this gives $\mathrm{diag}(v_i^2)$, up to the summand weight, including when the original state was coherent. The probabilities of h average $1/(4\lambda_s)$, strictly decreasing with s. Thus the lower endpoint alone selects S. For a stationary output process from a nonstationary finite store, Cesàro averaging its orbit gives a stationary realization with the same emitted marginals for every finite length.

## Checks, failure and follow-up

[peel.py](peel.py) checks mixed ladders in scrambled charge bases, extracts one maximal chain and verifies its coefficients and reduction. The [run](peel.txt) passed 144 examples. A deterministic hidden cycle with S successive upward steps then S downward steps misses every shorter reversal comparison. It is detected at j=S. A stationary mixture with an all-hold ladder can tune the single h rate if the largest comparison is omitted. This does not establish minimality among all conceivable tests.

## Scope

The [observable proof](Records.md) dispenses with the isometry and finite memory assumptions by adding two forbidden-word tests. It also gives a quantitative output bound. That argument does not imply that a nearly passing implementation is close in operator norm to a ladder. A rarely occupied direct summand can behave arbitrarily. Even at zero error, interactions on other inputs remain free.

The fixed-point step above is included explicitly. For comparison, see the general matrix product representation results of [Pérez-García et al.](https://arxiv.org/abs/quant-ph/0608197). This is a mathematical argument with selected Lean checks and numerical examples. No hardware trial has been performed.

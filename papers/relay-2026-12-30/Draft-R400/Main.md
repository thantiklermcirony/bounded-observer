# The information needed before a message exists

**Daniel John Murray · Bounded Observer R400 · 30 December 2026 · Written theorem and constructions**

[Guide](README.md) · [Support and examples](Layers.md) · [Imperfect readings](Margins.md) · [How the pattern is made](Prepare.md) · [Earlier result](../Draft-R399/Message.md)

A communication device can be completely silent when its unused degrees of freedom are random. Give it one bit of order distributed along the route, without knowing which message will be sent, and the same motion can deliver a bit perfectly. Erase any necessary share before the sender decides what to say and the receiver is back to guessing.

The amount of order alone does not settle when the bit can arrive. How much of the route that order covers also matters. We give a joint constraint on preparation, distance, visible frequencies and inspection time. At the joint limit **a receiver's local calibration fixes the whole curve of a communication experiment**. There are examples attaining every permitted intermediate layer count.

## 1. The setting

Take a finite tensor product, a specified decomposition of a fixed Hamiltonian $H$, and units with $\hbar=1$. Every pair of sites in a common interaction term is adjacent. There is a sender region $A$ and a receiver at distance at least $d\ge1$. Let $E$ be everything outside $A$, including the receiver. Write $D_A,D_E$ for dimensions and $\tau$ for normalized trace on the indicated space.

The sender chooses $s=\pm1$ with equal probabilities. The launch state is
$$
     \frac{I+sS}{D_A}\otimes\sigma,\qquad
     S=S^\dagger,\quad S^2=I,\quad\tau_A S=0,\quad F=D_E\sigma .
$$
The background state $\sigma$ is independent of $s$. It can have arbitrary internal correlations. There is one free wait and a fixed local binary read on the receiver, represented by a Hermitian contraction $B$ with effects $(I\pm B)/2$. Put $B(t)=e^{itH}B e^{-itH}$. Define the signed bias and reference bias by
$$
 z(t)=\tau[(S\otimes F)B(t)],\qquad z_0(t)=\tau[(S\otimes I)B(t)].
$$
The success probability is $(1+z)/2$. There is no access to a record of the individual preparation, to the sender's choice, or to intermediate interventions.

The comparison uses the entropy deficit in nats
$$
 J=\tau_E(F\log F)=\log D_E-S_{\rm vN}(\sigma),\quad
 j(q)=\tfrac12[(1+q)\log(1+q)+(1-q)\log(1-q)].
$$
Use $0\log0=0$. Divide by $\log2$ for bits. These are state resources relative to the fully mixed state. Energy, elapsed preparation time, calibration, controller complexity, clean writes and erasure costs are additional questions.

Label each site by its distance from $A$ capped at $d$. Expand the relative density $F$ in product words of identity and traceless local operators. Assume no word with nonzero coefficient occupies more than $r$ distinct positive layers, $1\le r\le d$. The decomposition into identity and traceless subspaces is basis independent within sites. This counts depth of correlation in layers, including the union covered by a single product term. It differs from the number of sites with nonuniform one-site marginals.

## 2. Joint theorem

Suppose $z_0(T)=0$ and $z(T)=q>0$ for an inspection time $T$. Only the chosen read has to be silent on the reference at that time. Stronger silence is attained in the examples.

**Order.** Necessarily $J\ge j(q)$. Equality holds precisely when there is a balanced background sign $Q$ such that
$$
          \boxed{F=I+qQ,\qquad B(T)=S\otimes Q.} \tag{1}
$$
In particular a perfect read at this lowest cost needs exactly one bit of entropy deficit. The receiver observable is then a sign, and the balanced background sign requires an even background dimension.

**Time at minimum order.** Suppose $J=j(q)$. Put $k=2d-r$. Measure the receiver's tracial autocorrelation in separate calibration trials,

```math
 C_B(t)=\tau(B B(t))=\int e^{it\omega}\,d\mu_B(\omega).
```

Let $N_B$ count the distinct frequencies including both signs and any constant, and let $W_B$ be their full span. Then
$$
            \boxed{N_B\ge k+1,\qquad W_B T\ge\pi k.} \tag{2}
$$
The count alone holds for any nonzero signal with the support premise, even without entropy equality. The width assertion here uses the minimum-cost conclusion (1).

**A complete curve.** At minimum order,
$$
                 z(t)-z_0(t)=q C_B(t-T)                 \tag{3}
$$
for every time. With $N_B=k+1$ the reference vanishes at every time. With equality in the width bound it follows in particular that

```math
 C_B(t)=\cos^k\!\left(\frac{\pi t}{2T}\right),\qquad
 z(t)=q\sin^k\!\left(\frac{\pi t}{2T}\right).            \tag{4}
```

This predicts the signed response of the fixed read. Optimizing the read again at each time is a separate experiment. In [one family](Layers.md) the absolute value of (4) is also the optimal bias at a single receiving qubit.

**Loss of a layer.** Under joint entropy and width equality every word of $Q$ occupies exactly $r$ layers. In the fastest case $r=d$, replacing any one complete layer by the fully mixed state while discarding its correlations removes the entire resource. The fixed read is then silent at every time. This statement also holds for any read when the reference is silent for the entire receiver. A layer can contain multiple parallel sites.

## 3. Proof of the order statement

Take the normalized partial trace
$$
 K=\tau_A[(S\otimes I) B(T)]
$$
on $E$. It is Hermitian by cyclicity on $A$, with $\tau_E K=0$, $\tau_E(FK)=q$ and $`\|K\|_{\rm op}\le1`$. For the last fact compress $B(T)$ against a unit vector in $E$, then pair the resulting contraction with $S$ in normalized trace.

Work in any eigenbasis of $F$, writing its eigenvalues as $a_i^2$ with $a_i\ge0$ and the diagonal entries of $K$ as $k_i\in[-1,1]$. Averaging over $i$ uniformly gives
$$
 \mathbb E a_i^2=1,\quad \mathbb E k_i=0,\quad \mathbb E k_i a_i^2=q.
$$
Set $u=(\sqrt{1+q}+\sqrt{1-q})/2$ and $v=(\sqrt{1+q}-\sqrt{1-q})/2$. Then $u^2+v^2=1$, $2uv=q$, $v>0$.

The scalar divergence $x\log(x/y)-x+y$ is at least $(\sqrt{x}-\sqrt y)^2$ by $\log z\le z-1$ applied at $z=\sqrt{y/x}$ and by limits. Pair $x=a_i^2$ with $y=1+q$ and $1-q$ using weights $(1+k_i)/2$ and $(1-k_i)/2$. At $q=1$ the second term has zero weighted input mass for every $i$ by nonnegativity. Averaging gives
$$
 \boxed{J-j(q)\ge
       \mathbb E\big[(a_i-u-v k_i)^2+v^2(1-k_i^2)\big].}       \tag{5}
$$
This is a finite form of the loss in passing from a state to a binary decision. The argument works when $F$ and $K$ do not commute. [Cost.lean](Cost.lean) checks the scalar inequalities, finite sum and row rigidity including the zero-mass endpoint under the displayed input conditions.

At equality each $k_i=\pm1$ and $a_i=u+vk_i$. A Hermitian contraction with such a diagonal acts on each basis vector by the indicated sign, since its column norm is at most one. Hence $K=Q$ is a balanced sign, and $F=I+qQ$. Finally

```math
 \|B(T)-S\otimes K\|_2^2=\|B\|_2^2-\|K\|_2^2
```

with $`\|X\|_2^2=\tau(X^\dagger X)`$. The right side is nonpositive, so (1) follows. Conversely (1) gives the claimed bias, reference and entropy by direct trace. Substituting (1) in $z(t)-z_0(t)$ proves (3).

## 4. Proof of the time and layer statements

By [the layer count](Layers.md), a word with $h$ occupied positive layers, multiplied by the launch sign, has zero inner product with $\mathcal L^n B$ for $n<2d-h$, where $\mathcal L X=[H,X]$. The short reason is that in one nonzero commutator transition at most one layer can change occupancy, and a rising minimum can advance by only one. Twice the minimum plus the number of occupied layers increases by at most one. The initial grade is $1+h$ and the receiver grade is $2d+1$. [Grade.lean](Grade.lean) verifies the finite-set and matrix-power implications under the local transition premise.

The cyclic space generated by $B$ under $\mathcal L$ has dimension $N_B$ because its spectral support is precisely $\mu_B$. All the first $k$ powers, starting at power zero, are orthogonal to $S\otimes F$. If $N_B\le k$ those powers span the orbit, contradicting $q>0$. The same argument with $F=I$ proves $z_0(t)=0$ for every time whenever $N_B\le2d$.

Under (1), $Q=(F-I)/q$ also satisfies the layer condition. Thus $B(T)$ is orthogonal to the first $k$ powers. Apply [R398's width theorem](../Draft-R398/Copies.md) to the self-adjoint operator $-\mathcal L$ restricted to this cyclic space, from the line of $B$ to the line of $B(T)$ with one inspection. The operator-space evolution has the required sign convention. Its spectral width is $W_B$. This proves the second assertion in (2). The equality case of that theorem gives $k+1$ binomially weighted frequencies spaced by $\pi/T$. Since $B$ is Hermitian the measure is symmetric, giving (4) by (3).

For $N_B=k+1$, any word with $`h<r`$ paired with $S$ is orthogonal to at least the first $k+1$ powers. Such a word has zero coefficient in $Q$ by (1). If $r=d$ every word contains a traceless contribution on each positive layer, so tracing out a complete layer annihilates $Q$. This proves the erasure statement.

The unassisted case $r=0$ has a different premise. There can be no increase over a silent reference merely by leaving the background tracial. [R399](../Draft-R399/Message.md) gives the $2d$ order for a working unassisted channel. Its exact time result uses perfect transmission. Do not extend (1) to $q=0$.

## 5. What survives outside equality

[Margins](Margins.md) supplies a time-dependent entropy lower bound, a quantitative check of the whole curve, and allowances for preparation and measurement errors. [Layers](Layers.md) constructs equality for every $d,r$ in (2) and shows what independent supplies cost. [Prepare](Prepare.md) bounds the time or circuit depth needed to distribute the order. [The exchange model](Context.md) allows an independent check with a different encoding and demonstrates why reusing a preparation changes the information balance.

[Comparison with a published experiment](Contrast.md) examines only phase measurements. Their parity structure is established spin physics. It is insufficient to establish (1) or the entropy optimum for a blind decoder. The mathematical inputs here include finite quantum theory, the division into parts, a fixed generator and experimental access. The work does not derive those inputs from boundedness, show that a bare entropy deficit selects physical dynamics or constitute independent confirmation of the programme.

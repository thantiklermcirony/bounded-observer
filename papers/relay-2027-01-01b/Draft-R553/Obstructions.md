# How much does the negative reference have to certify?

Use the R552 journey comparisons and normalized bag scores $r(X)=d^{-|X|}S(X)$. Write
$$
 V(Y)=\tfrac12[r(Y+Y)+r(Y+\bar Y)]-r(Y)^2.
$$
For each order, $Q$ is the sum of the entries $S(B_{ij})$ on an ordinary list, including the diagonal. We ask for $Q\ge0$ and $Q(U+W)\le C[Q(U)+Q(W)]$ on all ordinary lists at all orders. A single trace model would give $V=0$ everywhere and allow $C=2$.

Two examples separate the hypotheses. Both use finite cyclic groups with echo given by inversion. Both obey whole reversal, idle scaling, $S(\emptyset)=1$ and $|r|\le1$. Both can agree with genuine traces through any prescribed initial range of orders.

## 1. Without any negative reading, every optimal ceiling above two occurs

Choose $h\ge3$, $d=1$ and $g^2=1$. Count the occurrences $j$ of $g$ in a bag. Given $0<\alpha<1$, set $r=\alpha$ for even $j\ge 2h$ and $r=1$ otherwise. Every packet with fewer than $h$ words passes its duplicate test. A trace would require the one-dimensional $T(g)=1$, which contradicts $r(2h)=\alpha$.

For lists of weights $u,w$ the separate scores are at least $\alpha u^2,\alpha w^2$ and the cross term is at most $uw$. Thus $C=1+1/\alpha$ works. To see sharpness use $m$ journeys with $h$ flips each for $U$, and $m$ journeys with $h+1$ flips each for $W$. Keep endpoints fixed and use pairwise disjoint supports for all $2m$ journeys. The two mean within-list readings are $\alpha+(1-\alpha)/m$ and the mean cross reading is one. The joining ratio tends to $1+1/\alpha$.

## 2. An arbitrarily small duplicate error still matters at a negative reading

Fix any $C>2$, tolerance $\eta>0$, contrast $`0<a<1`$ and integer $L\ge4$. There is a table with the following properties.

* The prescribed $C$ works at every order, while two fails at a finite order.
* Every order through $L$ agrees with a single representation. In particular $V(Y)=0$ for $|Y|\le L/2$.
* Every packet has $0\le V(Y)<\eta$. Some packet $P$ has $r(P)<-a$, and **every** negative packet has strictly positive $V$.
* No single trace representation exists.

The small error here is uniform over packets. Its exact vanishing at a negative reading is the point at issue.

### Construction

Choose an integer $d$ so large that $\delta=2L/d<1$ and $2/(1-\delta)\le C$. Choose $0<\epsilon<\min(\eta/4,(1-a)/4)$. Take a cyclic group of even order $M$ with generator $g$ and $\zeta=\exp(2\pi i/M)$. Use two representations of dimension $d$. The first is trivial and the second sends $g$ to $\mathrm{diag}(1,\ldots,1,\zeta)$. Write

```math
 t_s=1+\frac{\zeta^s-1}{d},\qquad
 u(X)=\mathrm{Re}\,\prod_{g^s\in X}t_s .
```

Let $j(X)$ count nonidentity words after reduction, retaining repetitions. Define

```math
 r(X)=
 \begin{cases}
 u(X) & j(X)\le L,\\
 (1-\epsilon)u(X)+\epsilon & j(X)>L.
 \end{cases}
```

The number of nonidentity words is unchanged by adding idles or taking echoes, and never exceeds the journey order in a comparison. Since $|t_s|\le1$, telescoping gives $|1-u(X)|\le 2j(X)/d$. Thus every bag in the first branch has positive score.

### Control at every order, including arbitrary endpoint permutations

Let $A,H$ be the genuine comparison matrices of the trivial and second representation at the given order. Each is a real Gram matrix by the trace construction, and $A_{ij}=d^{|B_{ij}|}$ is entrywise positive, where $B_{ij}$ denotes the relative cycle bag. Write the new matrix as $K+\Delta$, with $K=(1-\epsilon)H+\epsilon A$. The correction is confined to the first branch and obeys
$$
 |\Delta_{ij}|\le\epsilon\delta A_{ij}.
$$
For nonnegative weights $x,y$, entrywise comparison and the Cauchy–Schwarz inequality for $A$ give
$$
 |\Delta(x,y)|\le\epsilon\delta A(x,y)
 \le\delta\sqrt{K(x,x)K(y,y)}.
$$
Here $K(x,x)\ge\epsilon A(x,x)$ follows from positivity of $H$. Consequently $Q(x)\ge(1-\delta)K(x,x)$, and the cross reading is bounded above by $(1+\delta)\sqrt{Q(x)Q(y)}/(1-\delta)$. Expanding the joined reading now gives the ceiling $2/(1-\delta)$ independently of $\epsilon$ and $M$.

### Negative packet and duplicate errors

The trace product identity for $u$ gives

```math
 V(Y)=
 \begin{cases}
 0 & 2j(Y)\le L,\\
 \epsilon(1-u(Y)^2) & j(Y)\le L<2j(Y),\\
 \epsilon(1-\epsilon)(1-u(Y))^2 & j(Y)>L.
 \end{cases}
```

All three values lie in $[0,4\epsilon]$. For any negative packet the last case applies and the variance is positive.

To obtain the promised contrast, use $n=Md/2$ separate copies of $g$ for $P$. Put $\theta=2\pi/M$. The bound $|e^{ix}-1-ix|\le x^2/2$ and telescoping powers give
$$
 |t_1^n+1|\le n|t_1-e^{i\theta/d}|
 \le \frac{\pi^2(1+1/d)}{M}.
$$
Choose even $M$ with $n>L$ and $\pi^2(1+1/d)/M<(1-a)/2$. Then $r(P)\le-1+\pi^2(1+1/d)/M+2\epsilon<-a$. In particular $V(P)>0$ rules out a trace. The dimension and packet size here may grow with the requested parameters.

### An ordinary comparison witnessing the strict gap above two

Let $Y$ be the singleton $g^{M/2}$, so $u(Y)=1-2/d>0$. For $X=P,Y$ let $L_X$ average $m$ placements of $X$ and $m$ of $\bar X$, using mutually disjoint fresh positions throughout and fixed endpoints. Let $I$ be all idle. Use normalized scores $q=d^{-k}Q$ at this common order $k$. From disjoint placements and the identity for $u$, the cross term of $L_P-r(P)I$ and $L_Y-u(Y)I$ equals
$$
 D=\tfrac12[r(P+Y)+r(P+\bar Y)]-r(P)u(Y)=\epsilon(1-u(Y))>0.
$$
Both mixed bags use the second branch. For either $X$ the centered self score is $V(X)+A_X/m$ with $A_X=[1-r(X+\bar X)]/2$, since the actual diagonal reads one. Set $c=V(P)/D$ and use the two **ordinary** lists
$$
 U=L_P+(cu(Y)-r(P))I,\qquad W=cL_Y.
$$
Then
$$
 2q(U)+2q(W)-q(U+W)=q(U-W)=-V(P)+(A_P+c^2A_Y)/m .
$$
This is strictly negative at a finite $m$. Approximate weights by positive rationals if necessary and clear a common denominator. Hence the optimal ceiling lies in $(2,C]$.

### Numerical scale

At $L=4$, $d=1024$ and $\epsilon=10^{-6}$, the ceiling is at most $256/127$. With $M=4$, the packet of 2048 copies gives $r(P)\approx-0.05656$ and $V(P)\approx1.1163\times10^{-6}$. The displayed comparison first crosses two at $m=571{,}436{,}120$ for these weights. With $M=2048$, the power estimate alone guarantees $r(P)<-0.995$ at 1,048,576 copies. These sizes describe a mathematical construction.

Run `python obstructions.py` for exact checks of the first example and a fourth-root instance of the second. The script checks the compressed finite comparison by rational arithmetic. The all-order bounds are proved above.

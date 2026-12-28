# Fitting the next derivative makes local clock changes depend on order

**R356 · Exact classification in a one-excitation sector**

[The missing diagonal](Sector.md) · [Original clock fit](../Inside-R355/Pace.md) · [A different prescription for internal clocks](Order.md) · [Rational checks](curve.py) · [Results](curve.txt)

A clock fit using only the initial change of every position operator leaves every site energy undetermined. Adding its acceleration fixes the differences of those energies. There is a price. On a loop, changing two rates in opposite orders can give different final energies, even though the hopping amplitudes agree exactly.

**Classification.** On a connected graph the two-stage fit gives order-independent finite rate changes from a specified starting Hamiltonian exactly when both conditions hold.

1. On every edge belonging to any cycle, the two initial site energies are equal.
2. On every triangle the product of hopping amplitudes around the triangle has zero real part.

Consequently the fit is order independent for **every** starting Hamiltonian on a given connected support exactly on trees. Some loop examples pass every pairwise Lie bracket test at launch and still fail for finite changes.

## 1. Specify the measurements and the fit

Work in a finite sector with one basis vector per address. Let $H$ be Hermitian, $h_i=H_{ii}$ and $P_i=|i\rangle\langle i|$. Join $a,b$ when $a\ne b$ and $H_{ab}\ne0$. Take one connected component at a time. A scalar multiple of the identity in it has no effect on these position tests. Fix that freedom by keeping the mean of $h$ fixed, or by fixing one site's value.

The data being fitted are **operators**, the first two derivatives of $e^{itH}P_i e^{-itH}$ at zero. Access to their matrix elements requires sufficiently many preparations or an equivalent reconstruction. A single list of occupation probabilities in one state need not supply them. The following prescription is additional. It uses the ordinary Frobenius norm on the chosen space and treats all sites equally.

Request an infinitesimal log-rate change $q_i$ at site $i$. A uniform multiplication of time by $e^u$ multiplies the first derivative by $e^u$ and the second by $e^{2u}$. Apply these targets separately to each site. Let $\dot H$ denote the generator change, with the dot here differentiating the **rate parameter**.

First minimize $`\sum_i\|[\dot H,P_i]-q_i[H,P_i]\|_F^2`$. The two endpoints of each off-diagonal entry ask for the values $q_a H_{ab}$ and $q_b H_{ab}$. The unique off-diagonal solution is

$$
\dot H_{ab}=a_{ab}H_{ab},\qquad a_{ab}=(q_a+q_b)/2 .
$$

On nonedges the derivative is zero. Hold that optimum fixed. Now choose the free diagonal $v_i=\dot H_{ii}$ to minimize

```math
\mathcal J(v)=\sum_i\|\dot C_i-2q_i C_i\|_F^2,\qquad
C_i=[H,[H,P_i]] .
```

The physical acceleration is $-C_i$, with the common sign irrelevant to the error. Changing the relative priority of the two fits can change the answer.

## 2. An explicit Poisson equation, including triangles

Assign each edge an arbitrary orientation $a\to b$ and put $D_{ab}x=x_a-x_b$. Write $D$ for this incidence matrix, $w_{ab}=|H_{ab}|^2$, $W=\mathrm{diag}(w)$ and $L=D^\mathsf T W D$. Define

$$
T_{ab}=\sum_{c\ne a,b}H_{ac}H_{cb},\qquad
M_{ab}=\Re(\overline{H_{ab}}T_{ab}),\qquad
t_{ab}=M_{ab}/w_{ab}.
$$

The last expression is used only on edges. Each triangle contributes the same real number $\theta_{abc}=\Re(H_{ab}H_{bc}H_{ca})$ to all three of its $M$ values. These quantities are independent of the chosen edge orientations and of local basis phases.

**The fitted diagonal is the weighted projection of a requested edge difference onto actual potential differences.** Define the requested value on each oriented edge by

$$
b_{ab}=a_{ab}(h_a-h_b)-t_{ab}(q_a-q_b).
$$

Then

$$
L v=D^\mathsf T W b,\qquad
\mathcal J(v+u)-\mathcal J(v)=4u^\mathsf T L u
$$

at a minimizer $v$. Connectedness gives uniqueness up to the scalar. Without triangles the second term in $b$ vanishes. For uniform $q_i=c$ the result is $v=ch$ modulo that scalar.

**Proof.** For the $ab$ entry only the requests from $i=a,b$ depend on $v$. Indeed, writing $y=h_a-h_b$ and $z=H_{ab}$, the two entries of $C_a,C_b$ are $T_{ab}-yz$ and $T_{ab}+yz$. For the residuals $R_i=\dot C_i-2q_i C_i$ the sum of these two entries is independent of $v$ and their half-difference is

```math
(R_b-R_a)_{ab}/2=(v_a-v_b-a_{ab}y)z+(q_a-q_b)T_{ab}.
```

Project the last term onto the real line spanned by $z$ in the complex plane. The missing orthogonal part has a fixed cost. The sum-and-difference identity and the conjugate $ba$ entry give $4w_{ab}(D_{ab}v-b_{ab})^2$ plus a constant. Diagonal entries and nonedges introduce no dependence on $v$. Differentiating the sum proves the equation and the exact excess cost.

## 3. The test for an infinitesimal order effect

Reapply the fit to the **current** $H$ at each step. For unit log-rate change at $i$ denote the resulting vector field by $X_i$. Its diagonal part is $f_i=X_i h$. Let $L_i$ be the Laplacian keeping just edges incident to $i$, with their original weights. Let $K$ be the signed Laplacian with weights $M_{ab}$, and $e_i$ the coordinate vector. Then

$$
L f_i=L_i h/2-K e_i .
$$

For distinct $i,j$ write $[X_i,X_j]=X_i X_j-X_j X_i$ on functions. Its off-diagonal action vanishes. Its diagonal action measures the leading difference of performing $i$ then $j$ versus $j$ then $i$, divided by the product of the two small changes. The formula is

$$
L[X_i,X_j]h
=\tfrac32\left(L_j f_i-L_i f_j+2M_{ij}(e_i-e_j)\right)
$$

with $M_{ij}=0$ on a nonedge.

**Proof.** $X_i L=L_i$ and $X_i L_j=X_j L_i$. Each triangle weight scales once under a unit log-rate change at any one of its vertices. In the difference $(X_j K)e_i-(X_i K)e_j$, only triangles containing both $i,j$ survive. Their unit triangle Laplacian applied to $e_i-e_j$ gives $3(e_i-e_j)$. Differentiate the two equations for $f_i,f_j$ and subtract, also differentiating the left-hand $L$. This yields the displayed result.

**Pointwise criterion.** All the brackets vanish at this Hamiltonian if and only if **every** request $b$ from Section 2 is already an exact difference $Dv$. Equivalently, for each vertex $i$, any two neighbours $j,k$ connected by a path avoiding $i$ satisfy

$$
h_j+2t_{ij}=h_k+2t_{ik}.
$$

To prove necessity take coordinate $i$ in the bracket equation for an edge $ij$. Here $`(L_i f_j)_i=(Lf_j)_i=w_{ij}(h_i-h_j)/2+M_{ij}`$. Thus

```math
(f_i)_i-(f_i)_j=(h_i-h_j)/2-t_{ij}.
```

All incident requests for $f_i$ are met. Therefore $L_i f_i=L f_i$. The remaining graph has $(L-L_i)f_i=0$, so $f_i$ is constant on each connected component after removing $i$. This also meets every zero request off the star. Conversely these exact edge differences give $L_j f_i-L_i f_j=-2M_{ij}(e_i-e_j)$ by retaining the one common edge, and zero for a nonedge. The bracket vanishes. Linearity extends the result from the unit requests to all $q$. Existence of the required constants on the components is precisely the neighbour criterion.

Here "exact difference" refers to the real edge requests. The original second-derivative error can still have terms independent of $v$. A vanishing bracket does not promise zero total discrepancy.

## 4. Why the finite criterion is stronger

Let $u_i$ be accumulated log changes. Ask whether **any** finite sequence of local changes with the same totals gives the same Hamiltonian up to the scalar. In fact order independence on a neighbourhood of zero already forces the classification at the start. For every path,

$$
H_{ab}(u)=e^{(u_a+u_b)/2}H_{ab}(0),\qquad
t_{ab}(u)=\sum_{c\ne a,b}e^{u_c}\theta_{abc}(0)/w_{ab}(0).
$$

The off-diagonal solution follows directly from the first fit. The second formula follows by dividing the changed triangle product by the changed edge weight. **Neither endpoint change affects $t_{ab}$.** This cancellation is what lets us test each path through a triangle separately. The graph support is fixed, and the diagonal differential equation remains affine with smooth coefficients along finite rate paths.

If there is a common solution depending only on $u$, every small rectangle at every reachable point must have vanishing bracket. One may construct the solution by composing smooth single-site flows in a fixed order, so mixed derivatives agree. At each point the exact differences from Section 3 give for $y=h_a-h_b$ on an edge

$$
\partial_{u_a}y=y/2-t_{ab},\qquad
\partial_{u_b}y=y/2+t_{ab},\qquad
\partial_{u_c}y=0\quad(c\ne a,b).
$$

The two mixed endpoint derivatives are $y/4-t_{ab}/2$ and $y/4+t_{ab}/2$. Hence $t_{ab}$ vanishes throughout the neighbourhood. Varying each third site's rate separately in the triangle sum forces every individual $\theta_{abc}(0)=0$.

It follows that $y_{ab}(u)=e^{(u_a+u_b)/2}y_{ab}(0)$. The oriented differences must sum to zero around any simple cycle at every $u$. Differentiate that sum at zero with respect to both endpoints of a chosen cycle edge. Only that edge remains, giving $y_{ab}(0)/4=0$ up to orientation. This proves the necessity of both conditions.

Conversely, if both hold, assign each edge exactly this exponential difference. Only bridges, meaning edges whose deletion disconnects the component, can have nonzero differences. All cycle sums vanish. Integrate the differences along paths from a fixed reference vertex to obtain $h(u)$ uniquely up to a common offset. Its derivatives meet every edge request, proving that it is the fitted evolution for all finite changes. Every assignment works on a tree. On any graph containing a cycle, choosing just one unequal pair on the cycle disproves universal order independence.

**Three traps for a local inspection**

* On a triangle-free graph the pointwise test asks that the previous and next values be equal around every cycle. Alternating energies on a square pass. Changing just one rate spoils that agreement in general.
* A unit real triangle with constant site energies also passes the bracket test at launch. Its real loop product is one, so it fails the finite test. Making one hop purely imaginary and its reverse the conjugate changes this conclusion while keeping all three edge weights fixed.
* Even $t_{ab}=0$ on every edge at launch can hide triangles. On six sites take a hub joined by positive unit hops to five leaves. Connect every pair of leaves, using positive unit hops along a pentagon and negative unit hops on its diagonals. Give every site energy zero. Every edge sees two positive and two negative loop products, so the second fit initially gives zero diagonal change for every request. A third site's rate can break the cancellation. All 20 individual loop products violate the finite criterion.

## 5. An exact finite order effect with no triangle

Take a square with unit real hops in cyclic order $0,1,2,3$ and initial $h=(1,0,0,0)$. Multiply the clock rates at zero and one by the same factor $t>0$ in sequence. The two orders have the same final hops. For the gap $h_0-h_1$, the result of changing zero first minus the result of changing one first is

$$
\frac{(\sqrt t-\sqrt{(1+t)/2})(t^{3/2}-1)}{2(t+1)} .
$$

For $t=e^x$ this starts at $3x^2/32$. At $t=49$ the two gaps are $1218/25$ and $1047/25$. A relative site energy can therefore retain a record of the order even though the final hopping intensities cannot.

**Finite calculation.** Orient all edges around the square. Let $y_e$ be their site differences, $\rho_e=1/w_e$ and $S$ the sum of the two incident differences at the site being changed. Let $a$ be the initial sum of the two incident $\rho_e$ and $b$ the sum of the other two. During a change $x$ in that one log rate, the incident resistances become $e^{-x}\rho_e$ and the rest stay fixed. To project the requested edge velocity onto zero-sum differences, subtract the sum of the requests times the current fraction of total resistance on each edge. This is the weighted least-squares projection with the single cycle constraint. It gives

$$
\frac{dS}{dx}=\frac{S}{2}\frac{b}{ae^{-x}+b},\qquad
S_{\rm end}=S_{\rm start}\sqrt{\frac{a+bt}{a+b}},\quad t=e^x.
$$

On incident edges $y_e-(\rho_e/a)S$ multiplies by $\sqrt t$. On other edges subtract $(\rho_e/b)(S_{\rm end}-S_{\rm start})$ from $y_e$. Use the initial resistances for these ratios. At both steps for either ordering $a=b$. Writing $c=\sqrt t$ and $k=\sqrt{(1+t)/2}$, the final gaps are respectively $c^2+c(k-c)/(t+1)$ and $c(k+c)/2+(k-c)(c-1)/(2(t+1))$. Subtraction proves the formula.

## 6. What the result establishes

Run `python curve.py` with the standard library. The [exact replay](curve.txt) uses one seeded assignment on each of the 771 connected labelled simple graph supports of two through five sites. It differentiates the linear systems independently for 7,521 pairs of rate changes, checks the pointwise criterion and evaluates the unreduced objective in 111 cases. It also checks the examples above, including both finite square paths by rational arithmetic.

The curvature here measures a failure of changes in **clock parameters** to commute. It has no immediate identification with the intrinsic curvature of a spatial metric. The finite examples assume a particular sequence of derivative fits and access to the requisite operators. They do not determine which clock prescription a physical observer can implement.

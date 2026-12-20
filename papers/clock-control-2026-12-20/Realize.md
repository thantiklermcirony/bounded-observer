# Which differences can a finite apparatus expose?

[Illustrated guide](When-Matter-Sets-the-Ruler.pdf) · [Arithmetic](Realize.py) · [Results](Realize.txt) · [Lean](Balances.lean) · [The mass classification](HiddenMass.md)

One can write down two lists of journeys that balance in total and yet cannot take place in the proposed order. A particle might have to arrive before it is launched. Or a change of direction might leave an impulse at a switch. This note gives a finite construction with every meeting balanced, using copies of the **same** forward steps. Then we allow bounded errors in position and reaction and see exactly what changes.

## 1. Inputs

Take a finite list of edge types. Edge $i$ advances by $v_i$ in an affine space. Some linear time increases on every step. Its additive load is $b_i$ and its frozen phase is $f_i$. The load can contain energy, momentum, charge and species counts. It need not determine the displacement. Assume the loads and displacements live in finite-dimensional real spaces. A comparison is a finite system of signed integer occupancies $w_i(X)$ on steps from $X$ to $X+v_i$, obeying

$$
 \sum_i b_i [w_i(X)-w_i(X-v_i)]=0
$$

at every event. The signed difference records two nonnegative histories. Assume arbitrary finite replication, common input and output channels at each event, and access to every local exchange of equal loads. Crossings may be routed independently. The result is a kinematic construction. It assumes neither that a coherent switch exists nor that an observer can actually read a phase in a large network. There is no uniform cap on the number of legs.

Use a rational basis of the span **over the rationals** of the listed displacements. Clear a common denominator so each step has integer coordinates $a_i$ in that rescaled basis. Integer combinations of these coordinates have distinct images for distinct lattice points. The rank can exceed the ambient real dimension. The construction takes place in these independent address coordinates. No metric is used.

## 2. From a sum to the actual meetings

**[P] An integer list of signed totals $c_i$ occurs up to a common positive integer multiplier if and only if**

```math
 \sum_i c_i\, b_i\otimes a_i=0 . \tag{1}
```

In (1) take ordinary real matrix entries using the integer addresses $a_i$. For necessity, divide the support into cosets of the address lattice, multiply the balance at each event by its address within its coset, and sum. Common offsets cancel. This is the finite moment identity in [Balances.lean](Balances.lean).

For sufficiency let $U_i$ average a function on the segment from $X$ to $X-a_i$. Start with a compactly supported smooth nonnegative function $\rho$ on address space whose integer translates sum to one. For example convolve a unit cube indicator with a smooth nonnegative bump of integral one. Write

$$
 B=\prod_j U_j\rho,\qquad B_i=\prod_{j\ne i} U_j\rho,\qquad
 D_{a_i}B(X)=B_i(X)-B_i(X-a_i). \tag{2}
$$

The operators commute. The derivative follows by integrating a derivative along one segment. These are the standard operations of [box splines](https://doi.org/10.1007/978-1-4757-2244-4), used here to distribute a list of steps. Every $B_i$ still sums to one on integer points. Put $w_i(X)=c_i B_i(X)$ there. The balance is exactly (1) contracted against the gradient of $B$ at that address. The totals are $c_i$, with no reversed movement.

Only finitely many addresses are used. To pass to whole particles, write the finitely many loads in a basis over the rationals and separate the coefficients. The equations for the weights, including the totals, now have rational coefficients. Keep the zeros from this real solution. Rational elimination gives a rational point arbitrarily close in the remaining affine solution space. Preserve each strict sign and clear denominators. This proves the claim. It gives finite support, not necessarily an economical multiplier. For a bump supported in $[-1,1]^r$ and starting cube $[0,1]^r$, every occupied vertex lies in the coordinate ranges $`[-1+\sum_i\min(0,a_{ik}),\,2+\sum_i\max(0,a_{ik})]`$.

**No missing input.** Split signed edges into positive history P and negative history N with their absolute counts. At each vertex let both receive a common additional input matching the entire outgoing bundle of P, and both send out a common additional output matching the incoming bundle of P. P can pass the two bundles through. N balances by the signed equation. Add short external stubs, distinct channels if needed. The two histories have the same external lines, with all internal steps forward. Selecting a superposition, maintaining coherence and matching control phases are extra physical operations. In particular, the proof does not use negative energy or a free recoil impulse.

**How to search at finite cost.** Restrict origins to a box, solve the rational local balance and total equations there, and increase the box if needed. For (1) a solution exists by the bound. With an independent limit on copies or permitted reactions the conclusion can fail. The [exact program](Realize.py) searches for small witnesses and verifies the incoming and outgoing loads at every occupied address. With steps $(1,k)$, loads $(1,k)$ and four types, a two-layer arrangement uses 36 internal leg copies. With five types and loads $(1,k^2)$ the search unexpectedly found a single-layer arrangement with 540 copies. We dropped an initial guess that both needed more than one layer. The second answer needs several distinct starting sites and many common inputs. Neither copy count is claimed minimal. The program also tests a box too narrow for all the steps and an extra conserved quantity that forbids the requested totals even in unlimited space.

## 3. Which frozen rates are invisible?

**[P] With arbitrary steps and frozen costs linear in duration, passing every finite comparison is equivalent to an additive momentum reassignment over the rationals.** Let a type carry $b_i$ with tangent $u_i$. All positive multiples $\ell u_i$ are available at cost $\ell f_i$, with the same load. There may be infinitely many types, but comparisons remain finite. Use the rational vector space generated by the loads and the real space of displacements regarded first as a rational vector space. Form their tensor product over the rationals, with real scalar multiplication on the displacement slot only.

Take a real linear relation $\sum_i b_i\otimes r_i u_i=0$ with finite support. Make the steps $|r_i|u_i$ and take signs from $r_i$, omitting zeros. Expanding in rational bases of loads and these steps gives (1). Thus a finite comparison exists up to integer multiplication. If every comparison has zero frozen cost then $\sum_i r_i f_i=0$. Consequently $b_i\otimes u_i\mapsto f_i$ gives a well-defined real linear functional on their real span. Extend it to the whole product by a basis. Equivalently,

$$
 f_i=F(b_i)(u_i),\qquad
 F(b+b')=F(b)+F(b') , \tag{3}
$$

where $F(b)$ is a real covector on displacements. Conversely such a map sends each vertex balance to a covector balance. Multiply by the vertex position and sum to prove invisibility. Additivity in the load gives rational linearity only. [HiddenMass](HiddenMass.md) works out that distinction exactly. Knowing how the **observed scalar** varies continuously with direction need not make this **lift** continuous.

## 4. What if positions and reactions have finite precision?

**[P] There is a stronger criterion that forces real bilinearity.** It applies already to the original fixed-step list in section 1. For each formal network attach each true step to nominal start and end events $X_e,Y_e$. Denote its signed integer count by $w_e$, its type by $i(e)$, and its delivery error by $\delta_e=v_{i(e)}-(Y_e-X_e)$. Let $r_X$ be total signed outgoing load minus total signed incoming load at the nominal vertex. Put

```math
 D=R\sum_X\|r_X\|+\sum_e |w_e|\|b_{i(e)}\|\|\delta_e\|,\quad
 R=\max_X\|X-O\|,\quad
 S=\sum_e w_e f_{i(e)} .
```

Use any fixed coordinate norms as error scales, with an arbitrary origin $O$. There is no assigned spacetime metric. Assume the following *uniform* criterion, with one finite $K$ independent of counts and precision,

$$
 |S|\le K D . \tag{4}
$$

These are tests on approximate diagrams. A residual must be measured or paid for. The criterion would follow if every diagram admitted a compensating device, the entire compensated comparison cancelled at frozen order, and the device's extra phase could be bounded by $KD$. Those three statements are physical assumptions. Exact conservation in one device does not imply (4).

The criterion is equivalent to a real bilinear function $L$ such that $f_i=L(b_i,v_i)$. Sufficiency follows by replacing $v_i$ by the nominal displacement plus its error and summing. The nominal contribution is $-\sum_X L(r_X,X-O)$.

For necessity, take any real relation $\sum_i c_i b_i\otimes v_i=0$ in the **ordinary real** tensor product. Repeat (2) in the physical coordinate space with the actual steps $v_i$ and any compact smooth density of integral one. This gives outgoing signed densities $c_i B_i(x)$ with exact balance at every point. Cut a fixed bounding box into cells of diameter at most $\epsilon$. For each type and each ordered pair of cells, integrate its signed density over the starts in the first cell whose ends land in the second. Use one nominal vertex in each cell. Integrated balance is exact at each nominal vertex. Each delivery error is at most $2\epsilon$ and the totals remain $c_i$. Take cells fine enough to preserve forward time on each step.

Multiply the finite array by $N$ and round each entry to an integer. At fixed mesh the residual cost divided by $N$ tends to zero for the first term in $D$. The second term divided by $N$ is bounded in the limit by $`2\epsilon\sum_i |c_i|\|b_i\|`$. The box stays fixed. Divide (4) by $N$, take $N$ to infinity and then $\epsilon$ to zero. We obtain $\sum_i c_i f_i=0$. Hence the cost factors through the real moment map by linear algebra. This is the implication checked abstractly by [Balances.factors](Balances.lean). The geometric construction and limits are written arguments.

The proof also works on an unlimited catalogue by requiring (4) with a possibly different constant for each fixed finite **type list**, uniform in the diagrams built from that list. Every linear relation has finite support. Extension from the span gives a single bilinear map. If $b=(u,q)$ and $v=u$, the result is a symmetric quadratic term in $u$ plus a term linear in $u$ and charge separately. Only the symmetric part of the first matrix is visible. For independent momentum and velocity labels the appropriate result is a bilinear pairing of those two labels. [Rest reversal](Reversal.md) gives additional premises linking them.

**A finite loss test.** For a measured comparison use an independent upper bound $K_0$ on the device cost per unit residual, an upper bound $D_+$ on the total mismatch and an absolute phase error $\sigma$ including field variations, phase unwrapping and control error. A value $|S_{\rm read}|>K_0D_++\sigma$ rejects those joint assumptions. The bound on the apparatus must be known independently. A finite budget cannot demonstrate (4) for every pattern. In particular a limit of near meetings does not turn them into exact collisions of point particles.

The distinction between the exact and robust tests is the main result here. Unlimited precision on **one** geometry and uniform control of **changing** geometries answer different questions.

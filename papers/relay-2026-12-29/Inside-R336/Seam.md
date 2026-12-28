# How many local rankings must one global reading miss?

[Guide](README.md) · [Exact search](seam.py) · [Results](seam.txt)

On the regular $n\times n$ triangular torus, fix a direction that gives a nonzero projection to each of $e,f,f-e$. The flat drawing in the plane then orders the two ends of every edge and all three vertices of every face. Ask how often a single real number assigned to each vertex of the **torus** must disagree with these local comparisons.

For $n\ge3$, the exact minima are simultaneous.

| Comparison | Number tested | Fewest wrong | Smallest possible worst-location error with randomization |
| --- | ---: | ---: | ---: |
| Edge sign | $3n^2$ | $3n$ | $1/n$ |
| Strict face order | $2n^2$ | $4n-2$ | $(2n-1)/n^2$ |
| Middle vertex alone | $2n^2$ | $4n-4$ | $(2n-2)/n^2$ |

A tie fails any required strict comparison. For a lower bound we may refine all ties to a strict total order, since no correct comparison is lost. For the last column the assignment may be random, and an error is judged against the given direction at the specified location. The direction may be known when choosing the assignment.

## Put the direction into the coordinates

Order the three points $0,e,f$ by increasing projection on the plane and take $u,v$ to be the two successive displacements. They form an integer basis of determinant $\pm1$ relative to $e,f$. The three positive directions are $u,v,u+v$. The basis change is invertible modulo $n$.

Call these steps east, north and diagonal. Each face has a prescribed increasing path from $(i,j)$ to $(i+1,j+1)$, going east then north or north then east. All indices are modulo $n$. A descent means the second number on a directed step is smaller than the first. Each of the three directions has $n$ disjoint cycles of length $n$. Every cycle must have a descent, proving the edge lower bound.

## The middle costs almost four times the side length

A prescribed middle is correct precisely when the two short steps of its path are both rising or both descending. When the steps disagree, the central vertex is a local valley or a local peak along that path.

Partition all east and north steps into alternating cycles, always following east with north and north with east. There are $n$ cycles of length $2n$, one for each diagonal class of east-step starting points. Their consecutive step pairs are exactly the $2n^2$ faces. The number of peaks equals the number of valleys on each cycle. Thus the number $M$ of wrong middles is twice the total valley count.

Insert the vertices in increasing order of their numbers. Charge a vertex one unit for each of the two pairs below that has no earlier neighbour.

- Its west and north neighbours.
- Its south and east neighbours.

The charge counts exactly the valleys centred there. It is two for no earlier axial neighbours, one for one earlier axial neighbour and nonnegative otherwise.

To see why many charges are unavoidable, form the connected components of the inserted vertices using **only east and north edges, viewed as undirected**. Give each component the value

$$
\min(n-1,\text{number of occupied rows})+
\min(n-1,\text{number of occupied columns}).
$$

The sum over components can increase by at most the charge at each insertion.

* With no earlier neighbour the new singleton adds two. With one, at most one coordinate is new.
* With earlier neighbours in perpendicular directions both coordinates already occur among the components being joined. Merging projections cannot increase their total capped sizes.
* The remaining case has two opposite earlier neighbours. Suppose they are west and east. If they belong to a single component, its column projection is connected in the cyclic column graph. It either contains the new column or goes all the way around the other side, already covering at least $n-1$ columns. Its row projection already contains the row.
* If those neighbours lie in different components, both components meet the same row. The merged capped row count saves at least one, paying for the possible extra column. Indeed if either count was saturated the other contributed at least one, and otherwise the common row accounts for the saving. The vertical case interchanges rows and columns.

The sum starts at zero and ends at $2(n-1)$. At least that many valleys are necessary, so $M\ge4n-4$.

## Full face orders and simultaneous attainment

Let $H$ count short descents on the whole web. Each short edge belongs to two faces. If a face has $d$ descending short steps then its full-order error indicator is $`(d+\mathbf{1}_{d=1})/2`$. Its middle error indicator is $`\mathbf{1}_{d=1}`$. Summing the first identity gives

$$
F=H+M/2\ge 2n+2n-2=4n-2 .
$$

Use representatives $0,\ldots,n-1$ for both coordinates and set $h(i,j)=ni+j$. East and north each descend once per cycle. Diagonal steps descend exactly where the first coordinate wraps, again once per cycle. Both faces in a square see one short descent per wrapped coordinate. There are $2n-1$ squares with at least one wrap and $2n-2$ with exactly one. Hence all three lower bounds are attained.

Translate the two coordinate cuts uniformly. Every edge and every face of its respective type now has the same error probability, equal to the minimal fraction in the table. No randomization can improve the worst location because the worst probability is at least the mean, and every single assignment obeys the count bounds.

## An observer of one face can miss the entire effect

Suppose in addition that the drawing is equilateral and the direction is uniform around the circle. The six desired orders of any given face are equally likely. Choose the translated assignment just described, also randomizing fairly which of $u,v$ is the leading coordinate in the formula for $h$.

Conditional on the desired face order, its two successive short steps use the leading and trailing coordinates in either order with equal probability. Each coordinate wraps independently with probability $1/n$. These three choices determine the observed permutation **relative to** the desired order. Their distribution is the same for all six desired orders. Applying such a random permutation to a uniform order gives a uniform order again.

Thus every face in isolation has exactly the correct six rank frequencies, while **on each run** at least $4n-2$ faces have the wrong order for the actual direction. Matching single-face distributions and matching a shared direction throughout the web are different tests. The earlier R333 study *What one triangle cannot tell us* used the same height for a different purpose, extremizing a sum of squared local indices. Here the obstruction is the directed wrap along periods.

## A fixed planar record is a stronger demand

The optimal construction above can change its coordinate assignment with the direction. Suppose instead each torus vertex carries a single fixed planar vector and all readings are projections of those same vectors as the direction rotates. Such an assignment cannot have just $3n$ wrong edge signs for almost every direction.

To prove this, choose one directed cycle and restrict directions to the open semicircle where its prescribed step projects positively. The assumed total forces exactly one non-increasing step on this cycle for almost every such direction. The other $n-1$ edges then form a strictly increasing path through all its vertices, so all its record points are distinct. In any interval between projection ties the order must be the cyclic order starting just after the unique descent.

If this starting point changes at a tie, two nonempty consecutive groups exchange order. Every cross-group pair changes comparison simultaneously, forcing all cycle points to have equal projection there. In particular they are collinear. If the points are noncollinear, some pair difference is not parallel to the prescribed step and must change sign inside the semicircle. That would force precisely the forbidden change. Collinear points on a line other than the prescribed direction reverse their whole order inside the semicircle, which cannot preserve cyclic order for $n\ge3$. So the points of every cycle must lie on a line parallel to its prescribed direction.

Take the original $e,f$ coordinates. Parallelism along the two axial families forces the record to be $A_i e+B_j f$ for periodic real sequences $A,B$. Along $f-e$ it then forces $A_i-A_{i-1}=B_{j+1}-B_j$ for every $i,j$. Both differences are constant, hence zero by periodicity. This contradicts distinctness on each cycle.

This last argument excludes exact almost-everywhere attainment with fixed planar records. It supplies no quantitative extra gap above the table for that stricter problem.

## Verification

Run `python -B seam.py` with Python 3.10 or newer. The [script](seam.py) independently minimizes each error count for $n=3,4$ by dynamic programming over subsets of vertices placed in increasing order. Adding a vertex settles every outgoing edge whose head is already present and every face for which this is the second vertex placed. Each complete order is represented by one path through the subsets. For larger examples the script checks the attaining construction directly in the original $e,f,f-e$ coordinates. It checks all translations, both choices of leading coordinate and all six direction sectors at $n=3,4,5$. These finite checks supplement the general written proof.

# Two stationary phase comparisons on a finite interval

**R67 · A projective converse**  
[Exposures and motivation](README.md) · [Lean steps](Ratio.lean) · [R66's linear recurrence](../../../R66/Return/README.md)

### Statement

Let $P$ be continuous strictly increasing on a closed interval of length at least $5h+3k$, where $`0<h\le k`$ and $k/h$ is irrational. For step $d$ form
$$
 \mathcal R_d(s)=
 \frac{[P(s+2d)-P(s)][P(s+3d)-P(s+d)]}
 {[P(s+d)-P(s)][P(s+3d)-P(s+2d)]}.
$$
If $\mathcal R_h$ is a constant above four at **every** fitting start and $\mathcal R_k$ is another constant above four at every fitting start, then
$$
 P(s)=\frac{A e^{2\lambda s}+B}{C e^{2\lambda s}+D},
 \quad \lambda=\mathrm{arcosh}(\sqrt{\mathcal R_h}/2)/h,\qquad
 \mathcal R_k=4\cosh^2(\lambda k).
$$
The denominator does not vanish in the interval. Conversely every strictly increasing profile of this form has the stated stationary readings. We do not claim the interval length is minimal.

For the measured primitive $P'=1/f^2$ this forces $f$ to be a linear combination of $e^{\lambda s}$ and $e^{-\lambda s}$ and the internal curvature to be $-\lambda^2$. Indeed $P'=2\lambda(AD-BC)e^{2\lambda s}/(Ce^{2\lambda s}+D)^2$. The denominator before squaring has fixed sign. A positive continuous $f$ is enough initially. No curvature derivative bound is assumed for the exact conclusion.

### 1. Continue the first recurrence without choosing affine coordinates

Translate the interval to $[0,L]$. Work on the real projective line, so infinity is allowed during the proof. Write $[ij]$ for the determinant of nonzero homogeneous representatives of points $i,j$. The comparison equation is
$$
              [02][13]-\mathcal R_d [01][23]=0. \tag{1}
$$
Rescaling any representative multiplies both terms by the same factor. Given three distinct consecutive points, the equation determines a unique fourth point forward or backward. For example it is linear in the fourth representative and is not identically zero, as seen by setting point 3 equal to point 2. Equivalently one may transform the first three points to any three distinct target points by a unique projective map.

For $d=h,k$ define $r_d>1$ by $\mathcal R_d=(1+r_d)^2/r_d$. The sequence $r_d^n$ solves (1) and all its points are distinct. Hence a sequence starting with three distinct points and obeying (1) is the image of $r_d^n$ under one invertible fractional linear map, for as many steps as are defined.

Extend each $h$-spaced chain in $[0,L]$ in both directions this way. All descriptions agree on shared points by uniqueness. The resulting $P$ is continuous on the line with values in the projective line. To see this, locally choose three consecutive steps strictly inside the given interval, possible for every residue since $L>3h$. Nearby triples remain distinct and their unique fitting projective maps vary continuously. Consequently for every real $s$
$$
              P(s+nh)=M_s(r_h^n),\qquad n\in\mathbb Z ,
$$
where $M_s$ is an invertible fractional linear map. One may recover $M_s$ continuously from the values at $s,s+h,s+2h$.

### 2. Why the second rule survives extension

Take any real $s$. At positions $s+ik+nh$ for $i=0,1,2,3$, homogeneous vectors can be chosen as the four fixed invertible matrices for $M_{s+ik}$ applied to $(z,1)^T$, $z=r_h^n$. Each determinant in (1) is a polynomial of degree at most two in $z$. The defect of the $k$ rule is thus a polynomial of degree at most four.

For each residue $s\in[0,h)$, the five translates $n=0,1,2,3,4$ fit because $L-3k\ge5h$. Thus the defect has five distinct roots and vanishes identically. The length bound includes an extra $h$ for the starting residue. Four step lengths alone would not supply these five tests for every residue. This gives (1) for **all** real starts of a $k$ quartet. The [Lean statements](Ratio.lean) named **wedge** and **five** check the degree and polynomial interpolation steps.

Cross multiplication could in principle have introduced degenerate chains. But every $k$ residue has at least three consecutive values inside the original interval, since $L>3k$. They are distinct by strict increase. Starting there and applying uniqueness forward and backward shows that every $k$ chain in the extension is a genuine image of $r_k^n$, throughout. In particular the fitting maps for the second step also vary continuously.

### 3. Both families have the same endpoints

For $d=h,k$ let $M_{d,s}$ take $1,r_d,r_d^2$ to the three successive $P$ values starting at $s$. Put
$$
          A_d(s)=M_{d,s}(0),\qquad B_d(s)=M_{d,s}(\infty).
$$
These are continuous, distinct at each $s$ and $d$-periodic because $M_{d,s+d}(z)=M_{d,s}(r_d z)$. In any compatible metric on the compact projective line,
$$
 \mathrm{dist}(P(t),B_d(t))\longrightarrow0\quad(t\to+\infty),
 \qquad
 \mathrm{dist}(P(t),A_d(t))\longrightarrow0\quad(t\to-\infty).
$$
This follows uniformly over residues in $[0,d]$ by continuity of the fitting maps acting on the compact projective line, as $r_d^n$ tends to infinity or zero.

Therefore the distance between $B_h(t)$ and $B_k(t)$ tends to zero. Fix any residue $s$ modulo $h$. The sequence $s+nh$ visits a dense set modulo $k$ in every positive tail, by irrationality. Continuity forces every value of $B_k$ to equal $B_h(s)$. Vary $s$. The two functions are the same constant. Using the negative tails shows the analogous assertion for the $A$ endpoints. The constants are distinct.

### 4. Remove the two endpoints

Send the common endpoints to $0,\infty$ by a fixed projective map. Write the transformed function as $U$. It is finite and never zero since $M_{d,s}(1)$ cannot equal either endpoint. The transformed maps fix $0,\infty$ separately so are just nonzero scalar multiplications. Thus
$$
                U(s+h)=r_h U(s),\qquad U(s+k)=r_k U(s).
$$
The function $V(s)=e^{-s\log(r_h)/h}U(s)$ is continuous, nonzero and $h$-periodic. A shift by $k$ multiplies it by $r_k r_h^{-k/h}$. A nonunit positive multiplier would violate boundedness on positive or negative iterates. The multiplier must be one. A continuous function with both incommensurate periods is constant. Undo the fixed projective change of coordinates to obtain the stated formula. Cross-ratio invariance gives the converse.

The continuation outside the experimental interval is a mathematical device. It assumes no physical field exists there. The theorem is a written proof with some formalized steps. It asks for exact comparisons at all fitting starts. Neither a finite apparatus nor a finite data file establishes those premises.

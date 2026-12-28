# Twelve readings that cancel a common change of frame

**Daniel John Murray · The Bounded Observer · R321 · Mathematical proposal for review**

[Guide](README.md) · [Algebra](Rays.lean) · [Time evolution](rays.py) · [Data](rays.txt) · [Range test](rangecheck.txt)

Can a mismatch in direction be removed by changing how the two measurement axes are calibrated? We give a test using four phase patterns, three scalar responses per pattern and a single instrument frame. All four responses can have different unknown positive gains. On a periodic six-by-six array with the ordinary forward curl, the test returns **3**. The corresponding test for a transverse response with a linear phase normal returns **4**. The distinction disappears in the smooth limit.

## 1. What the instrument needs to do

Use the flat free array, with one real electric field, or a selected channel of identical copies at uniform clock rate. The plane of the experiment is the first two axes. Modes are constant on the third. On a square torus of side $L>4$, put $t=2\pi/L$ and make the four phase gradients
$$
 q_1=(t,0),\quad q_2=(0,t),\quad q_3=(t,t),\quad q_4=(t,2t).
$$
These labels use translation steps and the addition of phases. They can be made from two patterns and their products. The construction assumes a calibrated tensor product grid, including where each link centre lies. It cannot derive that grid.

At each mode drive the two in-plane electric components by a real unit-normalized spatial cosine with amplitudes $Ha$. The invertible real two-by-two matrix $H$ is unknown but common. Use the centre of each link to evaluate the cosine. Use the same drive pattern for the scalar readout. For each mode choose $a=(1,0),(0,1),(1,1)$ with the last a coherent sum. The overall gain may differ between modes, but the three drives of a mode must have the stated relative calibration. Zero drive offsets have to be measured and removed.

At time zero start at rest and switch on the term $-\langle j,p\rangle$ in the Hamiltonian, where $p$ is the electric momentum and $j$ is the chosen pattern. With curl $C$, the free equation is $\ddot p=-C^\dagger C(p-j)$. The drive's longitudinal part drops out. For the forward curl in the physical centre convention put $w_i=2\sin(q_i/2)$. On this plane $C^\dagger C$ is $|w|^2$ times the orthogonal projector onto $(-w_2,w_1)$. The reading $\langle j,p(T)\rangle$ is
$$
 \frac{1-\cos(|w|T)}{|w|^2}
 \left[(-w_2,w_1)Ha\right]^2.
$$
Take $T=1/2$ in the direct replay. All four prefactors are positive. If frequencies are unknown use a uniform average from zero to any $T>0$, which replaces the numerator by $1-\sin(|w|T)/(|w|T)>0$ for nonzero $w$. This prevents a blind read exactly at a return. The experiment is linear in the field, quadratic in the applied amplitude, and requires a controlled source and a phase reference.

## 2. Recovering the invariant

The only needed form of each measurement is $g_i(r_i a)^2$ with $g_i>0$ and a nonzero row $r_i$. Write the three numbers as $A_i,B_i,C_i$ and $X_i=(C_i-A_i-B_i)/2$. Then
$$
 D_{ij}=A_i B_j+B_i A_j-2X_iX_j
       =g_i g_j\det(r_i,r_j)^2.
$$
For independent rows $x,y$ proportional to the first two responses, suppose the last two have directions $x+y$ and $x+\lambda y$, with arbitrary positive gains absorbing row scales. The squared cross ratio is
$$
 \boxed{\mathcal W=\frac{D_{14}D_{23}}{D_{13}D_{24}}=\lambda^2.}
$$
Every common invertible recalibration on the right multiplies each determinant by the same factor. None of the four gains remains. If a denominator vanishes, the proposed four distinct response directions have already failed. Tests require nonzero signals, nondegenerate controls and a rank-one quadratic form on each mode. With noisy data these requirements need error bounds.

If the normal is any common nonsingular linear image of the phase label, the two axis rows can be taken with the scales set by that linear map. Thus $\lambda=2$. In the forward curl $\lambda=\sin(t)/\sin(t/2)=2\cos(t/2)$. This gives
$$
 \mathcal W_{\rm linear}=4,\qquad
 \mathcal W_{\rm forward}=4\cos^2(\pi/L).
$$
For $L=6$ the two numbers are 4 and 3. The difference is $4\pi^2/L^2+O(L^{-4})$. This is about the chosen discrete derivative and control convention. It does not test curvature or imply that the physical universe has a six-site period.

Suppose each of the four positive **pair scores** has a relative error at most $\epsilon<1$. Each true witness $w$ gives a reported value between $w((1-\epsilon)/(1+\epsilon))^2$ and $w((1+\epsilon)/(1-\epsilon))^2$. At three percent the top of the lower interval is 3.383 and the bottom of the upper is 3.548, rounded. This is not a tolerance on the twelve raw numbers. Pair scores subtract terms and become poorly conditioned near parallel rows.

## 3. A control that really can defeat the test

For each mode separately replace $H$ by $\mathrm{diag}(w_i/q_i)H$ with the limiting ratio one at zero. On this plane the new response row is proportional to $(-q_2,q_1)H$ by direct multiplication. The statistic becomes 4 on the very same forward grid. This changes the source and its matching detector in a frequency-dependent way. It is not an innocuous rewrite of fixed measurements.

One possible extra requirement is that a translation-invariant recalibration commute with all local scalar modulations of a two-component array of controls registered to common cells. Commuting with each cell indicator makes the map block diagonal in cells. Translation symmetry makes those blocks equal. This suffices to exclude the varying filter on those controls. In applying the argument one must fix the relative centre phases as well. Without a rule tying the controls together, the comparison is underdetermined.

The [direct calculation](rays.py) evolves the curl in real space by an even Taylor series for the forced equation, through degree 28. The operator norm of $T\sqrt{C^\dagger C}$ in this plane is at most $\sqrt2$ for $T=1/2$. The tail on a unit input is bounded by $e^{\sqrt2}(\sqrt2)^{30}/30!$. Independently evaluating the projected response catches phase and transpose errors. All [48 additional random frame checks](rays.txt) include the varying calibration control.

## 4. A finite test against an entire class of stencils

A fixed stencil may imitate the linear response to many orders, as in [the filtered example](Derivative.md). We can still bound the number of experiments needed to disprove **exact** agreement if its support is bounded in advance.

Assume the response row before calibration is proportional to $(-w_2,w_1)$ for a real odd, cubic-equivariant vector symbol with $w(q)=c q+o(|q|)$, $c\ne0$. For component $i$, assume half-integer offsets along $i$ and integer offsets on the other axes. Require a finite trigonometric polynomial, or the same directions after removing a finite nonvanishing common factor. Along $(t,2t,0)$ assume an upper bound $J$ on the harmonic index relative to $t/2$. For a coordinate radius $R$ one may take $J=\lfloor6R\rfloor$, or simply maximize $2|x_1+2x_2|$ on the two supports. Necessarily $J\ge2$.

By reflection and exchange of axes the first three response directions still have the axis and diagonal form, provided the modes respond. The last therefore gives $\mathcal W=(w_2/w_1)^2$ or a degeneracy. Put $x=\cos(t/2)$. The first component on this ray contains only odd-index sines and the second only even-index sines, by the respective offset parities. The identity $\sin(jz)/\sin z=U_{j-1}(\cos z)$, with $U$ the Chebyshev polynomials of the second kind, follows from the sine addition recurrence. Thus
$$
 P(x)=\frac{w_2-2w_1}{\sin(t/2)},\qquad
 P(-x)=-\frac{w_2+2w_1}{\sin(t/2)}
$$
define the same real polynomial of degree at most $J-1$. Linear calibration gives $P(1)=0$ and $P(-1)=-8c\ne0$.

Take $M=J-1$ and a single torus with $L>4M$. For each $l=1,\dots,M$ run the four-mode protocol at $t_l=2\pi l/L$, keeping both components within the first zone. If every test gave 4, at least one of $x_l=\cos(\pi l/L)$ and $-x_l$ would be a root for each $l$. The absolute values are distinct and strictly between zero and one. Counting the endpoint 1 would give $M+1$ roots of a nonzero polynomial of degree at most $M$. Therefore at most $12M$ scalar readings suffice to force a mismatch or a degeneracy. The choice of frame can even change between complete sets of twelve. This conclusion is conditional on the rank-one response law, staggering, symmetry and support bound.

**Conditioning.** At each point choose the sign $z_l=\pm x_l$ giving the smaller absolute polynomial value. Interpolate at $1,z_1,\ldots,z_M$ and evaluate at $-z_l$. The endpoint value vanishes. Put $\rho=\min(|x_i-x_j|,1-x_i,2x_i)$ over the applicable indices with $i\ne j$ in the first term. Each interpolation weight is bounded by $(2/\rho)^M$. A nonzero sample must exist. Hence at some nondegenerate point
$$
 \frac{|\sqrt{\mathcal W}-2|}{\sqrt{\mathcal W}+2}
 =\frac{|P(z_l)|}{|P(-z_l)|}\ \ge\ \frac{(\rho/2)^M}{M},
$$
unless a mode already degenerates. Since $L>4M$, the consecutive cosines have differences at least $1-\cos(\pi/L)\ge2/L^2$. The floor $1/(M L^{2M})$ is conservative. It can be extremely small. The [interpolation check](rangecheck.py) evaluates all sign choices for small $M$ and illustrates this limitation. No claim of resolution at arbitrary precision follows.

[Lean](Rays.lean) proves the algebra from three numbers per row to the invariant, the separation condition on errors and the signed-root obstruction. The derivation of the wave response and the reduction of the stencil to that polynomial are paper arguments.

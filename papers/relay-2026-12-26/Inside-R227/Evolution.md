# From a changing geometry to a stored record and back

**Daniel John Murray · The Bounded Observer · R227 · Coupled example for independent review**

[Guide](README.md) · [General inverse](Pointers.md) · [Stored windows](Windows.md) · [Run](coupled.py) · [Output](coupled.txt) · [Explore](index.html)

Can we run the entire sequence in **one physical model**? Let a set of gravitating waves change a directional expansion. Let the waves operate a counter and write into matter. Allow the material to change the wave equations. Then put the metric aside and reconstruct it from the finished records.

Here is a homogeneous example with a direction-dependent spatial metric. It uses more structure than the general inverse of Pointers, so it can use fewer numerical derivatives. The symmetry and mode pairing are known to the inverse. The expansion history, component amplitudes, spatial wave numbers, densities and numerical values of the metric are withheld.

## 1 · Forward model

Use exactly [Pointers (4)](Pointers.md) with $\kappa=1$, $\Lambda=0$, $\lambda=m=\mu^2=1$, $b=0.3$. Work with a homogeneous three-torus with periodic material labels $y$, zero shift and

```math
 g=dT^2-h_{ab}(T)dy^ady^b,\qquad
 K=\tfrac12 h^{-1}\dot h,\quad \vartheta=\mathrm{tr}\, K,\quad
 n=n_0/\sqrt{\det h}.
```

Here $h$ is a positive spatial matrix and dot denotes proper-time derivative. It can develop off-diagonal entries. The model assumes spatially flat slices. The observer is not given their lengths or angles.

Take two homogeneous real waves $A_0,A_1$ and six pairs
$$
 A_j(T)\big(\cos(k_j\cdot y+\varphi_j),\ \sin(k_j\cdot y+\varphi_j)\big),
 \qquad j=2,\ldots,7.
$$
The forward directions are the three coordinate covectors and their three distinct pairwise sums. The pairing makes the squared field, summed kinetic energy and spatial stress independent of $y$. The total wave momentum vanishes by cancellation within each pair. The fluid force is spatially zero, so $U=\partial_T$ solves the spatial Euler equation. The internal occupations and the gated reference counter are as in [Windows](Windows.md). The local phase histories need not be homogeneous.

With $k_0=k_1=0$, put
$$
 S=\sum_j A_j^2 k_j k_j^T,\qquad
 \rho_{\rm w}=\tfrac12\left(\sum_j\dot A_j^2+
              \mu^2\sum_j A_j^2+\mathrm{tr}(h^{-1}S)\right),
$$
$$
 \rho_{\rm f}=mn+b n^{4/3}+\tfrac12\lambda n\sum_j A_j^2,
 \qquad P_{\rm f}=b n^{4/3}/3 .
$$

The evolution and constraint are

```math
 \begin{aligned}
 \ddot A_j&=-\vartheta\dot A_j-
    (\mu^2+\lambda n+k_j^T h^{-1}k_j)A_j,\\
 \dot h&=2hK,\\
 \dot K&=h^{-1}S-\vartheta K+
  \tfrac12(\rho_{\rm f}-P_{\rm f}+\mu^2\sum_j A_j^2)I,\\
 (\vartheta^2-\mathrm{tr}\,K^2)/2&=\rho_{\rm f}+\rho_{\rm w}.
 \end{aligned} \tag{1}
```

Indeed the only nonzero connection types in this chart are $`\Gamma^T_{ab}=(hK)_{ab}`$ and $`\Gamma^a_{Tb}=K^a{}_b`$. Thus $`\mathrm{Ric}_{TT}=-\dot\vartheta-\mathrm{tr}(K^2)`$ and the spatial Ricci block is $h(\dot K+\vartheta K)$. Trace reversal of the two stresses gives (1). The fluid gains power $\lambda n\sum A_j\dot A_j$ in addition to volume work, with the opposite contribution in the wave energy. The constraints propagate by stress conservation. The chosen momenta are not adjusted at later times.

Set $h(0)=I$, $n_0=1/2$, all $\varphi_j=0.4$, and

```math
 A(0)=(1,0.6,0.4,0.4,0.4,0.4,0.4,0.4),
 \qquad
 \dot A_j/A_j=(0.25,-0.3,0,0,0,0.5,0.5,0.5)_j .
```

Start with $K$ a positive scalar times identity satisfying the last equation of (1). The counter obeys $dt/dT=\lambda A_0^2$. All equations, including the proper time accumulator, can be evolved in $t$ by dividing their right sides by this quantity. Local existence follows from the smooth ordinary differential equation on the positive metric patch with $A_0\ne0$. Continuation to the reported range is checked numerically.

### Why these waves also have full local rank

At a fixed event rotate each pair in component space to put its local phase at zero. This is a row operation on jets at the event. The two homogeneous fields give independent value and time columns since their logarithmic rates differ. The six cosine rows give six independent spatial second derivative forms $k_j k_j^T$ after eliminating the homogeneous columns. The sine rows give six spatial gradient and mixed time derivative columns, with rows proportional to $(k_j,(\dot A_j/A_j)k_j)$. The first three wave numbers are independent, the last three are independent, and their two logarithmic rates differ initially. Hence the full fourteen-row rank of Pointers holds initially and on a short open patch. Choose a patch without field nodes to use signed square roots. The specialized inversion below can work even at nodes of individual pair members.

## 2 · Invert the completed material record

At each material line, convert the final pointer means to phases as in Windows. The phase in a bin is a weighted time integral of the corresponding squared field divided by $A_0^2$. Summing the phases of both members of a pair integrates $f_j^2$ with $f_j=A_j/A_0$. Likewise use the homogeneous comparison pointer for $f_1$. With positive amplitudes take square roots of the bin averages. This step only uses records already written. The comparison uses sufficiently small phases for unambiguous inversion.

**Get spatial directions from the same bins.** The difference divided by the sum of the cosine and sine phases is $D_j(y)=\cos(2k_j\cdot y+2\varphi_j)$ exactly, even for a finite window. Use a line $`y_*`$ with nonzero contrast and six opposite pairs of offsets. Then

```math
 \frac{D_j(y_*+v)+D_j(y_*-v)}{2D_j(y_*)}
   =\cos(2k_j\cdot v).
```

The assumption $|2 k_j\cdot v|<\pi$ excludes spatial aliasing. Squared inverse cosines determine the squared projections. Using 0.4 times the three coordinate displacements and their pairwise sums gives the six entries of $k_j k_j^T$ by polarization. These displacements are in the **labels**. No physical length or spatial scalar product is assumed in this calculation.

**Get the geometry from the time dependence.** Now write $L=dT/dt$ for the lapse, $F=\sqrt{\det h}/L^2$ and $Q=L^2h^{-1}$. In these coordinates the coefficient density of Pointers has $M^{tt}=F$, $M^{ta}=0$, $M^{ab}=-F Q^{ab}$. Primes in the rest of this paper denote counter derivatives. The ratio equations give
$$
 (F f_1')'=0,\qquad
 f_j''+(\log F)' f_j'+(k_j^T Q k_j) f_j=0\quad (j\ge2).
$$
The first integral is nonzero because the two homogeneous modes have nonzero Wronskian initially. Thus
$$
 F=\frac{\text{positive constant}}{|f_1'|},\qquad
 (\log F)'=-\frac{f_1''}{f_1'},\qquad
 k_j^T Q k_j=-\frac{f_j''-f_1'' f_j'/f_1'}{f_j}.
$$
The six recovered dyads give a linear system for the symmetric spatial matrix $Q$. Reject any fit that is not positive definite. Finally
$$
 \boxed{\quad L=F\sqrt{\det Q},\qquad h=L^2Q^{-1}.\quad} \tag{2}
$$
The undetermined constant sets one unit, fixed here by $L(1/8)=1$ for comparison. No input gravitational constant, Einstein acceleration or energy measurement is used in the inverse. These formulas require the stated comoving and wave symmetries. The more general inverse uses a neighbourhood of records.

## 3 · What happened when the script ran

[The program](coupled.py) solves (1) through counter reading 0.8, stores pointer means after the relevant windows close, and reconstructs on $1/8\le t\le5/8$. It checks both time and spatial evolution, the constraint, exchange, and agreement of two integration step limits. It hands the reconstruction the stored means, counter spacing and spatial labels. The known answer is used only for validation. The ratio of final to initial lapse in that interval is approximately **1.2468805**.

| Window spacing | Clean reconstruction | Largest absolute lapse error | Largest error with perturbed means |
| ---: | ---: | ---: | ---: |
| 1/16 | 1.2500380 | 0.0031575 | 0.0033298 |
| 1/32 | 1.2476730 | 0.0007924 | 0.0016852 |
| 1/64 | 1.2470788 | 0.0001983 | 0.0165569 |
| 1/128 | 1.2469301 | 0.0000496 | 0.1369596 |
| 1/256 | 1.2468929 | 0.0000124 | Rejected |

At the last clean setting the largest spatial matrix entry error is about $0.000060$ in the common unit. The final column uses a deterministic disturbance bounded by $10^{-9}$ in each binary mean, an illustrative numerical stress test. At spacing $1/256$ the spatial inverse develops a negative eigenvalue near $-0.382$. Silently projecting this matrix back to positive values would conceal the failure.

**A repair with the existing stored entries.** The bank includes additional margins at both ends. Apply a symmetric triangular average to the recovered squared rates with weights $(k-|j|)/k^2$ for $`|j|<k`$, where $k$ is the ratio of $1/32$ to the window spacing for finer grids. Then differentiate over $k$ grid steps. On this same perturbed $1/256$ bank the largest lapse error is approximately $0.0004354$ and the final ratio is $1.2472996$. This result depends on the chosen perturbation and smoother. It is not a guarantee against every error of that size.

The binary means are ensemble expectations, not single outcomes. The precision used here could require enormous samples. The model contains no instrumentation noise law, no source for all the required independently prepared copies and no demonstrated technology for preparing the fields. What has been tested is the consistency of the forward and inverse dynamics in a controlled example.

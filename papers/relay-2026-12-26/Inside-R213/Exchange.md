# Where the amplified energy comes from

[Guide](README.md) · [Plane pulse](Pulse.md) · [Finite locations](Readout.md)

Take the two-field action of the pulse theorem in three space dimensions. The plane carrier is infinite. The comparison below replaces it by smooth compact data on an ordinary time slice for each finite experiment. Neither an external energy drive nor a negative-energy reservoir is needed.

## 1 · Keeping the entire comparison finite

Write the common laboratory time as $t=\tau(X)$ with spatial coordinates on $\ker\tau$. For a velocity $v$ of the receiving field, normalized by $\tau(v)=1$ and in its closed forward propagation cone, one has

$$
p(v)\ge x-y=\Delta .
$$

Indeed $y\tau+k$ is future null for $Y$ and so nonnegative on that cone. If $\Delta\ge\delta>0$, every backward $Y$ domain from a point $B$ hits the slice $t=-T_0$ at phases at most $p(B)-\delta(t(B)+T_0)$. Choose $T_0$ so this is strictly negative throughout the finite union of the [readout supports](Readout.md). All quantities can be bounded using the displayed root bounds and support sizes. The incident phases there are the ordinary free waves.

Choose initial $Y$ data agreeing with these waves on that compact union of backwards sections, smoothly cut off farther out. In the linear problem the response on all the detectors is exact by finite propagation. Choose initial $X$ data agreeing with the whole incoming profile, including its time derivative, on the larger spatial region that feeds the relevant $Y$ domains. A finite common upper speed in the chosen chart exists because $\tau$ is timelike for both wave operators. A sufficiently large ball on the initial slice therefore suffices. Extend smoothly and cut off. The unperturbed $X$ solution is then exact throughout the region required by the linearized equation. No identification of the fastest cone with the slow one was made. A practical bound on the size of the ball needs a prior speed bound in **all** spatial directions.

For fixed such data and any fixed observation time, the full solutions with seed amplitude $\epsilon$ have the expansions

$$
 X_\epsilon=X_0+O(\epsilon^2),\qquad Y_\epsilon=\epsilon y+O(\epsilon^3).
$$

For clarity, each free constant-coefficient wave equation has bounded evolution over bounded times in $H^s\times H^{s-1}$ for integer $s\ge4$, by a linear change of coordinates or its spatial Fourier oscillator formula. The polynomial nonlinearities are smooth into $H^{s-1}$ by Sobolev multiplication. The integral equation with free evolution is contractive on bounded balls on sufficiently short intervals and differentiable in the data there by the convergent linearized iteration. Cover a compact time interval along the smooth seed-zero solution by finitely many such steps. The symmetry $Y\mapsto-Y$ gives the displayed parity. Constants can grow with duration and aperture. This is a finite-time small-amplitude statement. In particular the normalized average readout error is $O(\epsilon^2)$ for each fixed implementation. No numerical bound on the usable input amplitude is inferred without the corresponding norm estimates.

## 2 · A real transfer in an isolated system

The next experiment uses finite packets in place of point samples. Assume $d>0$ and start in the $Y$ coordinates with $s=p/\sqrt d$ as time. This coordinate is used only to solve the slow linear equation. Its equal-time slices can be null for the fast equation. We impose the joint nonlinear Cauchy data on the original laboratory slices.

Normalize free $Y$ wave amplitudes so an incoming real wave with positive-frequency amplitude $a(\mathbf k)$ has four-momentum $`\int q_{\mathbf k}|a(\mathbf k)|^2\,d^3k`$, in the convention $q_{\mathbf k}(s,\mathbf X)=|\mathbf k|s-\mathbf k\cdot\mathbf X$. A fixed volume normalization can be absorbed into $a$. This formula follows by integrating the free stress on an $s$ slice, or on any spacelike $Y$ slice before the pulse intersects the packet. The associated lab energy is its evaluation on $e$, future timelike for $Y$.

In Fourier coordinates the outgoing positive-frequency amplitudes are

```math
 a_{\rm out}(\mathbf k)=\alpha(k)a(\mathbf k)+\overline{\beta(k)}\,\overline{a(-\mathbf k)},\qquad k=|\mathbf k|.
```

Choose smooth nonzero input supported in a small momentum ball away from zero, disjoint from its negative and on which $\beta\ne0$. Such a ball exists by [the compact support theorem](Pulse.md). The two terms have disjoint supports. The Wronskian identity shows that the change of four-momentum is

```math
 \Delta P_Y=\int (q_{\mathbf k}+q_{-\mathbf k})|\beta(k)|^2 |a(\mathbf k)|^2\,d^3k
 =\frac{p}{\sqrt d}\int 2 k|\beta(k)|^2 |a(\mathbf k)|^2\,d^3k .
```

In particular $\Delta P_Y(e)>0$. A real travelling wave allows independent positive-frequency amplitudes at $\mathbf k$ and $-\mathbf k$. Reality relates positive to negative frequency and does not require the two positive-frequency packets to coincide.

The ideal data on a pre-pulse $s$ slice are Schwartz. Truncate both the real field and its derivative smoothly in space. They converge in $H^1\times L^2$. The linear evolution across the compact time interval is continuous in that norm by the bounded mass term. In the free regions the momentum components are continuous quadratic forms in these data. Thus some compact seed still yields a strictly positive lab energy change $D$. Convergence in position variables avoids any assumption of a uniform bound on $\beta(k)$ at zero.

By finite propagation, the support generated from this compact seed stays in a bounded union of $Y$ causal cones on any bounded time interval. Because $p(v)\ge\Delta>0$ the entire support on sufficiently early and sufficiently late *lab* slices is respectively before and after the pulse. One may move the free input and output data to these lab slices by free evolution. To justify the flux comparison, the support between the early lab slice and the pre-pulse $s$ slice is bounded and lies in the free region wherever the solution is nonzero. The analogous statement holds on the outgoing side. Conservation of the free stress there permits the change of integration surface.

Cut off the initial $X$ data outside the domain needed to reproduce the pulse across the entire intervening $Y$ support. At both endpoints the background vanishes on that support, with a strict margin. The full nonlinear $Y$ support remains in the same bounding domains, since the $Y$ equation is homogeneous in $Y$ with a smooth potential for each solution. Consequently the interaction energy is zero initially and $O(\epsilon^6)$ at the final slice. The exact conserved laboratory energy separates at these endpoints, to the indicated accuracy, into the two free energies plus the interaction. The expansions in §1 give

$$
 \Delta E_Y=\epsilon^2 D+O(\epsilon^4),\qquad
 \Delta E_X=-\epsilon^2 D+O(\epsilon^4),\qquad D>0 .
$$

This is an energy loss for some finite pulses in the coupled classical theory, for sufficiently small nonzero seeds. At precisely zero seed there is no classical loss in this solution. Equating a stimulated transfer with spontaneous decay would be an error.

## 3 · An equivalent stability principle, and its cost

Repeat the same compact profile with disjoint supports along its phase. The sum is still an exact single-field travelling solution. In the faster case normalize positive and negative mode coefficients at the local endpoints of one cell. A traversal followed by a free wait has matrix of the form

```math
\begin{pmatrix}e^{-ikb}&0\\0&e^{ikb}\end{pmatrix}
\begin{pmatrix}A&\bar B\\B&\bar A\end{pmatrix},
\qquad |A|^2-|B|^2=1,\quad |B|=|\beta(k)|.
```

Here $b$ is the free gap in $s$ units. Endpoint conventions can change phases. Fix a nonzero response at $k>0$. One can choose $b\ge0$ so the trace is $2|A|>2$, by adding whole periods as needed. This same gap is used throughout the train. The two eigenvalues are then $|A|\pm |B|$. By continuity the growing one stays above a number $r>1$ on a small momentum ball. The growing eigenvectors can be chosen continuously there since the eigenvalues are distinct. Paired real input packets supported on that ball and its negative can realize such two-component data by assigning the two positive-frequency amplitudes consistently. Their linear response grows at least as $r^N$ in the free energy norm (the square root of energy), for $N$ cells, up to fixed equivalence factors for the choice of lab time. Each finite train admits the compact small-seed approximation in §2.

A different result holds for slower profiles. The whole train is static in a single $Y$ frame. Its linear energy including the nonnegative static potential is conserved in that frame. Asymptotic free input and output energies in lab units are within fixed positive factors of that energy for scattered waves, independent of the number of barriers. In the matched case the transmitted action is only a phase on crossing packets. Therefore within this subclass the following are equivalent for both ordered tests in a direction.

* The two positive front roots agree.
* There is no conjugate pair amplitude in the specified crossing experiments.
* The asymptotic free linear energy gain on crossing packets stays bounded independently of the number of identical disjoint pulses for every fixed profile and fixed spacing, for both orders.

The third statement allows arbitrarily many finite experiments, with energy gain defined relative to the input of the small receiving field. It does not bound the number of pulses or total available energy. In the faster case choosing one profile and one spacing suffices to break it. This is a criterion for **uniform stability against repeated travelling disturbances**. A receiver that tolerates only a fixed number of disturbances need not satisfy it. An unlimited gain in the derivative is consistent with exact total energy conservation for finite amplitudes. It says nothing by itself about loss of a stored bit or the lifetime of a matter species.

[Transfer calculation](train.py) · [Results](train.txt)

## 4 · A direct coupled evolution

[closed.py](closed.py) steps both equations on a periodic line of length 192 in model units. This implements planar data per unit transverse area, or equivalently constant fields on a transverse torus. The initially occupied regions remain away from the numerical seam. Choose $c_X=2$, $c_Y=1$, $\lambda=1$, $p=2t+z$ and

```math
 X_0=\sqrt{2/3}\sin^2(\pi p)\ \ (0<p<1),\qquad X_0=0\text{ outside}.
```

The compact profile is continuously differentiable at its ends. The linear transfer calculation only needs its squared profile integrable. Here $I=1/4$, $s=1/8$, $h=3/8$, testing a gap of at least $1/2$. At $t=-12$ put the seed on $`-14<z<23`$, unattenuated from $-11$ through $22$, moving towards positive $z$. Detectors at $(t,z)=(l,1.5+l)$ with $l=0,1/4,1/2,1,2,4$ have the full required slow domains in that plateau. The fields are evolved to $t=32$ to separate the main outgoing profiles. Two real runs give the complex difference.

With $D_{zz}$ the centered spatial second difference and superscripts denoting time levels, the scheme uses

$$
 D_{tt}X^n=4D_{zz}X^n-\tfrac12 (X^{n+1}+X^{n-1})(Y^n)^2
$$

and the analogous $Y$ equation with unit speed. Both updates are explicit after division by positive diagonal factors. Multiplying by the centered first time difference and summing by parts conserves a discrete energy. At the half-step it contains the squared time increments divided by twice the step squared, the inner product of the two adjacent spatial gradients times half the respective squared speed, and $[(X^{n+1}Y^n)^2+(X^nY^{n+1})^2]/4$, all integrated with the spatial mesh weight. It is a discrete balance, not a continuum error certificate.

[The run](closed.txt) gives 0.6600911 for the largest normalized difference at 64 intervals per unit and input 0.01, compared with 0.6601336 from the independent oscillator. Every individual run transfers energy from $X$ to $Y$ and the change in total discrete energy has magnitude below $10^{-8}$. For the two smallest-amplitude quadratures taken together, the receiving energy gain divided by squared seed amplitude is approximately 0.23568. The tests vary mesh and amplitude separately. The continuum sign argument is §2, independent of these computed values.

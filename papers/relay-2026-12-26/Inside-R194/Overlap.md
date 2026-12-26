# A separate check on a fully specified transition

**R194 · Conditional energy resolution**

[Guide](README.md) · [Lean statements](ContactEnergy.lean) · [Dependency report](ContactEnergy-log.txt) · [Replay](overlap.py)

The [controller test](Main.md) works with one branch and an ordered drop. What if we instead know the complete incoming and outgoing states, but their energies have finite widths? A useful result already exists in [Gordon Fleming's work on a quantum master inequality](https://arxiv.org/abs/physics/0106077). Here we apply it to the problem of comparing the energy accounts of different observers. The inequality is prior work.

Let $H$ be the self-adjoint total Hamiltonian on a finite-dimensional Hilbert space. Include any interaction still present and all sources. Let unit vectors $x,y$ describe the incoming preparation and a specified target. Write $\mu_x=\langle x,Hx\rangle$ and $`\sigma_x=\|(H-\mu_x)x\|`$, and similarly for $y$. A closed isometry $U$ commuting with $H$ preserves both moments. Set $p=|\langle Ux,y\rangle|^2$.

$$
 p\big[(\mu_x-\mu_y)^2+(\sigma_x+\sigma_y)^2\big]
 \le (\sigma_x+\sigma_y)^2 .
$$

To see this put $z=Ux$ and $c=|\langle z,y\rangle|$. Expand the difference of the two mean contributions to the matrix element $\langle z,Hy\rangle$. Each centered vector is orthogonal to its own state, so the other state can be replaced by its orthogonal residual. Both residuals have length $\sqrt{1-c^2}$. Cauchy–Schwarz gives $c|\mu_x-\mu_y|\le(\sigma_x+\sigma_y)\sqrt{1-c^2}$. Square and rearrange. The real and complex calculations, including moment transport, are checked in Lean. For the identity evolution the projection onto the complement of $x$ attains equality. The real case has a separate formal proof.

## What this buys in an autonomous apparatus

Suppose the laboratory assigns free energies $E_x,E_y$ with $|\mu_s-E_s|\le b_s$ and independently bounded widths. Then

$$
 |E_x-E_y|\le b_x+b_y+(\sigma_x+\sigma_y)\sqrt{(1-p)/p}\quad(p>0).
$$

With $H=H_0+V$ and $H_0 x=E_x x$, one has $`(\mu_x-E_x)^2+\sigma_x^2=\|Vx\|^2`$ exactly. Thus an independently measured endpoint residual $`r_x\ge\|Vx\|`$ bounds both contributions together. Using Cauchy–Schwarz on each two-component budget gives $|E_x-E_y|\le (r_x+r_y)/\sqrt p$. The same reasoning applies when the bound is on $`\|(H-E_x)x\|`$ directly. For a packet it must include the packet width. Weak coupling can require long times even on resonance. For the two-level Hamiltonian with diagonal detuning $\delta$ and off-diagonal coupling $g$, the maximum transition probability is $4g^2/(\delta^2+4g^2)$. The first maximum takes time $\pi/\sqrt{\delta^2+4g^2}$ in units with $\hbar=1$.

Consequently if a family of closed protocols has nonvanishing target probability while both endpoint residuals go to zero, the assigned energy imbalance goes to zero. With the same finite set of matched processes in the frame test and a transfer table bounded away from rank loss, the shared-geometry conclusion holds in the limit. This transfers a concrete calibration burden to endpoint isolation, retained probability and stability of the transfer table.

**Do not substitute a coarse click probability for $p$.** The projector for a macroscopic outcome can contain orthogonal states of very different energies. For a subspace outcome of probability $p>0$, the normalized projected output $y$ has the required overlap, but its energy moments must still be independently bounded. A hidden recoil or a clock carrying an energy record can defeat this substitution. The numerical example in [the transcript](overlap.txt) includes that failure.

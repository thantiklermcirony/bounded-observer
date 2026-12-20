# Reading a delayed response without an outside trigger

[Illustrated guide](Clocks-That-Weigh.pdf) · [Two delays](ClockInterval.md) · [Previous clock model](ClockCost.md) · [Checks](Onboard.py) · [Output](Onboard.txt)

One hidden observer in a delay experiment is the person operating the switches. Can the predicted disturbance still be seen if the start time fluctuates and neither operation has an outside trigger?

**[P] Yes in a finite model.** Two finite pointers with independent initial wave packets at a specified relative delay pass two fixed switches. The first acts on a four-state signal. The second writes one bit. A time-independent Hamiltonian runs the entire experiment. Conditional on any common launch offset in a half-unit window, the bit probability at **any** read time from 2.5 to 3 differs by less than 0.0002 from the ideal timed probability. The first pointer never has to reach the second switch. The signal evolves freely between the operations in the comparison dynamics.

With the parameters below each measured contrast in the model exceeds 81 percentage points. Each early difference is below one point. Both later differences exceed 34 points. These are bounds on probabilities, without sampling errors. The device is a finite realization of an approximation to the measurement protocol in [ClockInterval, section 9](ClockInterval.md). Its controls are model inputs. The two shells of the gravity example would need a separate analysis.

## 1. The cost of programming a delay

Suppose two settings differ only by translating the initial program state of one pointer by $a$ under its free Hamiltonian $P$. For each choice of the kick, subsequent evolution and the final binary test are fixed, including the read time. If the response difference between early and late has magnitude at least $h$, the two program states have trace distance at least $h/2$ in the convention of half the trace norm. Indeed at least one of the two probabilities has changed by $h/2$. A common channel followed by an effect cannot distinguish inputs better than their trace distance.

For a pure pointer with finite energy variance this distance is at most $`a\,\Delta P`$. Subtract its mean energy, integrate the derivative of the evolving vector, then bound pure-state trace distance by vector distance. The same estimate holds for a mixed program by applying the translation to a purification. Other parts of the apparatus may be included in that purification if the only change is the specified translation. Thus
$$
 \Delta P\ge \frac{h}{2a}.
$$
For the ideal threshold in (8) of ClockInterval with $\omega=1$, use the direction with the larger later response. Then $h\ge0.326243439-0.01$ and the necessary spread is greater than 0.3019. This is a resource statement about a particular method of changing a delay. Extra classical settings telling the apparatus which answer to give would defeat it.

A related obstruction is immediate. If all interventions commute with a total free Hamiltonian and all the apparatus, including its references, simply evolves under that same generator during the delay, the second effect is constant in the Heisenberg picture. Varying only that wait cannot change any such probability. The internal switches below involve time-independent interactions that need not commute with the **separate** free energies. The total energy is conserved.

## 2. One finite signal and one memory bit

Take $\omega=1$, $a=\pi/6$, $\eta=0.811$, $K=\eta^2$, $R=1-K$, $s=K/2-0.009$ and $\lambda=\arcsin(s/R)/a$. Use the two-mode realization at the end of ClockInterval, with this small extra margin. In the vacuum, code excitation, auxiliary excitation and double occupation basis, the signal Hamiltonian is $H=\mathrm{diag}(0,1,\lambda,1+\lambda)$, with width below 4. The two readers act on columns as follows, with $b=\sqrt R$,

```math
 \begin{aligned}
 A(x,y,z,w)&=(\eta y+bz,\eta x-bw,bx+\eta w,-by+\eta z),\\
 B(x,y,z,w)&=(\eta y-bz,\eta x-bw,-bx-\eta w,-by-\eta z).
 \end{aligned}
```

They are commuting self-adjoint involutions at zero delay. Start in the vacuum with a degenerate bit in state zero. The experiment uses one of two first operations and then a write. A generator $G$ means the operation $e^{-iG}$.

* To test the response, choose $C=A$ or $B$ for the first reader. Take $G_1=\mp\pi C/4$. The other reader $D$ is used for the write with delay $d=a$ or $2a$.
* To calibrate the contrast, use $d=a$ and prepare $(|0\rangle\pm e^{ia}|1\rangle)/\sqrt2$ with $G_1=\pm(\pi/4)i(e^{ia}|1\rangle\langle0|-e^{-ia}|0\rangle\langle1|)$. Either reader can be $D$. The chosen phase compensates the **relative** delay. The vacuum before preparation needs no rotating phase reference.
* Write with $G_2=(\pi/2)(I+D)X_{\rm bit}/2$, where the Pauli flip acts on the bit alone. Only the positive outcome flips the bit. Subsequent free signal evolution leaves the bit probabilities unchanged.

The ideal contrast is 0.811. In either order the difference in bit probabilities for the two kicks is $K\sin d-R\sin(\lambda d)$. Its magnitude at $a$ is 0.009 and at $2a$ it is $K\sqrt3/2-2s\sqrt{1-(s/R)^2}$, between 0.34188 and 0.34190. This nearby device makes room for errors. The parameters attaining the exact lower bound in ClockInterval are slightly different.

## 3. Two moving pointers and a record that can wait

Use a circle of circumference 8 for each pointer, with unit speed, $p_j=-i\partial_{q_j}$ and position measured modulo 8. The circles are internal coordinates. There is no assumption of a spatial distance between the two readers. First use an auxiliary unbounded transport Hamiltonian
$$
 H_\infty=p_1+p_2+H+V,\qquad
 V=g(q_1)G_1+g(q_2)G_2 .
$$
Extend the following functions periodically from $[-4,4]$ with $w=10^{-5}$,

```math
 g(x)=\frac{1+\cos(\pi x/w)}{2w}\,1_{|x|\le w},\qquad
 \chi(x)=\frac{2}{\sqrt{3w}}\cos^2(\pi x/(2w))\,1_{|x|\le w}.
```

The integral of $g$ and the squared norm of $\chi$ are both one. Give the pointers packets $\chi$ centred at $-1-c$ and $-1-c-d$, respectively. Use any common offset $|c|\le1/4$, or a mixture of such placements. For fixed $c$ they are independent. The initial relative setting is a synchronization resource. The pointer Hamiltonians, the switches, the bit and the read window are the same for both delays.

For this auxiliary evolution follow the characteristics $q_j(t)=q_j(0)+t$. At each pair of starting positions the finite system sees two pulses, centred within $w$ of the nominal times $t_1=1+c$, $t_2=1+c+d$. Each pulse has integral one. They never overlap and are complete before 2.5, with no repetition through 3. In the interaction picture replace each conjugated generator by its value at the nominal time. The result is exactly the pulse protocol of section 2. Since $`[H,G]=[H-\mathrm{mid}(\mathrm{spec}\,H),G]`$, the derivative of the conjugated generator has norm at most $`4\|G\|`$. The norm of the change of final vector is at most the integral of the generator difference by unitary variation of constants. Uniformly on these characteristics it is below
$$
 4\cdot 2w\cdot(3\pi/4)=6\pi w .
$$
The nominal probabilities depend only on $d$ because the initial signal is stationary and the final bit commutes with $H$. Since positions are integrated with normalized packet weights, the same vector error bound holds before tracing out the pointers. Up to here the transport generator has no lower bound. The next step is essential.

## 4. A finite positive Hamiltonian

Keep the $2N+1$ Fourier modes $|n|\le N=10^{12}$ on each circle, with frequencies $\pi n/4$. Let $P$ project onto this product and $Q=1-P$. Use the normalized projection of the initial state and the fixed Hamiltonian on that finite space
$$
 H_N=P H_\infty P+(\pi N/2+4/w)I .
$$
This is nonnegative because $`\|V\|<4/w`$ and the sum of the free pointer energies is bounded below by $-\pi N/2$. The constant changes only the overall phase. The norm is bounded by $\pi N+8/w+4$. These large numbers are sufficient resources, with no claim of optimality. Conservation refers to $H_N$ including the interaction. Neither the free pointer energy nor an exact classical trajectory is imposed on the finite solution.

**Projection error.** Write $\Psi(t)$ for the auxiliary solution. We need only a bound on its second derivative in either starting coordinate. In moving coordinates it is the initial pair of packets times the conditional unitary on the signal and bit. For each $j$ the integrals of the norms of the first two derivatives of the generator in that coordinate are at most $4/w$ and $4\pi/w^2$. Indeed $`\|G_j\|<2`$, $\int|g'|=2/w$, $\int|g''|=2\pi/w^2$, and the path covers less than one circle. The unitary derivative is bounded by the first integral. The second derivative is bounded by the second integral plus the square of the first, from the two ordered insertions of the first derivative. Both pulse and packet have continuous first derivative at their edges, so the second derivatives can be taken weakly, or obtained by smooth approximation.

Since $`\|\chi'\|_2\le2/w`$ and $`\|\chi''\|_2\le6/w^2`$, the product rule gives

```math
 \|\partial_{q_j}^2\Psi(t)\|\le(6+16+4\pi+16)/w^2<51/w^2,\qquad
 \|Q\Psi(t)\|\le \frac{102}{(\pi N w/4)^2}=b_N .
```

The last inequality is the sum of two Fourier tail bounds, one for each coordinate. It holds at all times from zero to 3.

After removing the constant phase, compare the finite evolution to $P\Psi(t)$. The initial normalization costs at most $b_N$. The only residual in the projected equation is $PVQ\Psi(t)$ since the free part commutes with $P$. Integrate its norm for at most three units and add the omitted final tail. The full vector discrepancy is at most $(2+12/w)b_N$. Thus the probability error of any final bit outcome against the ideal protocol is bounded by
$$
 6\pi w+(2+12/w)b_N<0.0002 .
$$
Use the trace distance bound for normalized pure states and convexity for mixtures. Taking differences costs less than 0.0004. The indicated contrast and response margins follow. A pointer translated to change $d$ remains a translate after projection and normalization, so the program cost of section 1 applies at a common read time.

## 5. What this removes and what it keeps

No timed intervention is needed between launch and the final read window. The same bit works anywhere in that window even if the common launch time is unknown within its allowance. The program stores the desired relative delay. We still supply the correlated timing convention, the sign choice, switch generators, the signal Hamiltonian and the ability to prepare and retrieve the record. No controller is required to have an exact silent interval. A finite clock need not keep the bit forever. The finite Fourier compression has tails and gives no claim of strict spatial locality.

The four-state example, even with both pointers, assumes ordinary quantum mechanics. The proof compares its output to a specified ideal measurement. It does not force all apparatus to obey that measurement model. A real implementation would also require error bounds for calibration, reset, noise and sampling. [Onboard.py](Onboard.py) computes the binary probabilities, margins and Fourier estimates. It does not allocate the large finite matrices or report observations.

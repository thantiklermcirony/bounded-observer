# When does the observer know it is time to read?

**Daniel John Murray · The Bounded Observer · R236 · An internal time reading**

[Guide](README.md) · [Binary experiment](Record.md) · [Cost](Cost.md)

The main construction measures a relative phase at a prescribed area. Can a third internal degree of freedom tell the observer whether a sample is late enough to use? We can do this within the same energy scale. It costs a prepared clock state and sometimes a discarded run. The result concerns a single joint reading.

## 1 · Include the clock's energy

Use the same carrier, wave family, two detector actions and $b$ packet as in the [binary experiment](Record.md). Introduce one rotor with angle $\chi$ and action density $J$. The carrier coefficient becomes

```math
 e=\underbrace{\tfrac14+\tfrac18(I_1^2+I_2^2)+\tfrac18 J^2}_{e_0(J)}
       +\tfrac\kappa2 I_1^2 y^2.
```

All coefficients are positive and common across the two alternatives. On either detector sector $e_0(1)=1/2$. The new term $J^2/(8bt)$ in the reduced Hamiltonian contributes to the longitudinal expansion. The choice holds the nominal baseline energy fixed by reallocating half the previous internal energy to timing.

Let $\epsilon=1/N^2$. Prepare the reference in a normalized superposition of momentum eigenstates labelled $N^2+j$,

$$
 c_j=N^{-1/2}\cos(\pi j/(2N)),\qquad |j|\le N,
$$

zero elsewhere. Here $J_j=1+\epsilon j$. Normalization follows by summing $\cos^2$ over the range. The contribution to $e_0$ differs from its central value by at most $(2/N+1/N^2)/8$. It changes the scalar part of the bound for the dilation observable in the [main proof](Record.md) by less than $0.3/N$ after integration. For the extended apparatus one can use $9/\sqrt N$ in place of $8/\sqrt N$ in that estimate. The branch phase comparison is unchanged, since the extra term commutes with both wave evolutions, and the proof is uniform in $b$. No conditioning on a precise value of the area momentum is necessary.

## 2 · The angular error of the reference

At fixed $b$ the clock coefficients acquire phase $-\varphi_j$ with

$$
 \varphi_j=\frac{\log t}{8b\epsilon}(1+\epsilon j)^2.
$$

The ideal hand points at $a(t)=\log(t)/4$. The angle measurement is the standard position measurement on a circle. Multiplication by $e^{i\chi}$ shifts momentum by one. For $|j|\le N$,

$$
 |\varphi_{j+1}-\varphi_j-a(t)|
 \le\frac{\log2}{4(1-1/N)}
          \left(\frac1N+\frac{N+1/2}{N^2}\right)
 <0.36/N.
$$

The norm of the difference between the initial coefficient vector and its unit shift is $2\sin(\pi/(4N))\le\pi/(2N)$ by the elementary cosine recurrence with zero endpoints. The triangle inequality therefore gives

```math
 \|(e^{i\chi}-e^{ia(t)})\Psi(t)\|\le2/N.
```

The squared chord distance is at least $4\eta^2/\pi^2$ whenever the circular distance is at least $\eta$, $0<\eta\le\pi$. For the full evolving state, including both wave sectors,

```math
 \Pr(\mathrm{dist}_{\rm circle}(\chi,a(t))\ge\eta)
 \le\frac{\pi^2}{N^2\eta^2}.
```

The estimate survives integrating over $b$ because the measurement leaves $b$ unchanged. The detector sign and reference angle act on different factors. No independence assumption is needed for their joint readout.

## 3 · A single sample at an unknown area

Use the principal angle in $(-\pi,\pi]$. Accept a joint detector and reference sample only if

$$
 \frac{\log(1.9)+\log(1.95)}8\le\chi\le0.25.
$$

Either end of the gap between $a(1.9)$ and $a(1.95)$ is more than $1/320$ from its midpoint, since $\log(39/38)\ge1/39>1/40$. The upper cutoff also has ample margin. Set $q_N=(320\pi/N)^2$. For all areas up to 1.9 the chance of accepting is at most $q_N$, and from 1.95 through 2 the chance of rejecting is at most $q_N$. These statements hold separately for both inputs.

For an explicit performance statement suppose the readout is attempted once at an unknown externally sampled area supported in $[1,2]$, with probability at least $\beta>0$ of falling in $[1.95,2]$ for either input. No distribution within those intervals is required. The attempted time is independent of the measurement noise conditional on the input and the evolution has not been monitored beforehand. The acceptance probability is at least $\beta(1-q_N)$.

At fixed $b$ the reference measurement is independent of the detector given the input and time, because the reference term commutes and its initial state factors. The error estimate for the port in [section 2](Record.md) is uniform in $b$, including before integrating the packet. Thus conditioning on acceptance in the late interval does not degrade that estimate. Including the risk that a sample earlier than 1.9 is mistakenly accepted gives

$$
 \Pr(\text{wrong bit}\mid\text{accepted})\le
 \left(\frac{53}{2\sqrt N}+\frac{\pi}{38}\right)^2
       +\frac{q_N}{\beta(1-q_N)}
$$

when $q_N<1$. At $N=2^{20}$ a uniform area sample gives $\beta=1/20$, acceptance above 0.04999 and conditional error below 0.012. These numbers are deliberately conservative. Rejecting a run does not create another copy of the incident wave.

The reference rotor requires a prepared origin. Its angular concentration at order $1/N$ does not supply the distinct relative rotor calibration of order $1/N^2$ that the binary coherent readout requires.

The broad late interval was chosen for simplicity. The signal error can be made smaller by narrowing the accepted interval toward 2 with increasing $N$, at a cost to acceptance. This experiment supplies a time **label** at readout. It does not implement autonomous stopping, repeated nondestructive sampling, local distribution of the collective phase reference or a clock-independent solution to quantum gravity.

# What has to power a random phase flip?

**Daniel John Murray · Bounded Observer R450 · 30 December 2026 · Written results for review**

[Guide](README.md) · [Energy source](Energy.md) · [Checked inequalities](Detector.lean) · [Numerical tests](detector.txt) · [Earlier pulse experiment](../Draft-R449/Main.md)

R449 distinguished a closed device from fresh phase noise by supplying fast kicks at prescribed times. Here a laboratory is prepared once, runs under one fixed Hamiltonian and is read once. One bit reports whether it has left its starting state. There are no intermediate operations to schedule.

The same sharp worst-case error survives. If the flip process continues unchanged while the detector gap increases, it can raise the detector's mean energy by almost the entire spectral width times the probability of at least one event. A fixed finite energy supply cannot sustain that prediction across the family.

## 1 · What is being compared

Time runs from 0 to 1 and $\hbar=1$. The finite laboratory includes a port qubit and memory, starts independently of the device, and has a fixed Hermitian generator $C$ of spectral half-width at most $A$. A scalar shift is irrelevant. Allow arbitrary laboratory starts and a terminal binary measurement. Count all laboratory levels. Preparation, the decision to read at time one and implementation of the measurement are supplied. There is no locality restriction.

* **Reference.** Between events of a Poisson process with mean $\lambda>0$ per unit time, the laboratory evolves by $C$. Each event applies $Z$ to the port. The rate and kick are assumed unchanged by coupling to the detector. Without a detector this is the [independent phase law](../Draft-R446/Time.md).
* **Closed device.** The generator is $C+H$. The time-independent $H$ acts on port and hidden system, trivially on the pointer. Write $`K=\inf_c\|H-cI\|`$. Use an independent private start, possibly mixed. One device must serve all allowed tests. In the lower bounds its private dimension can be arbitrary with $H$ bounded.

Write $\delta_A$ for the supremum absolute difference in terminal event probabilities for a fixed simulator, and $\delta_\infty=\sup_A\delta_A$. The laboratory can grow across experiments. Its dimension in the construction is $2m$ including the port.

## 2 · The detector

A flip $Z$ interchanges the $X$ eigenstates $|+\rangle,|-\rangle$. Use pointer basis $|j\rangle$ for $`0\le j<m`$ and ready state $u=m^{-1/2}\sum_j|j\rangle$. Choose

```math
 C_+=a(I-|u\rangle\langle u|),\qquad
 C_-=\mathrm{diag}(a+jb)_{j=0}^{m-1},\qquad
 C=|+\rangle\langle+|\otimes C_+ + |-\rangle\langle-|\otimes C_-,
```

with $a,b>0$. The width is $W=a+(m-1)b=2A$. Only the initial state $x=|+,u\rangle$ has energy zero. The readout $Q=I-|x\rangle\langle x|$ commutes with $C$. One flip changes the sign. If the sign changes back, relative phases accumulated on the pointer can still reveal the visit to the minus sector.

## 3 · Closed device

Center $H$ so $`\|H\|=K`$ and leave $C$ with ground energy zero. Extend operators by identities, and purify the initial state to a vector $\psi$ with $C\psi=0$. Since $U=\exp[-it(C+H)]$ commutes with its generator,

```math
 a\|QU\psi\|\le\|CU\psi\|
 \le \|(C+H)\psi\|+\|HU\psi\|\le 2K.
```

The closed departure probability at **any** time is at most $\min(1,4K^2/a^2)$. This uses a bound on the whole hidden generator after centering. [Lean](Detector.lean) checks the norm argument given its stated hypotheses.

## 4 · What a fresh flip leaves behind

Let $P$ be the reference departure probability, $D=1-e^{-\lambda}$, and $q=(1-e^{-2\lambda})/2$ the odd-count probability. We obtain
$$
 \boxed{\left|P-\left(D-\frac{D-q}{m}\right)\right|
 \le \frac{2\pi\lambda q}{mb}.}
$$

With no events the detector stays ready. With an odd number it ends in the minus sector and certainly reports departure. For even $n\ge2$, condition on the event count and times $t_2,\ldots,t_n$. Then $t_1$ is uniform on $[0,t_2]$. Its only relevant effect is evolution in the minus sector for a duration $s=t_2-t_1$. The second flip and remaining evolution map this entire sector unitarily to the plus sector. Thus the return amplitude as a function of $s$ is
$$
 m^{-1/2}\sum_{j=0}^{m-1} c_j e^{-i(a+jb)s},\qquad \sum_j|c_j|^2=1,
$$
where the coefficients are independent of $s$. Its squared modulus averages to $1/m$ over every period $T=2\pi/b$ by orthogonality. The integral over $[0,t_2]$ is between the integrals over the largest whole number of periods contained in that interval and one more full period, by nonnegativity. The average therefore differs from $1/m$ by at most $T/(mt_2)$.

Conditional on $n$, the second order statistic has density $n(n-1)t(1-t)^{n-2}$. Integrating gives $\mathbb E[1/t_2\mid n]=n$. The Poisson-weighted sum of $n$ over positive even counts is $\lambda q$ by shifting the factorial. The probability of a positive even count is $D-q$. This proves the estimate. In particular $P\le D$ because of the zero-event branch.

For **exactly two jumps** the gap density is $2(1-s)$ on $[0,1]$. Direct integration of the Fourier sum gives return probability
$$
 \frac1m+\frac4{m^2}\sum_{j=1}^{m-1}(m-j)\frac{1-\cos(jb)}{(jb)^2}.
$$
At $b=2\pi$ it equals $1/m$ exactly. For four or more jumps the two-sided bound suffices.

## 5 · Sharp error without timed interventions

For any fixed $K$ choose $b=2\pi$, $m=\lfloor\sqrt A\rfloor$ and $a=2A-(m-1)b$ for sufficiently large $A$. Then $a/(2A)\to1$, $P\to D$ and the closed departure probability tends to zero. Conversely the zero simulator agrees with the reference conditional on no jumps for **any** $C$, start and test. Its error never exceeds $D$. Therefore
$$
 \boxed{\inf_{\text{bounded }H,\ \text{launch}}\delta_\infty=1-e^{-\lambda}.}
$$
At $\lambda=1$ the number is **63.21 percentage points**. This is a minimax limit. It is neither the error on every test nor a measured frequency. The detector and its available energy range grow along the sequence.

Let $`K_*(A,\epsilon)`$ be the infimum speed among devices serving the constant laboratories at accuracy $\epsilon$. For $`0<\epsilon<D`$, the same detector forces

```math
 K_*(A,\epsilon)\ge\frac{a}{2}\sqrt{(P-\epsilon)_+},
 \qquad \liminf_{A\to\infty}\frac{K_*(A,\epsilon)}A\ge\sqrt{D-\epsilon}.
```

Here $z_+=\max(z,0)$. Conversely the [R449 generator](../Draft-R449/Grid.md) works for these laboratories as well. Divide time into $n$ equal intervals and apply $\exp(-iC/n)$ before each one after centering $C$. The sum of the control distances from identity is at most $A$. For the same fixed device, the products converge to evolution by $C+H$ by the bounded-operator product formula. For the reference, condition on a path with finitely many jumps. Moving each jump to the end of its cell changes the total evolution by a norm tending to zero, bounded by $2A/n$ per jump. Bounded convergence passes terminal probabilities to the limit. The same error allowance survives since the simulator is independent of the partition. Using the R449 written upper bound for every $\nu>0$ gives

```math
 K_*(A,\epsilon)=O_{\lambda,\epsilon,\nu}((1+A)^{1+\nu}),\qquad
 \lim_{A\to\infty}\frac{\log K_*(A,\epsilon)}{\log A}=1.
```

The upper construction is conditional on the earlier approximation proof. The lower bound and sharp unlimited-budget error above are self-contained. For $\epsilon\ge D$, $H=0$ suffices.

## 6 · Connections and limits

[Marvian and Lidar, Eq. 2](https://arxiv.org/pdf/1505.07850#page=2) give a leakage estimate with interaction and reservoir terms. [Burgarth and collaborators, Theorem 3](https://arxiv.org/pdf/1807.02036#page=9) show persistence of a global purity decay rate in a strong-control limit. [Burgarth, Facchi and Hillier](https://arxiv.org/abs/2010.00279) examine controllability across physical dilations of noise. The question here asks for one finite detector, a return probability, and the energy price of maintaining the stated law across detectors. No priority is claimed.

An apparatus that changes the source spectrum, the effective rate, or the operation applied at an event can invalidate the reference prediction. An unbounded reservoir need not obey the norm estimate. The [energy calculation](Energy.md) states what extra measurements would support a finite exclusion. These results concern a specified pair of dynamical descriptions. They do not derive either dynamics from boundedness or decide which describes nature.

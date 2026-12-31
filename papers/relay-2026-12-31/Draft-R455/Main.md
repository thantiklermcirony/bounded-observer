# The energy behind a directional noise law

**Daniel John Murray · Bounded Observer R455 · 30 December 2026 · Written result for review**

[Guide](README.md) · [Repeated use](Stream.md) · [Contact theorem](../Draft-R454/Main.md) · [Prior work](Context.md)

A decay rule gives a completely randomized system a preferred direction. Change the energy assigned to that direction, keeping the rule fixed. If the system moves uphill, where does the energy come from?

## 1 · One binary question

Use [R454](../Draft-R454/Main.md) with no laboratory memory, port dimension $d$, duration one and $\hbar=1$. Choose $-I\le Z\le I$ and set $C=WZ$, $W>0$. This fits the contact budget. The target starts at $I/d$ and evolves under the fixed additive law $\mathcal L-i[C,\cdot]$. Its final probability for $E=(I+Z)/2$ is $p$. Call the starting probability $q=\mathrm{tr}(E)/d$.

A simulator starts at $\omega=I/d\otimes\rho_B$ under $C+D$, where $D=I\otimes H_B+V$. The maximum energy extractable by a unitary, called ergotropy, is
$$
 \mathcal E_H(\rho)=\mathrm{tr}(H\rho)-\min_U\mathrm{tr}(HU\rho U^\dagger).
$$
Passivity means this vanishes. Write $\mathcal E_B=\mathcal E_{H_B}(\rho_B)$. If the final probability error is at most $\epsilon$, then

```math
 \boxed{2W(p-q-\epsilon)\le\mathcal E_D(\omega)
 \le\mathcal E_B+\mathrm{tr}(\omega V)-\lambda_{\min}(V)
 \le\mathcal E_B+2\|V\|.} \tag{1}
```

The joint quantity $\mathcal E_D$ is unchanged by moving terms between the free source and interaction at fixed sum.

**Proof.** If the simulator gives probability $p'$, its port energy gain is $2W(p'-q)$. Conservation of $C+D$ identifies this with the fall in the mean of $D$, bounded by its ergotropy. The minimum energy on a unitary orbit pairs descending state eigenvalues with ascending energies. Indeed the change of populations between eigenbases is doubly stochastic, and sorting attains the minimum. A uniform port repeats every bath probability $d$ times divided by $d$, and each free bath energy $d$ times. It leaves the free ergotropy exactly unchanged. Bound the final interaction energy below by its smallest eigenvalue.

A stationary launch can still be active. A Gibbs state at nonnegative inverse temperature is passive for its free Hamiltonian. If the joint launch is passive for $D$, a positive left side is impossible at any coupling strength.

## 2 · A finite example

Take unit-rate decay from $|1\rangle$ into $|0\rangle$ and $Z=|0\rangle\langle0|-|1\rangle\langle1|$. The control raises the state into which the rule directs population. Since the input is diagonal, $q=1/2$ and $p=1-e^{-1}/2$ for every $W$. At tolerance 0.10,
$$
 \mathcal E_D\ge 2W((1-e^{-1})/2-0.10)\simeq0.43212056 W .
$$
This is about **21.6% of the imposed energy gap** $2W$. In a real apparatus the decay law could change when the level ordering changes. The calculation does not predict energy creation.

## 3 · Exactly which generators admit an uphill test?

In each orthonormal basis take the classical population matrix $G_{ij}=\langle i|\mathcal L(|j\rangle\langle j|)|i\rangle$. Off-diagonal entries are sums of squared jump entries and columns sum to zero. With $u=(1/d,\ldots,1/d)$ put

```math
 \tau_*=\max_{\text{bases}}\frac12\|e^G u-u\|_1 .
```

The maximum exists by compactness. **$`\tau_*>0`$ holds exactly when $\mathcal L(I)\ne0$.** In the unital case the uniform state stays fixed under all Hamiltonian controls. Conversely diagonalize the nonzero Hermitian $\mathcal L(I)$. Then $Gu\ne0$. For $c>\max_i(-G_{ii})$, $I+G/c$ is stochastic, so $G$ has no nonzero purely imaginary eigenvalues. The entire function $(e^z-1)/z$ extended by one at zero therefore gives an invertible matrix on $G$. Thus $\ker(e^G-I)=\ker G$, and $e^G u\ne u$.

Fix a maximizing basis and set $x=e^G u-u$. Choose distinct levels $z_i\in[-1,1]$ within $\delta$ of $+1$ for $x_i\ge0$ and of $-1$ otherwise, with $0<\delta<1$. Then $`z\cdot x\ge2(1-\delta)\tau_*`$. Use $Z=\mathrm{diag}(z_i)$. Section 4 gives $p-q\to z\cdot x/2$. Apply (1), take the limit inferior with each fixed splitting first, then send $\delta$ to zero. This proves

```math
 \boxed{\liminf_{W\to\infty}\frac{\mathcal E_D(\omega)}{2W}
 \ge [\tau_*-\epsilon]_+.} \tag{2}
```

The same simulator must work over the allowed controls for each budget. It may change with the budget. Equation (2) is a lower certificate. Other energy tests may be stronger.

For $`\epsilon<\tau_*`$, every freely passive source needs $`\|V\|=\Omega(W)`$. With $`\|V\|=o(W)`$ the free source needs $\mathcal E_B=\Omega(W)$. For positive tolerance the [R454 finite construction](../Draft-R454/Main.md) has $K=O(W)$ and $g=O(\sqrt W)$, hence both ergotropies are $O(W)$. One can choose a tighter positive internal tolerance in a strict tail gap. This matches the order for the active source. It says nothing about sufficiency of a given passive implementation.

## 4 · Population limit with an explicit remainder

Let $P$ take the diagonal part, $Q=1-P$, $A=[Z,\cdot]$, $\gamma=\min_{i\ne j}|z_i-z_j|>0$ and $`\ell=\|\mathcal L\|_{2\to2}`$ in Hilbert-Schmidt norm. Write $\rho(t)$ for the target. Since $`\|\rho\|_2\le1`$, $Q\rho(0)=0$ and $A$ is invertible off the diagonal, integration gives

```math
 iWA\int_0^t Q\rho(s)\,ds=\int_0^t Q\mathcal L\rho(s)\,ds-Q\rho(t),\qquad
 \left\|\int_0^t Q\rho(s)\,ds\right\|_2\le(1+\ell)/(W\gamma)
```

for $0\le t\le1$. The population vector $v(t)$ satisfies $`v(t)-u=\int_0^t G v(s)\,ds+e(t)`$ with $`\|e(t)\|_2\le\ell(1+\ell)/(W\gamma)`$. Subtract the equation for $e^{tG}u$ and apply Gronwall with $`\|G\|_2\le\ell`$. The terminal vector error is at most $e^\ell\ell(1+\ell)/(W\gamma)$. The error in the gain $p-q$ is at most $\sqrt d/2$ times this value. We need no uniform gap as $\delta$ goes to zero.

## 5 · Repeated use

For $N$ fresh independent uniform ports let one source encounter each in turn, without reset. Earlier outputs never interact again. Allow correlations with them. Write $V_i$ for the interaction and $\Delta_i$ for the actual gain of port $i$. Each trial conserves its own constant total generator. Summing the changes of the free source yields
$$
 \sum_i\Delta_i\le \mathcal E_B+\sum_i \mathrm{width}(V_i).
$$
Indeed the final mean of the source Hamiltonian $H_B$ is bounded below by its minimum on the global unitary orbit of the original source times all uniform inputs. Sorting again leaves the same passive minimum. If $[V_i,C_i+H_B]=0$ in every trial, omit the last sum. Recharging or external work must be accounted for separately.

Can a device reach this energy bound while also using the minimum possible memory? [Stream](Stream.md) treats fixed diagonal outputs on fresh randomized inputs. [Clock](Clock.md) puts the sequence of interactions under a single constant Hamiltonian, with every input present at launch. Both results concern a narrower comparison than implementing a channel on every input and setting.

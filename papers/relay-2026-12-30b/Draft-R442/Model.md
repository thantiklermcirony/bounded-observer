# A qubit whose most demanding test ends early

**Daniel John Murray · Bounded Observer R442 · Written example for review**

[Device theorem](Main.md) · [Budget threshold](Dual.md) · [Independent calculation](model.py) · [Transcript](model.txt)

A device returns a dephased qubit or raises a persistent warning. At tolerance $1/2$, every preparation has probability at most $1/2$ of staying quiet to the final visit. Yet matching the full flagged record at all prefixes costs about **0.69424 bits per visit** in the limit, counting log dimension of the whole device. The most demanding prefix ends about **72.36%** of the way through. Here both numbers follow from counting binary strings.

## Three regimes

Use the pure private launch, fixed repeated unitary for each horizon, input access, exact warning retention and unconditional error criterion of [Main](Main.md). Both input and output ports are qubits. For $N$ visits choose the quiet maps

```math
K_{i,N}=\sqrt{p_i}\,|i\rangle\langle i|,\qquad
p_i=2^{-d_i/N},\qquad (d_0,d_1)=(1,2).
```

Then $D_N=\mathrm{diag}(1-p_0,1-p_1)$ and $ND_N\to(\ln 2)\mathrm{diag}(1,2)$. Every input has positive warning probability at each finite $N$. The quiet probability per call is at most $p_0$, so even with feedback the all-quiet probability through $N$ is at most $p_0^N=1/2$.

Let $z=\rho_{11}$. The quiet environment matrix is $\mathrm{diag}((1-z)p_0,zp_1)$, including for coherent inputs. In the limit $H(\rho)=h_2(z)$, the binary entropy, and $d(\rho)=1+z$. For $B=-\log_2\epsilon>0$ we must maximize

```math
h_2(z)\min\{1,B/(1+z)\}.
```

Set $\varphi=(1+\sqrt5)/2$, $\gamma=\log_2\varphi$, $`z_*=\varphi^{-2}`$ and $`B_*=1+z_*\simeq1.381966`$. The maximizing prefix fraction $x$, input population $z$ and dimension rate are

| Budget | $x$ | $z$ | $R_\epsilon$ |
|---|---:|---:|---:|
| $`0<B<B_*`$ | $`B/B_*`$ | $`z_*`$ | $\gamma B$ |
| $`B_*\le B<3/2`$ | $1$ | $B-1$ | $h_2(B-1)$ |
| $B\ge3/2$ | $1$ | $1/2$ | $1$ |

Indeed reflecting $z>1/2$ to $1-z$ preserves entropy and reduces cost. On the full-prefix part the entropy increases up to $1/2$. On the shorter-prefix part the derivative of $h_2(z)/(1+z)$ has sign $\log_2((1-z)^2/z)$, which changes from positive to negative at $`z_*`$. Since $`1-z_*=\varphi^{-1}`$, $`h_2(z_*)=\gamma(1+z_*)`$. The formulas agree at the boundaries.

## The scaled finite power sum is exact

For $t>0$, put $a=1/(1+t)$. The power sum in R441 is $(p_0(1-z))^a+(p_1 z)^a$. Its maximum occurs at $z=p_1^{1/t}/(p_0^{1/t}+p_1^{1/t})$ by differentiation and strict concavity. Thus for **every** $N$ and $u>0$,
$$
F_N(t)=t\log_2(p_0^{1/t}+p_1^{1/t}),\qquad
N F_N(u/N)=u\log_2(2^{-1/u}+2^{-2/u}).
$$
Taking the positive part gives $G(u)$ in [Dual](Dual.md). The first regime uses $u=1/\gamma$, where the two weights sum to one. The second uses $1/u=\log_2((1-z)/z)$. In the last regime the infimum is obtained in the limit $u\to\infty$.

## Finite upper and lower bounds by counting

Write $`c(w)=j+\#\{i:w_i=1\}`$ for a binary word of length $j$. Denote the minimum total device dimension by $m_N^\star$. Keep exactly the words with $c(w)\le NB$, so the count at level $j$ is
$$
C_j=\sum_{0\le k\le j,\ j+k\le NB}\binom jk.
$$
Use one quiet label per retained prefix, including the empty word. At the first unaffordable child send its contribution to the parent's red entry. The entry effect is $D_N$ plus the discarded Kraus effects. It has rank two. The orthogonal parent labels and red ages in [Main](Main.md) give a single repeated unitary with
$$
m_N^\star\le U_N=2\sum_{j=0}^N(N-j+1)C_j.
$$
Each quiet label accounts for a two-dimensional port. Each parent needs $N-j$ two-dimensional red slots including its entry.

For any adaptive examiner, removing the scalar factors $\sqrt{p_i}$ gives the ordinary trace-preserving dephasing experiment with the same quiet-path controls. Each original quiet word has that experiment's weight times $2^{-c(w)/N}$. First discarded words are prefix-free, so the ordinary weights sum to at most one. Each factor there is below $\epsilon$. The common retained history and earlier warnings therefore bound full flagged trace distance by $\epsilon$.

For a **lower bound** fix $j$ and take all words of that length with $`c(w)<NB`$. Skip an empty set. Prepare a pure coherent superposition over these words with squared amplitudes $2^{c(w)/N}/Z_j$, where $Z_j$ is their sum of inverse survival factors. Feed the qubits one by one and keep all quiet outputs. This uses external quantum storage allowed by the access model. On the quiet branch the target is diagonal with eigenvalue $1/Z_j$ on every chosen word. The branch is unnormalized. The simulator's accessible state on that branch has rank at most $m_N^\star$ by purification. Testing quiet and the portion of the chosen span orthogonal to the simulator's support gives

```math
m_N^\star\ge
\max_{0\le j\le N}\sum_{k=0}^j\binom jk
\left[1-2^{(j+k)/N-B}\right]_+ .
```

No measurement of a private Kraus label is needed. The input amplitudes compensate for the different survival probabilities.

The [check](model.py) uses the smaller rational lower bound obtained by replacing $1-2^{-v}$ for $v\ge0$ by $\min(v,1)/2$, valid by concavity on $[0,1]$ and monotonicity thereafter. Round the resulting maximum up and include the minimum port dimension two. Call this integer $L_N$. Every retained word of positive length has a parent at least one cost unit below the cutoff. Each such parent contributes at least $1/(2N)$ at its depth, with at most two children. Thus
$$
L_N\le m_N^\star\le U_N\le4N(N+1)(N+2)L_N .
$$

These counts also recover the limiting rate directly. A uniform distribution over the $C_j$ retained words has entropy $\log_2 C_j\le j h_2(\bar z)$, where $\bar z$ is the average fraction of ones. This follows from entropy subadditivity and concavity. Its mean cost satisfies $j(1+\bar z)\le NB$, so $C_j\le2^{NR_\epsilon}$. Conversely, at the maximizing $x,z$ choose $j=\lfloor Nx\rfloor$, $k=\lfloor jz\rfloor$. These words are affordable, and $\log_2\binom jk=N x h_2(z)+o(N)$ by the factorial estimate. The polynomial ratio above gives the same rate for the optimal device.

For $B\le1$ all words of cost at most $M=\lfloor NB\rfloor$ fit within the horizon. Their total number including the empty word is $`\sum_j C_j=\mathrm{Fib}_{M+3}-1`$, with $`\mathrm{Fib}_0=0`$, $`\mathrm{Fib}_1=1`$. Splitting words by final cost one or two gives the Fibonacci recurrence. This explains the golden ratio in this particular example. It comes from the two chosen costs.

## Numerical check

The [transcript](model.txt) gives these brackets at $N=900$, in bits of log dimension per visit.

| $B$ | $\log_2 L_N/N$ | $\log_2 U_N/N$ | Limit |
|---|---:|---:|---:|
| $1$ | 0.678993 | 0.705233 | 0.694242 |
| $7/5$ | 0.955903 | 0.974164 | 0.970951 |
| $8/5$ | 0.995198 | 1.003333 | 1 |

The program uses integer arithmetic for the bounds and directly enumerates the small word sets at $N=12$. It also checks the scaled power sum against its original expression at four horizons. These are synthetic model calculations. They do not estimate a measured warning law.

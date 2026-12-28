# Can the same wave build the mixer?

**R351 · Continuous waiting times and sign flips**  
[Study guide](README.md) · [Earlier network](../Inside-R350/Echo.md) · [Simulation](continuous.py) · [Output](continuous.txt)

A vertex and a bond of the four-site network can be mixed exactly with **twelve waits and sign flips alone**. No change to the generator is needed. The extra input is the ability to choose precise real waiting times. The construction uses the same schedule for all markings.

There is a distinction even when the coupling being mixed is known. With access to a sign change on the entire vertex layer, one finite program can make an exact mixer for any **specified finite family** of possible webs. An interval of unknown site rates can defeat every fixed finite program. A shorter approximate construction works across such intervals, with a bound determined by a small neighbourhood.

## 1. The apparatus

Use a real weighted incidence matrix $B$, a Hamiltonian $H$ and its time evolution

```math
H=\begin{pmatrix}0&B^\top\\B&0\end{pmatrix},
\qquad U(t)=\exp(-itH).
```

Let $e$ be a bond and $h$ an incident vertex. Assume the nonzero magnitude $g=|B_{eh}|$ is known. Write $R_j=I-2|j\rangle\langle j|$. Choose coordinates $(e,h')$ where $`h'=-i\,\mathrm{sign}(B_{eh})h`$. The desired operation is the identity off these coordinates and on them is

```math
M=\frac1{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix}.
```

The coordinate convention is free because the half-period echoes used in R350 act separately on vertices and bonds. The reference always uses the same coordinate in preparation and recombination. There is no physical quarter-turn gate in the schedules below.

All waits are forward. Switching is idealized as instantaneous. A timekeeper, initial preparation, accessible signs, storage and the ability to select the contact are inputs. Bounds count **sign epochs** by allowing any indicated simultaneous flips at one instant. They do not bound the engineering cost of driving many addresses.

## 2. Exact local construction on the uniform four-site web

Here $g=1$, $U(\pi)=I$ and the nonzero singular values of $B$ are two. Let $P$ project on the two coordinates, $R_P=R_eR_h$ and $W=U(x/2)R_hU(y/2)$. In the stated coordinates the components of $v=We$ on $P$ are

$$
A=(1+\cos x\cos y)/2,\qquad
D=(\sin x\cos y)/2-(1+\cos x)\sin y/4 .
$$

Indeed the bare return at the bond after $t$ is $(1+\cos 2t)/2$, at the vertex it is $(1+3\cos 2t)/4$, and the transition from the bond to the vertex coordinate is $\sin(2t)/2$. The reverse transition has opposite sign. Expand $R_h$ to obtain the formulas.

Set $a=1-\cos(\pi/8)$. For $0\le x\le\arccos a$ choose

$$
y=\pi+\arccos(a/\cos x).
$$

Then $A=\cos(\pi/8)/2$ throughout. At the two endpoints $D$ equals $\sqrt{1-a^2}/2$ and its negative. Continuity gives an $x$ with $D=\sin(\pi/8)/2$. The numerical waits are about $x/2=0.6344262606$ and $y/2=2.2267673031$ in the generator's time units. The proof defines the times by the exact condition.

Write $u=\cos(\pi/8)e+\sin(\pi/8)h'$. Since $Pv=u/2$, there is a unit $w$ orthogonal to $P$ with $`v=u/2+\sqrt3\,w/2`$. The required word is

```math
\boxed{M=(R_P W R_e W^*)^3 .}
```

On the plane $(u,w)$, $`R_P W R_e W^*`$ has rows $(-1/2,\sqrt3/2)$ and $(-\sqrt3/2,-1/2)$, so its cube is the identity. On the other line in $P$ it acts by minus one. It is the identity on the remaining complement. This is exactly $M$, including restoration of every direction outside the two coordinates.

For $`W^*`$ replace the negative waits by $\pi-x/2$ and $\pi-y/2$ in reverse order. One mixer costs twelve waits, twelve sign epochs (fifteen individual sign flips) and time $6\pi$, equal to 36 of the old $\pi/6$ intervals. The individual waits require finer timing. A common energy offset contributes only an overall phase.

The R350 two-question schedule uses 24 mixers. Direct substitution without cancellations costs 288 extra waits and a total propagation time equivalent to $108+24\cdot36=972$ old intervals. No larger graph or perturbed graph is assumed to retain the four-site echo.

## 3. Isolating a contact on any finite incidence web

Now allow $S$, a simultaneous flip of the whole vertex layer. It satisfies $SHS=-H$. Use the four sign frames

$$
D_1=I,\qquad D_2=R_eR_h,\qquad D_3=SR_e,\qquad D_4=SR_h.
$$

The average of $D_j H D_j$ is exactly $H_0=B_{eh}(|e\rangle\langle h|+|h\rangle\langle e|)$. Each other entry cancels. The target is $M=\exp(-i\tau H_0)R_h$ with $\tau=\pi/(4g)$. The average describes a generator. The finite words below justify using it.

**How few frames suffice for this average?** In the bipartite graph of nonzero matrix entries, if the target incidence is a bridge, use $I$ and a sign pattern that cuts all other incidences but keeps the target signs equal. Two-colour the two components after deleting the bridge and orient their colours at the target. This pattern can require addressing other coordinates individually.

If the target is on a cycle, no such pattern exists. Along an alternative path its two endpoint signs would be opposite. Even allowing arbitrary positive durations, three frames cannot attain the full-strength isolated average on that cycle. To keep full strength, all target signs must agree across each incidence pair. For a cancelled edge, positive and negative frame weights must each sum to one half. With at most three frames there is a single half-weight frame against the rest, or two half-weight frames. Their relative signs would cut every unwanted incidence while preserving the target, a contradiction. This lower bound concerns only the first-order average, not all possible mixer programs.

## 4. Exact control of a finite set of candidate worlds

Take any finite family with the same target magnitude and named controls. Work on the direct sum of its spaces, so every program is the same sequence in all members. Set $A_j=-iD_j H D_j$ on this sum. One can implement both signs of time by using $S$. Let $G$ be the group of finite words and $L$ the real span of $V A_j V^{-1}$ for $V\in G$. It contains $A=-iH_0$ by averaging. Choose a basis $Y_1,\ldots,Y_r$ of $L$ from these conjugates. Each exponential of a basis element is a finite word by conjugation.

For $F(t)=\prod_{j=1}^r\exp(t_jY_j)$ in increasing index order,

```math
\frac{dF}{ds} F^{-1}
=\sum_j\dot t_j Z_j(t),\qquad Z_j(t)=F_{<j}(t)Y_j F_{<j}(t)^{-1}.
```

Here $`F_{<j}`$ is the prefix through $j-1$. All $Z_j$ belong to $L$ since $G$ preserves this span by conjugation. At zero they form a basis, hence still do so nearby. Solve the ordinary differential equation $\sum_j \dot t_j Z_j(t)=A$ starting at zero. The right side for the coordinates is smooth by invertibility and a solution exists for a positive interval. Therefore $F(t(s))=\exp(sA)$ there. Choose an integer $N$ with $\tau/N$ in that interval and repeat the same word $N$ times. This proves exact finite realizability for the entire family. It gives no economical pulse count. It assumes exact real durations computed from the family, with no knowledge of which member is installed.

## 5. An interval that defeats fixed exact control

On a connected $n$-vertex web hold every bond strength fixed. Multiply all vertex amplitude rates except $h$ by a common $\lambda>0$, meaning that those columns of the incidence matrix are multiplied by $\lambda$. The contact $B_{eh}$ is unchanged. For a standard incidence matrix with fixed positive row weights, the vertex vector

$$
h+\lambda^{-1}\sum_{j\ne h}|j\rangle
$$

lies in the kernel of $H$. The part of $h$ orthogonal to this stationary line has norm $\sqrt{n-1}/\sqrt{\lambda^2+n-1}$. Every wait, however long, moves $h$ in norm by at most twice this value. Diagonal signs preserve its line. By telescoping a word of $L$ waits against the sequence of sign gates alone, or applying its adjoint to $h$, the transition amplitude from $e$ to $h$ is at most

$$
2L\frac{\sqrt{n-1}}{\sqrt{\lambda^2+n-1}} .
$$

For a fixed finite schedule the transition probability is real analytic in $\lambda$. If it were $1/2$ on any open interval it would be $1/2$ everywhere, contradicting the bound at large $\lambda$. Even infinitely many exact calibrations with a positive finite accumulation point are excluded for this family. This concerns the mixer itself. Other ways of answering a particular question may remain.

## 6. A quantitative schedule with a local error bound

Use $m$ frames, $K_j=D_jHD_j/m$, $L_j=\sum_{k>j} K_k$. In each cycle of duration $d=\tau/N$, run frames $1,\ldots,m-1$ for $d/(2m)$ each, frame $m$ for $d/m$, then reverse the first list. Conjugations on adjacent intervals combine into one diagonal sign mask. With the initial $R_h$ and merged identity waits at the boundaries the cost is $2(m-1)N+1$ waits and the same number of sign epochs. The total propagation time is $\tau$.

The operator norm error is bounded by $C\tau^3/N^2$, where

```math
C=\frac1{24}\sum_{j<m}
\left(\|[K_j,[K_j,L_j]]\|+2\|[L_j,[L_j,K_j]]\|\right).
```

To see this, for skew-Hermitian $A,B$ let $V(t)=e^{tA/2}e^{tB}e^{tA/2}$. Conjugating $V'V^{-1}-A-B$ by $e^{-tA/2}$ gives

$$
B-e^{-tA/2}Be^{tA/2}+(e^{tB}Ae^{-tB}-A)/2 .
$$

The linear terms cancel. Taylor's integral remainder and unitary invariance give norm at most $`t^2(\|[A,[A,B]]\|/8+\|[B,[B,A]]\|/4)`$. Integrate once more to bound the difference of the propagators. Nest these splits and telescope the $N$ cycles to obtain the stated bound.

**Why this cost can be local.** In the four-frame schedule, away from incidences touching $e$ or $h$ each frame equals $H$ or $-H$ globally on that remainder. In the nested commutators, every three-step walk avoiding the contact therefore cancels. Only walks touching one of these two coordinates contribute. All their coordinates are within three steps of the contact in the incidence graph. For the bridge construction the same cancellation holds. Thus the constant can be evaluated from the weighted neighbourhood, even if a distant hub increases the global norm. This concerns the error bound. The four-frame hardware still needs the layer flip.

## 7. Numerical stress tests

| Graph | Frames | Cycles for a bound below 0.001 | Waits | Actual operator error |
|---|---:|---:|---:|---:|
| Four-site complete | 4 | 7 | 43 | 0.000274 |
| Four-site path with bridge sign pattern | 2 | 5 | 11 | 0.000627 |
| Eight-site ring | 4 | 6 | 37 | 0.000299 |
| Eight-site complete | 4 | 10 | 61 | 0.000218 |

At $\lambda=1.01$ on the four-site complete graph the fixed twelve-wait construction missed the mixer by 0.375 in operator norm. The eight-cycle symmetric schedule missed it by 0.000212. This measures **only the mixer**. The unchanged nine-tick measurement word can fail separately when the spectrum moves. The script compares the full matrices in the specified energy convention.

If wait errors are bounded by $\eta$ per merged interval, add $`\|H\|[2(m-1)N+1]\eta`$ to the guarantee by telescoping the exponentials. With alternating timing errors of magnitude $10^{-5}$ on the four-site complete graph, the actual error was 0.000427 at eight cycles and 0.00209 at 64. Repeating faster can make a timing problem worse. The sign epochs, the time resolution and a uniform bound on drift need independent justification in an apparatus.

Run **python -B continuous.py** with NumPy. The [output](continuous.txt) includes all twelve choices of incident bond and vertex on the four-site complete graph, edited rates and a graph enlarged beyond the relevant neighbourhood. These are synthetic checks. The existence argument for finite families, the obstruction on an interval and the norm estimates are paper proofs.

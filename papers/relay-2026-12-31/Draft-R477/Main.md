# Two signs and a missing clock

**Daniel John Murray · Bounded Observer · R477 · 31 December 2026 · Research draft**

[Guide](README.md) · [Explore the readout](When.html) · [Why the time matters](Time.md) · [Check the numbers](Finite.md)

## Abstract

One fixed finite quantum step compares two static labels and writes their relative sign on two initially separate displays. After launch there is no programmed schedule. The same preparation and wait work for either source. At tick 844 both displays are correct with probability above 90% for either source. At tick 1,298,463 another preparation gives over 99.3% and, even if the moving carrier must also return to its exact launch state, over 99.1%. There exist common times with arbitrarily small error.

**The limiting display state is nevertheless identical for the two sources if the reading time is uniformly unknown over increasingly many consecutive ticks.** At equal priors even an arbitrary joint read of the two displays succeeds with probability at most $1/2+220/N$ for a uniformly hidden tick among $N$ consecutive choices. The location of the read window is arbitrary. This is an access limit in a specific model. The full system keeps the source intact.

## 1. The question

[R475](../Draft-R475/Main.md) gave a record hidden in a relation between two cells. [R476](../Draft-R476/Main.md) turned a comparison into two ordinary signs, at the cost of four scheduled calls. Can the comparison happen under one unchanging step?

Here we redesign the device. The result concerns copying a basis label to two signs with the source intact. It does not reproduce the entire R476 sequence, read an arbitrary unknown quantum state, or implement a clock that knows the answer time. All the switching is removed. A choice of when to look remains.

## 2. Two vertices

Take the [R472 step](../Draft-R472/Walk.md) in the [R474 phase convention](../Draft-R474/Main.md). A carrier has position $z=0,1$, four spin components and five routes. There are two parallel bonds with signs $a,b$, initially $++$. The two vertices carry static labels $s_0,s_1=\pm1$. In the simplest reading $s_0=+1$ is the reference and $s_1=\sigma$ the source. The only place a source label enters is a local phase at its own vertex. Let $X$ interchange the two basis labels of the named register. Set
$$
 T_1=X_zX_a,\qquad T_2=X_zX_b,\qquad T_3=I,\qquad
 T_4=\sum_{j=0,1}|j\rangle\langle j|\otimes e^{i\mu Z_{s_j}},
 \qquad \cos\mu=2/3,\quad \sin\mu=\sqrt5/3 .
$$
Here $Z_{s_j}$ reads the sign at vertex $j$. Keeping both labels as physical controls makes this one operation for every input. For a fixed label pair the active space has dimension $2\cdot4\cdot5\cdot4=160$.

Let $\chi,\alpha_4$ be anticommuting Hermitian involutions on spin. The three involutive transports and the fourth phase give the route-diagonal involution

```math
 S=\mathrm{diag}\left(\chi,-\chi T_1,-\chi T_2,-\chi,
       -2\chi/3+\sqrt5\,\alpha_4 D/3\right),\qquad
 D=\mathrm{diag}(s_0,s_1)
```

in a fixed control sector. Let $V$ insert $v=(2,1,1,1,1)^t/\sqrt8$ in the route, $R=2VV^\dagger-I$ and
$$
 W=(I-iR)(I+iS)/2,\qquad L=8V^\dagger S V.
$$
Both factors divided by $\sqrt2$ are unitary. Start in route $v$, position zero and a specified unit spin. Apply $W$ repeatedly without reset, control or measurement. The vertex labels stay fixed. Each crossing flips one display. Thus $Z_zZ_aZ_b$ is conserved and two correct displays require the carrier back at zero. Its route and spin may still have changed.

## 3. Ten angles

In a simultaneous flip eigenspace $X_a=A$, $X_b=B$ with $A,B=\pm1$, write $w=A+B$. Then

```math
 L=\frac{7\chi+\sqrt5\,\alpha_4 D}{3}-w\chi X_z.
```

Let $\sigma=s_0s_1$. Only this relative sign matters for the spectrum. For $w=0$ the first term squares to six. When $w=\pm2$ and $\sigma=+1$, diagonalize $X_z$. The two squared values are $6-14w'/3+(w')^2$ for $w'=\pm2$. When $\sigma=-1$, put $`Y=(7\chi+\sqrt5\,s_0\alpha_4 Z_z)/3`$ and $C=\chi X_z$. Two anticommutations give $YC=CY$, $Y^2=6I$, $C^2=I$. Each joint sign occurs since $Y,C,YC$ have trace zero. This gives the list

```math
\begin{array}{c|c|c}
\text{display flip labels}&\text{vertex relation}&\lambda\text{ of }L\\ \hline
 A=-B&\text{either}&\pm\sqrt6\\
 A=B&+&\pm\sqrt{2/3},\ \pm\sqrt{58/3}\\
 A=B&-&\pm\sqrt6\pm2
\end{array}
```

For an eigenvector $u$ of $L$, let $h=\lambda/8$. The span of $Vu,SVu$ is invariant. Here $R(Vu)=Vu$, $R(SVu)=2hVu-SVu$. The determinant of $W$ on this plane is one and the trace is $1+h$. Hence the phases are $e^{\pm i\theta}$ with $\cos\theta=(8+\lambda)/16$. The launch has no component in any unused route sector. Orthogonal eigenvectors give orthogonal planes since $\langle Vu,SVu'\rangle=\langle u,Lu'\rangle/8$.

## 4. How the signs get written

Ask for phase $+1$ on the first six angles and $-1$ on the last four. On launched states the resulting target is identity for equal vertex labels. For opposite labels it is $+1$ on $A=-B$ and $-1$ on $A=B$, namely $-X_aX_b$. Consequently the ideal operation leaves $++$ for equal labels and produces $--$ for opposite labels. In both cases the carrier resets. There is an additional minus sign on the opposite-label branch. It matters for coherent inputs. The operation copies a binary comparison and does not clone an arbitrary state.

[The phase argument](Angles.md) proves simultaneous approach to these targets, uniformly for both labels and all launch spins. Each plane whose phases are within $\delta$ of the target in complex distance contributes operator error at most $\delta$. Orthogonality gives the same bound for the whole launched space, including entangled inputs. The argument allows arbitrary accuracy along selected integer waits. It supplies no short universal deadline.

## 5. How soon and for how long?

For $s_0=+$ use a unit spin in the indicated eigenspace of $`K=(7\chi+\sqrt5\,\alpha_4)/3`$. The values below are lower bounds rounded down, taking the worse of the two possible sources separately in each column. The last column requires the carrier back in its starting state as well.

| Spin | Tick | Both correct | Both correct and carrier restored |
|---|---:|---:|---:|
| $K_-$ | 844 | 90.8606% | 86.7089% |
| $K_-$ | 10,327 | 96.5870% | 94.9185% |
| $K_-$ | 784,522 | 98.9133% | 98.5323% |
| $K_+$ | 1,298,462 | 87.1169% | 52.3484% |
| $K_+$ | 1,298,463 | 99.3221% | 99.1970% |
| $K_+$ | 1,298,464 | 85.5835% | 50.3649% |

The [integer enclosures](short.txt) prove these selected values. A [full matrix check and time search](Direct.md) first identified the candidate times. At tick 844 the opposite choice of spin gives below 22% for either source. At the best displayed tick, shifting the final read by one tick in either direction brings both sources below 90%. No internal pulse has been changed.

A uniformly hidden time gives a sharper contrast. [The proof](Time.md) shows that the limiting channel on the two signs is independent of the unknown source, even if the observer can read their joint quantum state. Over one million consecutive possibilities it bounds the best equal-prior accuracy by **50.022%**. A known time, a clock correlated with it, a second observation, access to the source or a measurement on the carrier changes the problem.

## 6. Scope

The carrier and displays are finite. The diagram requires no lengths or angles. Its adjacency, local transports, spin algebra, phase, pure launch, isolated evolution and final read are inputs. There is a physical distinction between a correct sign at some time and a reliable record available to someone who arrives later. The [earlier device](../Draft-R474/Main.md) tolerated a wider window at a different price. A durable self-timed record using this simple comparison remains open. The results do not establish that this dynamics describes nature.

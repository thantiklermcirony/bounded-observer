# Which return tests are actually needed?

[Paper](Port.md) · [Implementation](port.py) · [Output](port.txt) · [Precision failures](Limits.md)

The full experiment table through duration $H$ has $(3^H-1)/2$ entries. A smaller adaptive search needs at most $H+3H(H-1)/2$ distinct probabilities. For a nonzero one-step amplitude the implementation needs at most $3d-2$. This counts settings. It leaves open the time, coherence and number of repetitions needed to estimate a probability. This part is a paper proof and a numerical implementation.

## 1. Build a table one duration at a time

Write $f_t=\eta_t g_t$ for a unit phase $\eta_t$. Choose $g_t(1)=u_t=|\mu_t|$ when the bare amplitude is nonzero. Call $t$ reachable if some program gives nonzero return. Keep one witness $W_t$ for each such duration. A cut $i$ is active when both $i$ and $t-i$ are reachable. A nonzero coefficient in the plate expansion entails reachability since the three-setting grid determines the polynomial. Joining nonzero coefficients shows that sums of reachable lengths are reachable. Hence $t$ is reachable exactly when $u_t>0$ or there is an active cut.

For each active cut define $b_{t,i}=\eta_i\eta_{t-i}/\eta_t$. Group terms by earliest insertion. Then

```math
g_t(\mathbf z)=u_t+\sum_{i\ {\rm active}} (z_i-1)b_{t,i}u_i\, g_{t-i}(\mathbf z_{>i}).
```

The formula also handles $u_i=0$. Such a cut can still occur after earlier insertions. For active $`i<j`$ join the cuts by an edge if $j-i$ is reachable. Both ways of splitting the same three pieces give

$$
b_{t,i}b_{t-i,j-i}=b_{t,j}b_{j,i}.
$$

Shorter tables give the ratio along each edge. For every component $C$, set its smallest vertex to relative phase one and propagate. Thus $b_{t,i}=\beta_C h_i$ with all $h_i$ known. A nonzero coefficient can only use cuts within a single component since every gap between its cuts is reachable. The table has the form $u_t+\sum_C \beta_C F_C$, with $F_C$ computed by the earliest-insertion formula using $h_i$. Each $F_C$ depends only on settings in its own component.

## 2. Find the one missing angle per component

At its smallest cut $i$, put the witnesses for $i$ and $t-i$ on the two sides. These witnesses have nonidle entries only at active cuts of their own time. After concatenation every such cut is connected to $i$ since the part between them is reachable. Starting with the empty witness when $u_t>0$, this property persists inductively. With the middle plate idle compute $F=F_C$. Varying that plate changes the contribution to $F+(z-1)D$, where $D=g_i(W_i)g_{t-i}(W_{t-i})\ne0$. The factor $h_i$ is one.

If $u_t>0$ leave every other component idle and take $R=u_t$. If $u_t=0$ choose the first component's $\beta=1$ as a convention. Take its better setting among $1,-1$, giving a known amplitude $R$ with $|R|\ge|D|$ by the triangle inequality. This supplies the witness for $t$. Leave this reference pattern in place when solving every further component. For each unknown $\beta$, the three readings at $i$ now have the form

$$
|R+\beta(F-D)+z\beta D|^2.
$$

The paper's three-setting difference yields $`c=\beta D\,\overline{R+\beta(F-D)}`$. Thus $\beta=(c/D-\overline{F-D})/\overline R$. All denominators are nonzero by construction. There is one bare query and at most three more per component, including the optional witness check. At most $t-1$ components occur at duration $t$. If $\mu_1\ne0$ all cuts are connected via unit gaps. The representative is then cut one, and if both $u_t$ and $u_{t-1}$ are positive the three tests include the bare setting. With $u_t=0$ there are at most two tests including the witness check. When $u_t>0$ follows $u_{t-1}=0$ there can be four tests. Charge the one extra to the preceding duration, which used at most two. Thus the first tick costs one and all later ticks average at most three.

## 3. Place different durations on a single clock

A primitive duration is reachable and has no active cut. Its bare amplitude is necessarily nonzero. Every reachable duration is a sum of primitives. At stage $n$ take all primitive pairs $a,b\le n$. Extend the above tables to the largest of $n$ and their least common multiples. Comparing the repeated-block terms for each such pair fixes the relative powers of the two primitive phases. In the code, multiplying $b_{ja,a}$ for $j=2,\ldots,t/a$ gives $\eta_a^{t/a}/\eta_t$. Dividing by the corresponding product for $b$ cancels $\eta_t$.

Choose the first primitive phase arbitrarily. For each new one enumerate roots from its shortest exponent constraint, keeping any root consistent with every previous choice. A compatible root exists. By the common-phase argument in the paper any consistent previous choices differ from the true ones by a single tick phase, which extends to the next duration. Then use $\eta_t=\eta_i\eta_{t-i}/b_{t,i}$ at any active cut in increasing order of $t$. Multiply by $u_t$ to obtain $\mu_t$, assigning zero at unreachable durations. The Gram test can be repeated at successive $n$ without a dimension supplied to the mathematical procedure.

## 4. Reading the numerical audit

The training interface accepts a duration and sparse plate settings. It returns one calculated probability. The simulator separately knows the dimension and unitary. All future tests are strictly later than the largest training duration. The script uses a cap of 95 as an audit guard and compares predictions on the fixtures at absolute tolerance $2\times10^{-7}$. The final column counts extra components compared against a witness when the bare return is zero.

In the eight- and nine-step pair the largest training duration is 72. The learner used 132 settings. In the two nine-dimensional three-cycle examples, one change from 0.30 to 0.33 radians removes an eigenvalue coincidence. The detected rank changes from eight to nine. Four cancellation fixtures have zero bare return at the first common circuit time. The program can still recover the comparison. See [the two cases where the same numerical procedure fails](Limits.md).

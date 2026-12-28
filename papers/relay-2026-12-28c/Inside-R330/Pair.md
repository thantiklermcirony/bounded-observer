# What survives four separate energy readings?

**R330 · Daniel John Murray · Scalar bounds for review**

[Lean source](Pair.lean) · [Compiler report](Pair-log.txt)

## One number independent of the two settings' separate costs

Let $E_{ab}$ be four real energies for $`a,b\in\{0,1\}`$. Define

$$
 \Delta=E_{11}+E_{00}-E_{10}-E_{01}.
$$

Adding any $f(a)+g(b)$ leaves $\Delta$ unchanged. Such separate terms can explain the entire table exactly if and only if $\Delta=0$. More precisely,

$$
 \min_{f,g}\max_{a,b}|E_{ab}-f(a)-g(b)|=|\Delta|/4.
$$

Indeed four residuals of magnitude at most $e$ imply $|\Delta|\le4e$. For equality put $t=\Delta/4$. Choose $f(0)=0$, $g(0)=E_{00}-t$, $g(1)=E_{01}+t$ and $f(1)=E_{10}+t-g(0)$. The two diagonal residuals are $t$ and the other two are $-t$. A simultaneous error allowance $e$ on each reported energy also bounds the error of the mixed difference by $4e$. An unrestricted joint cost depending on both settings can change it.

## Two conditional transfer bounds

* **Nonzero energy mismatch.** Let $g\ge0$ now denote the coupling, $p$ the transfer probability and $d>0$ the magnitude of the mismatch tested by the apparatus. If its dynamics imply $d^2p\le(2g)^2$, then $p\le4g^2/d^2$. For $d\ge20g$ this gives $p\le0.01$.
* **Matched energies.** Suppose $s$ is an overlap magnitude with $0.95\le s\le1$, $m>0$ and $0\le g\le m/100$. Assume an amplitude magnitude $A\ge\sin(\pi s/2)-\pi g/m$ with $p\ge A^2$. The sine lies above its chord on this interval and $\pi<4$. Therefore $A\ge0.91$ and $p\ge0.8281$.

The two bounds differ by at least **0.8181**. To justify the overlap threshold from two factors, specify their meaning. If $s^2=xy$ with $x,y\ge1-r$ and $0\le r\le1$, then $s^2\ge(1-r)^2\ge1-2r$. Keeping the quadratic term, $r\le1/20$ suffices for $s\ge0.95$. If instead $s=xy$, bounding each amplitude below by $1-r$ with $r\le1/40$ suffices.

The 16 Lean statements check these algebraic and trigonometric implications. Turning the four energies into the mismatch of a single coherent comparison, establishing the product overlaps and deriving the two dynamical premises are separate physical steps. A nonzero mixed difference by itself identifies no particular cause.

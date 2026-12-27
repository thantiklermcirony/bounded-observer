# A limit that survives a larger body

[Guide](README.md) · [Emission law](Emission.md) · [Run the calculation](floor.py) · [Results](floor.txt)

## A control input

Consider the first emission. The entrant is in the state $|0\rangle$. The other $b-1$ sites start at zero and get $8(b-1)$ independent uniformly selected Haar two-site gates. With the entrant present apply $5b$ further gates and emit the entrant wire and one specified older wire. Average equally over which of those two partners is queried. This changes the initial row from the half-filled example. It tests the generalization to arbitrary probes.

For the twelve insertions of [the emission law](Emission.md), only $k=Z$ survives and the four row matrices are $I,X,Y,Z$. Their squared Pauli trace powers are 4 on the empty support and 12 on the occupied support. With full live-register Haar mixing the mean square is

$$
v_{\rm global}=\frac{2D-1}{5(D^2-1)},\qquad D=2^b.
$$

The result follows either from the signed traces in the benchmark or by counting all nonidentity strings with older factors only $I$ or $Z$.

## What a finite number of pair gates misses

For general gate count $m$ and $b>2$, the probability of never touching the fresh wire is $(1-2/b)^m$. With half of probes on that output and squared response $1/5$ when it is intact, this gives

$$
v\ge\frac1{10}(1-2/b)^m.
$$

A stronger contribution comes from the backwards Pauli paths which stay supported solely on that wire. At each reverse gate the wire is selected with probability $2/b$. Conditional on selection it keeps sole support with probability $1/5$. Thus

$$
v\ge\frac1{10}(1-8/(5b))^m.
$$

This is a bound on an ensemble second moment. It need not describe a typical individual device. For $m=5b$ this last lower bound already exceeds the entire-register Haar mean square at $b=15$. Its limiting RMS is $e^{-4}/\sqrt{10}$. This schedule cannot give exponentially small RMS uniformly over the input class.

For example, to get $v\le e^{-cb}/10$ for $c>0$, the first bound alone requires $m\ge cb(b-2)/2$ since $\log(1-2/b)\ge-2/(b-2)$. See **gates_needed** and **blind_floor** in [Lean](Record.lean). This is a necessary gate count for independent pair choices and this accuracy target. It does not give a sufficiency result or constrain an engineered schedule which routes every new wire through a chosen gate.

## Exact limit for fixed gates per site

The support process also gives the limiting value. Measure time in gates per live site. Start at the observed output and run backwards through duration $r$ of mixing with the entrant, then $t$ without it. We will take $r=5,t=8$. For this input the factor 12 for an occupied entrant cancels its axis denominator and becomes 4, just as for empty support. Therefore $v$ is $1/5$ times the expected $3^{-h}$ on the initial old wires, averaging the two starting outputs.

For finitely many supported wires, a given wire meets an empty wire at limiting rate two. With probability $3/5$ both become supported, so the old support count becomes a pure birth process of rate $6/5$ per site. Its generating function for a single site is

$$
g_t(z)=\frac{ze^{-6t/5}}{1-z+ze^{-6t/5}} .
$$

One justification for the limit is to stop at $M$ supported sites. On this finite set the scaled one-step transition matrices converge in generator form. Encounters of two supported wires and accidental hits on an unoccupied marked wire have total rate $O(M^2/b)$. The expected support after any step is at most $1+6/(5b)$ times the previous support size. Stopping retains this estimate, so the probability of reaching $M$ during fixed durations is at most $e^{6(r+t)/5}/M$ for the stated integer schedules. Removing the entrant only decreases the count. Take the large-register limit first, then let $M$ grow. The generating functions are bounded by one.

For a marked supported fresh wire, a contact leaves only that wire, only a new old wire, or both. Let $f_r(z)$ be the generating function of the number of old supported wires at the instant the marked wire is removed, starting with that wire alone. Conditioning on the first gate in continuous time gives

$$
f'=\frac{6g-8}{5}f+\frac25g,\quad f_0=1,\qquad
g'=\frac65(g^2-g),\quad g_0=z.
$$

After the mark is lost it is not hit again in the limit. Subtract the two equations and integrate to obtain

$$
f_r(z)=g_r(z)+\frac{(1-z)e^{-8r/5}}{1-z+ze^{-6r/5}} .
$$

Finally put $z=g_t(1/3)$. Choosing the two output wires equally gives

$$
\lim_{b\to\infty}v=\frac{f_r(z)+g_r(z)}{10},\qquad
\sqrt{v_\infty}=0.005793362\ \text{ at }r=5,\ t=8 .
$$

The [replay](floor.txt) checks the closed expression against direct numerical integration and calculates the finite recurrence through 128 live sites. At 128 sites the RMS is about 0.005933, compared with $3.43\times10^{-20}$ for whole-register mixing. There is no observed radiation in this comparison.

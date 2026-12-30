# A warning that stays classical inside a closed room

**Daniel John Murray · Bounded Observer R443 · Written theorem for review**

[Guide](README.md) · [Main result](Main.md) · [Matrix check](room.py) · [Transcript](room.txt)

Can a pure closed apparatus imitate a lottery of scripts, stop the laboratory on the first warning and leave a readable time of failure? A visible flag alone can retain interference. Here is a finite unitary implementation with no observations before the chosen final tick.

## Access and cost

The laboratory is $H\otimes W$, with port dimension $h=\dim H$ and total working dimension $d=h\dim W$. All user storage, controls and any user clock fit in $d$. The initial state on this space is arbitrary. Add a visible time flag $F$ with basis $0,\ldots,N$, initialized at zero. Zero means quiet. A fixed laboratory unitary $C$ acts before each device step if $F=0$, and the laboratory takes no action otherwise. This flag is read-only during the run. At any chosen terminal tick the observer may measure **any** effect on $F\otimes H\otimes W$, including effects mixing times. There is no free reference or reset.

For script $\ell$ of weight $p_\ell$ among $L$ scripts, the quiet operation on visit $j$ has matrix
$$
K_{\ell j}=V_{\ell j}\sqrt{I-D_N},
$$
where each $V_{\ell j}$ is a port unitary and $0\le D_N\le I$. A warning has effect $D_N$, discards the affected port, returns a fixed placeholder $|0_H\rangle$ and leaves the corresponding subnormalized state on $W$ frozen. Choose $B:H\to\mathbb C^r$ with $B^\dagger B=D_N$, $`r=\mathrm{rank}\,D_N`$, by writing $\sqrt{D_N}$ in its range. No commutation between the controls and the effect is assumed.

The private space has a program, a clock and a single record space
$$
\mathbb C^L\otimes\mathbb C^{N+1}\otimes
\left(\mathbb C|\emptyset\rangle\ \oplus\ \bigoplus_{k=1}^N R_k\right),
\qquad R_k\simeq\mathbb C^r.
$$
Launch it in $\sum_\ell\sqrt{p_\ell}|\ell,0,\emptyset\rangle$. Its dimension is $m=L(N+1)(1+Nr)$. The visible dimension is $(N+1)d$ and the entire closed room has dimension $(N+1)dm$. Charging the flag to the apparatus instead gives $(N+1)m$ apparatus dimensions outside the working lab. For fixed $h$ the private rate is therefore the upper rate of $\log_2 L/N$. The visible flag likewise adds zero asymptotic rate. These are sufficient dimensions. The cost of specifying and synthesizing the unitary is separate.

## One device step

On $H,F$ and the private registers, with $W$ untouched, use the following columns for $j=1,\ldots,N$.

```math
\begin{aligned}
|\psi,0;\ell,j-1,\emptyset\rangle\ \longmapsto\ 
&|K_{\ell j}\psi,0;\ell,j,\emptyset\rangle\\
&+|0_H,j;\ell,j,(B\psi)_j\rangle .
\end{aligned}
```

The subscript on the last vector places it in $R_j$. For $`1\le k<j`$, leave a previous warning unchanged except for the clock,
$$
|\psi,k;\ell,j-1,v_k\rangle\ \longmapsto\
|\psi,k;\ell,j,v_k\rangle,\qquad v_k\in R_k .
$$
The quiet input columns are isometric since $K_{\ell j}^\dagger K_{\ell j}+B^\dagger B=I$. Newly warned outputs are orthogonal to earlier ones. At each fixed program and incoming clock value, complete these columns to a unitary on the port, flag and record. Choose identity for the unused incoming clock $N$. Control this whole table by the program and clock, then increment the clock cyclically modulo $N+1$. This is **one** unitary independent of $C$. Composing it after the controlled laboratory operation gives a single repeated closed evolution. Only the clock moves after warning through tick $N$. No persistence beyond the horizon is asserted.

## What a terminal measurement sees

Induction on visits gives one quiet amplitude and one amplitude per possible first-warning time for each script. Their private supports are mutually orthogonal because the program is retained and the record is either empty or in the indicated $R_k$. Tracing the private space therefore gives exactly the desired mixture, diagonal in the time flag. On a warning the workspace state from a pre-device state $X$ is

```math
\mathrm{Tr}_{\mathbb C^r}[(B\otimes I)X(B^\dagger\otimes I)]
=\mathrm{Tr}_H[(D_N\otimes I)X].
```

The placeholder is tensorized with this state. The trace is a calculation of accessible predictions. Nothing is physically thrown away. Even coherent processing of the entire visible state at the terminal time cannot detect the absent cross terms. Rewriting the flag and resuming the device during a run would change the access model and could enter unspecified columns.

For example, with $D_N=I/2$ and a single identity script, imagine storing the lost port in a register whose quiet launch is $|0\rangle$, with no separate private indication of warning. On input $|0_H\rangle$ the two private vectors can coincide. The visible flag then reads $+$ in the superposition basis with certainty instead of probability $1/2$. The extra orthogonal record prevents exactly this interference.

The [check](room.py) evolves the closed amplitudes through every prefix and compares the entire linear map on input states with direct script averaging. It includes phase scripts, noncommuting controls, singular effects and both extreme warning probabilities. This realizes a specified script mixture exactly. How well that mixture approximates fresh draws is a separate question in the [main result](Main.md).

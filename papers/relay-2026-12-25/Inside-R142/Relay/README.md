# Who brings the two answers together?

[R142 overview](../README.md) · [Local rule table and checks](check.py) · [Numerical results](check.txt)

**The carriers that paid for the outward journey can bring home the evidence.** In R141 two outside observers still had to inspect distant files, remember the first answer and compare it with the second. Here a finite receiver does all three jobs in the same time-independent quantum evolution. A person inspecting the result needs only a local ready signal and a bit. The device can undo the whole process.

## 1. Send the signs and read the files

Take the single-input version of R141. Two arms have $d$ links each, with $d\ge 1$. The centre has a pump, a conserved control sign $s$, and one slot at the mouth of each arm. Each outer end has a blank file. A separate centre receiver has two blank receipt slots and a bit $q$ initially zero. Blank, plus and minus are orthogonal. Neither the comparator nor the final readout has a coupling to the control. The launch interaction is the only rule that depends on $s$.

The Hamiltonian contains each transition and its adjoint, with identity on all unmentioned slots. The table numbers configurations by progress $j$ for the proof. There is no register that holds $j$. All moves are on site or between neighbours. A carrier hops into an empty slot, retaining its sign and travel direction.

| Step reached | Local change |
|---|---|
| 0 | The input pump is occupied. Both lanes, files and receipts are empty. |
| 1 | Convert it into left sign $b$ and parked right sign $sb$, in equal coherent branches for $b=\pm 1$. |
| $d+1$ | Left carrier arrives at the distant end. |
| $d+2$ | Move its sign into the blank file and change the carrier to a neutral reading state. |
| $d+3$ | Use the file to label the returning carrier. Keep the file intact. |
| $2d+3$ | The labelled carrier reaches the left mouth. |
| $2d+4$ | Unload it into the first receipt and update the bit. The carrier enters a spent state at the mouth. |
| $2d+5$ | Lock the spent left carrier and release the parked right carrier. |
| $3d+5$ | Right carrier arrives at its file. |
| $3d+6$ and $3d+7$ | Write the right file, then read it into the return label. |
| $4d+7$ | Right carrier reaches the right mouth. |
| $k=4d+8$ | Unload the second sign and update the bit. A nonblank second receipt means ready. |
| $h=k+1$ | Recombine the two spent carriers into a distinct output pump mode. |
| $h+1$ through $n$ | Move the recovered pump excitation through additional local storage modes, if provided. |

Each file drives its own read. The carrier at the reading step has lost its outgoing label. For either sign $x$ stored in the file, the next edge maps the neutral reader and $x$ to a return carrier labelled $x$ and the unchanged file. This copies an orthogonal label. A superposition becomes entangled with the copy. The unload is the reversible exchange

```math
(\mathrm{return}_x,0,q)\quad\longleftrightarrow\quad(\mathrm{spent},x,q\mathbin{\oplus}\mathbf{1}_{x<0}).
```

Here the zero in the middle is blank. The reverse direction restores the label to the carrier and toggles the bit back. The receiver retains both receipts. Erasing the incoming sign for free would make this rule many-to-one. The right receipt is the ready signal itself, so an initial zero on the accumulator cannot masquerade as a completed agreement.

When ready, $(-1)^q$ equals the product of the two file labels. Either individual label alone is equally likely to be plus or minus for either $s$. To challenge the route, independently reverse the **writing** convention at either end by a polarity $m_L$ or $m_R$ in $`\{+1,-1\}`$. The launch and receiver rules stay fixed. The answer then becomes $m_L m_R s$ in every ready configuration. The code also tries both possible file values directly at each neutral reading step. These are checks on the input to the copy interaction. A later edit after a copy has departed need not propagate to the receiver.

## 2. Exact reduction and the price of waiting

After removing a common carrier phase, set all diagonal terms to zero. The two emission edges each have amplitude $w_0/\sqrt{2}$. Each subsequent step $j$ to $j+1$ has amplitude $w_j>0$ in either branch. Once a branch is chosen, every reachable interior configuration permits just its predecessor and successor. Outgoing, reading and returning modes are distinct. The parked right carrier cannot move until the left unload. Locking the left prevents its inverse unload while the right travels. The pump cannot be recovered until both have returned. After recovery only the storage moves or the inverse recombination are possible at the recovery entrance. The files and receipts keep the two branches distinct.

There are $2n+1$ reachable configurations at fixed $s$. The launch and the normalized sums of the two branch states at each depth form an invariant path with weights $w_j$. If its amplitudes are $a_j(t)$ from launch, then

$$
P_{\mathrm{ready}}(t)=\sum_{j=k}^{n}\lvert a_j(t)\rvert^2,
\qquad P_{\mathrm{recovered}}(t)=\sum_{j=h}^{n}\lvert a_j(t)\rvert^2 .
$$

Thus the receipt operations leave the propagation law of a **path of the same length and weights** unchanged on this preparation. Compared with R141 they cost four more steps, two explicit reads and two unloads.

On the unperturbed launch the receiver gains no early access to $s$. The empty receiver, first receipt alone and two receipts correspond to disjoint configurations outside the receiver, since the spent and locked slots and the recovered pump distinguish the stages. The remote files distinguish the two first-receipt labels. Tracing out the rest therefore gives a diagonal receiver state. Restricted to unready outputs it has the same weights for both control signs. At readiness the product distinguishes them exactly. Even intervening projective inspections diagonal in the configuration basis cannot produce a wrong ready product at fixed control, since they preserve the reachable subspace. They can change the probability of finding one.

For $w_j=1/2$ let $M=n+2$. The sine modes have components $\sqrt{2/M}\sin(\pi l(j+1)/M)$ for $`1\le l<M`$, with distinct energies $\cos(\pi l/M)$. In the long uniform time average, only diagonal mode pairs remain. Summing the squared components weighted by their squared launch components gives $1/M$ at interior sites and $3/(2M)$ at the endpoints. This follows by expanding the product of squared sines into cosines. Nonconstant harmonics sum to zero over a full period, with an extra constant term at each endpoint. Therefore

```math
\overline{P}_{\mathrm{ready}}=1-\frac{k+1/2}{n+2},
\qquad \overline{P}_{\mathrm{recovered}}=1-\frac{h+1/2}{n+2}.
```

With two links per arm and 512 steps, the ready probability averages **96.79%**, with zero wrong products in the calibrated ideal device. The limit here takes the time window large at fixed size. No particular late time is guaranteed.

For the shaped links $w_j=\sqrt{(j+1)(n-j)}/n$ the path is the symmetric sector of $n$ independent two-state flips of strength $1/n$. From all zeros, the number flipped is binomial with parameter $\sin^2(t/n)$. At $t=\pi n/2$ the receiver is ready and the carrier energy recovered with certainty. At $t=\pi n$ the machine returns to launch, erasing both files and the comparison. For $d=2,n=32$ the entire interval $\pi/3\le t/n\le 2\pi/3$ has ready probability above 99.93% because the binomial parameter is at least $3/4$. These probabilities concern a single inspection with no earlier disturbance.

## 3. The comparison changes what the source can show

Let the conserved control start in a coherent equal superposition with equal bare energies. Write $\psi_+(t),\psi_-(t)$ for the two conditional states of everything else. Control visibility, defined as twice the absolute off-diagonal element of its reduced density matrix, is $\mathcal V=\lvert\langle\psi_-,\psi_+\rangle\rvert$. For any perfectly discriminating ready outputs, the two states have orthogonal ready parts. Cauchy–Schwarz on the remaining parts gives

$$
\mathcal V\le\sqrt{(1-P_{\mathrm{ready},+})(1-P_{\mathrm{ready},-})}.
$$

Here the two ready probabilities are identical. In fact the two reachable sets of configurations overlap **only at launch**. At every later depth, the pair of signs still exists in the outgoing or parked modes, the files, or one of each, allowing for the known write polarities. The common launch amplitude is the same in both sectors. Thus

$$
\mathcal V(t)=\lvert a_0(t)\rvert^2,\qquad
1-P_{\mathrm{ready}}(t)-\mathcal V(t)=\sum_{j=1}^{k-1}\lvert a_j(t)\rvert^2.
$$

The right side is the probability of having left launch without a completed comparison at inspection. The interference loss begins at emission. Charging all of it to the final XOR would misidentify the physical cause. In the shaped example control visibility returns to one at $t=\pi n$ if the entire apparatus evolves undisturbed.

## 4. Resources and limits

Take $\hbar=1$. One pump has bare energy $\omega_L+\omega_R$, and the two carriers have positive bare energies $\omega_L,\omega_R$. All internal sign, receiver and progress labels at given occupation are degenerate. Every move conserves pump number plus left carrier number, and pump number plus right carrier number. Both charges are one. Recombination restores bare pump energy in another mode. This construction assumes prepared blanks, stable couplings, a shared sign convention and sufficient local storage. It supplies no process to reuse the receiver with an unrelated signal while preserving its old result.

The device computes a joint answer without an external measurement schedule. It still assumes the quantum law, the engineered serial ordering and a final way to interrogate the receiver. It does not preserve the first answer after every possible future reversal. R141 compared two outside inspections at different times. Here the two transported copies are made by the dynamics itself, and any reversal that undoes the comparison also removes readiness.

Run **python -B check.py** with NumPy. The program builds the reachable basis from the local rules and checks both conserved charges, the path embedding, coherent-control overlap and sign at readiness. It compares 336 states over three sizes, eight control and polarity choices, two profiles and seven times. The large-size table evaluates the analytic formulae. The arguments above are written mathematics.

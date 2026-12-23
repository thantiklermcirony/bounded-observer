# One receiving site with interacting clock packets

**R67 · An externally scheduled quantum network**  
[Volume-clock estimate](../Volume/README.md) · [Boundary obstruction](../Mix/Local.md) · [Checks](check.py) · [Output](results.txt)

Can an actual finite graph return the decision to a single site when the clocks disturb one another? This chapter answers for a local quantum circuit. Its site Hamiltonians have the form in [Volume](../Volume/README.md). Network time is an imposed sequence of local operations. This experiment does not supply Einstein equations on a graph, a source of the switching schedules or a common fluctuating space-time. It retains the dynamical packet, charge, signed coupling and stored result at each site.

## 1. The circuit

Take $32\times16\times16=8192$ sites with nearest-neighbor edges. Only adjacency and degree matter for the dynamics. Each site has its **own** angle of charge $Q_i=1$, clock packet and one three-state working register. Set $h=1/8$, $R=0$, and use the nine-place calibrated switch of [Price §2](../Mix/Price.md). Before the clock evolution, prepare the root register in an equal three-level superposition, the rest in level zero. By controlled addition modulo three extend its computational label along the first axis, then in parallel along the second, then the third. This takes $31+15+15=61$ successive disjoint layers. The result is a superposition of equal labels. Each operation is a reversible neighboring gate, with no copying of an arbitrary unknown state.

Start every packet independently in the incoming state in [Volume §3](../Volume/README.md) with $P=2^{28}$. Run the site Hamiltonians in (1) of that paper in dimensionless circuit time up to $`\tau_*=9/v`$, where $v=P/\sqrt{P^2+1}$. At the midpoint apply the same gate on each edge,

```math
       \exp\!\left(i\kappa\sin(s_i/h)\sin(s_j/h)\right),
       \qquad \kappa=1/8 .
```

All these gates commute and can use six disjoint layers, one for each axis and starting parity, pausing free propagation for these circuit layers. They impart momentum kicks to the clocks, and can entangle them. They involve neither angular coordinates nor a programmed value of $F$. An energy account for the agent that performs these gates is absent.

After the second propagation undo the 61 layers on the working registers. The conditional evolution has preserved every computational label, so this inverse is valid even on histories with unfinished packets. The estimate is obtained by measuring only the Fourier basis at the original root. Every link is used through a local gate. A layer has no specified physical duration in a gravitating medium.

## 2. An error bound that allows correlations

The site shifts $M_j$ in [Volume](../Volume/README.md) commute with the edge kicks. Thus in a given alternative the common many-body evolution is followed by the product of the site shifts. On configurations where **every** packet has completed the pulse the relative phase is exactly that for total charge 8192. The complement has probability at most the sum of the individual miss probabilities, with no independence assumption.

To bound a miss at a particular site replace only that site's free propagations with the comparison transports of Volume §3. Keep all other dynamics exact, including the kicks. Use Duhamel on the first segment, apply the same unitary kicks in both evolutions and compare the second segment on the transported intermediate state. The comparison still moves that site's support from $[-5,-4]$ into $[4,5]$ because the kicks are multiplication operators. All norms for the comparison can be taken for functions of its coordinate with values in the Hilbert space of all other sites.

The added phase as a function of this coordinate at the midpoint is $\kappa\sin u(y)$ times a sum of at most six sines of neighboring coordinates. The compared site then lies in $[-1/2,1/2]$ in $y$, well within $|u|<2$. Here $|u'|<1.1$, $|u''|<0.36$. From $u'=D^{-1/2}$,
$$
 |u'''|\le\tfrac12 |D_{uu}|D^{-5/2}+|D_u|^2D^{-7/2}<1 ,
$$
using $|D_{uu}|\le a^2h^2 16$ in the interior and the bounds of Volume §4. On this interior the sharper $`|D_u|\le a^2\,16h^2`$ gives $|u''|<0.011$, $|u'''|<0.02$. Hence the first three derivatives of $\sin u$ have absolute bounds $2,2,4$. Unitary kicks on other sites do not enlarge these norms. During the second segment the phase is translated along with the packet. At fixed final time the propagation on other sites is unitary and independent of this site's position, so taking derivatives in that position gives the same bounds.

Accordingly in the derivative estimates of Volume §4 replace the bounds $(2M/v,2N/v,2T/v)$ by
$$
 (2M/v+2e,\ 2N/v+2e,\ 2T/v+4e),\qquad e=6|\kappa|.
$$
These larger bounds can be used throughout the whole transport. Each site has miss probability below $9.457\times10^{-9}$. Summing 8192 terms gives a loss below $7.75\times10^{-5}$ including the rounded completed phase error. The [calculation](results.txt) uses outward-rounded arithmetic and separately checks the logical gate schedule. It does not numerically evolve the full tensor product. This is a sufficient estimate with large finite momenta and continuous-variable packets. The memory per site is finite. The entire Hilbert space per site is not finite dimensional.

**Where the cost moved.** Splitting a conserved charge among sites requires preparing correlated labels and completing all the relevant local operations. A fixed per-site assurance cannot be multiplied indefinitely without tracking the failure budget. Here the union estimate scales as $O(n/(hP)^2)$ for $n$ sites of unit charge, bounded degree and the specified circuit with $P\ge1$, $hP\ge1$. With $n\asymp h^{-3}$ a sufficient condition for that contribution to vanish is $P h^{5/2}\to\infty$. No lower bound on distributed physical energy is claimed. The stronger unsolved target has communicating angular fields, a local receiver and gravitational constraints on the same space-time.

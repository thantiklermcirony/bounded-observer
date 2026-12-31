# Why the signal dimension also matters

**R498 · [Main result](Power.md) · [Calculation](ladder.py) · [Transcript](ladder.txt)**

Hold the reference fixed at a single qubit in $|+\rangle$ with energies 0 and 1. Give the signal levels $0,\ldots,2L-1$, $L\ge2$. Define
$$
 |a\rangle=L^{-1/2}\sum_{j=0}^{L-1}|2j\rangle,\qquad
 |b\rangle=L^{-1/2}\sum_{j=0}^{L-1}|2j+1\rangle .
$$
This changes the signal preparation and Hamiltonian with $L$. The examples concern uniformity over different signals.

## The reader

For the equally likely messages $(|a\rangle\pm|b\rangle)/\sqrt2$ the mean gap group is $2\mathbb Z$. Every exact-return comparison table has equal rows. Given a basis label $u$ and reference bit $z$ with $r=u+z$, output
$$
 |u\bmod2\rangle_{\text{tag}}\ |r\bmod2\rangle_C\
 |2\lfloor r/2\rfloor\rangle_{\text{environment}} .
$$
The tag has zero energy. Total energy is preserved and together with the tag identifies the input uniquely. Hence this is an isometry. Apart from the tags, the two ladder states become uniform superpositions indexed respectively by $0,\ldots,2L-1$ and $1,\ldots,2L$. Their overlap is $1-1/(2L)$. Reading the tag in the sum and difference basis gives that same row difference in TV. The even branch returns the qubit exactly. On the odd branch its two diagonal entries remain $1/2$ and both off-diagonal entries become $(L-1)/(2L)$. Ignoring the answer gives error $1/(4L)$ for either message while the distance to the comparison class approaches $1/2$.

## A forbidden signal block

Instead feed $|a\rangle|+\rangle_C$. Aim at the product target $|+\rangle_S|+\rangle_C|a\rangle_E$, with signal plus supported on levels 0 and 1. In each occupied total energy sector send the normalized input component to the normalized target component. Add a flagged complement as needed. The input probability is $1/(2L)$ on totals $0,\ldots,2L-1$. The target moves half of the mass at zero to $2L$ and agrees elsewhere. The overlap with the target is therefore
$$
 1-(1-1/\sqrt2)/(2L).
$$
The pure-state trace distance tends to zero and so do both marginal distances. The forbidden $0,1$ matrix entry tends to $1/2$, despite vanishing reference error. Hence no modulus tending to zero works uniformly over the signal size, even if $k=2$.

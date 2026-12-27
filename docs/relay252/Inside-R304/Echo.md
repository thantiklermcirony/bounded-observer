[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Echo.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# Exactly when can a return path empty the source?

Daniel John Murray · R304 · 27 December 2026 UTC · [Guide](README.md) · [Enclosures](Inputs.md) · [Direct replay](../../../papers/relay-2026-12-28/Inside-R304/direct.py)

In the R303 ring no finite one-way read can perfectly identify all 70 starting configurations. An empty light stream remains possible on **every** start. Give the receiver a lossless route back. The same device can now transfer an arbitrary superposition of those 70 configurations exactly, emptying its source and releasing the unused slots. Sixteen packet slots suffice. Fifteen fail for every operation in the class below.

## 1 · The permitted cycle

Start with four occupied sites in the eight-site body, and $t$ empty packet slots. Work in the sector of total charge four. One traversal $V$ runs the [specified ring](Inputs.md) for $t$ beats. Each beat applies the fixed 32-tick unitary on the body and swaps the scheduled site with the next packet. All states in this note include the returning slots. The inverse is the actual inverse on that space. It swaps a possibly occupied slot **back** and then inverts the beat, in reverse order.

The sequence is

1. Run $V$.
2. Apply any charge-preserving unitary $Y$ on the packets alone.
3. Run $V^\dagger$.
4. Give the empty packet string a phase $z$ relative to every other packet string, with $|z|=1$.
5. Run $V$ again. A final packet unitary can choose the output format.

Success means that the entire source is empty for **every** input. Since the full map is an isometry, the message, including entanglement with an untouched reference, has then moved into the packets. The receiver never needs to be told the input. This is a stronger task than identifying some classical labels while leaving a changed source. The lower bound concerns this sequence with a common traversal length. It allows arbitrary packet processing at step 2. Extra return paths, unrelated interactions, changing the phase on other input sectors or auxiliary systems are outside the converse.

## 2 · The quarter threshold

Write $P$ for the input projector, equivalently the packet-vacuum projector in the total-four sector. Use $D$ for the isometry of the 70 input coordinates into the output of the first traversal, so $VPV^\dagger=DD^\dagger$. Let $F$ project onto an empty body. Put

$$
 A=FD,\quad B=(I-F)D,\quad G=A^\dagger A,\quad
 B^\dagger B=I-G .
$$

The smallest eigenvalue of $G$ is the least possible probability of an empty body after a single forward traversal. It includes all coherent inputs. Testing only the 70 basis states could miss it.

Assume $G\ge I/4$ and that the good space has at least 140 dimensions. Put $L=A G^{-1/2}$ and choose a second isometry $C$ into that space perpendicular to $L$. Define

$$
 M=\tfrac12G^{-1/2},\qquad
 J=LM+C\sqrt{I-M^2}.
$$

Then $J^\dagger J=I$ and $D^\dagger J=A^\dagger J=I/2$. The entire image of $J$ has four particles in the light. Thus $Y=I-2JJ^\dagger$ is a packet-only reflection on the sector in question. It can act trivially on lower light weights. Choose the empty-string phase so that step 4 is $2P-I$, up to a global sign. The output before formatting is

$$
 (2DD^\dagger-I)(I-2JJ^\dagger)D
 =(2DD^\dagger-I)(D-J)=J .
$$

The two reflections act on subspaces, without measuring which message was sent. A fixed packet unitary now maps the 70 orthonormal columns of $J$ to the original four-occupied configurations of the first eight packet slots. The other slots are blank. This is a transfer, with no copy left in the body.

The use of amplitude $1/2$ for one exact step is established [oblivious amplitude amplification](https://arxiv.org/pdf/1312.1414#page=8), building on [amplitude amplification](https://arxiv.org/abs/quant-ph/0005055). Here the tilted subspace fits inside the emitted sector itself. The issue is whether the dynamics make that construction possible and whether a different packet operation can succeed earlier.

## 3 · Why no other packet rotation wins sooner

The first beat splits the input into two orthogonal spaces $X_0,X_1$ of dimension 35. These are the preimages under the first body unitary of site zero being empty or occupied. On $X_b$ the first outgoing packet is certainly $b$, and the remaining initial directions fill the whole weight-$`(4-b)`$ space with site zero empty. Later forward steps do not change the first packet.

Assume a perfect transfer. The total map before formatting is $(I+(z-1)DD^\dagger)YD$. Since $Y$ preserves light number it commutes with $F$. Vanishing of the bad component gives

$$
 YB=BT,\qquad T=(1-z)D^\dagger YD .
$$

The case $z=1$ is impossible since $B$ is nonzero. Consider just two parts of the bad component.

* No particle in the light. The corresponding map $B_0$ is injective on $X_0$ and has kernel exactly $X_1$. After the first beat it is a product of invertible restrictions of the weight-four beat between successive empty-site spaces. These [sixteen restrictions across two weights](Inputs.md) are checked with integers. Since $Y$ preserves the vacuum, $T X_1\subseteq X_1$.
* Exactly one particle in the light, on inputs from $X_1$. Its position must be the very first packet. The map is $|10\ldots0\rangle\otimes R$ where $R$ is injective by the corresponding weight-three restrictions. From $YB=BT$ and invariance of $X_1$, that single light string must be an eigenvector of $Y$, with a unit-modulus eigenvalue $y$. Injectivity forces $T x=yx$ for every $x\in X_1$.

For a unit vector $x\in X_1$ set $`g=\|Ax\|^2`$. The defining equation for $T$ implies

$$
 \frac{\langle Ax,YAx\rangle}{y}
   =\frac1{1-z}-(1-g).
$$

The left side has modulus at most $g$. The right side has real part $g-1/2$ for every unit phase $z\ne1$. Consequently $|g-1/2|\le g$ and **every input in $X_1$ must have $g\ge1/4$**. This necessity used no assumption that $Y$ is a reflection or preserves the original light history.

## 4 · The actual boundary

The following open intervals bound the *minimum* single-pass empty-body probability in each input subspace. The first-packet sectors remain orthogonal even after projection onto body vacuum, so the smaller minimum is the unrestricted one.

| Packets | First packet empty | First packet occupied |
|---:|---:|---:|
| 15 | (0.268781, 0.268782) | (0.229617, 0.229618) |
| 16 | (0.322219, 0.322220) | (0.265993, 0.265994) |

At 15, the first-occupied sector violates the necessary condition. The same witness fails at every shorter positive length because the forward empty-body probability cannot decrease as fresh slots arrive. Once empty, the forward body stays empty. At 16 both sectors pass the sufficient condition and $\binom{16}{4}=1820$ gives more than enough room for the two isometries. The zero-packet case cannot move charge. This proves the sharp threshold in this class.

[The direct calculation](../../../papers/relay-2026-12-28/Inside-R304/direct.py) separately constructs the light subspace in double precision. It propagates every column through the 10,626-dimensional weight-four space, including all reverse swaps. The norm difference from the prescribed isometry is below $10^{-9}$, also tested on a complex superposition. This numerical test checks the construction. The analytic result follows from the two inequalities and [integer certificates](../../../papers/relay-2026-12-28/Inside-R304/threshold.txt).

## 5 · What was paid

The 16 slots are used on **three** traversals. There are 48 applications of a beat or its inverse, two collective packet phases and one packet decoding unitary. Reading or losing a slot during the exchange can break the result. There is no assertion that a real astronomical source can be reversed. The [autonomous implementation](Clock.md) puts the schedule in a Hamiltonian, and makes explicit which interactions and input conditions still have to be supplied.

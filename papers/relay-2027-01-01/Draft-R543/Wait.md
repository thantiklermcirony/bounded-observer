# If only the answer stays fixed

**Daniel John Murray · Bounded Observer R543 · Unknown waiting time**

[Finite support enumeration and matrices](wait.py) · [Results](wait.txt) · [Stationary case](Dynamics.md)

Remove the stationarity assumption. Three readers have three levels each with unknown, simple local energy spectra. Their free generator is additive. There are two alphabets of three orthogonal pure states each. Within each alphabet every pair has the same reduced density matrix for every message. One fixed measurement must identify all six labels after any unknown common waiting time in an interval of positive length. There is no timing input to that measurement.

**Exactly two possibilities remain**, up to relabelling and changes of basis.

* The six states are stationary. The three centered spectra coincide. Six dimensions suffice for all histories.
* One alphabet is stationary. The second uses a moving three-level register and occupies nine dimensions over time. The six histories together span twelve dimensions. Two readers have opposite centered spectra and the third has their cyclic differences. Two of the three pairs can detect the motion without learning which of the three messages is being carried.

This sharp alternative explains the additional role of the checks in [Record](Record.md). The moving case cannot pass an exact trace test with budget three for that alphabet over a continuous range of waits. Requiring only exact answers leaves it possible.

## 1. Two restrictions from a clock-free decoder

The locally hidden pure states have the form derived in [Dynamics](Dynamics.md), section 2, which uses no stationarity. Each alphabet spans three product words built from three local orthonormal bases. Its states are Fourier sums of those words up to phases and names.

Under one perfect measurement, different labels have orthogonal **orbit spans**. Indeed the correct measurement effect is identity on each of its intended vectors and zero on all other labels' vectors. Conversely orthogonal spans give a decoder. For different labels $\psi,\varphi$ we therefore have $\langle\psi|e^{-itH}|\varphi\rangle=0$ on the difference interval, hence everywhere by analyticity. Two consequences follow.

1. Within an alphabet, the compression of each time evolution is diagonal in the message basis. In the three product words all its diagonal entries agree since the change of basis is flat. The three product words therefore have exactly the same total energy distribution by uniqueness of the finite Fourier expansion.
2. Between alphabets, for each pair of product words the time overlap vanishes identically. It factors into three local analytic functions by additivity. At least one factor must vanish identically, and simple local spectra then imply that the two local vectors have disjoint energy supports.

## 2. The finite step

For each laboratory let $S,T$ be the zero versus nonzero patterns of the two local bases in that laboratory's energy eigenbasis, with local basis vectors as columns. Let $R$ mark entry $(i,j)$ if column $i$ of $S$ and column $j$ of $T$ have any common energy. The three $R$ patterns have empty intersection by point 2.

The possible supports of three-dimensional unitary matrices are the six permutations, nine isolated entries with a complementary full two-by-two block, nine patterns with a single zero, and the full pattern. A column with just one entry forces an isolated row and column. Otherwise no two rows or columns may share exactly one entry, leaving at most one zero. Thus sizes are $3,5,8,9$. Each $R$ is one of the same patterns and has size at least that of either input.

For precision, the following small finite facts use the [exhaustive integer check](wait.py). Form the 25 masks just listed. For each of 625 ordered pairs take the union of the rectangles of column indices occupied in each row. This gives $R$. For every ordered triple of resulting masks discard nonempty intersections. The only sorted triples of sizes remaining are

$$
 (3,3,3),(3,3,5),(3,3,8),(3,3,9),(3,5,5),(3,5,8),(5,5,5).
$$

In the last case the isolated rows are all different and the isolated columns are all equal, or vice versa. For $|R|=5$ and $|S|=5$, the isolated row of $R$ is the isolated column of $S$, with the analogous statement for $T$. These claims are verified on the full discrete superset. They involve no tolerance on vector entries.

Consider the widths, highest minus lowest occupied energy, in the three columns of $S$ at one lab. They have the form $W,W,W-\delta$ in some order with $\delta\ge0$. Total widths add for product words. Since all three totals agree, a strict deficit anywhere requires three positive equal deficits in three different columns. Then all three $R$ sizes must be at least five and hence all equal five. All $S$ are two-by-two blocks with one isolated column, different at the three labs. The isolated $T$ columns for any nontrivial blocks would all be in the same position. Thus no $T$ can have a deficit, forcing all $T$ to be permutations.

The two $T$ product words away from that common isolated position differ in energy by a sum of three signed copies of the same positive gap. Each lab uses the two complementary energies of its $S$ block. Three such signed terms cannot add to zero, contradicting point 1. Interchanging the alphabets gives the same result. All local widths are therefore constant across the three columns.

There can be at most one lab with a non-permutation support in an alphabet. Only sizes eight and nine remain possible there, and no two $R$ sizes can both reach eight. A single size eight gives columns with different numbers of occupied energies, while the other two labs only translate those distributions. This contradicts point 1. A size nine requires the two other labs' energy sums to be independent of the word, by comparing the lowest energies. Then the three local distributions in the size-nine basis agree. Row normalization forces every probability to be $1/3$.

## 3. Solving the moving case

If all patterns are permutations, each word is an energy eigenvector and point 1 gives stationarity. Otherwise let $A$ have the full flat basis in the first alphabet. Its $R$ is full, so the other two labs use energy bases for both alphabets. Order the first alphabet's words as

$$
 |\widetilde i\rangle_A |i\rangle_B |i\rangle_C ,
 \qquad |\langle j|\widetilde i\rangle|^2=1/3.
$$

The last two spectra are $b_i,-b_i$ by the constant-sum property and centering. The second alphabet must use a disjoint matching of the last two labels, hence $(i,\pi i)$ for a three-cycle $\pi$. It cannot have a full basis at $A$ too. That would require $b_i-b_{\pi i}$ constant, and hence zero, contrary to simplicity. Therefore the second alphabet uses energy words in every lab. Order $A$ by its pairing in that alphabet. Then

$$
 a_i=b_{\pi i}-b_i,\qquad \sum_i a_i^2=3\sum_i b_i^2 .
$$

These differences must be distinct. The variance identity separates the moving and stationary cases. With $b=(-4,-1,5)$ the third field has levels $(3,6,-9)$. These satisfy all requirements. Conversely the specified supports with flat phases and these energies work. In the moving alphabet each projection onto one of the three $A$ energies has squared norm $1/3$ and the three projected messages are orthogonal there by flatness. They use nine dimensions. The other alphabet contributes three orthogonal stationary rays.

## 4. Observable difference

In the moving alphabet, measuring $B$ in its local energy basis reveals $i$ without conveying the message. The conditional state on $A$ is $e^{-itH_A}|\widetilde i\rangle$. Test it against its initial ray. The probability is

$$
 \left|\frac13\sum_j e^{-it a_j}\right|^2 .
$$

It starts at one, with continuous long-time mean $1/3$. Using $C$ instead of $B$ gives the same signal. The remaining pair is fixed and each single reader has state $I/3$. This is an age-sensitive correlation. It supplies neither an unbounded time coordinate nor a globally synchronized clock. A calibrated comparison to the initial basis is required.

The [matrix replay](wait.txt) verifies both realizations by energy projections and checks a perturbation preserving pair hiding but breaking the decoder. It also illustrates why a very short observation window can miss the motion. This exact classification uses launch purity, equality of pair states and an additive simple generator. [Separate tests](Swap.md) address the last dynamical restriction.

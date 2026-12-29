# Four register states cannot release two perfect singlets one qubit at a time

**Daniel John Murray · Bounded Observer R406 · 30 December 2026 · Written theorem for review**

[Correlations and capacity](Loans.md) · [Independent supply](Supply.md) · [Algebra checks](contact.py) · [Transcript](contact.txt)

A four-state register can release two consecutive singlets from a jointly mixed four-qubit tape if it starts correlated with the tape and can alternate between two conserving gates. What happens if the same gate has to act on each incoming qubit?

**Theorem.** Let the tape marginal be exactly $I_{16}/16$, with arbitrary initial correlations between the tape and a four-dimensional register $R$. A qubit has Hamiltonian $h=\mathrm{diag}(0,\Delta)$ with $\Delta>0$. Each contact uses the same unitary $U$ on the current qubit and $R$, commuting with $h\otimes I+I\otimes K$ for a fixed register Hamiltonian $K$. Outputs leave immediately. No additional memory, drive, feedback or intervention enters between calls. The probability of a singlet on outputs 1 and 2 and a singlet on outputs 3 and 4 cannot be one.

The conclusion holds even without imposing return of the register marginal. It concerns the two-pair problem and leaves longer streams at their respective minimum dimensions open.

## 1. Reverse the experiment

Suppose perfect release occurs. The final state must be the pure output $\psi\otimes\psi$ times a register state, where $\psi=(|01\rangle-|10\rangle)/\sqrt2$. By [Loans, section 2](Loans.md), every eigenvalue of the joint input is at most $4/16$. Unitarity therefore forces the final register to be $I_4/4$.

Purify it by a second register $R'$ in the state $\frac12\sum_l|l\rangle_R|l\rangle_{R'}$, using an energy eigenbasis. Undo the four contacts in reverse order, leaving $R'$ alone. The resulting pure state has tape marginal $I_{16}/16$. Its $RR'$ marginal is also $I_{16}/16$ by equality of the two dimensions and the Schmidt decomposition.

For completeness, the register energies now have a forced form. In the reversed pure state the 16 tape vectors multiplying the basis labels $|k\rangle_R|l\rangle_{R'}$ are mutually orthogonal with equal nonzero norm. Energy conservation places each in tape energy $2\Delta+E_l-E_k$. Thus all register energy differences are integer multiples of $\Delta$ with magnitude at most $2\Delta$. The tape energies $0$ and $4\Delta$ each need exactly one vector. This forces width $2\Delta$ and simple endpoints. After shifting the energy origin the register has ground vector $g$, middle plane $\mathcal M$ at $\Delta$, and top vector $e$ at $2\Delta$.

## 2. What the reversed pair must do

Write $J=U^\dagger$. Blocks of $J$ are register operators, with the reverse output wire indexing rows and the reverse input wire indexing columns,

```math
 J=\begin{pmatrix}A&B\\C&D\end{pmatrix},
 \qquad J_{ui}=(\langle u|\otimes I)J(|i\rangle\otimes I).
```

In this proof $D$ denotes the lower right block. The first reversed pair enters on physical wires 4 then 3, the next on 2 then 1. Reversing the order within a singlet gives only an overall sign. Use $\psi$ in reverse contact order. If the first and second reverse outputs for a pair are $u,v$, respectively, its register amplitude is $G_{uv}/\sqrt2$, where
$$
 G_{uv}=J_{v1}J_{u0}-J_{v0}J_{u1}.
$$
The rightmost factor acts first. In particular
$$
 G_+=G_{00}=BA-AB,\quad G_-=G_{11}=DC-CD,\quad
 G_{01}=DA-CB,\quad G_{10}=BC-AD. \tag{1}
$$
The blocks $A,D$ preserve register energy, $B$ raises it by $\Delta$, and $C$ lowers it by $\Delta$. Thus $G_+$ raises, $G_-$ lowers, and the other two operators preserve energy. Denote the neutral index set by $`\mathcal I=\{01,10\}`$.

Tracing the two wires gives the channel $\Phi(X)=\frac12\sum_iG_i X G_i^\dagger$. Hence $\sum_i G_i^\dagger G_i=2I$. More strongly, the 16 products $G_iG_j$ form an orthonormal basis of register matrices for the inner product $\mathrm{Tr}(X^\dagger Y)$. Indeed, in the reversed purification, order the two pair labels as $i$ for the later reverse pair and $j$ for the earlier one. The corresponding vector on $RR'$ is the list of entries of $G_iG_j$ divided by four. The tape marginal is $I_{16}/16$, which gives the claimed orthonormality. Equivalently $\Phi^2$ is completely depolarizing.

For each $j$, summing the four squared Hilbert–Schmidt norms $`\|G_i G_j\|_{\rm HS}^2`$ gives $`4=2\|G_j\|_{\rm HS}^2`$. In particular every $G_j$ has squared norm two.

## 3. The pair identities determine two middle directions

Write $G_+=|u\rangle\langle g|+|e\rangle\langle v|$ for $u,v\in\mathcal M$. Then

```math
 \|u\|^2+\|v\|^2=2,\qquad |\langle v,u\rangle|=\|G_+^2\|_{\rm HS}=1.
```

Equality in Cauchy–Schwarz and in the arithmetic-geometric mean inequality forces both vectors to be unit and parallel. Thus $G_+$ takes $g$ to a unit vector $a$, takes $a$ to $e$ up to phase and kills the perpendicular middle direction. The same argument gives a unit vector $b=G_-e$ with $G_-b$ equal to $g$ up to phase. Now

```math
 1=\|G_-G_+\|_{\rm HS}^2=1+|\langle b,a\rangle|^2 .
```

The first term on the right is the contribution from $a$, and the second from $g$. Thus $a,b$ form an orthonormal basis of $\mathcal M$.

For $i\in\mathcal I$ write $G_i g=x_i g$ and $G_i e=y_i e$. Trace preservation gives $`\|x\|=\|y\|=1`$. Completeness of the products at the two matrix entries $gg,ee$ gives
$$
 0=\sum_{ij}\overline{\langle g|G_iG_j|g\rangle}
                 \langle e|G_iG_j|e\rangle=(x^\dagger y)^2.
$$
Only neutral-neutral products can contribute to both diagonal entries. Thus $x,y$ are orthonormal in two dimensions. For each neutral index,

```math
 1=\|G_iG_+\|_{\rm HS}^2=\|G_i a\|^2+|y_i|^2,\qquad
 \|G_i a\|^2=|x_i|^2. \tag{2}
```

These deductions only concern the pair operations. The restriction to the same contact on both wires is crucial in the next step.

## 4. The first wire contradicts the pair

Write $Dg=d g$, $Ae=\alpha e$. The unique lowest and highest total-energy vectors give $Ag$ and $De$ unit norm. Also $Cg=Be=0$. Hence (1) and orthonormality of $x,y$ give
$$
 |d|=|x_{10}|=|y_{01}|=|\alpha| .
$$
Put $s^2=1-|d|^2$. The input column $|1,g\rangle$ gives $`\|Bg\|=s`$. This is positive, since $Bg=0$ would give $G_+g=0$.

Consider now a reverse pair with register input $a$. This is an operator test on the derived channel, so it is valid even if the register in the original reversed purification was mixed. By (2) and $G_-a=0$, the probability that its **first** wire exits as 1 is

```math
 \tfrac12\big(\|G_{10}a\|^2+\|G_{11}a\|^2\big)=|d|^2/2.
```

That wire enters the first contact with marginal $I/2$, independent of the register. Its entanglement with the second wire cannot affect this marginal after the first contact, and later operations leave it untouched. Computing the same probability directly gives

```math
 \tfrac12(\|Ca\|^2+\|Da\|^2)
  =\tfrac12(1+\|Ca\|^2-\|Ba\|^2).
```

The last equality uses the column $|1,a\rangle$. Thus $`\|Ba\|^2-\|Ca\|^2=s^2`$.

The row $|0,e\rangle$ has contributions from $|0,e\rangle$ and the columns $|1,\mathcal M\rangle$. Its unit norm gives $`\|B|_{\mathcal M}\|_{\rm HS}^2=1-|\alpha|^2=s^2`$, since $B$ maps the plane to the top line. Therefore $Ca=0$, $`\|Ba\|=s`$ and $Bb=0$. The pair relation $G_+b=0$ now gives $BAb=0$. Since $A$ preserves the plane and the kernel of $B$ there is precisely the line of $b$, we have $`Ab\in\mathrm{span}\{b\}`$.

There are two possibilities.

* If $d\ne0$, the row $|1,g\rangle$ gives $`\|Cb\|^2=1-|d|^2`$ using $Ca=0$. The column $|0,b\rangle$ then gives $`\|Ab\|=|d|>0`$. The column $|0,a\rangle$ gives $`\|Aa\|=1`$, and its orthogonality to $|0,b\rangle$ and $|1,g\rangle$ under $J$ gives $Aa\perp Ab$ and $Aa\perp Bg$. Hence $Bg$ lies on the line of $b$.
* If $d=0$, then $|x_{01}|=1$. Equation (1) gives $`\|CBg\|=1`$. Since $`\|Bg\|=1`$, $C$ is contractive and $Ca=0$, we again have $Bg$ on the line of $b$.

In both cases $BAg-ABg$ belongs to the line of $b$, contradicting $G_+g=a$. This proves the exclusion.

## 5. Where the limit applies

A strict gap from perfect success also exists, although this proof gives no useful numerical threshold. A rate above $15/16$ already forces the same spectrum by [Loans, section 5](Loans.md). After shifting energy and choosing a basis, the set of conserving gates for that spectrum and the set of joint initial states with the specified tape marginal are compact. The success probability is continuous. Its maximum there is attained and is below one. All other spectra give rates at most $15/16$.

A check on the gate assumption is to alternate the following two reverse contacts. With two register qubits $p,q$ and incoming bit $i$, use $(i,p,q)\mapsto(q,i,p)$ on the first contact and identity on the second, repeating for the next pair. Both conserve the common excitation number. The first contact emits $q$ and stores the first half of a fresh singlet, the second emits its partner. After two pairs the register contains two independent mixed halves. It has lost all dependence on its starting state, including correlations with an external reference. The reverse purification therefore has exactly the required mixed tape, and the register stays mixed at every boundary when started mixed. Reversing this schedule realizes the forward target with two different gates. A clock that supplies this alternation consumes an additional resource.

The [calculations](contact.py) check the reverse indices, first-wire marginal, four-call purification, pair identities and both branches of the final algebra. The exclusion follows from the proof above. The examples are synthetic and supply no empirical claim.

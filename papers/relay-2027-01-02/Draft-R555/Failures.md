# Three things the output rule does not give you

[Argument](Split.md) · [Proof](Split.lean) · [Exact examples](lists.py) · [Transcript](lists.txt)

## 1. A perfectly dark comparison can still be wrong

Take $F(x)=x^3$ on nonnegative integer counts. Let $A(s)=s^3/4$ and $R(x,y)=3(x+y)(x-y)^2/4$. These nonnegative outputs add correctly and equal piles give zero at the second port. Adding a token to both inputs changes the second reading by $3(x-y)^2/2$. It remembers the previous difference. The third difference on three singletons equals six. Thus equal-input darkness and conservation do not imply the new premise.

## 2. The exact split of an odd total is undetermined

For the readouts of the main theorem, define

$$
\phi(s)=A(s)-A(0)-L(s)-Q(s)/2+C(s)/2 .
$$

Comparing $(x,0)$ with $(x+t,t)$ shows $\phi(x+2t)=\phi(x)$. Substitution gives

$$
R(x,y)=R(0,0)+\frac{C(x)+C(y)}2 + \frac{\mathcal D(x,y)}2-\phi(x+y).
$$

On a free list of tokens the function $\phi$ can depend only on the parities of their counts. Its value on doubled lists is zero. If a given list is the sum of two identical available lists, the ambiguity vanishes there. These identities are checked in **parity**, **outlet** and **divisible**.

For $F(n)=n^2$, one valid choice is $A(s)=s^2/2$, $R(x,y)=(x-y)^2/2$. A second adds $1/2$ to the first output and subtracts it from the second whenever $s=x+y$ is odd. Both outputs stay nonnegative because odd totals have an odd difference. The readings at $(1,0)$ differ. Their input scores, all doubled checks and all common-addition checks agree.

## 3. A finite capacity can hide a negative direction

Fix any positive even capacity $N$. Each list has two token counts. For a pair $x,y$ use $s=x+y$, $v=x-y$, and let $|s|$ count the total input tokens. Define

$$
Q(i,j)=(i+j)^2+2ij/N,\quad F(x)=Q(x),\quad
A(s)=Q(s)/2-|s|/4,\quad R(x,y)=Q(v)/2+|s|/4.
$$

Conservation is exact. Adding $t$ to both inputs increases $R$ by $|t|/2$ whenever both readings can be taken. Every direct input is nonnegative and every feasible duplicate check passes. The first output is nonnegative by integrality. For $v=(i,j)$, the bound $4ij\ge-(|i|+|j|)^2$ yields

$$
R(x,y)\ge |s|(1-|s|/N)/4\ge0
$$

throughout the capacity. Nevertheless $Q(1,-1)=-2/N$. Take $N/2$ tokens of opposite kinds on opposite sides. This saturates the finite bound at zero. One more on each side gives a negative result. Extending the rule to all finite lists would be impossible. A finite instrument is not thereby inconsistent.

With a fixed empty baseline one can also hide a term of order $1/N^2$. Replace $2ij/N$ by $8bij/N^2$, take $F=Q+b/2$, $A(s)=Q(s)/2$ and $R(x,y)=Q(v)/2+b$ for $b>0$. Then $R\ge b(1-|s|^2/N^2)$ on the finite domain. At $v=(1,-1)$ the negative score is $-8b/N^2$. The constructions here are on paper, with a numerical check of the first family. They do not specify a journey algebra or show that a physical device implements the cap.

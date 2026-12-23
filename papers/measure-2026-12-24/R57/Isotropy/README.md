# A test for a changing expansion coefficient

[Exact tests](check.py) · [Numbers](results.txt) · [Lean algebra and integration](Isotropy.lean) · [Lean log](Lean-log.txt)

**Result.** A particular combination $\eta$ of momentum derivatives of a local current determines the running of the homogeneous coupling,
$$
 \boxed{\frac{d^2 H^2}{d\rho^2}=-\frac{\eta}{36t}.}
$$
Here $t$ is a fixed nonzero normalization of the current. The equality assumes the lower-order tests below. When the current law holds through second order, $\eta=0$. The square of the rate is then affine in density. A smooth counterexample passes even the first-order tests. This is a conditional test of a canonical model.

## 1. What has to be accessible

Fix the spatial Einstein tensor $Y=0$ and use diagonal momentum values $X$ in one orthonormal frame. Write $I=(1,1,1)$, and use the diagonal cofactor product

```math
 (S\times T)_1=(S_2 T_3+S_3 T_2)/2
```

and cyclic permutations. Then $I\times I=I$ and the inverse of $T\mapsto I\times T$ is $LT=(\sum_i T_i)I-2T$. Let $A=F_X$, $D=F_Y$ for the gravitational part of the scalar constraint, restricted to these data. Assume permutation covariance and three continuous momentum derivatives of $A,D$ locally. Define $U=\partial_X A$, $V=\partial_X D$ and
$$
 G(T)=D\times UT-A\times VT .
$$
This is the momentum coefficient in the bracket current of the Record-Law calculation. The test requires its three diagonal entries. The letters $S,T$ denote arbitrary diagonal changes of the **point value** of momentum. These derivatives differ from the spatial gradient whose coefficient is $G$.

For each $X=xI$ in a connected interval, assume $G(T)=tT$ with the same $t\ne0$ and that the first antisymmetrized momentum derivative vanishes there. A common convention is $t=-2\beta$ in rod units. The full law through second order in diagonal deviations suffices for these conditions and for $\eta=0$. The derivation uses no curvature variation of the test backgrounds. The response $D$ to curvature is retained as an unknown function. Access to the current and the indicated changes is a premise.

## 2. Only two shear tests

At $xI$ write $A=a I$, $D=d I$ with primes denoting $x$ derivatives. Permutation covariance makes $U,V$ scalar on the trace and traceless diagonal subspaces, since any matrix commuting with permutations has a common diagonal entry and a common off-diagonal entry. Denote the respective eigenvalues by $(a',u)$ and $(d',v)$. The value test gives
$$
 da'-ad'=t,\qquad du-av=-2t .
$$
Commuting the mixed derivatives of $A,D$ gives the local identity
$$
 \Omega(S,T)=\tfrac12[\partial_S G(T)-\partial_T G(S)]
        = VS\times UT - VT\times US .
$$
For $S=I$ and a nonzero traceless $T$, vanishing gives $d'u=a'v$. Solving gives $u=-2a'$, $v=-2d'$, so $U=a'L$, $V=d'L$ at every isotropic point. No kinetic inverse was taken.

Choose $P=(1,-1,0)$, diagonal coordinate units $E_i$ and $R_i=I\times E_i$. Set
$$
 J(S,T)=\partial_P\Omega(S,T),\qquad
 B=J(I,R_1),\quad C=J(R_1,R_2),\quad
 \eta=2(B_1+B_2-B_3)+4 C_1 .
$$
Thus only four scalar entries of two differentiated comparisons are needed at the second step. To see what they measure, put $M=a'\partial_P V-d'\partial_P U$ at the point. The product rule yields
$$
 J(S,T)=MS\times LT-MT\times LS .
$$
By equality of mixed derivatives, $(\partial_P U)I=\partial_I(UP)=-2a''P$ and likewise for $V$. This uses only derivatives along the isotropic line of the already determined shear eigenvalues. Thus $MI=mP$ with $m=-2(a'd''-d'a'')$. Write $b=MR_1$, $c=MR_2$. Since $LR_i=E_i$,
$$
 B=mP\times E_1-b\times I,\quad C=b\times E_2-c\times E_1 .
$$
Consequently $2(B_1+B_2-B_3)=m-2b_3$ and $4C_1=2b_3$. Every unknown shear entry cancels, giving $\eta=m$.

## 3. One consequence for the homogeneous clock

Differentiating the trace identity gives $da''-ad''=0$. Together with the measured contraction this implies
$$
 2t a''=-a\eta,\qquad 2t d''=-d\eta .
$$
Use proper-time rate $H=a/2$ and additive density $\rho=-F(xI,0)$, so $\rho'=-3a$. On a regular branch $a\ne0$,
$$
 \kappa(\rho)=\frac{dH^2}{d\rho}=-\frac{a'}6=\frac{u}{12},
 \qquad \frac{d\kappa}{d\rho}=\frac{a''}{18a}=-\frac{\eta}{36t}.
$$
In particular an error $|\eta|\le\epsilon$ throughout the interval, with exact lower-order tests, bounds the change in $\kappa$ by $\epsilon|\Delta\rho|/(36|t|)$. If $\eta=0$, the mean value theorem gives $a'$ constant and
$$
 H^2-H_0^2=\kappa(\rho-\rho_0).
$$
This integrated identity holds even at a zero of $a$ by differentiating $a^2/4-\kappa\rho$ in $x$. A clock with reciprocal rate requires a separate regular branch. In the R56 separated-probe ansatz, if the response generator obeys $\mathcal F'(\rho)=1/H$ and the mixed term cancels, the susceptibility must be
$$
 C_{\rm probe}=-\mathcal F''(\rho)=\frac{\kappa}{2H^3}=\frac{u}{24H^3}.
$$
This fixes the density dependence and ties the coefficient to shear. It does not fix a universal numerical value. Positive shear stiffness $u>0$ gives a positive slope. A singular branch survives these flat tests. For example $`F=a_0\mathrm{tr}\,X+(d_0I-(t/a_0)LX):Y`$ with $a_0>0$ has $`G=t\,\mathrm{Id}`$ at $Y=0$ and constant $H$. Other curvature tests can impose additional restrictions.

## 4. Why the second comparison matters

Let $`x=\mathrm{tr}\,X/3`$, $S=X-xI$, $c=1-\mathrm{tr}(S^2)/3$, and use the smooth scalar
$$
 F=-3e^{-x}+e^{-x}\mathrm{tr}(S^2)+e^x(cI-2S):Y.
$$
At $Y=0$, $A=e^{-x}(cI+2S)$ and $D=e^x(cI-2S)$. For $T=wI+T_0$ with $T_0$ traceless, $\delta c=-2\mathrm{tr}(ST_0)/3$. Direct substitution gives
$$
 G(T)=-2w(c^2 I-4S\times S)+2(\delta c) S-2cT_0 .
$$
Thus $G(T)=-2T+O(|S|^2)$ at **every** isotropic background, and the shear stiffness is positive. Yet $\rho=3e^{-x}$, $H=e^{-x}/2$, and $H^2=\rho^2/36$. The diagnostic gives $\eta=4$, $t=-2$ and precisely $1/18$ for the second derivative. At $S=P/2$ the trace test gives $G(I)=(-25,-25,-61)/18$ instead of $-2I$. This challenges the lower-order inference only.

The Python replay evaluates rational derivatives of these currents by exact centered differences with quartic cancellation, and tests three affine examples including a varying $D$. Lean checks the shear algebra, contraction, derivative ratios and integration given their input identities. The current reduction, tensor differentiations and physical access assumptions are separate analytic steps. The result does not classify the full gravitational constraint or its behavior away from the isotropic line.

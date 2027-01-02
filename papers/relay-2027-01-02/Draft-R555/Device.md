# Can a late choice check a contrast in an earlier record?

**R555 · Conventional quantum example and proposed calibration**

[Exact calculation](device.py) · [Transcript](device.txt)

Prepare a route qubit and a separate tag qubit. Read the route apparatus first, including both marker bits. Seal that record with a trial number. Only then choose which question to ask the tag. The later answer groups the earlier records in two different ways. No earlier mark has to change.

## An apparatus reaching one eighth

Use orthogonal routes $P,Q$. The stored bits are $a=10$ for Alice only, $b=01$ for Bob only, $c=11$ for both and $d=00$ for neither. Starting with blank markers, let the route control preparation of

$$
 |m_P\rangle=(3|10\rangle+|01\rangle+\sqrt6|00\rangle)/4,\qquad
 |m_Q\rangle=(|10\rangle+3|01\rangle+\sqrt6|00\rangle)/4.
$$

Leave the route unchanged in this step. The two images remain orthogonal because the route labels are orthogonal, so this isometry extends to a unitary. Copy the marker bits to the readers in the displayed basis. No other record distinguishes the two routes within a bin. Apply a Hadamard to the route, taking the minus output as rejection. Store both successes and rejections.

For a separately prepared route $v=(x,y)$ the state is $`(x|P\rangle+y|Q\rangle)/\|v\|`$. The two port amplitudes within a marker bin add or subtract the corresponding components. With $p_z=|\langle z|m_P\rangle|^2$ and $q_z=|\langle z|m_Q\rangle|^2$, the rejected score is

```math
 r_z(v)=2\|v\|^2\Pr(z,\mathrm{reject}\mid v)
       =(x\sqrt{p_z}-y\sqrt{q_z})^2.
```

The axis laws in sixteenths are $(9,1,0,6)$ and $(1,9,0,6)$. Balanced rejection is $1/8$. The rates at $(1,3)$ and $(3,1)$ are both $11/40$. This is a conventional quantum realization of the sharp table. Coherent control, stable phases and the availability of separate registers are supplied here.

## Two ways to group the same early records

Write $w_k=(1,k)$ and $e=(0,1)$. For $k=1,2$ prepare

```math
 |\Psi_k\rangle=\frac{|0\rangle|w_k\rangle+|1\rangle|e\rangle}{\sqrt{D_k}},
 \qquad D_k=\|w_k\|^2+\|e\|^2=k^2+2 .
```

The kets inside the numerator are **unnormalized** route vectors. Equivalently, rotate the tag to amplitudes $`\|w_k\|/\sqrt{D_k},1/\sqrt{D_k}`$ and use controlled rotations to prepare the corresponding unit route states. Keep the tag isolated while the route apparatus runs. Generate the later basis choice independently, with no feedback to the sealed log.

In the computational basis $Z$ the branches are $w_k,e$. In the Hadamard basis $X$ they are $w_{k+1},w_{k-1}$, each with an extra amplitude factor $1/\sqrt2$. In each setting count a joint event per launched trial of that setting, **without dividing by the number of tags of that kind**. The table gives the two raw joint probabilities for bin $a$ and rejection, alongside the factor that converts each to the corresponding $r_a$.

| $k$ | Tag basis | Branch fractions | Raw joint probabilities | Multiply by |
|---|---|---|---|---:|
| 1 | $Z$ | $2/3,\ 1/3$ | $1/24,\ 1/96$ | 6 |
| 1 | $X$ | $5/6,\ 1/6$ | $1/192,\ 3/64$ | 12 |
| 2 | $Z$ | $5/6,\ 1/6$ | $1/192,\ 1/192$ | 12 |
| 2 | $X$ | $5/6,\ 1/6$ | $0,\ 1/96$ | 24 |

The factors are $2D_k$ for $Z$ and $4D_k$ for $X$. The untagged early distribution is unchanged. With the independent branch identifications below, equality of the two raw sums gives

$$
 r_z(w_{k+1})+r_z(w_{k-1})=2r_z(w_k)+2r_z(e).
$$

Eliminating $r_z(w_2)$ gives $3r_z(w_1)-r_z(w_3)=2r_z(w_0)-6r_z(e)$. Exchange the route coordinates in both $w_k$ and $e$ for the other test. The table then applies to bin $b$. Both required contrasts are $3/4$.

## How to check the branch identification

1. Randomly interleave direct preparations of the unit routes and the normalized vectors for all branch settings. Count exposure before the apparatus. Verify phase, axis splitting, branch frequencies and both marker bits on separate calibration trials.
2. On a bypass sample replace the marker apparatus with a trusted route analyzer. Check the joint frequency of each tag and each route projection against the predicted branch fraction times the direct projection frequency. Test the route basis and its equal plus/minus superpositions. For these real pure targets the two measurements fix the diagonal and real coherence and saturate the positive-matrix bound on its magnitude. No imaginary part can remain in a trusted qubit. This does not exclude an additional unobserved state carrying preparation information.
3. In separate randomized trials through the actual apparatus, compare each tagged joint frequency to the branch fraction times the direct event frequency. Include both ports and each marker pair. This tests transfer beyond the bypass. Reserve fresh trials for the balanced prediction. Any claim across runs needs control of drift and the same preparation and measurement rules. With untrusted devices, the operational comparison supplies a measured premise, not an independent derivation of quantum mechanics.

**Why no-signalling alone falls short.** In the first $X$ table change the four bin-$`a`$ entries in order reject plus, reject minus, accept plus, accept minus from $(1,9,25,9)/192$ to $(5,5,21,13)/192$. Every early event summed over tags, every tag frequency and even every marker-bin total within a tag is unchanged. The plus rejection now disagrees with direct preparation of $(1,2)$. The untagged equality still holds, so it cannot by itself identify the branches. This altered table is a logical counterexample to that inference.

## Losses and finite errors

Use a source counter independent of detection. Keep a missing symbol for each marker, port and tag. Include missing tags in the early marginal. Keep unmatched trial numbers, preparation failures, ambiguous clicks and lost logs in the exposure budget. If no complete source count or independent bound on omitted launches is available, the conversion is unverified.

For an event with fully recorded probability $h$ and unresolved probability $\ell$, its ideal probability lies in $[h,h+\ell]$ **if loss only hides outcomes**. One may count only ambiguous records compatible with that event. Use simultaneous sampling limits on both quantities. Multiply intervals by the corresponding factor in the table, or by $`2\|v\|^2`$ for direct runs. For each branch compare the two converted intervals, taking the largest possible absolute difference as an error allowance. An actual change of state or an erroneous label needs a separate model or bound. The script tracks all 16 missing-field patterns with different tag efficiencies in the two bases.

Let $\delta_{X+},\delta_{X-},\delta_{Z0},\delta_{Z1}$ bound the four branch differences in score units at one stage. If the early event rates differ by at most $\nu_k$ in raw probability, the absolute recurrence error is at most

$$
 E_k=4D_k\nu_k+\delta_{X+}+\delta_{X-}+2\delta_{Z0}+2\delta_{Z1}.
$$

Allow $2E_1+E_2$ on the final contrast, separately for each route order. Calibrate the axis scores against the route laws as well. Any uncertainty in that identification must be added with the corresponding coefficients 2 and 6. These are conservative error bounds. No physical measurement or statistical power claim is made.

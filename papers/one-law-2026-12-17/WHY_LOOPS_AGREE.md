# Why short loops agree

Draft for The Bounded Observer, 15 December 2026. Marks: **[Lean]** checked by the Lean proof assistant, **[P]** proved under stated premises, **[D]** derived and awaiting review, **[H]** open bet, **[F]** proposed here and ruled out.

**Added 16 December 2026.** Working note. Some premises used here have been replaced since: see section 9 of [`THE_ONE_LAW.md`](THE_ONE_LAW.md). This note asks why space is smooth, as if space came first. From inside the question is shorter: why do small loops leave little? That is a bet (S2 in that section), and it is still open. That they leave nothing at all is something nobody could ever show, because every check has some width **[P]**. For steps told by one number a machine has checked the like: no finite list of sums, however sharply checked, can show that they simply add **[Lean]** (`flat_is_never_shown`).

**Correction.** [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) extends this note to speeds and finds an error in it. Counting records explains why loop values are *sharp*. It does not explain why they are *small*. Read literally, premise A1 below would forbid the Earth's gravity, so it must be read as "matched once the curvature due to contents is allowed for". The prediction in section 5 concerns the spread and is unaffected.

## 1. Result

[`WHY_SPACETIME.md`](WHY_SPACETIME.md) found that space looks smooth where short loops agree, and left open why they do.

> **A place is a frame that finds itself again. It is sharp because many records make it.**

| Proposed answer | Verdict |
| --- | --- |
| Boundedness forces some agreement | True **[P]**, but too little |
| We live in a lucky patch of a scrambled web | Fails **[F]** |
| Frames are shared facts made of many records | Survives **[D]**, with two premises |

The surviving answer predicts how much loops should *disagree*: about a Planck length at every size **[H]**. A rival idea predicts far more, and an experiment has been designed to look for it.

## 2. Boundedness forces some agreement [P]

**Theorem 1.** However scrambled a web is, among enough routes from one observer to another, some two agree as closely as you like.

*Proof.* Each route turns the record by an element of $U(n)$ up to phase. That set is compact, so finitely many small cells cover it. With more routes than cells, two share a cell. Going out by one and back by the other is a loop that nearly closes. $\square$

Complete disorder is impossible for bounded records. But this gives scattered agreeing loops, not a space.

## 3. Luck does not explain it [F]

In an unbounded scrambled web, every finite pattern turns up somewhere, including flat patches. Could we be in one?

No. In such a web the next loop knows nothing of the last. The chance that it closes to within angle $a$ is $(a-\sin a)/\pi$, about $5\times10^{-5}$ for $a=0.1$. Ten in a row has chance $2\times10^{-43}$. A lucky patch should end at the next step. Ours goes on. So something makes agreement persist.

**Update.** This assumes that the next observer is given in advance. [`WHO_IS_NEXT_TO_WHOM.md`](WHO_IS_NEXT_TO_WHOM.md) drops that assumption, and the objection then weakens. Why unseen regions are as orderly as seen ones remains open.

## 4. A frame must find itself [D]

### Premises

**A1. Frames are shared facts.** For two observers to be neighbours, there must be a frame of directions between them. Like any shared fact (I2), it must be found the same when carried round and compared with itself. This is required for regions of every size that have a frame at all.

**A2. Frames are made of many records.** The frame of a region consists of the $M$ smallest records on its edge, all aligned. By the area rule, E2 in [`WHY_GRAVITY.md`](WHY_GRAVITY.md), $M$ is proportional to the edge's area.

Before any comparison, no turn is preferred over another.

### Derivation

If a loop turns records by an angle $\theta$, one record finds itself with chance $\cos^2(\theta/2)$, when the axis of the turn is at right angles to it. A frame needs records along more than one axis. As a simple measure I use the whole-frame return value of the loop, $|W/2|^{2}=\cos^2(\theta/2)$ for each record **[P]**. For $M$ records together it is

$$\cos^{2M}(\theta/2)\approx e^{-M\theta^2/4}.$$

Start with all turns equally likely, and keep those for which the frame is found to be itself. Then

$$\langle\theta^2\rangle\to\frac6M .$$

**So agreement is the law of large numbers.** One record gives a loose frame. Many give a sharp one. Nothing had to be flat beforehand. (See the correction at the top: what is sharp need not be flat.)

With $`M=A/(4\ln2\,\ell_P^2)`$ for a region of size $L$,

```math
\boxed{\ \theta\ \approx\ \frac{4\,\ell_P}{L}\ }
```

The factor 4 depends on the simple measure used. The form $\ell_P/L$ does not.

| Size | Typical turn |
| ---: | ---: |
| $10^{-34}$ m | 0.7, no usable direction |
| $10^{-15}$ m | $7\times10^{-20}$ |
| 1 m | $7\times10^{-35}$ |

Space is scrambled near the Planck length and smooth above it. Wheeler reached the same size of fluctuation in the 1950s, from the energy in a box, as [Carlip's review](https://arxiv.org/abs/2209.14282) recounts. Here it comes from counting records.

## 5. A prediction that takes a side [H]

Errors could build up in two ways.

- **Only the smallest loops are checked.** Their errors are then independent, and a sheet of them drifts. Larger loops get worse with size.
- **Frames of every size are checked (A1).** A frame of size $L$ has its own $M\propto L^2$ records. Larger loops then get *better* with size.

In the check, as loops widen from 1 to 16, the squared error grows from 1 to 256 the first way and falls from 1 to 0.004 the second.

A1 selects the second. A turn of $4\ell_P/L$ over a length $L$ is a shift of about four Planck lengths, **whatever the length**:

$$\delta L\sim\ell_P,\qquad\text{not}\qquad\delta L\sim\sqrt{\ell_P L}.$$

The second form is what [Verlinde and Zurek](https://arxiv.org/abs/1902.08207) propose for some holographic models. For a 5 m arm the two are roughly $10^{-34}$ m and $10^{-17}$ m. The [GQuEST](https://arxiv.org/abs/2404.07524) design aims to detect the larger one.

> **Prediction: GQuEST, and any interferometer like it, will find no fluctuation of the $\sqrt{\ell_PL}$ kind.**

**How it loses.** A confirmed signal of that kind. A1, A2 or both would then be wrong, and with them this account of smooth space.

**How strong is it?** Modest, and worth stating plainly.

- It predicts *nothing seen*, which many ordinary approaches to gravity also expect. A null result would not single out this programme.
- It sides against a serious proposal, in a test that can be done. A confirmed signal would do real damage.
- The Fermilab [Holometer](https://arxiv.org/abs/1512.01216) has already reached Planck-level sensitivity for some kinds of fluctuation. I found no published GQuEST result.

## 6. What is still assumed

**A1 is close to what it explains.** It says that where there is a frame, the frame agrees with itself. That is nearly the meaning of an overlap: charts agree where they meet. What is gained is that *rough* agreement, checked by many records, becomes extremely sharp agreement, with a calculable error. What is not gained is why there are frames at all.

**Update.** [`IS_SPACE_STABLE.md`](IS_SPACE_STABLE.md) finds that checking only the smallest loops is not enough, so A1 at every size is essential. It also gives a condition under which webs whose checks come out matched are smooth and not scrambled.

**The final question.** Could there be nothing but scrambled relays? The law allows it. Such a world would contain no neighbours, no shared facts and no observers who could report it. Whether that counts as an *explanation* of why there is a world with frames, or only as the edge of what can be asked from inside, I cannot settle. I think it is the edge.

**Gaps in the argument.**

- It covers turns only, and so not tides ([`ECHOES.md`](ECHOES.md)). Boosts have no equal-chance starting point, because speeds have no largest rapidity. [`WHY_SPEEDS_AGREE.md`](WHY_SPEEDS_AGREE.md) settles this with clocks. [`BOOSTS_COME_HOME.md`](BOOSTS_COME_HOME.md) shows that round trips through moving observers are themselves turns, but not that their values are spread evenly.
- The records on an edge were treated as aligned and separate. A real frame uses several directions, which changes the factor 4.
- A2 uses the area rule, which is itself assumed.
- The sheet in section 5 is a toy in which small turns add as numbers.

## 7. The chain, and its weakest links

| Step | From | Rests on |
| --- | --- | --- |
| Quantum records | Loops and boundedness | Rule 2, complex weights |
| Far and near | Boundedness | An unbounded web |
| Light cones, three dimensions | Smallest record | **S1: one universal record carries direction** |
| Smooth space | Frames of many records | **A1, A2**, steps add |
| Gravity | Content costs capacity | **E2: the area rule**, E3, E4 |

In this chain the area rule carries both smoothness and gravity. [`WHY_AREA.md`](WHY_AREA.md) derives it from closed loops, so the two support each other, and one of them must still be assumed. In [`THE_ONE_LAW.md`](THE_ONE_LAW.md), section 9, the area rule is no premise of its own any more. There it follows, nearly, from the bet that what is empty gives nothing.

## 8. Credit and checks

Sharp frames from many spins are standard in the study of quantum reference frames. The $\ell_P/L$ form is Wheeler's. References were checked by abstract or search summary. Whether section 4 is new has not been established.

[`check_agreement.py`](check_agreement.py) tests forced agreement, the failure of luck, the $6/M$ law, the two ways errors add and the size of the effect. Nothing here has had independent review.

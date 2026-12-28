# Ask what the same arrival remembers

**R358 · A direct check when the observer can read the surviving record**

[Apparatus](Movement.md) · [How calibration can fail](Context.md) · [Another observer's private choice](../Inside-R353/Inside.md) · [Network test](Loop.md) · [Proof components](After.lean) · [Log](After-log.txt)

There is an alternative to carrying a calibration from one instrument to another. Allow a second question of the same arrival. The additional access matters. If the internal record has already escaped forever, the experiment cannot be performed.

## 1. A two-step example with a sharp gap

Let a visible site $S$ and a hidden bit $A$ start in $|00\rangle$. Make the same unitary movement $`V=(H_S\otimes I_A)\mathrm{SWAP}_{S,A}`$ twice, as in [the finite implementation](Movement.md), with $H$ the equal real Hadamard splitter. Halfway through, apply idle or a home sign selected by the sender. The state after two steps is

```math
|+\rangle_S\otimes\frac{(-1)^b|0\rangle+|1\rangle}{\sqrt2}_A,\qquad b=0,1 .
```

A receiver without the sender's label first records the site. It is fair for either choice. **Now** test $A$ in the two orthogonal directions above. The receiver recovers $b$ with certainty at either site. The encoder can be entirely unknown. The test requires only that the decoder have access to what reached that site and no other clue to the label. The particular decoding circuit is an example. It reads before slot 6 of Movement, which would otherwise remove the mark. Extra records of this experiment must be budgeted, and the cleanup prescription for the original instructions need not still apply.

Suppose the arrival has total dimension at most three, arbitrary states and two complementary sharp site projections. The first reading is by projection and the decoder is a fixed binary effect for each site. Unknown ancillary inputs must be independent, so they can be absorbed into an effect. At least one site has dimension at most one. If absent it misses a half-probability event. Otherwise its state conditional on a visit is fixed. At that site some label has chance $r\le1/2$ of correct decoding, regardless of how often that label visits. Call its visit chance $p$. If $p\le1/2$, the chance of this site **and a correct guess** is at most $1/4$ instead of $1/2$. If $p\ge1/2$, the chance of this site **and an error** is at least $1/4$ instead of zero. This avoids any division by a low visit frequency.

Thus at least one of the two joint distributions differs from the ideal by at least $1/4$ in total variation. Equality holds with a common state $u$ at one site and two orthogonal states $v_0,v_1$ at the other. Send $(u+v_b)/\sqrt2$. Randomize the guess on the first site and read the label perfectly on the second. The sharp gap refers to arbitrary preparations. This check needs neither a calibrated imaginary phase nor a pure-state promise.

## 2. Why the last question must be protected

A memory of the sender's setting in the receiver's laboratory can give the same answers. There is also a different way to fake the table. If the first detector can copy a label before the sharp site restriction acts, it may hand it to the decoder. Both mechanisms violate the claimed boundary. The site subspace is a statement about everything the second operation can still use, not a count of visible pixels.

Keep the decoding operation independent of the sender's choice. A further comparison can use two distinct decoding questions chosen only after arrival. For example, apply one of four phases $1,-1,i,-i$ at the intermediate point. In the four-dimensional construction either antipodal pair can be read perfectly at both sites, and the other basis gives fair answers. Independent access to the question is essential for interpreting these as responses of one arrival. The [internal choice study](../Inside-R353/Inside.md) supplies a conditional way to generate such a protected choice. It cannot guarantee that an actual apparatus prevented an earlier signal from reaching the selector.

## 3. More sites and more labels

For $k$ equiprobable sites and $n$ possible messages, if a site has dimension $`d<n`$, some message has conditional success at most $d/n$. For a fixed decoding measurement the effects sum to identity on that site, so their traces sum to $d$. A density matrix has expectation of a positive effect at most its trace. This remains a bound on the hypothetical success when the message never arrives. The same two-event argument gives a maximum total variation error at least $(1-d/n)/k$. Perfect transmission requires at least $kn$ dimensions, attained by a separate orthogonal code at every site. A classical record can attain the perfect table too.

This last experiment tests how much survives a reading. [The loop study](Loop.md) asks a different question. Do apparently faithful deliveries to several observers admit the same physical account of preparation and readout?

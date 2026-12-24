# Knowing the law and knowing which case is yours

[Essay](../What-remains.md) · [Memory theorem](../Observer/README.md) · [Lean](Location.lean) · [Proof log](Lean-log.txt) · [Checks](../Observer/results.txt)

Two people are operating the gates of two reservoirs. Both are looking at the same accurate map. One reservoir is nearly empty. The other is almost overflowing. One should admit water and the other should release it. A complete account can specify both instructions. Which gate is under my hand?

This is the problem of self-location. A label on a gate, a sensation of position, or a remembered instruction may provide the missing fact. Its availability is a physical question. If both operators can already see the necessary label, it belongs in their available evidence from the beginning.

## The cost of a label

In the [controlled system](../Observer/README.md) make an extra label $k(h)$ visible alongside $x(h)$. A model must keep the label up to date as well as the rest of its predictions. No new influence on the transitions or answers is permitted in this calculation. Let $K$ be its alphabet and $M$ the remaining private alphabet.

**Location.trade** gives an exact equivalence. A choice of maintained label and a private model exists if and only if the original lab has a model using $K\times M$ as private memory. A model can pack both fields together, or split its original pair and expose the first part. Both conversions are explicit in Lean. Thus, by **Location.capacity**, with finite alphabets and response families, the capacity test is

```math
|K|\,|M|\ \geq\ |C_x|\quad\text{for every } x.
```

This is an existence result over labels we may design freely. The label has to be initialized and made available. A label assigned in advance could carry entirely irrelevant detail. In the [five-sign example](../Questions/README.md), a well-chosen two-valued label lowers the required number of private labels from 32 to 16. A perfectly duplicated public instruction leaves it at 32.

## A common description and a personal reading

**Location.common** proves that if the added text is any fixed function of the current outside reading, exactly the same private alphabets work before and after adding that text. The proof simply takes the old reading and recomputes the text whenever required. This is true even with very long text. Computation and time are free in the theorem. In a real lab a table of answers can save enormous time or make a calculation practical.

Suppose the common display describes every person, their location and what happens to each. Use histories consisting of that world together with the person whose question we must answer. If we erase which person supplied the question, the world description can be the same while the required answers differ. A location-sensitive input then has work to do. A distinguishable microphone, encrypted personal record or an internal sensation could all supply it. The mathematics has no preference about where it is stored.

The result concerns the information needed to select a response. It gives no additional spatial axis, universal centre, nonphysical agent or proof that self-location always costs anything. If all candidate positions require identical answers to every allowed question, the cost is zero bits.

When a person **uses** the text and changes a decision, the fixed-law reading comparison must be replaced with an intervention in the dynamics. A prediction printed on the display and a prediction never read are then different inputs. This distinction motivates the [human test](../Reports/README.md).

The philosophical context includes [Perry on the essential indexical](https://www.uvm.edu/~lderosse/courses/lang/Perry%281979%29.pdf) and [Lewis on self-locating belief](https://www.joelvelasco.net/teaching/3865/lewis79-attitudesdedictodese.pdf). In cosmology [Srednicki and Hartle](https://arxiv.org/abs/0906.0042) consider location uncertainty when observational records recur. Their probabilistic proposal is separate from this finite memory calculation.

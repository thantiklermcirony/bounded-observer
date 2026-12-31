# What can an observer build without borrowing the answer?

**Daniel John Murray · Bounded Observer R550 · 1 January 2027 · Local research edition**

[Try the two devices](R550-order.html) · [Main argument](Draft-R550/Inside.md) · [Gate order](Draft-R550/Order.md) · [Proposed trial](Draft-R550/Lab.md) · [Guide](Draft-R550/README.md) · [Verification log](R550-replay.txt)

An observer might be able to describe a perfect reference without being able to make it. That is a serious distinction for a theory that wants to put the observer inside the world.

A reference here means a quarter-turn in quantum phase, measured relative to another path. It lets two laboratories compare a part of their accounts that individual real readings can hide. A perfect score is −1 on two separate targets in the same launch. A turn repeated twice on one target measures something else.

## The result before geometry

Suppose comparisons are symmetric and a record agrees perfectly with itself. At any accuracy, assume a finite number of classes is enough that records in the same class agree to that accuracy. No distances, clocks or complex numbers are supplied.

Make a list, compare every pair including each entry with itself, and average the scores. Repeat using the cube of each score, then the fifth power and each higher odd power. If a near-perfect opposite is impossible, **some finite odd power must leave a positive average no matter which list is chosen**. Conversely, a pair approaching perfect opposition drives every one of those averages toward zero.

The [formal theorem](Draft-R550/Archive.lean) also proves what fails without the assumption. Imagine that every new name is different forever, and outputs are just one for a match and zero otherwise. Large lists of distinct names drive every average toward zero. There is never even one negative comparison. A two-valued vocabulary can conceal an unlimited demand for memory.

## The application

Consider two devices with 12 levels each. Give both paths the same number of calls to each gate. Change only their order. This cancels arbitrary constant phase choices attached to individual gates under the routing assumptions. Run the randomized order experiment in the [paper](Draft-R550/Order.md).

| Predicted quantity | Device with period three | Device with period four |
|---|---:|---:|
| Ordinary average in the limit | 0 | 0 |
| Average of cubed scores in the limit | 1/4 | 0 |
| Best pair score at any length | −1/2 | −1 |

The first average would miss the difference. The cubic average exposes an obstruction for one device. For the other, an explicit order reversal produces the reference. A zero cubic average by itself would not prove success.

## What the programme still owes

The formal criterion concerns comparisons. Its application to gates is a written argument assuming unitary operations, fixed statistics, shared settings within each launch and trustworthy routing. A real experiment needs independent launches, retained records and error bounds. Those requirements are now visible in the [240-trial protocol](Draft-R550/Lab.md). There are no laboratory outcomes in this edition.

The next issue is the controller itself. If the apparatus storing the path choices must obey the same restrictions, can it supply stable routing, fresh trials and a reliable record without a separately trusted reference? That question joins the measurement argument to the earlier work on memory, time and the cost of maintaining a record.

This result rules out one shortcut. The existence of a consistent mathematical extension alone cannot put the required operation into the hands of an observer. It leaves the selection of actual physical dynamics, the origin of spacetime and the emergence of living and conscious observers open.

import BoundedObserver.Tactics
import BoundedObserver.Law
import BoundedObserver.Verdict
import BoundedObserver.Units
import BoundedObserver.History
import BoundedObserver.Existence.Basic
import BoundedObserver.Existence.Group
import BoundedObserver.Existence.Chart
import BoundedObserver.Einstein
import BoundedObserver.Logit
import BoundedObserver.Dial
import BoundedObserver.Trichotomy
import BoundedObserver.Projective
import BoundedObserver.Ceiling
import BoundedObserver.Flow
import BoundedObserver.Fibre
import BoundedObserver.Extensions.SoftMax
import BoundedObserver.Audit

/-!
# The Bounded Observer: machine-checked spine

The mathematics of the programme, stated as theorems and checked by Lean. Each module names the
part of the capstone it formalises and says what it does not cover. `Audit.lean` is generated; it
prints the axioms behind every theorem in the library.
-/

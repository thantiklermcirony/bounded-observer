import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace Origin310

/- K r y is the additive map from the spin input at origin r to output y.
Complex linear maps may be used through their underlying additive maps.
All sums are unnormalised. -/
variable {G X Y B : Type*} [Fintype G]
variable [AddCommMonoid X] [AddCommMonoid Y] [AddCommMonoid B]
variable (K : G → G → X →+ Y)

/-- The coherent output for identical inputs at every origin. -/
def w0 (y : G) (x : X) : Y := ∑ r, K r y x

/-- For a fixed displacement class, y selects exactly one possible origin. -/
theorem unique_origin (e : G ≃ G) (x : X)
    (off : ∀ r y, y ≠ e r → K r y x = 0) (y : G) :
    w0 K y x = K (e.symm y) y x := by
  unfold w0
  refine Finset.sum_eq_single_of_mem _ (Finset.mem_univ _) ?_
  intro r _ hr
  apply off r y
  intro hy
  exact hr (by rw [hy, e.symm_apply_apply])

/-- Diagonal output tests allow even a nonlinear pairing that vanishes at
the zero pair. Both arguments must have the same displacement support. -/
theorem diagonal_at (e : G ≃ G) (x z : X)
    (hx : ∀ r y, y ≠ e r → K r y x = 0)
    (hz : ∀ r y, y ≠ e r → K r y z = 0)
    (T : G → Y → Y → B) (ht : ∀ y, T y 0 0 = 0) (y : G) :
    (∑ r, T y (K r y x) (K r y z)) = T y (w0 K y x) (w0 K y z) := by
  rw [unique_origin K e x hx y, unique_origin K e z hz y]
  refine Finset.sum_eq_single_of_mem _ (Finset.mem_univ _) ?_
  intro r _ hr
  have hy : y ≠ e r := fun h => hr (by rw [h, e.symm_apply_apply])
  rw [hx r y hy, hz r y hy, ht]

/-- In a single sector the sum over separate origins equals the coherent
answer for measurements diagonal in y. -/
theorem diagonal_kraus (e : G ≃ G) (x z : X)
    (hx : ∀ r y, y ≠ e r → K r y x = 0)
    (hz : ∀ r y, y ≠ e r → K r y z = 0)
    (T : G → Y → Y → B) (ht : ∀ y, T y 0 0 = 0) :
    (∑ r, ∑ y, T y (K r y x) (K r y z)) =
      ∑ y, T y (w0 K y x) (w0 K y z) := by
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun y _ => diagonal_at K e x z hx hz T ht y

section Displacements

variable [AddCommGroup G]
variable (P : G → X →+ X)
variable (split : ∀ x, (∑ s, P s x) = x)
variable (support : ∀ s x r y, y ≠ r + s → K r y (P s x) = 0)

def shift (s : G) : G ≃ G where
  toFun r := r + s
  invFun y := y - s
  left_inv r := add_sub_cancel_right r s
  right_inv y := sub_add_cancel y s

include support in
theorem single_shift (s y : G) (x : X) :
    w0 K y (P s x) = K (y - s) y (P s x) :=
  unique_origin K (shift s) (P s x) (support s x) y

include support in
theorem sector_kraus (s : G) (x z : X)
    (T : G → Y → Y → B) (ht : ∀ y, T y 0 0 = 0) :
    (∑ r, ∑ y, T y (K r y (P s x)) (K r y (P s z))) =
      ∑ y, T y (w0 K y (P s x)) (w0 K y (P s z)) :=
  diagonal_kraus K (shift s) (P s x) (P s z) (support s x) (support s z) T ht

include split support in
/-- Every output of an arbitrary coherent wave packet. Only completeness
and support of the splitting are needed, even with many displacements. -/
theorem packet (ψ : G → X) (y : G) :
    (∑ r, K r y (ψ r)) = ∑ s, w0 K y (P s (ψ (y - s))) := by
  calc
    _ = ∑ r, ∑ s, K r y (P s (ψ r)) := by
      refine Finset.sum_congr rfl fun r _ => ?_
      rw [← map_sum, split]
    _ = ∑ s, ∑ r, K r y (P s (ψ r)) := Finset.sum_comm
    _ = _ := by
      refine Finset.sum_congr rfl fun s _ => ?_
      rw [single_shift K P support]
      refine Finset.sum_eq_single_of_mem _ (Finset.mem_univ _) ?_
      intro r _ hr
      exact support s (ψ r) r y fun h => hr (by rw [h, add_sub_cancel_right])

include split support in
/-- With a fixed origin and output, only one displacement can contribute. -/
theorem resolve_input (r y : G) (x : X) :
    K r y x = K r y (P (y - r) x) := by
  calc
    _ = ∑ s, K r y (P s x) := by rw [← map_sum, split]
    _ = _ := by
      refine Finset.sum_eq_single_of_mem _ (Finset.mem_univ _) ?_
      intro s _ hs
      exact support s x r y fun h => hs (by rw [h, add_comm r s, add_sub_cancel_right])

include split support in
/-- Random origins with an unsplit input give an incoherent sum of the
coherent sector answers. This does not assert coherence between sectors. -/
theorem random_origin (x z : X) (T : G → Y → Y → B) (ht : ∀ y, T y 0 0 = 0) :
    (∑ r, ∑ y, T y (K r y x) (K r y z)) =
      ∑ s, ∑ y, T y (w0 K y (P s x)) (w0 K y (P s z)) := by
  calc
    _ = ∑ r, ∑ y, ∑ s, T y (K r y (P s x)) (K r y (P s z)) := by
      refine Finset.sum_congr rfl fun r _ => Finset.sum_congr rfl fun y _ => ?_
      rw [resolve_input K P split support r y x, resolve_input K P split support r y z]
      symm
      refine Finset.sum_eq_single_of_mem _ (Finset.mem_univ _) ?_
      intro s _ hs
      have hy : y ≠ r + s := fun h => hs (by rw [h, add_comm r s, add_sub_cancel_right])
      rw [support s x r y hy, support s z r y hy, ht]
    _ = ∑ r, ∑ s, ∑ y, T y (K r y (P s x)) (K r y (P s z)) :=
      Finset.sum_congr rfl fun _ _ => Finset.sum_comm
    _ = ∑ s, ∑ r, ∑ y, T y (K r y (P s x)) (K r y (P s z)) := Finset.sum_comm
    _ = _ := Finset.sum_congr rfl fun s _ => sector_kraus K P support s x z T ht

end Displacements

#print axioms unique_origin
#print axioms diagonal_at
#print axioms diagonal_kraus
#print axioms single_shift
#print axioms sector_kraus
#print axioms packet
#print axioms resolve_input
#print axioms random_origin

end Origin310

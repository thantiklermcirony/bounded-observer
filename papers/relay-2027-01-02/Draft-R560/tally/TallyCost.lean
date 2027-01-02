import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.Free
import Mathlib.LinearAlgebra.Dimension.FreeAndStrongRankCondition

/-! Finite memory price for order at a tally. See README.md. -/
namespace TallyCost
open Finset

variable {T S : Type} [Fintype T] [Fintype S]

theorem pay_for_copies (d : T → ℕ) (base : ∀ t, 1 ≤ d t)
    (move : S → T) (distinct : Function.Injective move)
    (k : ℕ) (lifted : ∀ s, 1 + k ≤ d (move s)) :
    Fintype.card T + Fintype.card S * k ≤ ∑ t, d t := by
  classical
  let I := univ.image move
  have size : I.card = Fintype.card S :=
    (card_image_of_injective univ distinct).trans card_univ
  have each (t : T) : 1 + (if t ∈ I then k else 0) ≤ d t := by
    split
    · next h =>
      obtain ⟨s, _, rfl⟩ := mem_image.mp h
      exact lifted s
    · simpa using base t
  have h := sum_le_sum (s := univ) (fun t _ => each t)
  rw [sum_add_distrib, sum_ite_mem] at h
  simpa [size] using h

variable {K : Type} [Field K] {V W : Type}
  [AddCommGroup V] [Module K V] [Module.Finite K V]
  [AddCommGroup W] [Module K W]
  (F : T → Type) [∀ t, AddCommGroup (F t)] [∀ t, Module K (F t)]
  [∀ t, Module.Finite K (F t)]
  (pack : (∀ t, F t) →ₗ[K] V) (separated : Function.Injective pack)
  (base : ∀ t, 1 ≤ Module.finrank K (F t))
  (move : S → T) (distinct : Function.Injective move)
  (suffix : ∀ s, W →ₗ[K] F (move s)) (kept : ∀ s, Function.Injective (suffix s))

include separated base distinct kept in
theorem transport_cost (k : ℕ) (rich : 1 + k ≤ Module.finrank K W) :
    Fintype.card T + Fintype.card S * k ≤ Module.finrank K V := by
  have bound := LinearMap.finrank_le_finrank_of_injective separated
  rw [Module.finrank_pi_fintype] at bound
  apply le_trans _ bound
  apply pay_for_copies _ base move distinct
  intro s
  exact rich.trans (LinearMap.finrank_le_finrank_of_injective (kept s))

include separated base distinct kept in
theorem below_two_copies (tight : Module.finrank K V < Fintype.card T + Fintype.card S) :
    Module.finrank K W ≤ 1 := by
  by_contra! bad
  have h := transport_cost F pack separated base move distinct suffix kept 1 (by omega)
  omega

variable [Module.Finite K W]

theorem phase_lock (narrow : Module.finrank K W ≤ 1)
    (read : W →ₗ[K] K) (x y : W) (same : read x = read y)
    (alive : read x ≠ 0) : x = y := by
  obtain ⟨v, hv⟩ := finrank_le_one_iff.mp narrow
  obtain ⟨a, ha⟩ := hv x
  obtain ⟨b, hb⟩ := hv y
  rw [← ha, ← hb, map_smul, map_smul, smul_eq_mul, smul_eq_mul] at same
  have nonzero : read v ≠ 0 := by
    intro h
    apply alive
    rw [← ha, map_smul, h, smul_zero]
  have ab := mul_right_cancel₀ nonzero same
  rw [← ha, ← hb, ab]

include separated base distinct kept in
theorem tally_forced (tight : Module.finrank K V < Fintype.card T + Fintype.card S)
    (read : W →ₗ[K] K) (x y : W) (same : read x = read y)
    (alive : read x ≠ 0) : x = y :=
  phase_lock (below_two_copies F pack separated base move distinct suffix kept tight)
    read x y same alive

omit [Module.Finite K W] in
/-- A common linear readback that multiplies by a fixed scalar on each
    step gives the same nonzero answer in either order. -/
theorem pilot (A B : W →ₗ[K] W) (read : W →ₗ[K] K) (a b : K)
    (ha : a ≠ 0) (hb : b ≠ 0)
    (pa : ∀ v, read (A v) = a * read v) (pb : ∀ v, read (B v) = b * read v)
    (x : W) (alive : read x ≠ 0) :
    read (A (B x)) = read (B (A x)) ∧ read (A (B x)) ≠ 0 := by
  rw [pa, pb, pb, pa]
  exact ⟨mul_left_comm _ _ _, mul_ne_zero ha (mul_ne_zero hb alive)⟩

/-- An order discrepancy can survive in a single ray. Two signed coordinate
permutations on the two-by-two periodic tally grid witness it. -/
abbrev Grid := Bool → Bool → ℤ
def east (v : Grid) : Grid := fun i j => v (!i) j
def north (v : Grid) : Grid := fun i j => if i then -v i (!j) else v i (!j)
def start : Grid := fun i j => if i || j then 0 else 1

theorem reversible (v : Grid) : east (east v) = v ∧ north (north v) = v := by
  constructor <;> funext i j <;> cases i <;> cases j <;> simp [east,north]

theorem phase (v : Grid) : north (east v) = -east (north v) := by
  funext i j
  cases i <;> simp [north,east]

theorem observable : north (east start) true true = -1 ∧
    east (north start) true true = 1 := by decide

end TallyCost

#print axioms TallyCost.pay_for_copies
#print axioms TallyCost.transport_cost
#print axioms TallyCost.below_two_copies
#print axioms TallyCost.reversible
#print axioms TallyCost.phase
#print axioms TallyCost.observable
#print axioms TallyCost.phase_lock
#print axioms TallyCost.tally_forced
#print axioms TallyCost.pilot

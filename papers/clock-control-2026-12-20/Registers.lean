import Pressure

/- Algebra after the spatial constructions of FaceMap.md. The hypotheses
   start after localization, comparison on cubes and face extraction. -/
namespace Registers
open Locality
open InsideKernel
open Reconstruction Balls Matrix Finset FromTheLaw
open scoped ComplexOrder

structure Tests (a b c : Row → Row) : Prop where
  emptyA : a 0 = 0
  emptyB : b 0 = 0
  emptyC : c 0 = 0
  cancel : ∀ u v w, u+v+w = 0 → a u + b v + c w = 0

/-- Null tests on three disjoint slots identify their responses and
    give the group law for loads. -/
theorem slots {a b c : Row → Row} (h : Tests a b c) :
    a = b ∧ a = c ∧ ∀ u v, a (u+v) = a u + a v := by
  have ac (u : Row) : a u + c (-u) = 0 := by
    simpa [h.emptyB] using h.cancel u 0 (-u) (by simp)
  have ab (u : Row) : a u + b (-u) = 0 := by
    simpa [h.emptyC] using h.cancel u (-u) 0 (by simp)
  have bc (u : Row) : b u + c (-u) = 0 := by
    simpa [h.emptyA] using h.cancel 0 u (-u) (by simp)
  have eq : a = b := funext fun u => add_right_cancel ((ac u).trans (bc u).symm)
  have eq' : a = c := by
    funext u
    have p := add_left_cancel ((ab (-u)).trans (ac (-u)).symm)
    simpa [eq] using p
  refine ⟨eq,eq',?_⟩
  intro u v
  have p := h.cancel u v (-(u+v)) (by simp)
  rw [← eq] at p
  exact add_right_cancel ((ac (u+v)).trans p.symm)

/-- The lists encode signed differences of eight face cancellations. -/
def Covered (a : Row → Row) (X Y : Table) : Prop :=
  ∀ i, ∃ n : ℕ, ∃ loads : Fin n → Row,
    X i + ∑ k, loads k = 0 ∧ Y i + ∑ k, a (loads k) = 0

def applyRows (a : Row → Row) (X : Table) : Table := fun i => a (X i)

theorem extraction {a b c : Row → Row} (h : Tests a b c)
    {X Y : Table} (m : Covered a X Y) : Y = applyRows a X := by
  let f : Row →+ Row := {toFun := a, map_zero' := h.emptyA, map_add' := (slots h).2.2}
  funext i
  obtain ⟨n,v,p,r⟩ := m i
  have u := congrArg f p
  rw [map_add,map_sum,map_zero] at u
  exact add_right_cancel (r.trans u.symm)

/-- Symmetric output on a covering experiment for each symmetric
    input is enough to invoke the earlier row theorem. -/
theorem one_rate {a b c : Row → Row} (h : Tests a b c)
    (w : ∀ X, Sym X → ∃ Y, Sym Y ∧ Covered a X Y)
    (cal : Continuous (fun t : ℝ => a (axis 0 t) 0)) :
    ∃ κ : ℝ, ∀ X Y, Sym X → Covered a X Y → ∀ i j, Y i j = κ * X i j := by
  have f0 : applyRows a 0 = 0 := funext fun _ => h.emptyA
  have sy : ∀ X, Sym X → Sym (applyRows a X) := by
    intro X sx
    obtain ⟨Y,syY,cov⟩ := w X sx
    rwa [← extraction h cov]
  have bal : Preserves (applyRows a) := by
    intro A B C D _ _ _ _ p
    change a (A 0) = a (B 1) + a (C 2) + a (D 3)
    rw [p,(slots h).2.2,(slots h).2.2]
  have ct : Continuous (fun t : ℝ => applyRows a (liftRow 0 (axis 0 t)) 0 0) := by
    unfold applyRows
    simpa only [(lift_ok 0 _).2] using cal
  obtain ⟨k,p⟩ := one_coefficient (applyRows a) f0 sy bal ct
  refine ⟨k,?_⟩
  intro X Y sx cov i j
  rw [extraction h cov]
  exact p X sx i j

def flip (X : Table) : Table := fun i j =>
  (if i = 0 then (-1:ℝ) else 1) * X i j * (if j = 0 then (-1:ℝ) else 1)

theorem flip_sym {X : Table} (h : Sym X) : Sym (flip X) := by
  intro i j
  unfold flip
  rw [h i j]
  ring

/-- A positive calibration and the derived cancellation certificates
    for the actual clock and geometric tables imply ruler agreement.
    The reference offsets have to be removed consistently first. -/
theorem from_face_tests {D : Directions (rooms cap) (left cap)} (B : Edges D)
    (T : Place → Matrix (Fin 4) (Fin 4) ℝ) (clocks : ClocksRead B T)
    {a b c : Row → Row} (h : Tests a b c)
    (w : ∀ X, Sym X → ∃ Y, Sym Y ∧ Covered a X Y)
    (cal : Continuous (fun t : ℝ => a (axis 0 t) 0))
    (pos : 0 < a (axis 0 1) 0)
    (observed : ∀ x, Covered a (flip (fun i j => T x i j))
      (flip (fun i j => ein (D.leaves x) i j))) :
    ∃ κ : ℝ, 0 < κ ∧ (∀ x, Matrix.of (ein (D.leaves x)) = κ • T x) ∧
      TwoRulersAgree B (2 * Real.pi / κ) := by
  obtain ⟨κ,rule⟩ := one_rate h w cal
  obtain ⟨Y,_,cov⟩ := w _ (lift_ok 0 (axis 0 1)).1
  have k := rule _ _ (lift_ok 0 (axis 0 1)).1 cov 0 0
  rw [extraction h cov] at k
  change a (liftRow 0 (axis 0 1) 0) 0 = _ at k
  rw [(lift_ok _ _).2] at k
  have hk : 0 < κ := by rw [k] at pos; simpa [liftRow,axis] using pos
  have fit : ∀ x, Matrix.of (ein (D.leaves x)) = κ • T x := by
    intro x
    have p := rule _ _ (flip_sym (X := fun i j => T x i j) (clocks.1 x)) (observed x)
    ext i j
    have r := p i j
    change ein (D.leaves x) i j = κ * T x i j
    by_cases hi : i = 0 <;> by_cases hj : j = 0 <;> simpa [flip,hi,hj] using r
  have hp : 0 < 2 * Real.pi / κ := by positivity
  have units : 8 * Real.pi * (1 / (4 * (2 * Real.pi / κ))) = κ := by
    have hpi := Real.pi_pos
    field_simp
    norm_num
  refine ⟨κ,hk,fit,(gravity_in_a_lawful_web (rooms_are_lawful cap) B hp).mpr ?_⟩
  have f : ∀ x, Matrix.of (ein (D.leaves x)) =
      (8 * Real.pi * (1 / (4 * (2 * Real.pi / κ)))) • T x := by
    rw [units]
    exact fit
  exact ⟨T,clocks,f,content_is_kept_by_the_law (rooms_are_lawful cap) D hp f⟩

end Registers

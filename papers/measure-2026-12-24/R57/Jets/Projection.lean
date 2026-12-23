import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Six rank-one tests at one point. Matrices are functions of two coordinate
indices. The preparation identities are hypotheses, including the factor
two in the momentum equation. No normalization of the directions is needed.
-/
namespace JetProjection
noncomputable section
open Finset

abbrev Axis := Fin 3
abbrev Vec := Axis → ℝ
abbrev Mat := Axis → Axis → ℝ
def Sym (M : Mat) : Prop := ∀ i j, M i j = M j i
def e (i : Axis) : Vec := fun j => if j = i then 1 else 0
def Tested (n : Vec) : Prop :=
  (∃ i, n = e i) ∨ (∃ i j, i < j ∧ n = e i + e j)
def dot (u v : Vec) := ∑ i, u i * v i
def mv (M : Mat) (v : Vec) : Vec := fun i => dot (M i) v
def quad (M : Mat) (n : Vec) := dot n (mv M n)

theorem axis_value (M : Mat) (i : Axis) : quad M (e i) = M i i := by
  simp [quad, dot, e, mv]

theorem pair_value (M : Mat) (i j : Axis) :
    quad M (e i + e j) = M i i + M i j + M j i + M j j := by
  simp [quad, dot, e, mv, add_mul, mul_add, sum_add_distrib]
  ring

theorem trace_test {n dq k : Vec} {U : Mat}
    (hp : ∀ i j, dq i*k j = 2*n i*mv U n j) :
    dot dq k = 2*quad U n := by
  unfold quad dot
  rw [mul_sum]
  exact sum_congr rfl (fun i _ => by rw [hp i i, mul_assoc])

theorem six_directions {G U : Mat} {b : ℝ} (hg : Sym G) (hu : Sym U)
    (ht : ∀ n, Tested n → quad G n + b*(2*quad U n) = 0) :
    G = (-2*b) • U := by
  have diag : ∀ i, G i i + b*(2*U i i) = 0 := by
    intro i
    simpa only [axis_value] using ht (e i) (.inl ⟨i, rfl⟩)
  funext i j
  change G i j = -2*b*U i j
  by_cases h : i = j
  · subst j
    linarith [diag i]
  have hn : Tested (e i + e j) := by
    right
    rcases lt_or_gt_of_ne h with hlt | hgt
    · exact ⟨i, j, hlt, rfl⟩
    · exact ⟨j, i, hgt, add_comm _ _⟩
  have q := ht _ hn
  rw [pair_value, pair_value, hg j i, hu j i] at q
  linarith [diag i, diag j]

/-- The auxiliary vectors can vary with the chosen direction. -/
theorem projection {G U : Mat} {b : ℝ} (hg : Sym G) (hu : Sym U)
    (hp : ∀ n, Tested n → ∃ dq k : Vec, quad G n + b*dot dq k = 0 ∧
      ∀ i j, dq i*k j = 2*n i*mv U n j) :
    G = (-2*b) • U := by
  apply six_directions hg hu
  intro n hn
  obtain ⟨dq, k, hq, hd⟩ := hp n hn
  rwa [trace_test hd] at hq

def tr (M : Mat) := ∑ i, M i i
def mm (A B : Mat) : Mat := fun i j => ∑ k, A i k * B k j
def cross (A B : Mat) : Mat := fun i j =>
  (mm A B i j + mm B A i j - tr A*B i j - tr B*A i j +
    (if i = j then tr A*tr B-tr (mm A B) else 0))/2

theorem tr_scale (s : ℝ) (A : Mat) : tr (s • A) = s*tr A := by
  simp only [tr, Pi.smul_apply, smul_eq_mul, mul_sum]

theorem mm_scale (s : ℝ) (A B : Mat) : mm (s • A) (s • B) = s^2 • mm A B := by
  funext i j
  simp only [mm, Pi.smul_apply, smul_eq_mul, mul_sum]
  exact sum_congr rfl (fun k _ => by ring)

/-- Polarized cofactor with both input matrices rescaled. -/
theorem cross_scale (s : ℝ) (A B : Mat) :
    cross (s • A) (s • B) = s^2 • cross A B := by
  funext i j
  simp only [cross, mm_scale, tr_scale, Pi.smul_apply, smul_eq_mul]
  split <;> ring

def current (D A AX DX : Mat) := cross D AX - cross A DX

theorem current_scale (s : ℝ) (D A AX DX : Mat) :
    current (s • D) (s • A) (s • AX) (s • DX) = s^2 • current D A AX DX := by
  rw [current, cross_scale, cross_scale, current, smul_sub]

theorem scale_exists {b : ℝ} (hb : 0 < b) : (1/Real.sqrt b)^2*b = 1 := by
  rw [div_pow, one_pow, Real.sq_sqrt hb.le, div_mul_cancel₀ _ hb.ne']

theorem unit_current {s b : ℝ} {D A AX DX U : Mat} (hs : s^2*b = 1)
    (h : current D A AX DX = (-2*b) • U) :
    current (s • D) (s • A) (s • AX) (s • DX) = (-2:ℝ) • U := by
  rw [current_scale, h, smul_smul, show s^2*(-2*b) = -2 by linarith]

theorem tr_pair (A B : Mat) : tr (mm A B) = tr (mm B A) := by
  unfold tr mm
  rw [Finset.sum_comm]
  exact sum_congr rfl (fun _ _ => sum_congr rfl (fun _ _ => mul_comm _ _))

theorem cross_symm (A B : Mat) : cross A B = cross B A := by
  funext i j
  simp only [cross, tr_pair A B]
  split <;> ring

theorem mm_affine (s r : ℝ) (A B C : Mat) :
    mm (s • A) (s • B + r • C) = s^2 • mm A B + (s*r) • mm A C := by
  funext i j
  simp only [mm, Pi.smul_apply, Pi.add_apply, smul_eq_mul, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl (fun k _ => by ring)

theorem mm_affine_left (s r : ℝ) (A B C : Mat) :
    mm (s • B + r • C) (s • A) = s^2 • mm B A + (s*r) • mm C A := by
  funext i j
  simp only [mm, Pi.smul_apply, Pi.add_apply, smul_eq_mul, mul_sum, ← sum_add_distrib]
  exact sum_congr rfl (fun k _ => by ring)

theorem tr_plus (A B : Mat) : tr (A+B) = tr A + tr B := by
  simp only [tr, Pi.add_apply, sum_add_distrib]

theorem cross_affine (s r : ℝ) (A B C : Mat) :
    cross (s • A) (s • B + r • C) = s^2 • cross A B + (s*r) • cross A C := by
  funext i j
  simp only [cross, mm_affine, mm_affine_left, tr_plus, tr_scale,
    Pi.smul_apply, Pi.add_apply, smul_eq_mul]
  split <;> ring

/-- A varying common normalization. r is its directional derivative. -/
theorem normalized_projection {D A AX DX U : Mat} {b : ℝ} (hb : 0<b)
    (hg : Sym (current D A AX DX)) (hu : Sym U)
    (hp : ∀ n, Tested n → ∃ dq k : Vec,
      quad (current D A AX DX) n + b*dot dq k = 0 ∧
      ∀ i j, dq i*k j = 2*n i*mv U n j) (r : ℝ) :
    let s := 1 / Real.sqrt b
    current (s • D) (s • A) (s • AX + r • A) (s • DX + r • D) =
      (-2:ℝ) • U := by
  let s := 1 / Real.sqrt b
  have hs : s^2*b = 1 := scale_exists hb
  have h := projection hg hu hp
  change current (s • D) (s • A) (s • AX + r • A) (s • DX + r • D) = _
  rw [current, cross_affine, cross_affine, cross_symm D A, add_sub_add_right_eq_sub,
    ← smul_sub, ← current, h, smul_smul, show s^2*(-2*b) = -2 by linarith]

#print axioms tr_pair
#print axioms cross_symm
#print axioms mm_affine
#print axioms mm_affine_left
#print axioms tr_plus
#print axioms cross_affine
#print axioms normalized_projection

#print axioms axis_value
#print axioms pair_value
#print axioms trace_test
#print axioms six_directions
#print axioms projection
#print axioms tr_scale
#print axioms mm_scale
#print axioms cross_scale
#print axioms current_scale
#print axioms scale_exists
#print axioms unit_current
end
end JetProjection

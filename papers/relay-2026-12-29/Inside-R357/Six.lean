import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! R357. The scalar obstruction for six clock readings.

The input is six proposed inner products of three vectors in a real
plane. Here we prove their incompatibility and quantify the excess
of their putative Gram determinant above zero. The reduction of
a particular physical model to these six equations is a separate
step. No quantum or measurement assumptions are implicit here.
-/

namespace Six357
noncomputable section

abbrev Plane := ℝ × ℝ

def dot (x y : Plane) : ℝ := x.1*y.1 + x.2*y.2

/-- Determinant of a symmetric three by three table, with the
    diagonal given first and then the three upper entries. -/
def det3 (xx yy zz xy xz yz : ℝ) : ℝ :=
  xx*(yy*zz - yz*yz) - xy*(xy*zz - yz*xz) + xz*(xy*yz - yy*xz)

theorem plane_zero (x y z : Plane) :
    det3 (dot x x) (dot y y) (dot z z) (dot x y) (dot x z) (dot y z) = 0 := by
  unfold det3 dot
  ring

def target (a μ : ℝ) : ℝ :=
  let b := 2*a^2-μ
  det3 (1-b^2) (1-μ^2) (1-a^2) (2*a^2-1-b*μ) (-2*a*(μ-a^2)) 0

theorem expansion (a μ : ℝ) :
    target a μ =
      4*a^2*(1-μ)*((1-a^2)*(1-(2*a^2-μ)) - (μ-a^2)^2*(1+μ)) := by
  unfold target det3
  ring

/-- The determinant has a second factor of 1-μ. -/
theorem factorization (a μ : ℝ) :
    target a μ =
      4*a^2*(1-μ)^2*((1-μ) + 3*(μ-a^2) + (μ-a^2)^2) := by
  rw [expansion]
  ring

variable {a t μ b c : ℝ}

theorem lower_bound (h : a^2 ≤ μ) :
    4*a^2*(1-μ)^3 ≤ target a μ := by
  have d := sub_nonneg.mpr h
  have e : 0 ≤ 4*a^2*(1-μ)^2*(3*(μ-a^2)+(μ-a^2)^2) := by positivity
  rw [factorization]
  linarith

theorem strictly_positive (ha : a ≠ 0) (h : a^2 ≤ μ) (hμ : μ < 1) :
    0 < target a μ := by
  have e := sq_pos_of_ne_zero ha
  have d := sub_pos.mpr hμ
  exact lt_of_lt_of_le (by positivity) (lower_bound h)

theorem zero_criterion (h : a^2 ≤ μ) (hμ : μ ≤ 1) :
    target a μ = 0 ↔ a = 0 ∨ μ = 1 := by
  constructor
  · intro e
    by_cases ha : a = 0
    · exact Or.inl ha
    exact Or.inr (hμ.eq_or_lt.resolve_right (fun u => (strictly_positive ha h u).ne' e))
  · rintro (rfl|rfl) <;> simp [factorization]

theorem obstruction (ha : a ≠ 0) (h : a^2 ≤ μ) (hμ : μ < 1)
    (hb : b = 2*a^2-μ) (hc : c = μ) (x y z : Plane)
    (xx : dot x x = 1-b^2) (yy : dot y y = 1-c^2) (zz : dot z z = 1-a^2)
    (xy : dot x y = 2*a^2-1-b*c) (xz : dot x z = -2*a*(μ-a^2))
    (yz : dot y z = 0) : False := by
  have e := plane_zero x y z
  rw [xx,yy,zz,xy,xz,yz,hb,hc] at e
  exact (strictly_positive ha h hμ).ne' e

/-- The six proposed entries are inconsistent even if t = 0.
    A separate assumption that μ is positive is unnecessary. -/
theorem six_readings (ha : a ≠ 0) (hm : μ = a^2+t^2) (hμ : μ < 1)
    (hb : b = 2*a^2-μ) (hc : c = μ) :
    ¬ ∃ x y z : Plane,
      dot x x = 1-b^2 ∧ dot y y = 1-c^2 ∧ dot z z = 1-a^2 ∧
      dot x y = 2*a^2-1-b*c ∧ dot x z = -2*a*(μ-a^2) ∧ dot y z = 0 := by
  rintro ⟨x,y,z,xx,yy,zz,xy,xz,yz⟩
  exact obstruction ha (by linarith [sq_nonneg t]) hμ hb hc x y z xx yy zz xy xz yz

end
end Six357

#print axioms Six357.plane_zero
#print axioms Six357.expansion
#print axioms Six357.factorization
#print axioms Six357.lower_bound
#print axioms Six357.strictly_positive
#print axioms Six357.zero_criterion
#print axioms Six357.obstruction
#print axioms Six357.six_readings

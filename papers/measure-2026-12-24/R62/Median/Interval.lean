import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity

namespace ReadInterval

/-- Feasibility at a point in the unit symmetry model. The ordered three
values are perturbed by at most e. The base curvature is k. -/
def Fits (l a h e k : ℝ) : Prop :=
  ∃ x y z : ℝ, x ≤ y ∧ y ≤ z ∧ y ≤ x+z ∧ x+z=k ∧
    |x-l| ≤ e ∧ |y-a| ≤ e ∧ |z-h| ≤ e

theorem block {x y z : ℝ} (hx : x ≤ y) (hz : y ≤ z) (h : y ≤ x+z) :
    0 ≤ x+z-y ∧ 0 ≤ (y-x)*(z-y) ∧
    y*(x+z-y)-(y-x)*(z-y) = x*z := by
  exact ⟨by linarith, mul_nonneg (by linarith) (by linarith), by ring⟩

theorem exact_range (l a h e k : ℝ) (hl : l ≤ a) (ha : a ≤ h) (he : 0 ≤ e) :
    Fits l a h e k ↔
    0 ≤ h+e ∧ max (l+h-2*e) (a-e) ≤ k ∧ k ≤ l+h+2*e := by
  constructor
  · rintro ⟨x,y,z,hxy,hyz,hy,hk,hx,hy',hz⟩
    rcases abs_le.mp hx with ⟨h₁,h₂⟩
    rcases abs_le.mp hy' with ⟨h₃,h₄⟩
    rcases abs_le.mp hz with ⟨h₅,h₆⟩
    rw [max_le_iff]
    exact ⟨by linarith, ⟨by linarith, by linarith⟩, by linarith⟩
  · rintro ⟨hv,hmin,hk⟩
    obtain ⟨hm,hm'⟩ := max_le_iff.mp hmin
    let x := max (l-e) (k-(h+e))
    let z := k-x
    let y := max x (a-e)
    have xl : l-e ≤ x := le_max_left _ _
    have xk : k-(h+e) ≤ x := le_max_right _ _
    have xu : x ≤ l+e := max_le (by linarith) (by linarith)
    have xh : x ≤ k-(h-e) := max_le (by linarith) (by linarith)
    have x0 : x ≤ k := max_le (by linarith) (by linarith)
    have eq : z=k-x := rfl
    have xz : x ≤ z := by
      by_cases hh : l-e ≤ k-(h+e)
      · have hi : x = k-(h+e) := max_eq_right hh
        linarith
      · have hi : x = l-e := max_eq_left (le_of_not_ge hh)
        linarith
    have yx : x ≤ y := le_max_left _ _
    have ya : a-e ≤ y := le_max_right _ _
    have yu : y ≤ a+e := max_le (by linarith) (by linarith)
    have yz : y ≤ z := max_le xz (by linarith)
    have yn : y ≤ k := max_le x0 hm'
    refine ⟨x,y,z,yx,yz,by linarith,by linarith,?_,?_,?_⟩
    all_goals rw [abs_le]; constructor <;> linarith

theorem rejection (l a h e : ℝ) (hl : l ≤ a) (ha : a ≤ h) (he : 0 ≤ e)
    (hn : h+e < 0 ∨ l+h+2*e < a-e) : ¬ ∃ k, Fits l a h e k := by
  rintro ⟨k,hk⟩
  obtain ⟨hz,h₁,h₂⟩ := (exact_range l a h e k hl ha he).mp hk
  have hm := (max_le_iff.mp h₁).2
  rcases hn with hv|hv <;> linarith

theorem surprising_sign (k : ℝ) :
    Fits (-7/4) (1/2) 1 (42/100) k ↔ 8/100 ≤ k ∧ k ≤ 9/100 := by
  rw [exact_range _ _ _ _ _ (by norm_num) (by norm_num) (by norm_num)]
  rw [max_le_iff]
  constructor
  · rintro ⟨_,⟨_,h⟩,hh⟩
    constructor <;> linarith
  · rintro ⟨h,hh⟩
    exact ⟨by linarith, ⟨by linarith,by linarith⟩, by linarith⟩

end ReadInterval
#print axioms ReadInterval.block
#print axioms ReadInterval.exact_range
#print axioms ReadInterval.rejection
#print axioms ReadInterval.surprising_sign

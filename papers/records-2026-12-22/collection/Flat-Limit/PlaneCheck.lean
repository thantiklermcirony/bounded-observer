import Mathlib

namespace PlaneCheck
open Matrix
noncomputable section

/-- Two directions related by a plane projector. Identical mixed partials.
    D is the current divergence inside just one eigenspace. -/
theorem plane {a b E k j₀ j₁ : ℝ}
    (h₀ : a*k+b = E*j₁) (h₁ : a*k+b = -E*j₀)
    (h : j₀+j₁ ≠ 0) : E = 0 := by
  have q : E*(j₀+j₁) = 0 := by linarith
  exact (mul_eq_zero.mp q).resolve_right h

theorem response {a b E k j₀ j₁ u : ℝ}
    (h₀ : a*k+b = u*E*j₁) (h₁ : a*k+b = -(u*E)*j₀)
    (field : E ≠ 0) (h : j₀+j₁ ≠ 0) : u = 0 :=
  (mul_eq_zero.mp (plane h₀ h₁ h)).resolve_right field

theorem noise {a b E k j₀ j₁ u e d : ℝ} (he : 0 < e)
    (calibration : e ≤ |E*(j₀+j₁)|)
    (first : |a*k+b - u*E*j₁| ≤ d)
    (second : |a*k+b + u*E*j₀| ≤ d) : |u| ≤ 2*d/e := by
  apply (le_div_iff₀ he).mpr
  calc
    _ ≤ |u| * |E*(j₀+j₁)| := mul_le_mul_of_nonneg_left calibration (abs_nonneg _)
    _ = |(a*k+b+u*E*j₀) - (a*k+b-u*E*j₁)| := by
      rw [← abs_mul]; congr 1; ring
    _ ≤ 2*d := by
      exact (abs_sub _ _).trans (by linarith)

def U (s : ℝ) : Fin 4 → ℝ := ![5/4,0,3*s/4,0]
def W (s : ℝ) : Fin 4 → ℝ := ![2/5,0,-2*s/3,0]
def update (i j : Fin 4) := U 1 i * W 1 j + U (-1) i * W (-1) j

theorem timelike (s : ℝ) (hs : s^2=1) :
    (U s 0)^2 - (U s 2)^2 = 1 ∧ ∑ i, U s i * W s i = 0 := by
  simp [Fin.sum_univ_succ,U,W]
  constructor <;> nlinarith

theorem charges (i j : Fin 4) :
    update i j = (if i=j then (![1,0,-1,0] : Fin 4 → ℝ) i else 0) := by
  fin_cases i <;> fin_cases j <;> norm_num [U,W,update]

theorem cancel (s u v : ℝ) :
    u*v*(s/2) + u*v*(-s/2) = 0 ∧ u*(s/2)-u*(-s/2)=u*s := by
  constructor <;> ring

#print axioms plane
#print axioms response
#print axioms noise
#print axioms timelike
#print axioms charges
#print axioms cancel
end
end PlaneCheck

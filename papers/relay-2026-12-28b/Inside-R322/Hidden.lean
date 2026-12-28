import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

namespace Hidden322
open scoped ComplexInnerProductSpace Real
noncomputable section

theorem count (v e f c : ℤ) (h : v-e+f-c=0) (hf : f=3*c) :
    e-(v-1)=2*c+1 := by linarith

theorem surplus (v e f c : ℤ) (h : v-e+f-c=0) (hf : f=3*c) :
    4*e-12*c=4*(v-c) := by linarith

theorem corner : (12:ℤ) * (3^2 + 5^2 - 2*4^2) = 24 := by norm_num

theorem flat_squeeze (m n : ℝ) (hn : 0 < n) (he : n=2*m^2-1) :
    1 + 2*(2*m/n)^2 = (1+2/n)^2 := by
  field_simp
  nlinarith

theorem coupling (m n : ℝ) (hn : 0 < n) (he : n=2*m^2-1) :
    (9/2)*(2*m/n)^2 = (3/n)*(3+3/n) := by
  field_simp
  nlinarith

theorem roots (n z : ℝ) :
    (-1-z)*(2-z) - (3/n)*(3+3/n) = (-1-3/n-z)*(2+3/n-z) := by ring

theorem opposite (n : ℝ) (hn : 0 < n) :
    0 < (-1:ℝ) + (1+2/n) ∧ (-1-3/n) + (1+2/n) < 0 := by
  constructor <;> field_simp <;> linarith

theorem population (n : ℝ) (hn : 0 < n) :
    4*(3/n)*(3+3/n)/(3+6/n)^2 = 4*(n+1)/(n+2)^2 := by
  field_simp
  ring

theorem phase_alias (a b t : ℂ) (j : ℤ)
    (h : -t * b * Complex.I = -t * a * Complex.I + (j:ℂ) * (2 * π * Complex.I)) :
    Complex.exp (-t * b * Complex.I) = Complex.exp (-t * a * Complex.I) := by
  rw [h,Complex.exp_add,Complex.exp_int_mul_two_pi_mul_I, mul_one]

theorem both_shifts (n : ℕ) (hn : 0 < (n:ℝ)) (t : ℂ)
    (ht : t=2*π*(n:ℂ)/3) :
    Complex.exp (-t * (-1-3/(n:ℂ)) * Complex.I) = Complex.exp (-t * (-1) * Complex.I) ∧
    Complex.exp (-t * (2+3/(n:ℂ)) * Complex.I) = Complex.exp (-t * (-1) * Complex.I) ∧
    Complex.exp (-t * 2 * Complex.I) = Complex.exp (-t * (-1) * Complex.I) := by
  have hp : (n:ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  subst t
  refine ⟨phase_alias _ _ _ 1 ?_,phase_alias _ _ _ (-(n:ℤ)-1) ?_,
    phase_alias _ _ _ (-(n:ℤ)) ?_⟩
  all_goals push_cast
  all_goals field_simp
  all_goals ring

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

theorem overlap_bound (L R : E → E) (g h : E) (a b : ℂ)
    (hg : ‖g‖ = 1) (hl : ∀ v : E, ⟪g,L v⟫ = a * ⟪g,v⟫)
    (hr : R h = b • h) : ‖a-b‖ * ‖⟪g,h⟫‖ ≤ ‖L h-R h‖ := by
  have he : ⟪g,L h - R h⟫ = (a-b)*⟪g,h⟫ := by
    rw [inner_sub_right,hl,hr,inner_smul_right,sub_mul]
  have hi := norm_inner_le_norm (𝕜 := ℂ) g (L h-R h)
  rw [he,norm_mul,hg,one_mul] at hi
  exact hi

theorem same_phase (L : E → E) (g h : E) (a b : ℂ)
    (hg : ‖g‖ = 1) (hl : ∀ v : E, ⟪g,L v⟫ = a * ⟪g,v⟫)
    (hr : L h = b • h) (hne : ⟪g,h⟫ ≠ 0) : a=b := by
  have hi := overlap_bound L L g h a b hg hl hr
  rw [sub_self,norm_zero] at hi
  by_contra hh
  exact (not_lt.mpr hi) (mul_pos (norm_pos_iff.mpr (sub_ne_zero.mpr hh))
    (norm_pos_iff.mpr hne))

theorem same_protocol {State : Type*} (F G : State → State)
    (h : ∀ x, F x = G x) (control : ℕ → State → State)
    (u v : ℕ → State) (hi : u 0 = v 0)
    (hu : ∀ i, u (i+1) = control i (F (u i)))
    (hv : ∀ i, v (i+1) = control i (G (v i))) (j : ℕ) : u j = v j := by
  induction j with
  | zero => exact hi
  | succ j ih => rw [hu j,hv j,ih,h]

theorem no_wrap (d turn : ℝ) (ht : 0 < turn) (small : |d| < turn)
    (j : ℤ) (h : d = (j:ℝ)*turn) : d=0 := by
  by_cases hz : j=0
  · rw [h,hz]
    simp
  have hj : 1 ≤ |(j:ℝ)| := by
    exact_mod_cast (show (1:ℤ) ≤ |j| from Int.one_le_abs hz)
  rw [h,abs_mul,abs_of_pos ht] at small
  linarith [mul_le_mul_of_nonneg_right hj ht.le]

theorem hidden_between (n : ℝ) (hn : 0 < n) :
    (2/n) - (-1/n) = 3/n ∧ 4*(n+1)/(n+2)^2 > 0 := by
  constructor
  · ring
  · positivity

theorem coherent_probability (n : ℝ) (hn : 0 < n) :
    0 < (n+2)/(2*(n+1)) ∧ (n+2)/(2*(n+1)) < 1 := by
  constructor
  · positivity
  · rw [div_lt_iff₀ (by positivity)]
    linarith

theorem coherent_cancel (n : ℝ) (hn : 0 < n) :
    let p := (n+2)/(2*(n+1))
    (1-p) + p*(1/(n+2)-(n+1)/(n+2)) = 0 := by
  dsimp
  field_simp
  ring

theorem half_overlap (x y a b : E) (c d : ℝ)
    (h₁ : ⟪x,b⟫ = 0) (h₂ : ⟪y,a⟫ = 0)
    (h₃ : ⟪y,b⟫ = 1) :
    ⟪(c:ℂ) • x + (d:ℂ) • y, (c:ℂ) • a + (d:ℂ) • b⟫ =
    (c:ℂ)^2 * ⟪x,a⟫ + (d:ℂ)^2 := by
  simp only [inner_add_left,inner_add_right,inner_smul_left,inner_smul_right,
    h₁,h₂,h₃,Complex.conj_ofReal]
  ring

theorem retuned (n : ℝ) (hn : 0 < n) :
    (9/2)*((2*n+1)/(2*n^2)) = (3/(2*n))*(3+3/(2*n)) := by
  field_simp
  ring

theorem control_amplitude (n : ℝ) (hn : 0 < n) :
    0 < (2*n+1)/(2*n^2) ∧ (2*n+1)/(2*n^2) < 2*(n+1)/n^2 := by
  constructor
  · positivity
  · field_simp
    linarith

end

#print axioms count
#print axioms surplus
#print axioms corner
#print axioms flat_squeeze
#print axioms coupling
#print axioms roots
#print axioms opposite
#print axioms population
#print axioms phase_alias
#print axioms both_shifts
#print axioms overlap_bound
#print axioms same_phase
#print axioms same_protocol
#print axioms no_wrap
#print axioms hidden_between
#print axioms coherent_probability
#print axioms coherent_cancel
#print axioms half_overlap
#print axioms retuned
#print axioms control_amplitude

end Hidden322

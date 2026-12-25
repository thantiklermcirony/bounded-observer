import Shell
import Tangent

open scoped RealInnerProductSpace
open Scatter Shell
namespace Joint

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι κ ρ : Type*} [Fintype ι] [Fintype κ] [Fintype ρ]

theorem contact (x y : E) (s v : ℝ)
    (touch : ‖x‖^2 = s^2)
    (support : ∀ t : ℝ, (s+t*v)^2 ≤ ‖x+t • y‖^2) :
    ⟪x,y⟫ = s*v := by
  apply sub_eq_zero.mp
  apply Tangent.zero_slope _ (‖y‖^2 - v^2)
  intro t
  have h := support t
  rw [norm_add_sq_real, real_inner_smul_right, norm_smul, mul_pow, Real.norm_eq_abs,
    sq_abs] at h
  linarith

theorem gram (A : ι → E) (p : ι → ℝ) :
    ‖pencil A p‖^2 = ∑ i, ∑ j, p i * p j * ⟪A i,A j⟫ := by
  rw [← real_inner_self_eq_norm_sq]
  simp only [pencil, sum_inner, inner_sum, real_inner_smul_left,real_inner_smul_right,
    ← mul_assoc]
  exact Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => by rw [real_inner_comm (A j) (A i)]))

/-- Recover one form for an affine square law and every tested field polarization.
    The last two inputs identify where the calibrated velocity bounds touch. -/
theorem common (Q : Form E) (sym : ∀ a b, Q a b = Q b a)
    (one : E) (square : E → E)
    (center : ∀ x, Q x x = square x - ‖x‖^2 • one)
    (B : E) (A : ι → E) (test : ρ → E)
    (axes : ∀ i, ∃ k, test k = A i)
    (pairs : ∀ i j, i ≠ j → ∃ k, test k = A i + A j)
    (data : let f := signal (Q B B) (fun k => Q B (test k)) (fun k => Q (test k) (test k))
            f 1 = 0 ∧ f 2 = 0)
    (offset : ι → ℝ) (rest : ∀ p, ⟪B + pencil A offset,pencil A p⟫ = 0)
    (a b : ι → ℝ) (u : ι → ι → ℝ)
    (S : κ → ι → ι → ℝ) (W : κ → ι → ℝ)
    (ha : ∀ i, 0 < a i) (hb : ∀ i, 0 < b i)
    (forward : ∀ k i, 0 ≤ S k i i + 2*a i*W k i - (a i)^2)
    (backward : ∀ k i, 0 ≤ S k i i - 2*b i*W k i - (b i)^2)
    (supported : ∀ k i j (t : ℝ), 0 ≤ S k i i + 2*t*S k i j + t^2*S k j j +
      2*(a i+t*u i j)*(W k i+t*W k j) - (a i+t*u i j)^2)
    (pooled : ∑ k, ∑ i, (S k i i-a i*b i) = 0)
    (touch : ∀ i, ‖A i‖^2 = ((a i+b i)/2)^2)
    (support : ∀ i j (t : ℝ),
      ((a i+b i)/2 + t*(u i j - (a j-b j)/2))^2 ≤ ‖A i + t • A j‖^2) :
    (∀ k i, W k i = (a i-b i)/2) ∧
    (∀ k i j, S k i j + W k i*W k j = ⟪A i,A j⟫) ∧
    (∀ k p, square (B + pencil A (offset+p)) =
      square (B + pencil A offset) +
      (∑ i, ∑ j, p i*p j*(S k i j+W k i*W k j)) • one) := by
  obtain ⟨w,f⟩ := Tangent.all_entries a b u S W ha hb forward backward supported pooled
  have same (k : κ) (i j : ι) : S k i j + W k i*W k j = ⟪A i,A j⟫ := by
    rw [w,w,f,contact _ _ _ _ (touch i) (support i j)]
    ring
  refine ⟨w,same,?_⟩
  intro k p
  rw [square_law Q sym one square center B A test axes pairs data offset rest p, gram]
  simp only [same]

end Joint
#print axioms Joint.contact
#print axioms Joint.gram
#print axioms Joint.common

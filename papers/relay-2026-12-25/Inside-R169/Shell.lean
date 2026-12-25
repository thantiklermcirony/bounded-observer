import Scatter

open scoped RealInnerProductSpace
open Scatter
namespace Shell

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable {ι κ : Type*} [Fintype ι] [Fintype κ]

abbrev Form (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] :=
  E →ₗ[ℝ] E →ₗ[ℝ] E

theorem mix (Q : Form E) (sym : ∀ a b, Q a b = Q b a)
    (a b : E) (ha : Q a a = 0) (hb : Q b b = 0) (hab : Q (a+b) (a+b) = 0) :
    Q a b = 0 := by
  have hx : (2:ℝ) • Q a b = 0 := by
    simpa only [map_add, LinearMap.add_apply, ha, hb, sym b a,
      zero_add, add_zero, two_smul] using hab
  exact (smul_eq_zero.mp hx).resolve_left (by norm_num)

noncomputable def pencil (A : ι → E) (p : ι → ℝ) : E := ∑ i, p i • A i

theorem contract (Q : Form E) (A : ι → E) (p : ι → ℝ) (x : E)
    (h : ∀ i, Q x (A i) = 0) : Q x (pencil A p) = 0 := by
  simp [pencil,map_sum,h]

/-- Q is the centered symmetric product. The two numbers pool all tested directions. -/
theorem from_readings (Q : Form E) (sym : ∀ a b, Q a b = Q b a)
    (B : E) (A : ι → E) (test : κ → E)
    (axes : ∀ i, ∃ k, test k = A i)
    (pairs : ∀ i j, i ≠ j → ∃ k, test k = A i + A j)
    (data : let f := signal (Q B B) (fun k => Q B (test k)) (fun k => Q (test k) (test k))
            f 1 = 0 ∧ f 2 = 0) :
    ∀ p, Q (B + pencil A p) (B + pencil A p) = Q B B := by
  obtain ⟨h,d⟩ := (certify (Q B B) (fun k => Q B (test k))
    (fun k => Q (test k) (test k))).mp data
  have slope : ∀ i, Q B (A i) = 0 := by
    intro i
    obtain ⟨k,hk⟩ := axes i
    rw [← hk]
    exact h k
  have diagonal : ∀ i, Q (A i) (A i) = 0 := by
    intro i
    obtain ⟨k,hk⟩ := axes i
    rw [← hk]
    exact d k
  have cross : ∀ i j, Q (A i) (A j) = 0 := by
    intro i j
    by_cases e : i = j
    · rw [e]
      exact diagonal j
    obtain ⟨k,hk⟩ := pairs i j e
    apply mix Q sym _ _ (diagonal i) (diagonal j)
    rw [← hk]
    exact d k
  intro p
  have u := contract Q A p B slope
  have v : Q (pencil A p) (pencil A p) = 0 := by
    apply contract
    intro i
    rw [sym]
    exact contract Q A p _ (cross i)
  simp only [map_add, LinearMap.add_apply, sym (pencil A p) B, u, v, add_zero]

theorem square_law (Q : Form E) (sym : ∀ a b, Q a b = Q b a)
    (one : E) (square : E → E)
    (center : ∀ x, Q x x = square x - ‖x‖^2 • one)
    (B : E) (A : ι → E) (test : κ → E)
    (axes : ∀ i, ∃ k, test k = A i)
    (pairs : ∀ i j, i ≠ j → ∃ k, test k = A i + A j)
    (data : let f := signal (Q B B) (fun k => Q B (test k)) (fun k => Q (test k) (test k))
            f 1 = 0 ∧ f 2 = 0)
    (offset : ι → ℝ) (rest : ∀ p, ⟪B + pencil A offset,pencil A p⟫ = 0) (p : ι → ℝ) :
    square (B + pencil A (offset+p)) =
      square (B + pencil A offset) + ‖pencil A p‖^2 • one := by
  have all := from_readings Q sym B A test axes pairs data
  have h := (all (offset+p)).trans (all offset).symm
  have s : pencil A (offset+p) = pencil A offset + pencil A p := by
    simp [pencil, add_smul, Finset.sum_add_distrib]
  rw [center,center,s,← add_assoc,norm_add_sq_real,rest p] at h
  rw [s,← add_assoc]
  have f := sub_eq_iff_eq_add.mp h
  rw [f]
  module

end Shell
#print axioms Shell.mix
#print axioms Shell.contract
#print axioms Shell.from_readings
#print axioms Shell.square_law

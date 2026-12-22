import Mathlib
noncomputable section
namespace HiddenTurn

variable {V : Type*} [AddCommGroup V] [Module ℝ V]

def orbit (A : V →ₗ[ℝ] V) (v : V) : ℕ → V
 | 0 => v
 | n+1 => A (orbit A v n)

theorem ladder (A : V →ₗ[ℝ] V) (v : V) (b : ℝ)
    (line : A (A (A v)) = (-b) • A v) (k : ℕ) :
    orbit A v (k+3) = (-b) • orbit A v (k+1) := by
  induction k with
  | zero => exact line
  | succ n ih =>
    change A (orbit A v (n+3)) = (-b) • (A (orbit A v (n+1)))
    rw [ih,map_smul]

/-- With the base signal on one line, equality of all derivatives in a
common representation requires testing only the first three commutators. -/
theorem blind (A D : V →ₗ[ℝ] V) (v : V) (b : ℝ)
    (line : A (A (A v)) = (-b) • A v) :
    (∀ k, orbit (A+D) v k = orbit A v k) ↔
      D v = 0 ∧ D (A v) = 0 ∧ D (A (A v)) = 0 := by
  constructor
  · intro h
    have w (k : ℕ) := h (k+1)
    have e (k : ℕ) : D (orbit A v k) = 0 := by
      have hh := w k
      rw [orbit,orbit,h,LinearMap.add_apply] at hh
      exact add_left_cancel (hh.trans (add_zero _).symm)
    exact ⟨e 0,e 1,e 2⟩
  · rintro ⟨a,c,d⟩
    have z (k : ℕ) : D (orbit A v k) = 0 := by
      induction k using Nat.strong_induction_on with
      | ind n ih =>
        match n with
        | 0 => exact a
        | 1 => exact c
        | 2 => exact d
        | m+3 => rw [ladder A v b line m,map_smul,ih (m+1) (by omega),smul_zero]
    intro k
    induction k with
    | zero => rfl
    | succ n ih => rw [orbit,orbit,ih,LinearMap.add_apply,z,add_zero]

def read (l g : ℝ) := g^2/(l^2+4*g^2)
theorem resolve {l : ℝ} (pos : 0 < l) (g : ℝ) :
    0 ≤ read l g ∧ read l g < 1/4 ∧
      l^2 * read l g / (1-4*read l g) = g^2 := by
  have u : 0 < l^2+4*g^2 := by positivity
  have lt : read l g < 1/4 := by
    unfold read
    rw [div_lt_iff₀ u]
    nlinarith [sq_pos_of_pos pos]
  have z : 0 < 1-4*read l g := by linarith
  refine ⟨by unfold read; positivity,lt,?_⟩
  rw [div_eq_iff z.ne']
  unfold read
  field_simp
  ring

end HiddenTurn

#print axioms HiddenTurn.ladder
#print axioms HiddenTurn.blind
#print axioms HiddenTurn.resolve

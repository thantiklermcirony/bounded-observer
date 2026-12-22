import ReadingTime
noncomputable section
open Matrix ClockFrame ReadingTime LoopMap CyclicReads
open InsideKernel.Reconstruction (QuantumWeb)
open scoped InnerProductSpace
namespace WordClock

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}
  {f : M → ℂ} {Q : QuantumWeb M n} {ι : Type*}

abbrev Mat (n : ℕ) := Matrix (Fin n) (Fin n) ℂ

def full (n : ℕ) : QuantumWeb (Mat n) n where
  act := MonoidHom.id _
  echo := fun _ => rfl

def step (H : Fin n → ℝ) (t : ℝ) : Mat n := diagonal (fun j => phase 1 t (H j))

theorem action (H : Fin n → ℝ) (t : ℝ) (X : ι → Space n) (i : ι) (m : ℕ) :
    (step H t ^ m) *ᵥ (X i).ofLp = (roll H t X m i).ofLp := by
  induction m with
  | zero => rw [pow_zero,Matrix.one_mulVec,ClockFrame.start]
  | succ m ih =>
    rw [pow_succ',← Matrix.mulVec_mulVec,ih]
    funext j
    rw [step,Matrix.mulVec_diagonal]
    change phase 1 t (H j) * (X i j * phase m t (H j)) = X i j * phase (m+1) t (H j)
    rw [compose]
    ring

theorem rotate (H : Fin n → ℝ) (t : ℝ) :
    turns (trace : Mat n → ℂ) (step H t) := by
  have h : Shows trace (full n) := fun _ => rfl
  rw [turns,zero h,zero h]
  change star (step H t) * step H t = 1 ∧ step H t * star (step H t) = 1
  have eq : star (step H t) = diagonal (fun i => star (phase 1 t (H i))) := by
    ext i j
    by_cases u : i = j
    · subst j
      simp [step]
    · simp [step,u,Ne.symm u]
  rw [eq,step,diagonal_mul_diagonal,diagonal_mul_diagonal]
  constructor
  · convert diagonal_one (n:=Fin n) (α:=ℂ) using 2
    funext i
    rw [mul_comm,Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq,normPhase]
    simp
  · convert diagonal_one (n:=Fin n) (α:=ℂ) using 2
    funext i
    rw [Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq,normPhase]
    simp

/-- Work in eigen-coordinates of the tagged preparation. -/
def marked (f : M → ℂ) (Q : QuantumWeb M n) (z : M) (p : Fin n → ℝ) :=
  f (z * star z) ≠ 0 ∧ (∀ j, 0 < p j) ∧
  Q.act (z * star z) = diagonal (fun j => (p j : ℂ) * f (z * star z))

theorem normal (s : Shows f Q) {z : M} {p : Fin n → ℝ} (a : marked f Q z p) :
    ∑ j, p j = 1 := by
  have m := s (z * star z)
  rw [a.2.2,trace_diagonal,← Finset.sum_mul] at m
  have u : ∑ j, (p j : ℂ) = 1 := mul_right_cancel₀ a.1 (by rwa [one_mul])
  exact_mod_cast u

theorem scalar {p H : Fin n → ℝ} {c d : ℝ} (h : ∀ j, H j = d - c * Real.log (p j))
    (t : ℝ) (X : ι → Space n) (m : ℕ) (i : ι) :
    roll H t X m i = phase m t d • roll (cost p) (c*t) X m i := by
  apply WithLp.ofLp_injective
  funext j
  change X i j * phase m t (H j) = phase m t d * (X i j * phase m (c*t) (cost p j))
  rw [h, mul_left_comm,phase,phase,phase,← Complex.exp_add]
  congr 2
  unfold cost
  push_cast
  ring

theorem move {p H : Fin n → ℝ} {c d t : ℝ} {X : ι → Space n}
    {h R : ℕ} (e : ∀ j, H j = d - c * Real.log (p j)) (a : Dial (roll H t X) h R) :
    Dial (roll (cost p) (c*t) X) h R := by
  have go : ∀ m l i j, ⟪roll H t X m i,roll H t X l j⟫_ℂ = 0 →
      ⟪roll (cost p) (c*t) X m i,roll (cost p) (c*t) X l j⟫_ℂ = 0 := by
    intro m l i j r
    rw [scalar e,scalar e,inner_smul_left,inner_smul_right] at r
    simpa [phase,Complex.exp_ne_zero] using r
  refine ⟨a.period_pos,a.turns_pos,?_,invariant _ _ _,?_,?_⟩
  · have o := a.start
    rw [ClockFrame.start] at o ⊢
    exact o
  · exact fun m l neq i j => go _ _ _ _ (a.phase m l neq i j)
  · exact fun m l neq i j => go _ _ _ _ (a.record m l neq i j)

end WordClock

#print axioms WordClock.action
#print axioms WordClock.rotate
#print axioms WordClock.normal
#print axioms WordClock.scalar
#print axioms WordClock.move

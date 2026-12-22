import RelayLaw
noncomputable section
open Real Matrix WordClock ClockFrame
namespace WeightTest

def defect (x : ℝ) := x + exp (-x) - 1

theorem good (x : ℝ) : 0 ≤ defect x := by
  unfold defect
  linarith [add_one_le_exp (-x)]

theorem sharp (x : ℝ) : defect x = 0 ↔ x = 0 := by
  constructor
  · intro h
    by_contra a
    unfold defect at h
    linarith [add_one_lt_exp (neg_ne_zero.mpr a)]
  · rintro rfl
    simp [defect]

variable {n : ℕ} {p q : Fin n → ℝ} {U : Mat n}

def w (U : Mat n) (i j : Fin n) := ‖U j i‖^2

theorem left (u : U ∈ unitaryGroup (Fin n) ℂ) (i : Fin n) :
    ∑ j, w U i j = 1 := by
  have a := congrArg (fun X : Mat n => X i i) (mem_unitaryGroup_iff'.mp u)
  simp only [star_eq_conjTranspose, Matrix.mul_apply, conjTranspose_apply,
    one_apply_eq, Complex.star_def] at a
  have b (j : Fin n) : (w U i j : ℂ) = (star (U j i)) * (U j i) := by
    rw [w,← Complex.normSq_eq_norm_sq,Complex.star_def,mul_comm,Complex.mul_conj]
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_one]
  simp only [b,Complex.star_def]
  exact a

theorem right (u : U ∈ unitaryGroup (Fin n) ℂ) (j : Fin n) :
    ∑ i, w U i j = 1 := by
  have a := congrArg (fun X : Mat n => X j j) (mem_unitaryGroup_iff.mp u)
  simp only [star_eq_conjTranspose, Matrix.mul_apply, conjTranspose_apply,
    one_apply_eq, Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq] at a
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_one]
  exact a

def entropy (p : Fin n → ℝ) := ∑ i, p i * cost p i

def cross (p q : Fin n → ℝ) (U : Mat n) :=
  ∑ i, p i * ∑ j, w U i j * cost q j

def mismatch (p q : Fin n → ℝ) (U : Mat n) :=
  ∑ i, ∑ j, p i * w U i j * defect (cost q j - cost p i)

theorem expand (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j)
    (s : ∑ i, p i = 1) (r : ∑ j, q j = 1) (u : U ∈ unitaryGroup (Fin n) ℂ) :
    cross p q U - entropy p = mismatch p q U := by
  have point (i j : Fin n) :
      p i * w U i j * defect (cost q j - cost p i) =
      p i * (w U i j * cost q j) - w U i j * (p i * cost p i) +
      w U i j * q j - w U i j * p i := by
    have e : exp (-(cost q j - cost p i)) = q j / p i := by
      rw [cost,cost,neg_sub_neg,neg_sub,exp_sub,exp_log (hp i),exp_log (hq j)]
    rw [defect,e]
    field_simp [(hp i).ne']
  have b : ∑ i, ∑ j, w U i j * q j = 1 := by
    rw [Finset.sum_comm]
    simp only [← Finset.sum_mul,right u,one_mul,r]
  simp only [mismatch, point, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum, ← Finset.sum_mul,left u,one_mul] at b ⊢
  unfold cross entropy
  linarith

theorem nonneg (hp : ∀ i, 0 < p i) (q : Fin n → ℝ) (U : Mat n) :
    0 ≤ mismatch p q U := by
  exact Finset.sum_nonneg fun i _ => Finset.sum_nonneg fun j _ =>
    mul_nonneg (mul_nonneg (hp i).le (sq_nonneg _)) (good _)

theorem detect (hp : ∀ i, 0 < p i) :
    mismatch p q U = 0 ↔ ∀ i j, U j i ≠ 0 → cost p i = cost q j := by
  have a (i j : Fin n) : 0 ≤ p i * w U i j * defect (cost q j - cost p i) :=
    mul_nonneg (mul_nonneg (hp i).le (sq_nonneg _)) (good _)
  constructor
  · intro h i j nz
    have b := (Finset.sum_eq_zero_iff_of_nonneg
      (fun i _ => Finset.sum_nonneg (fun j _ => a i j))).mp h i (Finset.mem_univ _)
    have z := (Finset.sum_eq_zero_iff_of_nonneg
      (fun j _ => a i j)).mp b j (Finset.mem_univ _)
    have k : 0 < p i * w U i j := mul_pos (hp i) (pow_pos (norm_pos_iff.mpr nz) 2)
    exact (sub_eq_zero.mp ((sharp _).mp ((mul_eq_zero.mp z).resolve_left k.ne'))).symm
  · intro h
    apply Finset.sum_eq_zero
    intro i _
    apply Finset.sum_eq_zero
    intro j _
    by_cases a : U j i = 0
    · simp [w,a]
    · simp [h i j a,defect]

end WeightTest

#print axioms WeightTest.good
#print axioms WeightTest.sharp
#print axioms WeightTest.left
#print axioms WeightTest.right
#print axioms WeightTest.expand
#print axioms WeightTest.nonneg
#print axioms WeightTest.detect

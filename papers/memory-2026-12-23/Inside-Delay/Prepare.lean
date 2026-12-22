import PairSource
noncomputable section
open PairSource
namespace Prepare

/-- d is the difference between the first and last populations. -/
def imbalance (d x : ℝ) := x*x-((1-x+d)/2)*((1-x-d)/2)
def move (s d x : ℝ) := x-s*imbalance d x
def target (d : ℝ) := (Real.sqrt (4-3*d^2)-1)/3

theorem root {d : ℝ} (hd : |d| ≤ 1) :
    imbalance d (target d)=0 ∧ 0 ≤ target d ∧ target d ≤ 1/3 := by
  obtain ⟨l,r⟩ := abs_le.mp hd
  have t : 1 ≤ 4-3*d^2 := by nlinarith
  have f := Real.sq_sqrt (show 0 ≤ 4-3*d^2 by linarith)
  have a := Real.sqrt_nonneg (4-3*d^2)
  unfold imbalance target
  refine ⟨?_,?_,?_⟩ <;> nlinarith [sq_nonneg d]

theorem factor (s d x y : ℝ) (h : imbalance d y = 0) :
    move s d x-y = (1-s*(1/2+3*(x+y)/4))*(x-y) := by
  unfold move imbalance
  unfold imbalance at h
  linear_combination -s*h

theorem contract {d x s : ℝ} (hd : |d| ≤ 1) (hx : 0 ≤ x) (hu : x ≤ 1)
    (hs : 0 ≤ s) (ht : s ≤ 1) :
    |move s d x-target d| ≤ (1-s/2)*|x-target d| := by
  obtain ⟨z,h,y⟩ := root hd
  rw [factor s d x (target d) z,abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  rw [abs_le]
  constructor <;> nlinarith

theorem repeated {d s : ℝ} (x : ℕ → ℝ) (hd : |d| ≤ 1)
    (hx : ∀ n, 0 ≤ x n ∧ x n ≤ 1) (hs : 0 ≤ s) (ht : s ≤ 1)
    (step : ∀ n, x (n+1) = move s d (x n)) (n : ℕ) :
    |x n-target d| ≤ (1-s/2)^n*|x 0-target d| := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [step,pow_succ',mul_assoc]
    exact (contract hd (hx n).1 (hx n).2 hs ht).trans
      (mul_le_mul_of_nonneg_left ih (by linarith))

theorem prior : target (9/61) = 20/61 := by
  have h : (4:ℝ)-3*(9/61)^2 = (121/61)^2 := by norm_num
  unfold target
  rw [h,Real.sqrt_sq (by norm_num)]
  norm_num

theorem numerical : move 1 (9/61) (4/61) = 4/61+776/3721 := by norm_num [move,imbalance]

theorem loglaw {p : Site → ℝ} (hp : ∀ i, 0 < p i)
    (h : p 1*p 1=p 0*p 2) (i : Site) :
    Real.log (p i) = Real.log (p 0) + (i.val:ℝ)*(Real.log (p 1)-Real.log (p 0)) := by
  have g := congrArg Real.log h
  rw [Real.log_mul (hp 1).ne' (hp 1).ne',Real.log_mul (hp 0).ne' (hp 2).ne'] at g
  fin_cases i <;> norm_num
  linarith


/-- The same interaction selects both bases and all gap ratios, including
the sign of the scale once the first energy step and probability order are fixed. -/
theorem together {A R : Small} (ha : A.IsHermitian) (hr : R.IsHermitian)
    (hi : same A*C=C*same A) (hj : joint R*C=C*joint R)
    {E p : Site → ℝ} (e : ∀ i, A i i = (E i : ℂ)) (r : ∀ i, R i i = (p i : ℂ))
    (hp : ∀ i, 0 < p i) (he : E 0 < E 1) (ho : p 1 < p 0) :
    clear A ∧ clear R ∧ ∃ c : ℝ, 0 < c ∧
      ∀ i, E i - E 0 = c * (Real.log (p 0) - Real.log (p i)) := by
  have nz : R 0 0 ≠ 0 := by rw [r]; exact_mod_cast (hp 0).ne'
  obtain ⟨ca,h⟩ := additive ha hi
  obtain ⟨cr,l⟩ := PairSource.product hr (fun t => (nz t).elim) hj
  rw [e,e,e] at h
  rw [r,r,r] at l
  have lin : 2*E 1 = E 0 + E 2 := by exact_mod_cast h
  have geo : p 1*p 1 = p 0*p 2 := by exact_mod_cast l
  have pos := sub_pos.mpr (Real.log_lt_log (hp 1) ho)
  refine ⟨ca,cr,(E 1-E 0)/(Real.log (p 0)-Real.log (p 1)),div_pos (sub_pos.mpr he) pos,?_⟩
  intro i
  have u : E i = E 0 + (i.val:ℝ)*(E 1-E 0) := by
    fin_cases i <;> norm_num
    linarith
  rw [loglaw hp geo i,u]
  field_simp
  ring

end Prepare

#print axioms Prepare.root
#print axioms Prepare.factor
#print axioms Prepare.contract
#print axioms Prepare.repeated
#print axioms Prepare.prior
#print axioms Prepare.numerical
#print axioms Prepare.loglaw
#print axioms Prepare.together

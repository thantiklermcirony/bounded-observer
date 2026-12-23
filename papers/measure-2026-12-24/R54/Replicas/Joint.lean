import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/-!
R54. Joint probability bound. The independent signs index the coherent
sum in the calculation. The measured records can be correlated.
-/

noncomputable section
namespace Joint
open Real

variable {M : ℕ} {G p e q r : ℝ}

def kernel (M : ℕ) (G p e X Y : ℝ) : ℝ :=
  exp (-(G*X^2/(4*M))) * cos (p*Y/M + e*X/2)

def price (M : ℕ) (G p e : ℝ) : ℝ :=
  G/2 + 2*p^2*(1-1/(M:ℝ)) + M*e^2/4

theorem pointwise {a : ℝ} (ha : 0 ≤ a) (b : ℝ) :
    1-exp (-a)*cos b ≤ a+b^2/2 := by
  have h := mul_le_mul_of_nonneg_left (one_sub_sq_div_two_le_cos (x := b)) (exp_pos (-a)).le
  have j := mul_le_mul_of_nonneg_right
    (exp_le_one_iff.mpr (neg_nonpos.mpr ha)) (sq_nonneg b)
  linarith only [h, j, add_one_le_exp (-a)]

theorem kernel_loss (M : ℕ) (hg : 0 ≤ G) (p e X Y : ℝ) :
    1-kernel M G p e X Y ≤ (G/(4*M)+e^2/8) * X^2 +
      p^2/(2*(M:ℝ)^2) * Y^2 + (p*e/(2*M)) * (X*Y) := by
  refine (pointwise (a := G*X^2/(4*M)) (by positivity) (p*Y/M+e*X/2)).trans_eq ?_
  simp only [div_eq_mul_inv, mul_inv_rev]
  ring

/-- X is the difference of two sign sums. Y is the difference of their squares.
The moment result only needs three averages and nonnegative normalized weights. -/
theorem joint_moments {Ω : Type*} [Fintype Ω] (w X Y : Ω → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1) (hm : 1 ≤ M) (hg : 0 ≤ G)
    (hx : ∑ i, w i * (X i)^2 = 2*(M:ℝ))
    (hy : ∑ i, w i * (Y i)^2 = 4*(M:ℝ)*(M-1))
    (hxy : ∑ i, w i * (X i * Y i) = 0)
    (hr : r = ∑ i, w i * kernel M G p e (X i) (Y i)) :
    1-r ≤ price M G p e := by
  have m : (0:ℝ) < M := by exact_mod_cast (show 0 < M from hm)
  rw [hr, ← hn, ← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ i, ((G/(4*M)+e^2/8) * (w i * X i^2) +
        p^2/(2*(M:ℝ)^2) * (w i * Y i^2) + (p*e/(2*M)) * (w i * (X i*Y i))) := by
      refine Finset.sum_le_sum ?_
      intro i _
      linarith only [mul_le_mul_of_nonneg_left (kernel_loss M hg p e (X i) (Y i)) (hw i)]
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_add_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, ← Finset.mul_sum, hx, hy, hxy]
      unfold price
      field_simp
      ring

theorem arithmetic (hm : M ≤ 1000000000) (hg : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 16/100000000)
    (hr : 1-r ≤ price M G p e) (herr : r-q ≤ 2/10000000) :
    99950/100000 < q := by
  have hs : p^2 ≤ (2/1000:ℝ)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg p) hp 2
  have ht : e^2 ≤ (16/100000000:ℝ)^2 := by
    simpa only [sq_abs] using pow_le_pow_left₀ (abs_nonneg e) he 2
  have m : (M:ℝ) ≤ 1000000000 := by exact_mod_cast hm
  have hn : 0 ≤ p^2*(1/(M:ℝ)) := by positivity
  unfold price at hr
  linarith only [hg, hr, hs, ht, hn, herr, mul_le_mul_of_nonneg_right m (sq_nonneg e)]

theorem billion {Ω : Type*} [Fintype Ω] (w X Y : Ω → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hn : ∑ i, w i = 1)
    (hm : 1 ≤ M) (hm' : M ≤ 1000000000) (hg : 0 ≤ G) (hg' : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 16/100000000)
    (hx : ∑ i, w i * (X i)^2 = 2*(M:ℝ))
    (hy : ∑ i, w i * (Y i)^2 = 4*(M:ℝ)*(M-1))
    (hxy : ∑ i, w i * (X i * Y i) = 0)
    (hr : r = ∑ i, w i * kernel M G p e (X i) (Y i))
    (herr : r-q ≤ 2/10000000) :
    99950/100000 < q :=
  arithmetic hm' hg' hp he (joint_moments w X Y hw hn hm hg hx hy hxy hr) herr

/-! Verify the moments for the two independent strings of signs explicitly.
Writing X = S - T, P = S + T gives Y = S^2 - T^2 = X P.
Adding one sign to each string changes either X or P by ±2. -/

abbrev Paths (n : ℕ) := Fin n → Bool × Bool

def left {n : ℕ} (s : Paths n) : ℝ := ∑ i, if (s i).1 then (1:ℝ) else -1
def right {n : ℕ} (s : Paths n) : ℝ := ∑ i, if (s i).2 then (1:ℝ) else -1

def avg (n : ℕ) (f : ℝ → ℝ → ℝ) : ℝ :=
  ∑ s : Paths n, (1/4:ℝ)^n * f (left s - right s) (left s + right s)

theorem step (n : ℕ) (f g : ℝ → ℝ → ℝ)
    (h : ∀ x t : ℝ, f x (t+2) + f (x+2) t + (f (x-2) t + f x (t-2)) = 4*g x t) :
    avg (n+1) f = avg n g := by
  unfold avg
  rw [← Equiv.sum_comp (Fin.consEquiv fun _ : Fin (n+1) => Bool × Bool),
      Fintype.sum_prod_type_right]
  apply Finset.sum_congr rfl
  intro s _
  rw [Fintype.sum_prod_type, Fintype.sum_bool, Fintype.sum_bool, Fintype.sum_bool]
  simp only [Fin.consEquiv_apply, left, right, Fin.sum_univ_succ, Fin.cons_zero,
    Fin.cons_succ, ite_true, Bool.false_eq_true, ite_false]
  rw [← mul_add, ← mul_add, ← mul_add, pow_succ]
  generalize (∑ i : Fin n, if (s i).1 then (1:ℝ) else -1) = a
  generalize (∑ i : Fin n, if (s i).2 then (1:ℝ) else -1) = b
  have hh := h (a-b) (a+b)
  ring_nf at hh ⊢
  linarith only [congrArg (fun z : ℝ => ((1/4:ℝ)^n)*z) hh]

theorem add_avg (n : ℕ) (f g : ℝ → ℝ → ℝ) (c : ℝ) :
    avg n (fun x t => f x t + c * g x t) = avg n f + c * avg n g := by
  unfold avg
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intros
  ring

theorem moments (n : ℕ) :
    avg n (fun _ _ => 1) = 1 ∧
    avg n (fun _ t => t) = 0 ∧
    avg n (fun x _ => x^2) = 2*(n:ℝ) ∧
    avg n (fun _ t => t^2) = 2*(n:ℝ) ∧
    avg n (fun x t => (x*t)^2) = 4*(n:ℝ)*(n-1) ∧
    avg n (fun x t => x*(x*t)) = 0 := by
  induction n with
  | zero => simp [avg, left, right, Paths]
  | succ n ih =>
    obtain ⟨h₀,h₁,h₂,h₃,h₄,h₅⟩ := ih
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · rw [step n _ (fun _ _ => 1) (by intros; ring), h₀]
    · rw [step n _ (fun _ t => t) (by intros; ring), h₁]
    · rw [step n _ (fun x _ => x^2 + 2*1) (by intros; ring),
        add_avg n (fun x _ => x^2) (fun _ _ => 1) 2, h₂, h₀, Nat.cast_succ]
      ring
    · rw [step n _ (fun _ t => t^2 + 2*1) (by intros; ring),
        add_avg n (fun _ t => t^2) (fun _ _ => 1) 2, h₃, h₀, Nat.cast_succ]
      ring
    · rw [step n _ (fun x t => (x*t)^2 + 2*x^2 + 2*t^2) (by intros; ring),
        add_avg n (fun x t => (x*t)^2 + 2*x^2) (fun _ t => t^2) 2,
        add_avg n (fun x t => (x*t)^2) (fun x _ => x^2) 2, h₄, h₂, h₃, Nat.cast_succ]
      ring
    · rw [step n _ (fun x t => x*(x*t) + 2*t) (by intros; ring),
        add_avg n (fun x t => x*(x*t)) (fun _ t => t) 2, h₅, h₁]
      ring

theorem register_bound (hm : 1 ≤ M) (hg : 0 ≤ G)
    (hr : r = avg M (fun x t => kernel M G p e x (x*t))) :
    1-r ≤ price M G p e := by
  obtain ⟨hn,_,hx,_,hy,hxy⟩ := moments M
  apply joint_moments (fun _ : Paths M => (1/4:ℝ)^M) (fun s => left s - right s)
    (fun s => (left s - right s)*(left s + right s)) (by intros; positivity)
    _ hm hg hx hy hxy hr
  simpa only [avg, mul_one] using hn

theorem register_billion (hm : 1 ≤ M) (hm' : M ≤ 1000000000)
    (hg : 0 ≤ G) (hg' : G ≤ 34301/36000000)
    (hp : |p| ≤ 2/1000) (he : |e| ≤ 16/100000000)
    (hr : r = avg M (fun x t => kernel M G p e x (x*t)))
    (herr : r-q ≤ 2/10000000) :
    99950/100000 < q :=
  arithmetic hm' hg' hp he (register_bound hm hg hr) herr

#print axioms step
#print axioms add_avg
#print axioms moments
#print axioms register_bound
#print axioms register_billion

#print axioms pointwise
#print axioms kernel_loss
#print axioms joint_moments
#print axioms arithmetic
#print axioms billion

end Joint
end

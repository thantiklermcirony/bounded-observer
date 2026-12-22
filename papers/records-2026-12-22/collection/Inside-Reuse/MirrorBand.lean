import WholeSign
noncomputable section
open Matrix Passage Function Finset
namespace MirrorBand

variable {V : Type*} [Fintype V] [DecidableEq V] {μ : Pay V}

def toggle (i : V) (x : State V) := update x i (!(x i))
def sign (V : Type*) [Fintype V] [DecidableEq V] :=
  diagonal (WholeSign.parity (V:=V))
def companion (μ : Pay V) : Pay V := fun x => 1 / μ x
def refresh (μ : Pay V) (i : V) (x y : State V) :=
  if y=x then μ x / (μ x + μ (toggle i x))
  else if y = toggle i x then
    Real.sqrt (μ x * μ y / (μ x + μ y)^2)
  else 0
def weighted (μ : Pay V) (w : V → ℝ) (a : ℝ) : Matrix (State V) (State V) ℝ :=
  fun x y => a * (1 : Matrix (State V) (State V) ℝ) x y +
    ∑ i, w i * refresh μ i x y

omit [DecidableEq V] in
theorem whole (x : State V) : WholeSign.parity x * WholeSign.parity x = 1 := by
  rw [WholeSign.parity,← Finset.prod_mul_distrib]
  apply Finset.prod_eq_one
  intro i _
  unfold bit
  split <;> norm_num

theorem reverse (i : V) (x : State V) :
    WholeSign.parity (toggle i x) = -WholeSign.parity x := by
  have e := WholeSign.opposite i x
  unfold toggle
  cases b : x i
  · rw [show update x i false = x by rw [← b];simp] at e
    simpa using (neg_eq_iff_eq_neg.mpr e).symm
  · rw [show update x i true = x by rw [← b];simp] at e
    exact e

theorem reversed {a b : ℝ} (h : 0 < a) (g : 0 < b) :
    (1/a)/(1/a+1/b) + a/(a+b) = 1 ∧
    (1/a)*(1/b)/(1/a+1/b)^2 = a*b/(a+b)^2 := by
  constructor <;> field_simp <;> ring

theorem pair (h : ∀ x, 0 < μ x) (i : V) (x y : State V) :
    refresh (companion μ) i x y +
    WholeSign.parity x * refresh μ i x y * WholeSign.parity y =
    (1 : Matrix (State V) (State V) ℝ) x y := by
  by_cases e : y=x
  · subst y
    simp only [refresh,ite_true,companion,one_apply_eq]
    rw [mul_right_comm (WholeSign.parity x),whole,one_mul]
    exact (reversed (h x) (h _)).1
  · rw [one_apply_ne (Ne.symm e)]
    by_cases b : y=toggle i x
    · simp only [refresh,ite_eq_right e,ite_eq_left b,companion,(reversed (h x) (h y)).2]
      rw [b,reverse,mul_neg,mul_right_comm (WholeSign.parity x),whole,one_mul,add_neg_cancel]
    · simp [refresh,e,b]

theorem dual (h : ∀ x, 0 < μ x) (w : V → ℝ) (a : ℝ) (m : a + ∑ i, w i = 1) :
    weighted (companion μ) w a + sign V * weighted μ w a * sign V = (1+a) • (1 : Matrix (State V) (State V) ℝ) := by
  ext x y
  let d := (1 : Matrix (State V) (State V) ℝ) x y
  have s : (∑ i, w i * refresh (companion μ) i x y) +
      WholeSign.parity x * (∑ i, w i * refresh μ i x y) * WholeSign.parity y =
      (∑ i, w i)*d := by
    simp only [Finset.mul_sum,Finset.sum_mul,← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    unfold d
    linear_combination w i * pair h i x y
  have t : WholeSign.parity x * (a*d) * WholeSign.parity y = a*d := by
    by_cases e : x=y
    · subst y
      rw [mul_right_comm (WholeSign.parity x),whole,one_mul]
    · simp [d,e]
  rw [Matrix.add_apply,sign,Matrix.mul_diagonal,Matrix.diagonal_mul,Matrix.smul_apply,
    smul_eq_mul]
  unfold weighted
  change a*d+_ + _*(a*d+_) * _ = (1+a)*d
  rw [mul_add (WholeSign.parity x),add_mul,t]
  linear_combination s+d*m

end MirrorBand
#print axioms MirrorBand.whole
#print axioms MirrorBand.reverse
#print axioms MirrorBand.reversed
#print axioms MirrorBand.pair
#print axioms MirrorBand.dual

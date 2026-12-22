import Rack
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Rack NodeAverage
namespace RefTable

def waste (K M : ℕ) := K * (M-1)
def shift (K M D : ℕ) (t W : ℝ) := log (D:ℝ) + minimum K (waste K M) t W

variable {ι Y : Type*} [Fintype ι] [Fintype Y] [DecidableEq Y] {K n : ℕ}
variable (e : (ι × Y × Fin K) ≃ Fin n) (y : Y) (t W : ℝ)

def levels (j : Fin n) :=
  if (e.symm j).2.1 = y then node K (e.symm j).2.2 / t else W - half K t

def bath (j : Fin n) :=
  exp (-(shift K (Fintype.card Y) (Fintype.card ι) t W + levels e y t W j))

theorem logged (j : Fin n) :
    cost (bath e y t W) j =
      shift K (Fintype.card Y) (Fintype.card ι) t W + levels e y t W j := by
  rw [cost,bath,log_exp,neg_neg]

omit [Fintype ι] [Fintype Y] in
theorem active (i : ι) (l : Fin K) :
    levels e y t W (e (i,y,l)) = node K l / t := by
  simp [levels]

omit [Fintype ι] [Fintype Y] in
theorem spread (ht : 0 < t) (enough : 2 * half K t ≤ W) (j : Fin n) :
    -half K t ≤ levels e y t W j ∧ levels e y t W j ≤ W - half K t := by
  unfold levels
  split
  · let l := (e.symm j).2.2
    have kp : 0 < (K:ℝ) := by exact_mod_cast Nat.zero_lt_of_lt l.isLt
    have low : 0 ≤ (l.val:ℝ) := by positivity
    have hi : (l.val:ℝ)+1 ≤ K := by exact_mod_cast l.isLt
    have c : -half K t ≤ node K l / t ∧ node K l / t ≤ half K t := by
      unfold half node
      constructor <;> field_simp <;> nlinarith [pi_pos]
    exact ⟨c.1,c.2.trans (by linarith)⟩
  · have kp : 1 ≤ (K:ℝ) := by exact_mod_cast Nat.zero_lt_of_lt (e.symm j).2.2.isLt
    have nn : 0 ≤ half K t := div_nonneg (mul_nonneg (sub_nonneg.mpr kp) pi_pos.le)
      (by positivity)
    constructor <;> linarith

omit [Fintype ι] in
theorem mass (hk : 0 < K) (ht : 0 < t) (i : ι) :
    (∑ a : Y, ∑ l : Fin K, exp (-levels e y t W (e (i,a,l)))) =
      partition K (waste K (Fintype.card Y)) t W := by
  let H := exp (LapPrice.price K t)
  let L := (K:ℝ) * exp (half K t-W)
  have per (a : Y) :
      (∑ l : Fin K, exp (-levels e y t W (e (i,a,l)))) =
        L + (if a = y then H-L else 0) := by
    by_cases u : a = y
    · subst a
      simp only [ite_true,add_sub_cancel]
      rw [show H = _ from (Coefficients.total hk ht).symm]
      refine Finset.sum_congr rfl fun l _ => ?_
      rw [active]
      congr 1
      ring
    · simp [levels,u,L,neg_sub]
  have ge : 1 ≤ Fintype.card Y := Fintype.card_pos_iff.mpr ⟨y⟩
  simp only [per,Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,nsmul_eq_mul,
    Fintype.sum_ite_eq',partition,waste,Nat.cast_mul,Nat.cast_sub ge,Nat.cast_one,H,L]
  ring

variable [Nonempty ι]

theorem normalized (hk : 0 < K) (ht : 0 < t) :
    ∑ j, bath e y t W j = 1 := by
  have cp : 0 < (Fintype.card ι:ℝ) := by exact_mod_cast Fintype.card_pos
  rw [← e.sum_comp]
  simp only [bath,neg_add,exp_add,Fintype.sum_prod_type,← Finset.mul_sum,mass e y t W hk ht,
    Finset.sum_const,Finset.card_univ,nsmul_eq_mul]
  rw [shift,exp_neg,exp_add,exp_log cp,minimum,exp_log (BlankCost.pos _ _ _ _)]
  have pp := BlankCost.pos K (waste K (Fintype.card Y)) t W
  field_simp
end RefTable

#print axioms RefTable.logged
#print axioms RefTable.active
#print axioms RefTable.spread
#print axioms RefTable.mass
#print axioms RefTable.normalized

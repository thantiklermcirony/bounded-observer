import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-! Three-bank vote and skew direction. The finite moment bounds are hypotheses.
The products use the actual independent finite trial laws, with arbitrary
dependence between the two comparisons inside any one trial. -/
namespace Vote479

noncomputable section

variable {n : ℕ} {Ω : Type*} [Fintype Ω]

def factor (d : ℝ) := 1 + 2*d + 2*d^2

def tally (d : Fin n → ℝ) := ∏ i, factor (d i)

theorem positive (x : ℝ) : 0 < factor x := by
  unfold factor
  nlinarith [sq_nonneg (2*x+1)]

theorem opposite (x : ℝ) : factor x * factor (-x) = 1 + 4*x^4 := by
  unfold factor
  ring

theorem exclusive (d : Fin n → ℝ) (beat : tally d < 1) :
    1 ≤ tally (fun i => -d i) := by
  have ge : 1 ≤ tally d * tally (fun i => -d i) := by
    unfold tally
    rw [← Finset.prod_mul_distrib]
    apply Finset.one_le_prod₀
    intro i _
    rw [opposite]
    nlinarith [sq_nonneg ((d i)^2)]
  by_contra! bad
  have pos : 0 ≤ tally d :=
    Finset.prod_nonneg fun i _ => (positive (d i)).le
  exact (not_lt.mpr ge) ((mul_le_of_le_one_right pos bad.le).trans_lt beat)

theorem unique_winner {J : Type*} (score : J → Fin n → ℝ) {j k : J}
    (a : ∀ i, j ≠ i → tally (fun t => score j t - score i t) < 1)
    (b : ∀ i, k ≠ i → tally (fun t => score k t - score i t) < 1) : j=k := by
  by_contra h
  have m := exclusive _ (a k h)
  simp only [neg_sub] at m
  exact (not_lt.mpr m) (b j (Ne.symm h))

theorem signs (r j k : ℝ) : r*(-j)*(-k) = r*j*k := by ring

theorem score_square (x y z t u : ℝ) :
    (x*(y*z-t*u))^2 = x^2*y^2*z^2 + x^2*t^2*u^2 - 2*x^2*(y*t)*(z*u) := by
  ring

theorem sign_factor (s q : ℝ) (hs : s^2=1) :
    factor (-(s*q)/10) = 1-s*q/5+q^2/50 := by
  unfold factor
  rw [div_pow,neg_sq,mul_pow,hs]
  ring

def mass (p : Fin n → Ω → ℝ) (x : Fin n → Ω) := ∏ i, p i (x i)

def risk (p d : Fin n → Ω → ℝ) :=
  ∑ x : Fin n → Ω, if 1 ≤ tally (fun i => d i (x i)) then mass p x else 0

def miss (p d e : Fin n → Ω → ℝ) :=
  ∑ x : Fin n → Ω, if 1 ≤ tally (fun i => d i (x i)) ∨
    1 ≤ tally (fun i => e i (x i)) then mass p x else 0

theorem trial (p d : Ω → ℝ) (δ v : ℝ) (total : ∑ x, p x = 1)
    (mean : ∑ x, p x * d x ≤ -δ) (second : ∑ x, p x * (d x)^2 ≤ v) :
    ∑ x, p x * factor (d x) ≤ 1 - 2*δ + 2*v := by
  have e : ∀ x, p x * factor (d x) = p x + 2*(p x*d x) + 2*(p x*(d x)^2) := by
    intro x
    unfold factor
    ring
  simp_rw [e]
  rw [Finset.sum_add_distrib,Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum,total]
  linarith

theorem independent (p d : Fin n → Ω → ℝ) :
    (∑ x : Fin n → Ω, mass p x * tally (fun i => d i (x i))) =
    ∏ i, ∑ w, p i w * factor (d i w) := by
  rw [Fintype.prod_sum (κ := fun _ => Ω) (fun i w => p i w * factor (d i w))]
  simp only [Finset.prod_mul_distrib,mass,tally]

theorem comparison (p d : Fin n → Ω → ℝ) (δ v : ℝ)
    (pos : ∀ i x, 0 ≤ p i x) (total : ∀ i, ∑ x, p i x = 1)
    (mean : ∀ i, ∑ x, p i x * d i x ≤ -δ)
    (second : ∀ i, ∑ x, p i x * (d i x)^2 ≤ v) :
    risk p d ≤ (1 - 2*δ + 2*v)^n := by
  calc
    _ ≤ ∑ x : Fin n → Ω, mass p x * tally (fun i => d i (x i)) := by
      apply Finset.sum_le_sum
      intro x _
      have hp : 0 ≤ mass p x := Finset.prod_nonneg fun i _ => pos i (x i)
      split
      · exact le_mul_of_one_le_right hp (by assumption)
      · exact mul_nonneg hp (Finset.prod_nonneg fun i _ => (positive _).le)
    _ = _ := independent p d
    _ ≤ ∏ _ : Fin n, (1 - 2*δ + 2*v) := by
      apply Finset.prod_le_prod₀
      · exact fun i _ => Finset.sum_nonneg fun w _ => mul_nonneg (pos i w) (positive _).le
      · exact fun i _ => trial (p i) (d i) δ v (total i) (mean i) (second i)
    _ = _ := by simp

theorem both (p d e : Fin n → Ω → ℝ) (δ v : ℝ)
    (pos : ∀ i x, 0 ≤ p i x) (total : ∀ i, ∑ x, p i x = 1)
    (md : ∀ i, ∑ x, p i x * d i x ≤ -δ)
    (me : ∀ i, ∑ x, p i x * e i x ≤ -δ)
    (sd : ∀ i, ∑ x, p i x * (d i x)^2 ≤ v)
    (se : ∀ i, ∑ x, p i x * (e i x)^2 ≤ v) :
    miss p d e ≤ 2*(1 - 2*δ + 2*v)^n := by
  have union : miss p d e ≤ risk p d + risk p e := by
    unfold miss risk
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_le_sum
    intro x _
    have hp : 0 ≤ mass p x := Finset.prod_nonneg fun i _ => pos i (x i)
    by_cases a : 1 ≤ tally (fun i => d i (x i)) <;>
      by_cases b : 1 ≤ tally (fun i => e i (x i)) <;> simp [a,b,hp]
  rw [two_mul]
  exact union.trans (add_le_add (comparison p d δ v pos total md sd)
    (comparison p e δ v pos total me se))

set_option maxRecDepth 4096

theorem exact_sum :
    2 * (1 - 2*(448/10000:ℝ) + 2*(194/10000))^224 < 16950/1000000000 := by
  norm_num

theorem skew_sum :
    2 * (1 - 2*(416/10000:ℝ) + 2*(194/10000))^256 < 17854/1000000000 := by
  norm_num

theorem direction_arithmetic (n : ℕ) (hn : n=100000) :
    (1 - 2*(99/1000000:ℝ) + 2*(44/1000000))^n < 16691599/1000000000000 := by
  rw [hn]
  have e : 1 - 2*(99/1000000:ℝ) + 2*(44/1000000) = 99989/100000 := by norm_num
  rw [e,show 100000 = 100*100*10 by rfl,pow_mul,pow_mul]
  have x : (99989/100000:ℝ)^100 ≤ 9890596803501962/10000000000000000 := by norm_num
  have y : (9890596803501962/10000000000000000:ℝ)^100 ≤
      3328509441298305/10000000000000000 := by norm_num
  have z : (3328509441298305/10000000000000000:ℝ)^10 <
      16691599/1000000000000 := by norm_num
  have step := (pow_le_pow_left₀ (pow_nonneg (by norm_num) 100) x 100).trans y
  have ha : 0 ≤ (99989/100000:ℝ) := by norm_num
  have hh : 0 ≤ ((99989/100000:ℝ)^100)^100 := pow_nonneg (pow_nonneg ha 100) 100
  have fin := pow_le_pow_left₀ hh step 10
  exact lt_of_le_of_lt fin z

theorem direction (p q : Fin n → Ω → ℝ) (s : ℝ) (hs : s^2=1)
    (pos : ∀ i x, 0 ≤ p i x) (total : ∀ i, ∑ x, p i x = 1)
    (mean : ∀ i, 990/1000000 ≤ ∑ x, p i x * (s*q i x))
    (second : ∀ i, ∑ x, p i x * (q i x)^2 ≤ 44/10000) :
    risk p (fun i x => -(s*q i x)/10) ≤ (1 - 2*(99/1000000:ℝ) + 2*(44/1000000))^n := by
  apply comparison _ _ _ _ pos total
  · intro i
    have e : ∀ x, p i x * (-(s*q i x)/10) = (-1/10)*(p i x*(s*q i x)) := by
      intro x
      ring
    simp_rw [e]
    rw [← Finset.mul_sum]
    linarith [mean i]
  · intro i
    have e : ∀ x, p i x * (-(s*q i x)/10)^2 = (1/100)*(p i x*(q i x)^2) := by
      intro x
      rw [div_pow,neg_sq,mul_pow,hs]
      ring
    simp_rw [e]
    rw [← Finset.mul_sum]
    linarith [second i]

theorem finite_guarantee (p d e : Fin n → Ω → ℝ) (δ : ℝ)
    (pos : ∀ i x, 0 ≤ p i x) (total : ∀ i, ∑ x, p i x = 1)
    (md : ∀ i, ∑ x, p i x * d i x ≤ -δ)
    (me : ∀ i, ∑ x, p i x * e i x ≤ -δ)
    (sd : ∀ i, ∑ x, p i x * (d i x)^2 ≤ 194/10000)
    (se : ∀ i, ∑ x, p i x * (e i x)^2 ≤ 194/10000)
    (design : (n=224 ∧ δ=448/10000) ∨ (n=256 ∧ δ=416/10000)) :
    miss p d e < 1/50000 := by
  apply lt_of_le_of_lt (both p d e δ _ pos total md me sd se)
  rcases design with ⟨rfl,rfl⟩ | ⟨rfl,rfl⟩
  · exact lt_trans exact_sum (by norm_num)
  · exact lt_trans skew_sum (by norm_num)

theorem integer_test (d : Fin n → ℤ) :
    tally (fun i => (d i : ℝ)/2048) < 1 ↔
    (∏ i, ((2048:ℤ)^2 + 2*2048*d i + 2*(d i)^2)) < (2048:ℤ)^(2*n) := by
  have h : ∀ i, factor ((d i : ℝ)/2048) =
      ((2048:ℝ)^2 + 2*2048*(d i : ℝ) + 2*(d i : ℝ)^2)/2048^2 := by
    intro i
    unfold factor
    ring
  unfold tally
  simp_rw [h]
  rw [Finset.prod_div_distrib,Finset.prod_const,Finset.card_univ,Fintype.card_fin,
    ← pow_mul,div_lt_iff₀ (pow_pos (by norm_num) _),one_mul]
  exact_mod_cast Iff.rfl

theorem direction_unique (q : Fin n → ℝ) (s : ℝ)
    (chosen : tally (fun i => -(s*q i)/10) < 1) :
    1 ≤ tally (fun i => -(-s*q i)/10) := by
  have h := exclusive _ chosen
  simpa only [neg_mul,neg_neg,← neg_div] using h

theorem direction_guarantee (p q : Fin n → Ω → ℝ) (s : ℝ) (hs : s^2=1)
    (pos : ∀ i x, 0 ≤ p i x) (total : ∀ i, ∑ x, p i x = 1)
    (mean : ∀ i, 990/1000000 ≤ ∑ x, p i x * (s*q i x))
    (second : ∀ i, ∑ x, p i x * (q i x)^2 ≤ 44/10000) (hn : n=100000) :
    risk p (fun i x => -(s*q i x)/10) < 1/50000 := by
  have bound := direction p q s hs pos total mean second
  apply lt_of_le_of_lt bound
  have shrink (x : ℝ) (h : x < 16691599/1000000000000) : x < 1/50000 :=
    lt_trans h (by norm_num)
  apply shrink
  exact direction_arithmetic n hn

end

end Vote479

#print axioms Vote479.positive
#print axioms Vote479.opposite
#print axioms Vote479.exclusive
#print axioms Vote479.unique_winner
#print axioms Vote479.signs
#print axioms Vote479.score_square
#print axioms Vote479.sign_factor
#print axioms Vote479.trial
#print axioms Vote479.independent
#print axioms Vote479.comparison
#print axioms Vote479.both
#print axioms Vote479.exact_sum
#print axioms Vote479.skew_sum
#print axioms Vote479.direction_arithmetic
#print axioms Vote479.direction
#print axioms Vote479.finite_guarantee
#print axioms Vote479.integer_test
#print axioms Vote479.direction_unique
#print axioms Vote479.direction_guarantee

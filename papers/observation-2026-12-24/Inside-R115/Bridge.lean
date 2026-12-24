import Mathlib.Algebra.Polynomial.FieldDivision
import Mathlib.Algebra.Polynomial.Roots
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination

/- R115. Integrated wave equation and selected inverse-problem implications. -/
open MeasureTheory Set
namespace BO115

def denom (f x w : ℝ → ℝ) (t : ℝ) := f t * w t * (x t)^2

def numer (f df x dx J u w g : ℝ → ℝ) (t : ℝ) :=
  f t * (u t * (x t)^2 - dx t * J t) - df t * x t * J t -
    g t * denom f x w t

theorem weighted_deriv {t η : ℝ} {f df x dx J u w g : ℝ → ℝ}
    (hf : HasDerivAt f (df t) t)
    (hx : HasDerivAt x (dx t) t)
    (hJ : HasDerivAt J (((η + g t) * w t - u t) * x t) t) :
    HasDerivAt (fun r => f r * x r * J r)
      (η * denom f x w t - numer f df x dx J u w g t) t := by
  have h := (hf.mul hx).mul hJ
  convert h using 1
  simp only [numer, denom, Pi.mul_apply]
  ring

theorem wave_integral (a b η : ℝ) (f df x dx J u w g : ℝ → ℝ)
    (hf : ∀ t ∈ uIcc a b, HasDerivAt f (df t) t)
    (hx : ∀ t ∈ uIcc a b, HasDerivAt x (dx t) t)
    (hJ : ∀ t ∈ uIcc a b, HasDerivAt J (((η+g t)*w t-u t)*x t) t)
    (hD : IntervalIntegrable (denom f x w) volume a b)
    (hN : IntervalIntegrable (numer f df x dx J u w g) volume a b) :
    η * (∫ t in a..b, denom f x w t) -
      (∫ t in a..b, numer f df x dx J u w g t) =
        f b*x b*J b - f a*x a*J a := by
  have h : ∀ t ∈ uIcc a b, HasDerivAt (fun r => f r*x r*J r)
      (η * denom f x w t - numer f df x dx J u w g t) t :=
    fun t ht => weighted_deriv (hf t ht) (hx t ht) (hJ t ht)
  have l := intervalIntegral.integral_eq_sub_of_hasDerivAt
    (f' := fun t => η * denom f x w t - numer f df x dx J u w g t)
    h ((hD.const_mul η).sub hN)
  rw [intervalIntegral.integral_sub (hD.const_mul η) hN,
      intervalIntegral.integral_const_mul] at l
  exact l

theorem components {ι : Type} (s : Finset ι) (A B : ι → ℝ) (η : ℝ)
    (h : ∀ i ∈ s, η*B i-A i=0) :
    (∑ i ∈ s, A i) = η*∑ i ∈ s, B i := by
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun i hi => (sub_eq_zero.mp (h i hi)).symm

theorem identify (A B η j : ℝ) (hb : B ≠ 0) (h : A = η*B) (h' : A = j*B) :
    η = j := mul_right_cancel₀ hb (h.symm.trans h')

theorem read_error (A B a b η L e d : ℝ)
    (h : A = η * B) (hm : |η| ≤ 12) (hl : L ≤ B)
    (ha : |a-A| ≤ e) (hb : |b-B| ≤ d) (hp : d < L) :
    |a/b-η| ≤ (e + 12*d)/(L-d) := by
  have hlow : L-d ≤ b := by linarith [le_abs_self (-(b-B)), abs_neg (b-B)]
  have hbp : 0 < b := by linarith
  apply (le_div_iff₀ (sub_pos.mpr hp)).mpr
  calc
    _ ≤ |a/b-η| * b := mul_le_mul_of_nonneg_left hlow (abs_nonneg _)
    _ = |(a-A)-η*(b-B)| := by
      conv => lhs; rhs; rw [← abs_of_pos hbp]
      rw [← abs_mul, sub_mul, div_mul_cancel₀ _ hbp.ne', h]
      congr 1
      ring
    _ ≤ |a-A|+|η*(b-B)| := abs_sub _ _
    _ ≤ _ := by
      rw [abs_mul]
      exact add_le_add ha (mul_le_mul hm hb (abs_nonneg _) (by norm_num))

theorem launch_compatibility (v dv r dr ha hb hc pa pb pc : ℝ)
    (hv : dv=v*(ha+hb+hc))
    (hr : dr= -(ha*(r+pa)+hb*(r+pb)+hc*(r+pc))) :
    -(dv*r+v*dr)=v*pa*ha+v*pb*hb+v*pc*hc := by rw [hv,hr]; ring

theorem path_gradient (df t g₁ g₂ g₃ a b c x y z : ℝ)
    (h : df=g₁*a+g₂*b+g₃*c) :
    df*t+g₁*(x-a*t)+g₂*(y-b*t)+g₃*(z-c*t)=g₁*x+g₂*y+g₃*z := by
  rw [h]; ring


theorem hidden_isotropic (s a b c : ℝ) :
    2*(a+s)-(b+s)-(c+s)=2*a-b-c := by ring

theorem shear_pivot (F L P R Z t h : ℝ)
    (hf : F > 0) (hl : L > 0) (hp : P > 0)
    (hr : R ≥ 0) (hz : Z > 0) (ht : P < t+h) :
    F*P*L*(6*P*(P-t-h)-3*R-2*Z) < 0 := by
  apply mul_neg_of_pos_of_neg (mul_pos (mul_pos hf hp) hl)
  have h' : 6*P*(P-t-h) < 0 := mul_neg_of_pos_of_neg (by linarith) (by linarith)
  linarith

theorem repeat_ratio (F E κ d j b c : ℝ) (hb : b = κ*F*d)
    (hc : c = κ*j*E*d) (he : E ≠ 0) (h : b ≠ 0) :
    j = (F*c)/(E*b) := by
  apply (eq_div_iff (mul_ne_zero he h)).mpr
  rw [hb,hc]; ring

theorem two_terms (A B U V m n i j : ℝ)
    (det : B*U-V*A ≠ 0)
    (e₁ : i*B-m*A=j*B-n*A) (e₂ : i*V-m*U=j*V-n*U) :
    i = j ∧ m = n := by
  constructor
  · apply mul_left_cancel₀ det
    linear_combination U*e₁ - A*e₂
  · apply mul_left_cancel₀ det
    linear_combination V*e₁ - B*e₂

theorem known_reaction (η γ a b c : ℝ)
    (h : a=η*b+γ*c) : a-γ*c=η*b := by linarith

theorem local_missing_flux (F A B η : ℝ)
    (h : η*B-A=F) (hB : B ≠ 0) :
    η=(A+F)/B := by apply (eq_div_iff hB).mpr; linarith

open Polynomial

theorem scan_unique (p : Polynomial ℝ) (S : Finset ℝ) (m : ℕ)
    (roots : ∀ x ∈ S, ∀ j ≤ m+1, (derivative^[j] p).IsRoot x)
    (bound : p.natDegree < (m+2)*S.card) : p=0 := by
  classical
  by_contra hp
  have incl : S ⊆ S ∪ p.roots.toFinset := Finset.subset_union_left
  have card : ∑ x ∈ S ∪ p.roots.toFinset, p.roots.count x = p.roots.card :=
    Multiset.sum_count_eq_card (fun _ h => Finset.mem_union_right _ (Multiset.mem_toFinset.mpr h))
  have lower : (m+2)*S.card ≤ p.natDegree := by
    calc
      (m+2)*S.card = ∑ _x ∈ S, (m+2) := by simp [Nat.mul_comm]
      _ ≤ ∑ x ∈ S, p.roots.count x := by
        apply Finset.sum_le_sum
        intro x hx
        rw [Polynomial.count_roots]
        exact Polynomial.lt_rootMultiplicity_of_isRoot_iterate_derivative hp (roots x hx)
      _ ≤ ∑ x ∈ S ∪ p.roots.toFinset, p.roots.count x :=
        Finset.sum_le_sum_of_subset_of_nonneg incl (fun _ _ _ => Nat.zero_le _)
      _ = p.roots.card := card
      _ ≤ p.natDegree := Polynomial.card_roots' p
  exact (not_lt_of_ge lower) bound

end BO115

#print axioms BO115.weighted_deriv
#print axioms BO115.wave_integral
#print axioms BO115.components
#print axioms BO115.identify
#print axioms BO115.read_error
#print axioms BO115.launch_compatibility
#print axioms BO115.path_gradient
#print axioms BO115.hidden_isotropic
#print axioms BO115.shear_pivot
#print axioms BO115.repeat_ratio
#print axioms BO115.two_terms
#print axioms BO115.known_reaction
#print axioms BO115.local_missing_flux
#print axioms BO115.scan_unique

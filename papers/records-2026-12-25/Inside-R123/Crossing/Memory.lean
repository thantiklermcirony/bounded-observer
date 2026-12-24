import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Analysis.InnerProductSpace.Basic

/- The scalar step in binary discrimination. A and B are nonnegative
   masses, without a normalization convention. The two output laws are
   (p,1-p) and (q,1-q). No dimension bound or operator facts are needed
   once their affinity has a lower bound. -/
namespace Memory
open Real Set
noncomputable section

def affinity (p q : ℝ) : ℝ := √(p*q) + √((1-p)*(1-q))
def radius (A B h : ℝ) : ℝ := √((A+B)^2 - 4*A*B*h^2)

theorem affinity_nonneg (p q : ℝ) : 0 ≤ affinity p q :=
  add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)

theorem complement (p q : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1) :
    2*(1-affinity p q) = (√p-√q)^2 + (√(1-p)-√(1-q))^2 := by
  have u := sub_nonneg.mpr hp.2
  have v := sub_nonneg.mpr hq.2
  rw [affinity,Real.sqrt_mul hp.1,Real.sqrt_mul u,sub_sq,sub_sq,
    Real.sq_sqrt hp.1,Real.sq_sqrt hq.1,Real.sq_sqrt u,Real.sq_sqrt v]
  ring

theorem affinity_le_one (p q : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1) :
    affinity p q ≤ 1 := by
  linarith [complement p q hp hq, sq_nonneg (√p-√q), sq_nonneg (√(1-p)-√(1-q))]

theorem binary_identity (A B p q : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1) :
    (2*(A*p-B*q)-A+B)^2 + 4*A*B*(affinity p q)^2 +
      4*(A*√(p*(1-p))-B*√(q*(1-q)))^2 = (A+B)^2 := by
  have u := sub_nonneg.mpr hp.2
  have v := sub_nonneg.mpr hq.2
  have hx := Real.sq_sqrt (mul_nonneg hp.1 hq.1)
  have hy := Real.sq_sqrt (mul_nonneg u v)
  have ha := Real.sq_sqrt (mul_nonneg hp.1 u)
  have hb := Real.sq_sqrt (mul_nonneg hq.1 v)
  have z : √(p*q)*√((1-p)*(1-q)) = √(p*(1-p))*√(q*(1-q)) := by
    rw [← Real.sqrt_mul (mul_nonneg hp.1 hq.1), ← Real.sqrt_mul (mul_nonneg hp.1 u)]
    congr 1
    ring
  unfold affinity
  linear_combination 4*A^2*ha + 4*B^2*hb + 4*A*B*hx + 4*A*B*hy + 8*A*B*z

theorem centered_bound (A B p q h : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1)
    (hh : 0 ≤ h) (hf : h ≤ affinity p q) :
    |2*(A*p-B*q)-A+B| ≤ radius A B h := by
  have z := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hh hf 2)
    (show 0 ≤ 4*A*B by positivity)
  rw [radius, ← Real.sqrt_sq_eq_abs]
  apply Real.sqrt_le_sqrt
  linarith only [z, binary_identity A B p q hp hq,
    sq_nonneg (A*√(p*(1-p))-B*√(q*(1-q)))]

theorem discrimination (A B p q h : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1)
    (hh : 0 ≤ h) (hf : √(p*q)+√((1-p)*(1-q)) ≥ h) :
    2*(A*p-B*q) ≤ A-B+√((A+B)^2-4*A*B*h^2) := by
  have w := (abs_le.mp (centered_bound A B p q h ha hb hp hq hh hf)).2
  unfold radius at w
  linarith

theorem success (A B p q h : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B)
    (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1)
    (hh : 0 ≤ h) (hf : h ≤ affinity p q) :
    A*p+B*(1-q) ≤ (A+B+radius A B h)/2 := by
  unfold radius
  linarith [discrimination A B p q h ha hb hp hq hh hf]

theorem radius_zero (A B : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B) :
    radius A B 0 = A+B := by
  simp only [radius, zero_pow (by decide : (2:ℕ) ≠ 0), mul_zero, sub_zero,
    Real.sqrt_sq (add_nonneg ha hb)]

theorem radius_one (A B : ℝ) : radius A B 1 = |A-B| := by
  rw [radius, show (A+B)^2-4*A*B*1^2 = (A-B)^2 by ring, Real.sqrt_sq_eq_abs]

theorem radius_sq (A B h : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B) (hh : h ∈ Icc (0:ℝ) 1) :
    (radius A B h)^2 = (A+B)^2-4*A*B*h^2 := by
  apply Real.sq_sqrt
  have z := mul_le_mul_of_nonneg_left (pow_le_pow_left₀ hh.1 hh.2 2)
    (show 0 ≤ 4*A*B by positivity)
  linarith [sq_nonneg (A-B)]

theorem equal_prior (p q d : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1)
    (hd : d ≤ 1/2) (hf : 1-2*d ≤ affinity p q) :
    (p+1-q)/2 ≤ 1/2 + √(d*(1-d)) := by
  have z := success (1/2) (1/2) p q (1-2*d) (by norm_num) (by norm_num) hp hq
      (by linarith) hf
  rw [radius, show (1/2+1/2)^2-4*(1/2)*(1/2)*(1-2*d)^2 = 2^2*(d*(1-d)) by ring,
    Real.sqrt_mul (sq_nonneg _),Real.sqrt_sq (by norm_num : (0:ℝ)≤2)] at z
  linarith

/- Construct an extremal binary channel, including all singular cases.
   This proves sharpness of the scalar problem only. -/
theorem admissible (x : ℝ) (hx : 0 ≤ x*(1-x)) : x ∈ Icc (0:ℝ) 1 := by
  constructor
  · nlinarith [sq_nonneg x]
  · nlinarith [sq_nonneg (1-x)]

theorem interior_channel (A B h r : ℝ) (ha : 0 < A) (hb : 0 < B)
    (hh : h ∈ Icc (0:ℝ) 1) (hr : 0 < r) (eq : r^2 = (A+B)^2-4*A*B*h^2) :
    ∃ p q : ℝ, p ∈ Icc (0:ℝ) 1 ∧ q ∈ Icc (0:ℝ) 1 ∧ affinity p q = h ∧
      A*p+B*(1-q) = (A+B+r)/2 := by
  let p := (r+A+B-2*B*h^2)/(2*r)
  let q := (r-A-B+2*A*h^2)/(2*r)
  have hp : 2*r*p = r+A+B-2*B*h^2 := mul_div_cancel₀ _ (by positivity)
  have hq : 2*r*q = r-A-B+2*A*h^2 := mul_div_cancel₀ _ (by positivity)
  have vp : 4*r^2*(p*(1-p)) = 4*B^2*h^2*(1-h^2) := by
    rw [show 4*r^2*(p*(1-p)) = (2*r*p)*(2*r-2*r*p) by ring, hp]
    linear_combination eq
  have vq : 4*r^2*(q*(1-q)) = 4*A^2*h^2*(1-h^2) := by
    rw [show 4*r^2*(q*(1-q)) = (2*r*q)*(2*r-2*r*q) by ring, hq]
    linear_combination eq
  have w : 0 ≤ 1-h^2 := by linarith [pow_le_pow_left₀ hh.1 hh.2 2]
  have up : 0 ≤ p*(1-p) := by
    apply nonneg_of_mul_nonneg_right _ (show 0 < 4*r^2 by positivity)
    rw [vp]
    positivity
  have uq : 0 ≤ q*(1-q) := by
    apply nonneg_of_mul_nonneg_right _ (show 0 < 4*r^2 by positivity)
    rw [vq]
    positivity
  have same : A*√(p*(1-p)) = B*√(q*(1-q)) := by
    apply (sq_eq_sq₀ (by positivity) (by positivity)).mp
    rw [mul_pow,mul_pow,Real.sq_sqrt up,Real.sq_sqrt uq]
    apply mul_left_cancel₀ (show 4*r^2 ≠ 0 by positivity)
    linear_combination A^2*vp - B^2*vq
  have opt : 2*(A*p-B*q)-A+B = r := by
    apply mul_left_cancel₀ hr.ne'
    linear_combination A*hp - B*hq - eq
  refine ⟨p,q,admissible _ up,admissible _ uq,?_,by linarith only [opt]⟩
  have z := binary_identity A B p q (admissible _ up) (admissible _ uq)
  rw [opt,same,sub_self,eq] at z
  apply (sq_eq_sq₀ (affinity_nonneg _ _) hh.1).mp
  apply mul_left_cancel₀ (show 4*A*B ≠ 0 by positivity)
  linarith only [z]

theorem attainable (A B h : ℝ) (ha : 0 ≤ A) (hb : 0 ≤ B) (hh : h ∈ Icc (0:ℝ) 1) :
    ∃ p q : ℝ, p ∈ Icc (0:ℝ) 1 ∧ q ∈ Icc (0:ℝ) 1 ∧ h ≤ affinity p q ∧
      A*p+B*(1-q) = (A+B+radius A B h)/2 := by
  have eq := radius_sq A B h ha hb hh
  have hr : 0 ≤ radius A B h := Real.sqrt_nonneg _
  have left (e : radius A B h = A-B) :
      ∃ p q : ℝ, p ∈ Icc (0:ℝ) 1 ∧ q ∈ Icc (0:ℝ) 1 ∧ h ≤ affinity p q ∧
        A*p+B*(1-q) = (A+B+radius A B h)/2 :=
    ⟨1,1,by simp,by simp,by simpa [affinity] using hh.2,by linarith⟩
  have right (e : radius A B h = B-A) :
      ∃ p q : ℝ, p ∈ Icc (0:ℝ) 1 ∧ q ∈ Icc (0:ℝ) 1 ∧ h ≤ affinity p q ∧
        A*p+B*(1-q) = (A+B+radius A B h)/2 :=
    ⟨0,0,by simp,by simp,by simpa [affinity] using hh.2,by linarith⟩
  rcases ha.eq_or_lt with e|a
  · apply right
    apply (sq_eq_sq₀ hr (by linarith)).mp
    rw [← e] at eq ⊢
    linarith
  rcases hb.eq_or_lt with e|b
  · apply left
    apply (sq_eq_sq₀ hr (by linarith)).mp
    rw [← e] at eq ⊢
    linarith
  rcases hh.2.eq_or_lt with e|v
  · rcases le_total A B with h₁|h₁
    · exact right (by rw [e,radius_one,abs_of_nonpos (by linarith : A-B ≤ 0)]; ring)
    · exact left (by rw [e,radius_one,abs_of_nonneg (by linarith : 0 ≤ A-B)])
  have r : 0 < radius A B h := by
    have t := pow_lt_pow_left₀ v hh.1 (by decide : (2:ℕ) ≠ 0)
    have z := mul_lt_mul_of_pos_left t (show 0 < 4*A*B by positivity)
    have u : 0 < (radius A B h)^2 := by linarith only [z,eq,sq_nonneg (A-B)]
    exact lt_of_le_of_ne hr (by intro e; rw [← e] at u; norm_num at u)
  obtain ⟨p,q,hp,hq,f,g⟩ := interior_channel A B h _ a b hh r eq
  exact ⟨p,q,hp,hq,f.ge,g⟩

/- Split two unit vectors through the same binary measurement. The
   squared distance of their amplitudes in outcome space can only fall.
   The argument uses the real norm even for complex Hilbert spaces. -/
section Distances
variable {E : Type*} [NormedAddCommGroup E]

theorem component_gap (x y : E) :
    (√(‖x‖^2)-√(‖y‖^2))^2 ≤ ‖x-y‖^2 := by
  rw [Real.sqrt_sq (norm_nonneg _),Real.sqrt_sq (norm_nonneg _)]
  exact sq_le_sq.mpr ((abs_norm_sub_norm_le x y).trans (le_abs_self _))

theorem outcome_affinity (x₀ x₁ y₀ y₁ : E) (d : ℝ)
    (hx : ‖x₀‖^2+‖x₁‖^2=1) (hy : ‖y₀‖^2+‖y₁‖^2=1)
    (h : ‖x₀-y₀‖^2+‖x₁-y₁‖^2 ≤ 4*d) :
    1-2*d ≤ affinity (‖x₀‖^2) (‖y₀‖^2) := by
  have px : ‖x₀‖^2 ∈ Icc (0:ℝ) 1 := ⟨sq_nonneg _, by linarith [sq_nonneg ‖x₁‖]⟩
  have py : ‖y₀‖^2 ∈ Icc (0:ℝ) 1 := ⟨sq_nonneg _, by linarith [sq_nonneg ‖y₁‖]⟩
  have r := complement _ _ px py
  rw [show 1-‖x₀‖^2 = ‖x₁‖^2 by linarith,show 1-‖y₀‖^2 = ‖y₁‖^2 by linarith] at r
  linarith only [r,h,component_gap x₀ y₀,component_gap x₁ y₁]

theorem measured_success (x₀ x₁ y₀ y₁ : E) (A B d : ℝ)
    (ha : 0 ≤ A) (hb : 0 ≤ B) (hd : d ≤ 1/2)
    (hx : ‖x₀‖^2+‖x₁‖^2=1) (hy : ‖y₀‖^2+‖y₁‖^2=1)
    (h : ‖x₀-y₀‖^2+‖x₁-y₁‖^2 ≤ 4*d) :
    A*‖x₀‖^2+B*‖y₁‖^2 ≤ (A+B+radius A B (1-2*d))/2 := by
  have px : ‖x₀‖^2 ∈ Icc (0:ℝ) 1 := ⟨sq_nonneg _, by linarith [sq_nonneg ‖x₁‖]⟩
  have py : ‖y₀‖^2 ∈ Icc (0:ℝ) 1 := ⟨sq_nonneg _, by linarith [sq_nonneg ‖y₁‖]⟩
  rw [show ‖y₁‖^2 = 1-‖y₀‖^2 by linarith]
  exact success _ _ _ _ _ ha hb px py (by linarith) (outcome_affinity _ _ _ _ d hx hy h)
end Distances

#print axioms affinity_nonneg
#print axioms complement
#print axioms affinity_le_one
#print axioms binary_identity
#print axioms centered_bound
#print axioms discrimination
#print axioms success
#print axioms radius_zero
#print axioms radius_one
#print axioms radius_sq
#print axioms equal_prior
#print axioms admissible
#print axioms interior_channel
#print axioms attainable
#print axioms component_gap
#print axioms outcome_affinity
#print axioms measured_success
end
end Memory

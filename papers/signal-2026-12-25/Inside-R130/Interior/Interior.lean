import Mathlib.LinearAlgebra.Lagrange
import Mathlib.LinearAlgebra.Matrix.Determinant.Basic
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Interior
open Finset Polynomial
noncomputable section

def kernel (z h : ℝ) : ℝ := -h / (1 + h*z)
def den (J : Finset ℝ) (h : ℝ) : ℝ := ∏ i ∈ J.erase h, (i-h)
def weight (J : Finset ℝ) (z : ℝ) : ℝ := ∏ i ∈ J, (1+i*z)

theorem folded_response (a h t : ℝ) (ha : a-t ≠ 0) (hh : a+h-t ≠ 0) :
    1/(a+h-t) - 1/(a-t) = (1/(a-t))^2 * kernel (1/(a-t)) h := by
  unfold kernel
  rw [show 1+h*(1/(a-t)) = (a+h-t)/(a-t) by field_simp; ring]
  field_simp [hh, ha]
  ring

theorem kernel_diff (z h i : ℝ) (hh : 0 < 1+h*z) (hi : 0 < 1+i*z) :
    kernel z h - kernel z i = (i-h)/((1+h*z)*(1+i*z)) := by
  unfold kernel
  rw [div_sub_div _ _ hh.ne' hi.ne']
  ring

theorem kernel_injective (J : Finset ℝ) (z : ℝ) (hp : ∀ i ∈ J, 0 < 1+i*z) :
    Set.InjOn (kernel z) J := by
  intro h hh i hi he
  have hz := (kernel_diff z h i (hp h hh) (hp i hi)).symm.trans (sub_eq_zero.mpr he)
  exact (sub_eq_zero.mp ((div_eq_zero_iff.mp hz).resolve_right
    (mul_pos (hp h hh) (hp i hi)).ne')).symm

theorem kernel_product (J : Finset ℝ) (z h : ℝ) (hh : h ∈ J)
    (hp : ∀ i ∈ J, 0 < 1+i*z) {d : ℕ} (hc : J.card = d+2) :
    (∏ i ∈ J.erase h, (kernel z h - kernel z i)) =
      den J h / ((1+h*z)^d * weight J z) := by
  have he : (J.erase h).card = d+1 := by rw [card_erase_of_mem hh, hc]; rfl
  have hw : weight J z = (1+h*z) * ∏ i ∈ J.erase h, (1+i*z) :=
    (mul_prod_erase J (fun i => 1+i*z) hh).symm
  calc
    _ = ∏ i ∈ J.erase h, (i-h) / ((1+h*z)*(1+i*z)) := by
      apply prod_congr rfl
      intro i hi
      exact kernel_diff z h i (hp h hh) (hp i (mem_of_mem_erase hi))
    _ = _ := by
      rw [prod_div_distrib, prod_mul_distrib, prod_const, he, pow_succ, hw, mul_assoc]
      rfl

theorem interpolation_coeff (J : Finset ℝ) (z : ℝ) (hp : ∀ i ∈ J, 0 < 1+i*z)
    {j k : ℕ} (hc : J.card = j+k+2) :
    z^k = ∑ h ∈ J, (kernel z h)^(j+1) * (1+z*kernel z h)^k /
           ∏ i ∈ J.erase h, (kernel z h - kernel z i) := by
  let p : ℝ[X] := 1+C z * X
  have hd : p.natDegree ≤ 1 := (natDegree_add_le _ _).trans
    (max_le (by simp) ((natDegree_C_mul_le _ _).trans (by simp)))
  have hk : (p^k).natDegree ≤ k := by
    rw [natDegree_pow]
    simpa only [mul_one] using Nat.mul_le_mul_left k hd
  have hq : ((X:ℝ[X])^(j+1)*p^k).degree < J.card := by
    apply lt_of_le_of_lt degree_le_natDegree
    norm_cast
    apply lt_of_le_of_lt (natDegree_mul_le)
    rw [natDegree_X_pow, hc]
    omega
  have he := Lagrange.coeff_eq_sum (kernel_injective J z hp) hq
  rw [show J.card - 1 = j+1+k by omega,
      coeff_mul_add_eq_of_natDegree_le (natDegree_X_pow _).le hk, coeff_X_pow_self] at he
  have hpk : (p^k).coeff k = z^k := by
    have he : p.coeff 1 = z := by
      unfold p
      rw [coeff_add, coeff_one, coeff_C_mul]
      simp
    simpa only [mul_one, he] using (coeff_pow_of_natDegree_le (m := k) hd)
  rw [hpk, one_mul] at he
  simpa [p] using he

theorem kernel_moment (J : Finset ℝ) (z : ℝ) (hp : ∀ i ∈ J, 0 < 1+i*z)
    {j k : ℕ} (hc : J.card = j+k+2) :
    (∑ h ∈ J, (-h)^j * kernel z h / den J h) = z^k / weight J z := by
  rw [interpolation_coeff J z hp hc, div_eq_mul_inv (∑ h ∈ J, _), sum_mul]
  apply sum_congr rfl
  intro h hh
  rw [kernel_product J z h hh hp hc]
  have hd : den J h ≠ 0 := prod_ne_zero_iff.mpr
    (fun i hi => sub_ne_zero.mpr (mem_erase.mp hi).1)
  have hw : weight J z ≠ 0 := (prod_pos hp).ne'
  have hn := (hp h hh).ne'
  have he : 1+z*kernel z h = 1/(1+h*z) := by
    unfold kernel
    rw [← mul_div_assoc, add_div' _ _ _ hn]
    ring
  rw [he, pow_add (1+h*z), pow_succ (kernel z h)]
  unfold kernel
  simp only [div_pow, one_pow]
  field_simp [hw, hd, hn]

theorem constant_cancels (J : Finset ℝ) (b : ℝ) {j k : ℕ}
    (hc : J.card = j+k+2) :
    (∑ h ∈ J, (-h)^j * b / den J h) = 0 := by
  have hd : ((X:ℝ[X])^j).degree < J.card := by
    rw [degree_X_pow, hc]
    norm_cast
    omega
  have hinj : Set.InjOn (fun i : ℝ => -i) J := fun _ _ _ _ h => neg_injective h
  have he := Lagrange.coeff_eq_sum hinj hd
  rw [coeff_X_pow, ite_eq_right (by omega)] at he
  have hs : (∑ h ∈ J, (-h)^j / den J h) = 0 := by
    simpa [den, sub_eq_add_neg, add_comm] using he.symm
  rw [← zero_mul b, ← hs, sum_mul]
  exact sum_congr rfl (fun _ _ => by ring)

theorem rank_one_minor (a b c p q x : ℝ) :
    (a+x*p^2)*(c+x*q^2) - (b+x*p*q)^2 =
      a*c-b^2+x*(a*q^2-2*b*p*q+c*p^2) := by ring

theorem one_atom_minor (w z : ℝ) :
    (w*z)*(w*z^3) - (w*z^2)^2 = 0 := by ring

theorem alternating_den (J : Finset ℝ) (h : ℝ) :
    0 < (-1:ℝ)^((J.erase h).filter (· < h)).card * den J h := by
  unfold den
  rw [← prod_filter_mul_prod_filter_not (J.erase h) (· < h), ← mul_assoc,
      ← prod_const, ← prod_mul_distrib]
  apply mul_pos
  · apply prod_pos
    intro i hi
    simpa using sub_pos.mpr (mem_filter.mp hi).2
  · apply prod_pos
    intro i hi
    obtain ⟨hi', hle⟩ := mem_filter.mp hi
    exact sub_pos.mpr (lt_of_le_of_ne (le_of_not_gt hle) (mem_erase.mp hi').1.symm)

-- x = -h and j is the sum of the reversed row and column indices.
theorem even_weight (x l u : ℝ) (j : ℕ) :
    -(l*u)*x^(j+2)+(l+u)*x^(j+1)-x^j =
      -(1-l*x)*(1-u*x)*x^j := by ring

theorem odd_weights (x l u : ℝ) (j : ℕ) :
    x^j-l*x^(j+1) = (1-l*x)*x^j ∧
    u*x^(j+1)-x^j = -(1-u*x)*x^j := by constructor <;> ring

theorem square_test (S : Finset ℕ) (p : ℕ → ℝ) (x : ℝ) :
    (∑ i ∈ S, ∑ j ∈ S, p i*p j*x^(i+j)) = (∑ i ∈ S, p i*x^i)^2 := by
  rw [sq, sum_mul]
  apply sum_congr rfl
  intro i _
  rw [mul_sum]
  apply sum_congr rfl
  intro j _
  rw [pow_add]
  ring

-- Coordinates are signed so the target has positive sign in the first family.
variable {ι : Type} [Fintype ι]

structure Test (ι : Type) where
  slope : ℝ
  weight : ι → ℝ
  cut : ℝ
  slope_nonneg : 0 ≤ slope
  weight_nonneg : ∀ i, 0 ≤ weight i

def value (p : Test ι) (x : ι → ℝ) (t : ℝ) : ℝ :=
  p.slope * t + ∑ i, p.weight i * x i

def passes (A B : Set (Test ι)) (x : ι → ℝ) (t : ℝ) : Prop :=
  (∀ p ∈ A, p.cut ≤ value p x t) ∧ (∀ p ∈ B, value p x t ≤ p.cut)

theorem value_mono (p : Test ι) {x y : ι → ℝ} {s t : ℝ}
    (h : x ≤ y) (hst : s ≤ t) : value p x s ≤ value p y t :=
  add_le_add (mul_le_mul_of_nonneg_left hst p.slope_nonneg)
    (sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (h i) (p.weight_nonneg i))

theorem whole_box {A B : Set (Test ι)} {lo hi : ι → ℝ} {t : ℝ}
    (ord : lo ≤ hi) :
    (∀ x, lo ≤ x → x ≤ hi → passes A B x t) ↔
    passes A B lo t ∧ passes A B hi t := by
  constructor
  · intro h
    exact ⟨h lo le_rfl ord, h hi ord le_rfl⟩
  · intro h x hx hy
    exact ⟨fun p hp => (h.1.1 p hp).trans (value_mono p hx le_rfl),
      fun p hp => (value_mono p hy le_rfl).trans (h.2.2 p hp)⟩

theorem lower_corner {A B : Set (Test ι)} {x hi : ι → ℝ} {s a : ℝ}
    (hx : x ≤ hi) (hs : passes A B x s) (ha : passes A B hi a)
    (hmin : ∀ t, passes A B hi t → a ≤ t) : a ≤ s := by
  rcases le_total a s with h | h
  · exact h
  · exact hmin s ⟨fun p hp => (hs.1 p hp).trans (value_mono p hx le_rfl),
                   fun p hp => (value_mono p le_rfl h).trans (ha.2 p hp)⟩

theorem upper_corner {A B : Set (Test ι)} {x lo : ι → ℝ} {s b : ℝ}
    (hx : lo ≤ x) (hs : passes A B x s) (hb : passes A B lo b)
    (hmax : ∀ t, passes A B lo t → t ≤ b) : s ≤ b := by
  rcases le_total s b with h | h
  · exact h
  · exact hmax s ⟨fun p hp => (hb.1 p hp).trans (value_mono p le_rfl h),
                   fun p hp => (value_mono p hx le_rfl).trans (hs.2 p hp)⟩

theorem value_mix (p : Test ι) (x y : ι → ℝ) (s t r : ℝ) :
    value p (fun i => (1-r)*x i+r*y i) ((1-r)*s+r*t) =
    (1-r)*value p x s + r*value p y t := by
  unfold value
  rw [mul_add (1-r), mul_add r, mul_sum, mul_sum]
  have he : (∑ i, p.weight i * ((1-r)*x i+r*y i)) =
      (∑ i, (1-r)*(p.weight i*x i)) + ∑ i, r*(p.weight i*y i) := by
    rw [← sum_add_distrib]
    exact sum_congr rfl (fun _ _ => by ring)
  rw [he]
  ring

theorem mix_le {a b c d r : ℝ} (h : a ≤ b) (k : c ≤ d)
    (hr : 0 ≤ r) (hr' : r ≤ 1) :
    (1-r)*a+r*c ≤ (1-r)*b+r*d :=
  add_le_add (mul_le_mul_of_nonneg_left h (sub_nonneg.mpr hr'))
             (mul_le_mul_of_nonneg_left k hr)

theorem exact_box_forecast {A B : Set (Test ι)} {lo hi : ι → ℝ} {a b : ℝ}
    (ord : lo ≤ hi) (ha : passes A B hi a) (hb : passes A B lo b)
    (hmin : ∀ t, passes A B hi t → a ≤ t) (hmax : ∀ t, passes A B lo t → t ≤ b)
    (s : ℝ) :
    (∃ x, lo ≤ x ∧ x ≤ hi ∧ passes A B x s) ↔ a ≤ s ∧ s ≤ b := by
  constructor
  · rintro ⟨x, hx, hy, hs⟩
    exact ⟨lower_corner hy hs ha hmin, upper_corner hx hs hb hmax⟩
  rintro ⟨has, hsb⟩
  rcases (has.trans hsb).eq_or_lt with e | h
  · have hs : s = b := by linarith
    exact ⟨lo, le_rfl, ord, hs.symm ▸ hb⟩
  let r := (s-a)/(b-a)
  have hpos := sub_pos.mpr h
  have hr : 0 ≤ r := div_nonneg (sub_nonneg.mpr has) hpos.le
  have hr' : r ≤ 1 := (div_le_one hpos).mpr (by linarith)
  have hs : s = (1-r)*a+r*b := by unfold r; field_simp [hpos.ne']; ring
  rw [hs]
  refine ⟨fun i => (1-r)*hi i+r*lo i, ?_, ?_, ?_, ?_⟩
  · intro i
    change lo i ≤ (1-r)*hi i+r*lo i
    linarith only [mix_le (ord i) (le_refl (lo i)) hr hr']
  · intro i
    change (1-r)*hi i+r*lo i ≤ hi i
    linarith only [mix_le (le_refl (hi i)) (ord i) hr hr']
  · intro p hp
    rw [value_mix]
    linarith only [mix_le (ha.1 p hp) (hb.1 p hp) hr hr']
  · intro p hp
    rw [value_mix]
    linarith only [mix_le (ha.2 p hp) (hb.2 p hp) hr hr']

end

noncomputable section
open Matrix
variable {ι : Type} [DecidableEq ι]

def shift (M : Matrix ι ι ℝ) (u v : ι → ℝ) (x : ℝ) (s : Finset ι) :
    Matrix ι ι ℝ :=
  Matrix.of fun i j => M i j + if i ∈ s then (x * u i) * v j else 0

theorem shift_empty (M : Matrix ι ι ℝ) (u v : ι → ℝ) (x : ℝ) :
    shift M u v x ∅ = M := by
  ext i j
  simp [shift]

theorem shift_insert (M : Matrix ι ι ℝ) (u v : ι → ℝ) (x : ℝ)
    {s : Finset ι} {i : ι} (hi : i ∉ s) :
    shift M u v x (insert i s) =
      (shift M u v x s).updateRow i ((shift M u v x s) i + (x*u i) • v) := by
  ext k j
  by_cases hk : k = i
  · subst k
    simp [shift, updateRow_self, hi]
  · rw [updateRow_ne hk]
    simp [shift, hk]

variable [Fintype ι]

theorem det_fixed_row (M : Matrix ι ι ℝ) (u v : ι → ℝ) (x : ℝ)
    (s : Finset ι) (j : ι) :
    ((shift M u v x s).updateRow j v).det = (M.updateRow j v).det := by
  induction s using Finset.induction_on with
  | empty => rw [shift_empty]
  | @insert i s hi ih =>
    rw [shift_insert M u v x hi]
    by_cases h : i = j
    · subst i
      rw [updateRow_idem, ih]
    · rw [updateRow_comm _ h, ← ih]
      exact (by simpa only [updateRow_ne h, updateRow_self] using
        det_updateRow_add_smul_self ((shift M u v x s).updateRow j v) h (x*u i))

theorem determinant_affine (M : Matrix ι ι ℝ) (u v : ι → ℝ) (x : ℝ)
    (s : Finset ι) :
    (shift M u v x s).det = M.det + x * ∑ i ∈ s, u i * (M.updateRow i v).det := by
  induction s using Finset.induction_on with
  | empty => rw [shift_empty, sum_empty, mul_zero, add_zero]
  | @insert i s hi ih =>
    rw [shift_insert M u v x hi, det_updateRow_add, det_updateRow_smul,
        updateRow_eq_self, ih, det_fixed_row, sum_insert hi]
    ring

end
end Interior

#print axioms Interior.folded_response
#print axioms Interior.kernel_diff
#print axioms Interior.kernel_injective
#print axioms Interior.kernel_product
#print axioms Interior.interpolation_coeff
#print axioms Interior.kernel_moment
#print axioms Interior.constant_cancels
#print axioms Interior.rank_one_minor
#print axioms Interior.one_atom_minor
#print axioms Interior.alternating_den
#print axioms Interior.even_weight
#print axioms Interior.odd_weights
#print axioms Interior.square_test
#print axioms Interior.value_mono
#print axioms Interior.whole_box
#print axioms Interior.lower_corner
#print axioms Interior.upper_corner
#print axioms Interior.value_mix
#print axioms Interior.mix_le
#print axioms Interior.exact_box_forecast
#print axioms Interior.shift_empty
#print axioms Interior.shift_insert
#print axioms Interior.det_fixed_row
#print axioms Interior.determinant_affine

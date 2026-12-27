import Mathlib.Analysis.Complex.Basic
import Mathlib.GroupTheory.OrderOfElement
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.GroupWithZero.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Finset
open scoped ComplexConjugate
namespace Record298
noncomputable section
set_option maxHeartbeats 1200000

variable {ι : Type*} [Fintype ι]

def moments (w : ι → ℝ) (t : ι → ℂ) (k : ℕ) : ℂ :=
  ∑ i, (w i : ℂ) * (t i)^k

theorem mixed (w : ι → ℝ) (t : ι → ℂ) (ht : ∀ i, t i * conj (t i)=1)
    {m : ℕ} (h : ∀ n : ℕ, n ≤ m → moments w t n=0)
    (j k : ℕ) (hj : j≤m) (hk : k≤m) :
    (∑ i, (w i : ℂ) * (t i)^j * (conj (t i))^k)=0 := by
  rcases le_total k j with l | r
  · rw [← h (j-k) (by omega)]
    unfold moments
    apply Finset.sum_congr rfl
    intro i _
    conv_lhs => rw [← Nat.sub_add_cancel l, pow_add]
    rw [mul_assoc,mul_assoc,← mul_pow,ht,one_pow,mul_one]
  · have hc := congrArg (fun z : ℂ => conj z) (h (k-j) (by omega))
    simp only [moments,map_zero,map_sum,map_mul,map_pow,Complex.conj_ofReal] at hc
    rw [← hc]
    apply Finset.sum_congr rfl
    intro i _
    conv_lhs => rw [← Nat.sub_add_cancel r, pow_add]
    rw [mul_assoc,mul_left_comm ((t i)^j),← mul_pow,ht,one_pow,mul_one]


theorem poly_sum (w t : ι → ℂ) (S : Finset ℂ)
    (h : ∀ k : ℕ, k≤S.card → (∑ i, w i * (t i)^k)=0) :
    (∑ i, w i * ∏ a ∈ S, (t i-a))=0 := by
  classical
  induction S using Finset.induction_on generalizing w with
  | empty => simpa using h 0 (by omega)
  | @insert a S ha ih =>
    rw [card_insert_of_notMem ha] at h
    simp only [prod_insert ha,← mul_assoc]
    apply ih
    intro k hk
    have hh := h (k+1) (by omega)
    have hl := h k (by omega)
    calc
      _ = (∑ i, w i * (t i)^(k+1)) - a * (∑ i, w i * (t i)^k) := by
        rw [Finset.mul_sum,← Finset.sum_sub_distrib]
        apply Finset.sum_congr rfl
        intro i _
        rw [pow_succ]
        ring
      _ = _ := by rw [hh,hl]; ring

theorem square_sum (w : ι → ℝ) (t : ι → ℂ) (ht : ∀ i, t i * conj (t i)=1)
    (S : Finset ℂ) (h : ∀ n : ℕ, n ≤ S.card → moments w t n=0) :
    (∑ i, w i * Complex.normSq (∏ a ∈ S,(t i-a)))=0 := by
  classical
  apply Complex.ofReal_injective
  simp only [Complex.ofReal_zero,Complex.ofReal_sum,Complex.ofReal_mul,← Complex.mul_conj]
  have aux (k : ℕ) (hk : k≤S.card) :
      (∑ i, ((w i : ℂ) * conj (t i)^k) * ∏ a ∈ S, (t i-a))=0 := by
    apply poly_sum
    intro j hj
    simpa only [mul_right_comm (↑(w _) : ℂ) (_^j)] using mixed w t ht h j k hj hk
  let T := S.image (conj : ℂ → ℂ)
  have hh : (∑ i, ((w i : ℂ) * ∏ a ∈ S, (t i-a)) *
      ∏ b ∈ T, (conj (t i)-b))=0 := by
    apply poly_sum
    intro k hk
    have hs : T.card ≤ S.card := Finset.card_image_le
    simpa only [mul_right_comm (↑(w _) : ℂ) (_^k)] using aux k (hk.trans hs)
  have hi : Function.Injective (conj : ℂ → ℂ) := by
    intro x y hxy
    simpa using congrArg (conj : ℂ → ℂ) hxy
  simpa only [T,prod_image hi.injOn,map_prod,map_sub,mul_assoc] using hh

theorem force_support (w : ι → ℝ) (t : ι → ℂ) (ht : ∀ i, t i * conj (t i)=1)
    (S : Finset ℂ) (h : ∀ n : ℕ, n ≤ S.card → moments w t n=0)
    (hw : ∀ i, w i < 0 → t i ∈ S) (j : ι) (hj : 0 < w j) : t j ∈ S := by
  classical
  by_contra miss
  have hh := square_sum w t ht S h
  have hpos : ∀ i ∈ (Finset.univ : Finset ι),
      0 ≤ w i * Complex.normSq (∏ a ∈ S,(t i-a)) := by
    intro i _
    by_cases hn : w i < 0
    · rw [Finset.prod_eq_zero (hw i hn) (by simp)]
      simp
    · exact mul_nonneg (not_lt.mp hn) (Complex.normSq_nonneg _)
  have hu := Finset.single_le_sum hpos (Finset.mem_univ j)
  rw [hh] at hu
  apply (mul_pos hj (Complex.normSq_pos.mpr _)).not_ge hu
  rw [Finset.prod_ne_zero_iff]
  intro a ha
  exact sub_ne_zero.mpr (by rintro rfl; contradiction)

theorem extend_moments (w t : ι → ℂ) (S : Finset ℂ)
    (hw : ∀ i, t i ∉ S → w i=0)
    (h : ∀ k : ℕ, k≤S.card → (∑ i, w i * (t i)^k)=0) :
    ∀ k : ℕ, (∑ i, w i * (t i)^k)=0 := by
  classical
  induction S using Finset.induction_on generalizing w with
  | empty => intro k; simp [fun i => hw i (by simp)]
  | @insert a S ha ih =>
    rw [card_insert_of_notMem ha] at h
    let v := fun i => w i * (t i - a)
    have step (k : ℕ) : (∑ i, v i * (t i)^k) =
        (∑ i, w i * (t i)^(k+1)) - a * (∑ i, w i * (t i)^k) := by
      rw [Finset.mul_sum,← Finset.sum_sub_distrib]
      apply Finset.sum_congr rfl
      intro i _
      rw [pow_succ]
      unfold v
      ring
    have hv : ∀ i, t i ∉ S → v i=0 := by
      intro i hi
      by_cases he : t i=a
      · simp [v,he]
      · simp [v,hw i (by simp [he,hi])]
    have hr := ih v hv (fun k hk => by rw [step,h _ (by omega),h _ (by omega)]; ring)
    intro k
    induction k with
    | zero => exact h _ (by omega)
    | succ k hk =>
      have h0 := hr k
      rwa [step,hk,mul_zero,sub_zero] at h0

theorem all_moments (w : ι → ℝ) (t : ι → ℂ) (ht : ∀ i, t i * conj (t i)=1)
    (S : Finset ℂ) (h : ∀ n : ℕ, n ≤ S.card → moments w t n=0)
    (hw : ∀ i, w i < 0 → t i ∈ S) :
    ∀ n : ℕ, moments w t n=0 := by
  apply extend_moments (fun i => (w i : ℂ)) t S _ h
  intro i hi
  have hn : w i = 0 := by
    rcases lt_trichotomy (w i) 0 with hn | he | hp
    · exact (hi (hw i hn)).elim
    · exact he
    · exact (hi (force_support w t ht S h hw i hp)).elim
  simp [hn]

section Period
variable {G : Type*} [Group G] (S : Finset G) (Z : Set G)
    (hz : Z.Nonempty) (hinv : ∀ z ∈ Z, z⁻¹ ∈ Z) (hsub : ∀ z ∈ Z, z ∈ S)
    (hmove : ∀ a ∈ S, ∀ z ∈ Z, a*z ∈ S)

include hz hinv hsub hmove in
theorem closed_in {x : G} (hx : x ∈ Subgroup.closure Z) : x ∈ S := by
  have hi : (1:G) ∈ S := by
    obtain ⟨z,h⟩ := hz
    simpa using hmove z (hsub z h) z⁻¹ (hinv z h)
  have hh : ∀ a ∈ S, a*x ∈ S ∧ a*x⁻¹ ∈ S := by
    induction hx using Subgroup.closure_induction with
    | mem z h => exact fun a ha => ⟨hmove a ha z h,hmove a ha z⁻¹ (hinv z h)⟩
    | one => simp
    | mul x y _ _ ix iy =>
      intro a ha
      constructor
      · rw [← mul_assoc]
        exact (iy _ (ix a ha).1).1
      · rw [mul_inv_rev,← mul_assoc]
        exact (ix _ (iy a ha).2).2
    | inv x _ ix =>
      intro a ha
      rw [inv_inv]
      exact (ix a ha).symm
  simpa using (hh 1 hi).1

include hz hinv hsub hmove in
theorem common_period : ∃ p : ℕ, 0 < p ∧ p ≤ S.card ∧ ∀ z ∈ Z, z^p=1 := by
  let H := Subgroup.closure Z
  let f : H → ↥S := fun x => ⟨x.val,closed_in S Z hz hinv hsub hmove x.property⟩
  have hi : Function.Injective f := by
    intro x y hxy
    exact Subtype.ext (congrArg (fun a : ↥S => a.val) hxy)
  have : Finite H := Finite.of_injective f hi
  refine ⟨Nat.card H,Nat.card_pos,?_,?_⟩
  · have hh := Nat.card_le_card_of_injective f hi
    simpa [Nat.card_eq_fintype_card (α:=↥S)] using hh
  · intro z hh
    let a : H := ⟨z,Subgroup.subset_closure hh⟩
    have hp : a ^ Nat.card H = 1 := pow_card_eq_one'
    exact congrArg (fun x : H => (x : G)) hp
end Period

theorem circle_coords {z : ℂ} (h : z * conj z = 1) :
    z.re^2 + z.im^2 = 1 := by
  have hh := congrArg Complex.re h
  simp only [Complex.mul_re,Complex.conj_re,Complex.conj_im,Complex.one_re] at hh
  linarith

theorem rightmost {z : ℂ} (h : z * conj z = 1) (hz : 1 ≤ z.re) : z=1 := by
  have hh := circle_coords h
  have hr : z.re=1 := by nlinarith [sq_nonneg z.im]
  apply Complex.ext
  · exact hr
  · rw [Complex.one_im]
    rw [hr] at hh
    nlinarith

theorem square_step {z : ℂ} (h : z * conj z = 1) (hb : -(1:ℝ)/2 < z.re)
    (hs : z.re ≤ (z^2).re) : 1 ≤ z.re := by
  rw [sq, Complex.mul_re] at hs
  have hh := circle_coords h
  by_contra! hn
  nlinarith [mul_pos (sub_pos.mpr hn) (sub_pos.mpr hb)]

theorem narrow_cycle (S : Finset ℂ) (hb : ∀ t ∈ S, -(1:ℝ)/2 < t.re)
    {z : ℂ} (hz : z * conj z = 1) (h0 : z ∈ S)
    (hm : ∀ a ∈ S, a*z ∈ S) : z=1 := by
  classical
  let T := S.filter (fun t => ∃ n : ℕ, t=z^(n+1))
  have h1 : z ∈ T := Finset.mem_filter.mpr ⟨h0,0,by simp⟩
  obtain ⟨t,ht,hmin⟩ := Finset.exists_min_image T Complex.re ⟨z,h1⟩
  obtain ⟨hs,n,hn⟩ := Finset.mem_filter.mp ht
  have hpow (k : ℕ) : z^(k+1) ∈ S := by
    induction k with
    | zero => simpa using h0
    | succ k ih => rw [pow_succ]; exact hm _ ih
  have htt : t*t ∈ T := by
    rw [hn,← pow_add]
    exact Finset.mem_filter.mpr ⟨hpow (n+1+n),n+1+n,rfl⟩
  have hu : t * conj t = 1 := by
    rw [hn,map_pow,← mul_pow,hz,one_pow]
  have he := square_step hu (hb t hs) (by rw [sq]; exact hmin _ htt)
  exact rightmost hz (he.trans (hmin z h1))

theorem direct_phase (w : ι → ℝ) (t : ι → ℂ)
    (ht : ∀ i, t i * conj (t i)=1) (S : Finset ℂ)
    (h : ∀ n : ℕ, n ≤ S.card → moments w t n=0)
    (hw : ∀ i, w i < 0 → t i ∈ S)
    (hb : ∀ u ∈ S, -(1:ℝ)/2 < u.re)
    (j : ι) (hj : 0 < w j)
    (shift : ∀ a ∈ S, ∃ i, 0<w i ∧ t i = a*t j) : t j=1 := by
  apply narrow_cycle S hb (ht j) (force_support w t ht S h hw j hj)
  intro a ha
  obtain ⟨i,hp,he⟩ := shift a ha
  rw [← he]
  exact force_support w t ht S h hw i hp

theorem cleared {q r x y z : ℝ} (hx : 0<1+q*x) (hy : 0<1+r*y)
    (hz : 0<1+q*r*z) :
    (1-z)/(1+q*r*z) = (1-x)/(1+q*x)*((1-y)/(1+r*y)) ↔
    (1+q)*x+(1+r)*y =
    (1-q*r)*x*y+(1+q*r)*z+q*(1-r)*x*z+r*(1-q)*y*z+2*q*r*x*y*z := by
  rw [div_mul_div_comm,div_eq_div_iff hz.ne' (mul_pos hx hy).ne']
  constructor <;> intro hh <;> linarith

theorem three_lengths (p h : ι → ℝ) (hp : ∀ i, 0 ≤ p i) (b : ℝ) :
    0 ≤ (∑ i, p i * (h i-1)^2) -
      2*b*((∑ i, p i*h i)-(∑ i, p i)) + b^2*(∑ i, p i) := by
  have hl : 0 ≤ ∑ i, p i * (h i-1-b)^2 :=
    Finset.sum_nonneg (fun i _ => mul_nonneg (hp i) (sq_nonneg _))
  rw [← Finset.sum_sub_distrib,Finset.mul_sum,Finset.mul_sum,
    ← Finset.sum_sub_distrib,← Finset.sum_add_distrib]
  apply le_trans hl
  apply le_of_eq
  apply Finset.sum_congr rfl
  intro i _
  ring

theorem robust_margin {p q r x y z e b : ℝ} (hb : 0≤b)
    (h : 0 ≤ r-2*b*(q-p)+b^2*p)
    (l : p ≤ x+e) (m : y-e ≤ q) (n : r ≤ z+e) :
    2*b*(y-x)-b^2*x-z ≤ (1+4*b+b^2)*e := by
  have hl := mul_le_mul_of_nonneg_left l (sq_nonneg b)
  have hm := mul_le_mul_of_nonneg_left (sub_le_sub m l) hb
  linarith

theorem numerical_floor (p h : ι → ℝ) (hp : ∀ i, 0≤p i) (e : ℝ)
    (l : (∑ i, p i) ≤ 81/1042+e)
    (m : 729/3538-e ≤ (∑ i, p i*h i))
    (n : (∑ i, p i*(h i-1)^2) ≤ 81/22882+e) :
    32589503321/1000000000000 < e := by
  have ha := robust_margin (b:=572261/1000000) (by norm_num)
    (three_lengths p h hp _) l m n
  linarith

end

#print axioms mixed
#print axioms poly_sum
#print axioms square_sum
#print axioms force_support
#print axioms extend_moments
#print axioms all_moments
#print axioms closed_in
#print axioms common_period
#print axioms circle_coords
#print axioms rightmost
#print axioms square_step
#print axioms narrow_cycle
#print axioms direct_phase
#print axioms cleared
#print axioms three_lengths
#print axioms robust_margin
#print axioms numerical_floor
end Record298

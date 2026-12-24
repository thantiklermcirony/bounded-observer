import Mathlib.Analysis.SpecialFunctions.Log.Base
import Mathlib.Algebra.BigOperators.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/- A bounded cost table on orthogonal labels gives a necessary error.
   On the upper side we work with scalar spectral weights and finite
   averages only. Matrix reduction is outside these implications. -/
namespace Cap
open Real Finset
variable {ι : Type*}

theorem threshold (B : ℝ) (hb : 0 ≤ B) :
    0 < (2:ℝ)^(-B) ∧ (2:ℝ)^(-B) ≤ 1 ∧ logb 2 ((2:ℝ)^(-B)) = -B := by
  exact ⟨rpow_pos_of_pos (by norm_num) _,
    rpow_le_one_of_one_le_of_nonpos (by norm_num) (neg_nonpos.mpr hb),
    logb_rpow (by norm_num) (by norm_num)⟩

theorem logloss_bounds (q B : ℝ) (hb : 0 ≤ B)
    (lo : (2:ℝ)^(-B) ≤ q) (hi : q ≤ 1) :
    0 ≤ -logb 2 q ∧ -logb 2 q ≤ B := by
  obtain ⟨ht,_,he⟩ := threshold B hb
  have a := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) ht lo
  have b := logb_le_logb_of_le (by norm_num : (1:ℝ)<2) (ht.trans_le lo) hi
  rw [logb_one] at b
  constructor <;> linarith

theorem single_label [DecidableEq ι] (s : Finset ι) (a : ι)
    (ha : a ∈ s) (x y : ℝ) :
    (∑ i ∈ s, if i=a then x else y) = x+((s.card:ℝ)-1)*y := by
  calc
    _ = ∑ i ∈ s, (y + if i=a then x-y else 0) := by
      apply Finset.sum_congr rfl
      intro i _
      split <;> ring
    _ = _ := by
      rw [Finset.sum_add_distrib, Finset.sum_const, nsmul_eq_mul]
      simp only [Finset.sum_ite_eq', ite_eq_left ha]
      ring

theorem normalizer (s : Finset ι) (a : ι) (ha : a ∈ s) (t : ℝ) (ht : 0<t) :
    0 < 1 + ((s.card:ℝ)-1)*t := by
  have n : 1 ≤ s.card := Finset.card_pos.mpr ⟨a,ha⟩
  have h : 1 ≤ (s.card:ℝ) := by exact_mod_cast n
  nlinarith

theorem gibbs_mass [DecidableEq ι] (s : Finset ι) (a : ι)
    (ha : a ∈ s) (t Z : ℝ) (ht : 0<t)
    (hz : Z=1+((s.card:ℝ)-1)*t) :
    (∑ i ∈ s, if i=a then 1/Z else t/Z) = 1 := by
  have z : 0 < Z := hz.symm ▸ normalizer s a ha t ht
  rw [single_label s a ha]
  field_simp
  linarith

theorem gibbs_entropy [DecidableEq ι] (s : Finset ι) (a : ι)
    (ha : a ∈ s) (t Z B : ℝ) (ht : 0<t) (hl : logb 2 t = -B)
    (hz : Z=1+((s.card:ℝ)-1)*t) :
    (∑ i ∈ s, (if i=a then 1/Z else t/Z) *
      (-logb 2 (if i=a then 1/Z else t/Z))) =
    logb 2 Z+B*((s.card:ℝ)-1)*t/Z := by
  have z : 0 < Z := hz.symm ▸ normalizer s a ha t ht
  have w := gibbs_mass s a ha t Z ht hz
  rw [single_label s a ha] at w
  calc
    _ = ∑ i ∈ s, if i=a then 1/Z * logb 2 Z else t/Z * (B+logb 2 Z) := by
      apply Finset.sum_congr rfl
      intro i _
      split
      · rw [logb_div one_ne_zero z.ne',logb_one]
        ring
      · rw [logb_div ht.ne' z.ne',hl]
        ring
    _ = _ := by
      rw [single_label s a ha]
      calc
        _ = (1/Z+((s.card:ℝ)-1)*(t/Z))*logb 2 Z+B*((s.card:ℝ)-1)*t/Z := by ring
        _ = _ := by rw [w,one_mul]

theorem guess_one [DecidableEq ι] (s : Finset ι) (a : ι)
    (ha : a ∈ s) (t Z B : ℝ) (ht : 0<t) (hz : 0<Z)
    (c : ι → ℝ) (h0 : c a=0) (cap : ∀ i ∈ s, c i ≤ B) :
    (∑ i ∈ s, (if i=a then 1/Z else t/Z)*c i) ≤ B*((s.card:ℝ)-1)*t/Z := by
  calc
    _ ≤ ∑ i ∈ s, if i=a then (0:ℝ) else (t/Z)*B := by
      apply Finset.sum_le_sum
      intro i hi
      split
      · subst i
        rw [h0,mul_zero]
      · exact mul_le_mul_of_nonneg_left (cap i hi) (by positivity)
    _ = _ := by rw [single_label s a ha]; ring

theorem necessary_error [DecidableEq ι] (s : Finset ι) (a : ι)
    (ha : a ∈ s) (t Z B V : ℝ) (hb : 0 ≤ B)
    (ht : t=(2:ℝ)^(-B)) (hz : Z=1+((s.card:ℝ)-1)*t)
    (c : ι → ℝ) (h0 : c a=0) (cap : ∀ i ∈ s, c i ≤ B)
    (hv : V ≤ ∑ i ∈ s, (if i=a then 1/Z else t/Z)*c i) :
    logb 2 Z ≤ (∑ i ∈ s, (if i=a then 1/Z else t/Z) *
      (-logb 2 (if i=a then 1/Z else t/Z))) - V := by
  subst t
  obtain ⟨p,_,h⟩ := threshold B hb
  have z : 0<Z := hz.symm ▸ normalizer s a ha _ p
  rw [gibbs_entropy s a ha _ _ B p h hz]
  linarith [guess_one s a ha _ Z B p z c h0 cap]

theorem clip_one (p t : ℝ) (hp : 0 ≤ p) (h : p ≤ 1) (ht : 0<t) (u : t ≤ 1) :
    max p t ≤ p*(1-t)+t := by
  apply max_le <;> nlinarith

theorem clip_sum (s : Finset ι) (p : ι → ℝ) (t : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (h : ∑ i ∈ s, p i=1)
    (ht : 0<t) (u : t ≤ 1) :
    (∑ i ∈ s, max (p i) t) ≤ 1+((s.card:ℝ)-1)*t := by
  calc
    _ ≤ ∑ i ∈ s, (p i*(1-t)+t) := by
      apply Finset.sum_le_sum
      intro i hi
      exact clip_one _ _ (hp i hi) ((Finset.single_le_sum hp hi).trans_eq h) ht u
    _ = _ := by
      rw [Finset.sum_add_distrib, ← Finset.sum_mul, h, Finset.sum_const,nsmul_eq_mul]
      ring

theorem clip_score (s : Finset ι) (p : ι → ℝ) (t : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) :
    (∑ i ∈ s, p i * (-logb 2 (max (p i) t))) ≤ ∑ i ∈ s, p i * (-logb 2 (p i)) := by
  apply Finset.sum_le_sum
  intro i hi
  rcases (hp i hi).eq_or_lt with h|h
  · rw [← h,zero_mul,zero_mul]
  · exact mul_le_mul_of_nonneg_left (neg_le_neg
      (logb_le_logb_of_le (by norm_num) h (le_max_left _ _))) h.le

theorem jensen_error (s : Finset ι) (w f g : ι → ℝ)
    (u v δ : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∑ i ∈ s, w i=1)
    (hx : 0 ≤ u-v ∧ u-v ≤ δ) (hd : ∀ i ∈ s, 0 ≤ f i-g i ∧ f i-g i ≤ δ) :
    |(u-∑ i ∈ s, w i*f i) - (v-∑ i ∈ s, w i*g i)| ≤ δ := by
  have lo : 0 ≤ ∑ i ∈ s, w i*(f i-g i) :=
    Finset.sum_nonneg (fun i hi => mul_nonneg (hw i hi) (hd i hi).1)
  have hi : (∑ i ∈ s, w i*(f i-g i)) ≤ ∑ i ∈ s, w i*δ :=
    Finset.sum_le_sum (fun i hj => mul_le_mul_of_nonneg_left (hd i hj).2 (hw i hj))
  rw [← Finset.sum_mul,hm,one_mul] at hi
  simp_rw [mul_sub, Finset.sum_sub_distrib] at lo hi
  apply abs_le.mpr
  constructor <;> linarith [hx.1,hx.2]

/- Auxiliary scalar information inequality, including p=0.
   The test q need only satisfy sum q ≤ Z. -/
theorem log_tangent (p q Z : ℝ) (hp : 0 ≤ p) (hq : 0<q) (hz : 0<Z) :
    p*(-logb 2 p) - p*(-logb 2 q) - p*logb 2 Z ≤ (q/Z-p)/log 2 := by
  have l : 0 < log 2 := log_pos (by norm_num)
  rcases hp.eq_or_lt with h|h
  · subst p
    simp only [zero_mul,sub_zero]
    positivity
  · have y := log_le_sub_one_of_pos (show 0 < q/Z/p by positivity)
    rw [log_div (by positivity : q/Z≠0) h.ne',log_div hq.ne' hz.ne'] at y
    have x := mul_le_mul_of_nonneg_left y h.le
    rw [mul_sub p (q/Z/p),mul_one,mul_div_cancel₀ _ h.ne'] at x
    field_simp at x
    unfold logb
    field_simp
    linarith

theorem spectral_floor (s : Finset ι) (p q : ι → ℝ) (Z : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hm : ∑ i ∈ s, p i=1)
    (hq : ∀ i ∈ s, 0<q i) (hz : 0<Z) (hs : ∑ i ∈ s, q i ≤ Z) :
    (∑ i ∈ s, p i*(-logb 2 (p i))) - logb 2 Z ≤
      ∑ i ∈ s, p i*(-logb 2 (q i)) := by
  have le := Finset.sum_le_sum
    (fun i hi => log_tangent (p i) (q i) Z (hp i hi) (hq i hi) hz)
  rw [Finset.sum_sub_distrib,Finset.sum_sub_distrib,← Finset.sum_mul,
    ← Finset.sum_div,Finset.sum_sub_distrib,← Finset.sum_div,hm,one_mul] at le
  have hi : ((∑ i ∈ s, q i)/Z-1)/log 2 ≤ 0 :=
    div_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr ((div_le_one hz).mpr hs))
      (log_pos (by norm_num : (1:ℝ)<2)).le
  linarith

theorem spectral_defect (s : Finset ι) (p : ι → ℝ) (t Z : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hm : ∑ i ∈ s, p i=1)
    (ht : 0<t) (hz : Z=1+((s.card:ℝ)-1)*t)
    (S : Set ℝ)
    (hmin : ∀ x ∈ S, ∃ q : ι → ℝ, (∀ i ∈ s, 0 < q i) ∧
       (∑ i ∈ s, q i) ≤ Z ∧ x = ∑ i ∈ s, p i*(-logb 2 (q i)))
    (hclip : (∑ i ∈ s, p i*(-logb 2 (max (p i) t))) ∈ S) :
    0 ≤ (∑ i ∈ s, p i*(-logb 2 (p i))) - sInf S ∧
      (∑ i ∈ s, p i*(-logb 2 (p i))) - sInf S ≤ logb 2 Z := by
  have hs : s.Nonempty := by
    by_contra h
    rw [Finset.not_nonempty_iff_eq_empty.mp h,Finset.sum_empty] at hm
    exact zero_ne_one hm
  obtain ⟨a,ha⟩ := hs
  have z : 0<Z := hz.symm ▸ normalizer s a ha _ ht
  have low : (∑ i ∈ s, p i*(-logb 2 (p i))) - logb 2 Z ∈ lowerBounds S := by
    intro x hx
    obtain ⟨q,hq,hz',rfl⟩ := hmin x hx
    exact spectral_floor s p q Z hp hm hq z hz'
  have lo := le_csInf (show S.Nonempty from ⟨_,hclip⟩) low
  have hi := (csInf_le (show BddBelow S from ⟨_,low⟩) hclip).trans (clip_score s p t hp)
  constructor <;> linarith

theorem bounded_cost_floor [DecidableEq ι] {A : Type*} (s : Finset ι) (a : ι)
    (ha : a ∈ s) (t Z B : ℝ) (hb : 0 ≤ B)
    (ht : t=(2:ℝ)^(-B)) (hz : Z=1+((s.card:ℝ)-1)*t)
    (c : ι → A → ℝ) (guess : A) (h0 : c a guess=0)
    (bounds : ∀ i ∈ s, ∀ y, 0 ≤ c i y ∧ c i y ≤ B) :
    logb 2 Z ≤ (∑ i ∈ s, (if i=a then 1/Z else t/Z) *
      (-logb 2 (if i=a then 1/Z else t/Z))) -
      sInf (Set.range (fun y => ∑ i ∈ s, (if i=a then 1/Z else t/Z)*c i y)) := by
  have p : 0<t := ht.symm ▸ (threshold B hb).1
  have z : 0<Z := hz.symm ▸ normalizer s a ha _ p
  apply necessary_error s a ha t Z B _ hb ht hz (fun i => c i guess) h0
    (fun i hi => (bounds i hi guess).2)
  apply csInf_le _ (Set.mem_range_self guess)
  refine ⟨0,?_⟩
  rintro _ ⟨y,rfl⟩
  apply Finset.sum_nonneg
  intro i hi
  exact mul_nonneg (by split <;> positivity) (bounds i hi y).1

/- An explicit scalar score family. The labels outside s are irrelevant. -/
theorem test_envelope (s : Finset ι) (p : ι → ℝ) (B t Z V : ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (hm : ∑ i ∈ s, p i=1)
    (hb : 0 ≤ B) (ht : t=(2:ℝ)^(-B)) (hz : Z=1+((s.card:ℝ)-1)*t)
    (hv : V=sInf {x | ∃ q : ι → ℝ, (∀ i ∈ s, t ≤ q i ∧ q i ≤ 1) ∧
       (∑ i ∈ s, q i) ≤ Z ∧ x = ∑ i ∈ s, p i*(-logb 2 (q i))}) :
    (0 ≤ V ∧ V ≤ B) ∧ (0 ≤ (∑ i ∈ s, p i*(-logb 2 (p i))) - V ∧
      (∑ i ∈ s, p i*(-logb 2 (p i))) - V ≤ logb 2 Z) := by
  subst t
  let b := (2:ℝ)^(-B)
  let S : Set ℝ := {x | ∃ q : ι → ℝ, (∀ i ∈ s, b ≤ q i ∧ q i ≤ 1) ∧
       (∑ i ∈ s, q i) ≤ Z ∧ x = ∑ i ∈ s, p i*(-logb 2 (q i))}
  change V=sInf S at hv
  obtain ⟨pos,up,_⟩ := threshold B hb
  have hclip : (∑ i ∈ s, p i*(-logb 2 (max (p i) b))) ∈ S := by
    refine ⟨fun i => max (p i) b, ?_, ?_, rfl⟩
    · intro i hi
      exact ⟨le_max_right _ _,max_le ((Finset.single_le_sum hp hi).trans_eq hm) up⟩
    · rw [hz]
      exact clip_sum s p b hp hm pos up
  have rangeB : ∀ x ∈ S, 0 ≤ x ∧ x ≤ B := by
    rintro x ⟨q,hq,_,rfl⟩
    have l := fun i hi => logloss_bounds (q i) B hb (hq i hi).1 (hq i hi).2
    constructor
    · exact Finset.sum_nonneg (fun i hi => mul_nonneg (hp i hi) (l i hi).1)
    · calc
        _ ≤ ∑ i ∈ s, p i*B := Finset.sum_le_sum
          (fun i hi => mul_le_mul_of_nonneg_left (l i hi).2 (hp i hi))
        _ = B := by rw [← Finset.sum_mul,hm,one_mul]
  rw [hv]
  have lo : 0 ∈ lowerBounds S := fun x hx => (rangeB x hx).1
  refine ⟨⟨le_csInf ⟨_,hclip⟩ lo,(csInf_le ⟨_,lo⟩ hclip).trans (rangeB _ hclip).2⟩,?_⟩
  apply spectral_defect s p b Z hp hm pos hz S _ hclip
  rintro x ⟨q,hq,hz',rfl⟩
  exact ⟨q,fun i hi => pos.trans_le (hq i hi).1,hz',rfl⟩

theorem gibbs_tight [DecidableEq ι] (s : Finset ι) (a : ι) (ha : a ∈ s)
    (B t Z V : ℝ) (hb : 0 ≤ B) (ht : t=(2:ℝ)^(-B))
    (hz : Z=1+((s.card:ℝ)-1)*t) (p : ι → ℝ)
    (hp : ∀ i, p i=if i=a then 1/Z else t/Z)
    (hv : V=sInf {x | ∃ q : ι → ℝ, (∀ i ∈ s, t ≤ q i ∧ q i ≤ 1) ∧
       (∑ i ∈ s, q i) ≤ Z ∧ x = ∑ i ∈ s, p i*(-logb 2 (q i))}) :
    (∑ i ∈ s, p i*(-logb 2 (p i))) - V = logb 2 Z := by
  have pos : 0<t := ht.symm ▸ (threshold B hb).1
  have z : 0<Z := hz.symm ▸ normalizer s a ha _ pos
  have up : t≤1 := ht.symm ▸ (threshold B hb).2.1
  have np : ∀ i ∈ s, 0 ≤ p i := by
    intro i _
    rw [hp]
    split <;> positivity
  have mass : ∑ i ∈ s, p i=1 := by
    simp_rw [hp]
    exact gibbs_mass s a ha t Z pos hz
  refine le_antisymm (test_envelope s p B t Z V np mass hb ht hz hv).2.2 ?_
  let q : ι → ℝ := fun i => if i=a then 1 else t
  have lim : ∀ i ∈ s, t ≤ q i ∧ q i ≤ 1 := by
    intro i _
    unfold q
    split <;> exact ⟨by linarith, by linarith⟩
  have fit : (∑ i ∈ s, q i) ≤ Z := by
    unfold q
    rw [single_label s a ha,hz]
  have bound : V ≤ ∑ i ∈ s, p i*(-logb 2 (q i)) := by
    rw [hv]
    refine csInf_le ?_ ⟨q,lim,fit,rfl⟩
    refine ⟨0,?_⟩
    rintro x ⟨r,hr,_,rfl⟩
    apply Finset.sum_nonneg
    intro i hi
    have l := hr i hi
    rw [ht] at l
    exact mul_nonneg (np i hi) (logloss_bounds (r i) B hb l.1 l.2).1
  simp_rw [hp] at bound ⊢
  apply necessary_error s a ha t Z B V hb ht hz (fun i => -logb 2 (q i)) _ _ bound
  · simp [q]
  · intro i hi
    have l := lim i hi
    rw [ht] at l
    exact (logloss_bounds (q i) B hb l.1 l.2).2

/- The common-action step uses only affinity of the physical score
   on the ensemble and bounds on all scores, not attainment. -/
theorem mean_regret {A : Type*} [Nonempty A] (s : Finset ι)
    (w h : ι → ℝ) (g : A → ℝ) (cost : ι → A → ℝ)
    (hg : ∀ a, 0 ≤ g a) (aff : ∀ a, g a=∑ i ∈ s, w i*cost i a) :
    sInf (Set.range (fun a => ∑ i ∈ s, w i*(cost i a - h i))) =
      sInf (Set.range g) - ∑ i ∈ s, w i*h i := by
  let R : A → ℝ := fun a => ∑ i ∈ s, w i*(cost i a - h i)
  let C := ∑ i ∈ s, w i*h i
  have he (a : A) : R a=g a-C := by
    unfold R C
    rw [aff]
    simp_rw [mul_sub,Finset.sum_sub_distrib]
  have bg : BddBelow (Set.range g) := by
    refine ⟨0,?_⟩
    rintro _ ⟨a,rfl⟩
    exact hg a
  have br : BddBelow (Set.range R) := by
    refine ⟨-C,?_⟩
    rintro _ ⟨a,rfl⟩
    rw [he]
    linarith [hg a]
  change sInf (Set.range R)=sInf (Set.range g)-C
  apply le_antisymm
  · apply (le_sub_iff_add_le).mpr
    apply le_csInf (Set.range_nonempty g)
    rintro _ ⟨a,rfl⟩
    have le := csInf_le br (Set.mem_range_self a)
    rw [he] at le
    exact (le_sub_iff_add_le).mp le
  · apply le_csInf (Set.range_nonempty R)
    rintro _ ⟨a,rfl⟩
    rw [he]
    linarith [csInf_le bg (Set.mem_range_self a)]

theorem uniform_error {A : Type*} [Nonempty A] (s : Finset ι)
    (w h f : ι → ℝ) (g : A → ℝ) (cost : ι → A → ℝ)
    (hg : ∀ a, 0 ≤ g a) (aff : ∀ a, g a=∑ i ∈ s, w i*cost i a)
    (u δ : ℝ) (hw : ∀ i ∈ s, 0 ≤ w i) (hm : ∑ i ∈ s, w i=1)
    (hx : 0 ≤ u-sInf (Set.range g) ∧ u-sInf (Set.range g) ≤ δ)
    (hd : ∀ i ∈ s, 0 ≤ f i-h i ∧ f i-h i ≤ δ) :
    |(u - ∑ i ∈ s, w i*f i) -
      sInf (Set.range (fun a => ∑ i ∈ s, w i*(cost i a - h i)))| ≤ δ := by
  rw [mean_regret s w h g cost hg aff]
  exact jensen_error s w f h u (sInf (Set.range g)) δ hw hm hx hd

#print axioms threshold
#print axioms logloss_bounds
#print axioms single_label
#print axioms normalizer
#print axioms gibbs_mass
#print axioms gibbs_entropy
#print axioms guess_one
#print axioms necessary_error
#print axioms clip_one
#print axioms clip_sum
#print axioms clip_score
#print axioms jensen_error
#print axioms log_tangent
#print axioms spectral_floor
#print axioms spectral_defect
#print axioms bounded_cost_floor
#print axioms test_envelope
#print axioms gibbs_tight
#print axioms mean_regret
#print axioms uniform_error
end Cap

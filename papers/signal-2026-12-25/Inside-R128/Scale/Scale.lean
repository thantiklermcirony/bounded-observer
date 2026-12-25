import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Prod
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Scale
open Real Finset
noncomputable section

/- A bounded set of readings at distinct settings. Each pair gives a
   lower bound on slope. The largest such bound constructs the line. -/
def triples (S : Finset ℝ) (lo hi : ℝ → ℝ) : Prop :=
  ∀ i ∈ S, ∀ j ∈ S, ∀ k ∈ S, i < j → j < k →
    (k - i) * lo j ≤ (k - j) * hi i + (j - i) * hi k ∧
    (k - j) * lo i + (j - i) * lo k ≤ (k - i) * hi j

theorem necessary (S : Finset ℝ) (lo hi : ℝ → ℝ) (a b : ℝ)
    (good : ∀ i ∈ S, lo i ≤ a + b*i ∧ a + b*i ≤ hi i) :
    triples S lo hi := by
  intro i si j sj k sk ij jk
  have ik := ij.trans jk
  constructor
  · linear_combination (k-i)*(good j sj).1 + (k-j)*(good i si).2 + (j-i)*(good k sk).2
  · linear_combination (k-i)*(good j sj).2 + (k-j)*(good i si).1 + (j-i)*(good k sk).1

theorem attain (S : Finset ℝ) (lo hi : ℝ → ℝ) (more : ∃ i ∈ S, ∃ j ∈ S, i < j) :
    ∃ i ∈ S, ∃ j ∈ S, i < j ∧ ∃ b : ℝ,
      lo j = hi i + b*(j-i) ∧
      ∀ u ∈ S, ∀ v ∈ S, u < v → lo v ≤ hi u + b*(v-u) := by
  classical
  let P := (S ×ˢ S).filter (fun p => p.1 < p.2)
  let f (p : ℝ × ℝ) := (lo p.2 - hi p.1)/(p.2-p.1)
  have ne : P.Nonempty := by
    obtain ⟨i,si,j,sj,ij⟩ := more
    exact ⟨(i,j),mem_filter.mpr ⟨mem_product.mpr ⟨si,sj⟩,ij⟩⟩
  obtain ⟨⟨i,j⟩,sij,hmax⟩ := exists_max_image P f ne
  obtain ⟨mem,ij⟩ := mem_filter.mp sij
  obtain ⟨si,sj⟩ := mem_product.mp mem
  change i < j at ij
  refine ⟨i,si,j,sj,ij,f (i,j),?_,?_⟩
  · dsimp [f]
    rw [div_mul_cancel₀ _ (sub_ne_zero.mpr ij.ne')]
    ring
  · intro u su v sv uv
    have h : (lo v - hi u)/(v-u) ≤ f (i,j) :=
      hmax (u,v) (mem_filter.mpr ⟨mem_product.mpr ⟨su,sv⟩,uv⟩)
    linarith [(div_le_iff₀ (sub_pos.mpr uv)).mp h]

theorem sufficient (S : Finset ℝ) (lo hi : ℝ → ℝ) (more : ∃ i ∈ S, ∃ j ∈ S, i < j)
    (boxes : ∀ i ∈ S, lo i ≤ hi i) (valid : triples S lo hi) :
    ∃ a b : ℝ, ∀ k ∈ S, lo k ≤ a + b*k ∧ a + b*k ≤ hi k := by
  obtain ⟨i,si,j,sj,ij,b,contact,bounds⟩ := attain S lo hi more
  refine ⟨hi i - b*i,b,?_⟩
  intro k sk
  constructor
  · rcases lt_trichotomy i k with ik|e|ki
    · linarith [bounds i si k sk ik]
    · subst k
      linarith [boxes i si]
    · have h := (valid k sk i si j sj ki ij).2
      apply le_of_mul_le_mul_left _ (sub_pos.mpr ij)
      linear_combination h - (i-k)*contact
  · rcases lt_trichotomy k j with kj|e|jk
    · linarith [bounds k sk j sj kj]
    · subst k
      linarith [boxes j sj]
    · have h := (valid i si j sj k sk ij jk).1
      apply le_of_mul_le_mul_left _ (sub_pos.mpr ij)
      linear_combination h - (k-i)*contact

theorem line_iff (S : Finset ℝ) (lo hi : ℝ → ℝ) (more : ∃ i ∈ S, ∃ j ∈ S, i < j)
    (boxes : ∀ i ∈ S, lo i ≤ hi i) :
    (∃ a b : ℝ, ∀ k ∈ S, lo k ≤ a + b*k ∧ a + b*k ≤ hi k) ↔ triples S lo hi := by
  constructor
  · rintro ⟨a,b,ok⟩
    exact necessary S lo hi a b ok
  · exact sufficient S lo hi more boxes

/- A three-setting equation for the inverse exponent, with x = 0
   interpreted by the limiting exponential law. -/
def arc (a x : ℝ) := if x = 0 then a else (exp (a*x) - 1)/x

theorem arc_eq (a x : ℝ) (hx : x ≠ 0) :
    arc a x = a * ((exp (a*x) - exp 0)/(a*x - 0)) := by
  unfold arc
  rw [ite_eq_right hx, exp_zero, sub_zero]
  by_cases ha : a = 0
  · simp [ha]
  field_simp

theorem arc_inc (a : ℝ) (ha : a ≠ 0) : StrictMono (arc a) := by
  intro x y xy
  by_cases hx : x = 0
  · subst x
    rw [arc, ite_eq_left rfl, arc, ite_eq_right xy.ne']
    apply (lt_div_iff₀ xy).mpr
    linarith [Real.add_one_lt_exp (mul_ne_zero ha xy.ne')]
  by_cases hy : y = 0
  · subst y
    rw [arc, ite_eq_right hx, arc, ite_eq_left rfl]
    apply (div_lt_iff_of_neg xy).mpr
    linarith [Real.add_one_lt_exp (mul_ne_zero ha hx)]
  rw [arc_eq a x hx, arc_eq a y hy]
  rcases lt_or_gt_of_ne ha with h|h
  · apply mul_lt_mul_of_neg_left _ h
    exact strictConvexOn_exp.secant_strict_mono (Set.mem_univ _) (Set.mem_univ _)
      (Set.mem_univ _) (mul_ne_zero ha hy) (mul_ne_zero ha hx)
      (mul_lt_mul_of_neg_left xy h)
  · apply mul_lt_mul_of_pos_left _ h
    exact strictConvexOn_exp.secant_strict_mono (Set.mem_univ _) (Set.mem_univ _)
      (Set.mem_univ _) (mul_ne_zero ha hx) (mul_ne_zero ha hy)
      (mul_lt_mul_of_pos_left xy h)

/- A = log(middle / left), B = log(middle / right).
   w is the interpolation weight on the left. -/
def residual (w A B x : ℝ) := w * arc A x + (1-w) * arc B x

theorem residual_inc (w A B : ℝ) (hw : 0 < w) (hw' : w < 1)
    (hA : A ≠ 0) (hB : B ≠ 0) : StrictMono (residual w A B) := by
  intro x y xy
  exact add_lt_add (mul_lt_mul_of_pos_left (arc_inc A hA xy) hw)
    (mul_lt_mul_of_pos_left (arc_inc B hB xy) (sub_pos.mpr hw'))

theorem identifiable (w A B x y : ℝ) (hw : 0 < w) (hw' : w < 1)
    (hA : A ≠ 0) (hB : B ≠ 0)
    (hx : residual w A B x = 0) (hy : residual w A B y = 0) : x = y :=
  (residual_inc w A B hw hw' hA hB).injective (hx.trans hy.symm)

theorem arc_parameter (x : ℝ) : StrictMono (fun a => arc a x) := by
  intro a b ab
  by_cases hx : x = 0
  · simpa [arc,hx] using ab
  simp only [arc,ite_eq_right hx]
  rcases lt_or_gt_of_ne hx with neg|pos
  · rw [div_eq_mul_inv, div_eq_mul_inv]
    exact mul_lt_mul_of_neg_right
      (sub_lt_sub_right (exp_lt_exp.mpr (mul_lt_mul_of_neg_right ab neg)) 1) (inv_lt_zero.mpr neg)
  · exact div_lt_div_of_pos_right
      (sub_lt_sub_right (exp_lt_exp.mpr (mul_lt_mul_of_pos_right ab pos)) 1) pos

theorem residual_boxes (w A B a b x : ℝ) (hw : 0 ≤ w) (hw' : w ≤ 1)
    (ha : a ≤ A) (hb : b ≤ B) : residual w a b x ≤ residual w A B x :=
  add_le_add (mul_le_mul_of_nonneg_left ((arc_parameter x).monotone ha) hw)
    (mul_le_mul_of_nonneg_left ((arc_parameter x).monotone hb) (sub_nonneg.mpr hw'))

theorem transformed_eq (w A B x : ℝ) (hx : x ≠ 0) :
    residual w A B x = 0 ↔ w * exp (A*x) + (1-w) * exp (B*x) = 1 := by
  simp only [residual, arc, ite_eq_right hx]
  field_simp
  constructor <;> intro h <;> linarith

/- Use v = -log(m), so transformed intervals are increasing in v. -/
theorem shifted (w u v z x : ℝ) :
    w * arc u x + (1-w) * arc z x - arc v x =
    exp (v*x) * residual w (u-v) (z-v) x := by
  by_cases hx : x = 0
  · simp [hx, arc, residual]
    ring
  simp only [residual,arc,ite_eq_right hx,sub_mul,exp_sub]
  field_simp
  ring

theorem sign_transfer (i j k u v z x : ℝ) (ik : i < k) :
    (k-j) * arc u x + (j-i) * arc z x - (k-i) * arc v x =
    ((k-i) * exp (v*x)) * residual ((k-j)/(k-i)) (u-v) (z-v) x := by
  rw [mul_assoc, ← shifted]
  have h : k-i ≠ 0 := sub_ne_zero.mpr ik.ne'
  field_simp
  ring

theorem fit_iff (S : Finset ℝ) (l h : ℝ → ℝ) (x : ℝ)
    (more : ∃ i ∈ S, ∃ j ∈ S, i < j) (boxes : ∀ i ∈ S, l i ≤ h i) :
    (∃ a b : ℝ, ∀ k ∈ S, arc (l k) x ≤ a + b*k ∧ a + b*k ≤ arc (h k) x) ↔
    (∀ i ∈ S, ∀ j ∈ S, ∀ k ∈ S, i < j → j < k →
      0 ≤ residual ((k-j)/(k-i)) (h i-l j) (h k-l j) x ∧
      residual ((k-j)/(k-i)) (l i-h j) (l k-h j) x ≤ 0) := by
  rw [line_iff S (fun i => arc (l i) x) (fun i => arc (h i) x) more
    (fun i si => (arc_parameter x).monotone (boxes i si))]
  unfold triples
  refine forall_congr' fun i => forall_congr' fun _ =>
    forall_congr' fun j => forall_congr' fun _ =>
    forall_congr' fun k => forall_congr' fun _ =>
    forall_congr' fun ij => forall_congr' fun jk => ?_
  have ik := ij.trans jk
  have hp := mul_pos (sub_pos.mpr ik) (exp_pos (l j*x))
  have hq := mul_pos (sub_pos.mpr ik) (exp_pos (h j*x))
  constructor
  · rintro ⟨first,second⟩
    constructor
    · apply nonneg_of_mul_nonneg_right _ hp
      rw [← sign_transfer i j k _ _ _ x ik]
      exact sub_nonneg.mpr first
    · apply nonpos_of_mul_nonpos_right _ hq
      rw [← sign_transfer i j k _ _ _ x ik]
      exact sub_nonpos.mpr second
  · rintro ⟨first,second⟩
    constructor
    · apply sub_nonneg.mp
      rw [sign_transfer i j k _ _ _ x ik]
      exact mul_nonneg hp.le first
    · apply sub_nonpos.mp
      rw [sign_transfer i j k _ _ _ x ik]
      exact mul_nonpos_of_nonneg_of_nonpos hq.le second

end
end Scale

#print axioms Scale.necessary
#print axioms Scale.attain
#print axioms Scale.sufficient
#print axioms Scale.line_iff
#print axioms Scale.arc_eq
#print axioms Scale.arc_inc
#print axioms Scale.residual_inc
#print axioms Scale.identifiable
#print axioms Scale.arc_parameter
#print axioms Scale.residual_boxes
#print axioms Scale.transformed_eq
#print axioms Scale.shifted
#print axioms Scale.sign_transfer
#print axioms Scale.fit_iff

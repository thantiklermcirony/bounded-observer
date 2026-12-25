import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Intent
noncomputable section

-- Cue S,F masses t,f. Quiet S,F masses q,g. Total mass n.
def valid (n t f q g : ℝ) : Prop :=
  0 ≤ t ∧ 0 ≤ f ∧ 0 ≤ q ∧ 0 ≤ g ∧ t+f ≤ n ∧ q+g ≤ n

-- The common retained mass w. Inside it x,y are cue and quiet successes.
def feasible (n t f q g w x y : ℝ) : Prop :=
  0 ≤ w ∧ t+f+q+g-n ≤ w ∧ w ≤ t+f ∧ w ≤ q+g ∧
  0 ≤ x ∧ x ≤ t ∧ x ≤ w ∧ w-x ≤ f ∧ 0 ≤ y ∧ y ≤ q ∧ y ≤ w ∧ w-y ≤ g

-- Every admissible hidden 3-by-3 table satisfies these inequalities.
theorem projection (a b c d e h i j k : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b)
    (hc : 0 ≤ c) (hd : 0 ≤ d) (he : 0 ≤ e) (hh : 0 ≤ h)
    (hi : 0 ≤ i) (hj : 0 ≤ j) (hk : 0 ≤ k) :
    feasible (a+b+c+d+e+h+i+j+k) (a+b+c) (d+e+h) (a+d+i) (b+e+j)
      (a+b+d+e) (a+b) (a+d) := by
  unfold feasible
  repeat' apply And.intro
  all_goals linarith

-- Conversely the S,F block can always be filled. The other five
-- entries are the residual row / column counts and the changed pair.
theorem fill (n t f q g w x y : ℝ) (ok : feasible n t f q g w x y) :
    ∃ a b c d e h i j k : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧ 0 ≤ e ∧
      0 ≤ h ∧ 0 ≤ i ∧ 0 ≤ j ∧ 0 ≤ k ∧ a+b+c = t ∧ d+e+h = f ∧
      a+d+i = q ∧ b+e+j = g ∧ a+b+d+e = w ∧ a+b = x ∧ a+d = y ∧
      a+b+c+d+e+h+i+j+k = n := by
  obtain ⟨_,h₁,_,_,h₂,h₃,h₄,h₅,h₆,h₇,h₈,h₉⟩ := ok
  let z := min x y
  have hzx : z ≤ x := min_le_left _ _
  have hzy : z ≤ y := min_le_right _ _
  have hzp : 0 ≤ z := le_min h₂ h₆
  have hw : x+y-w ≤ z := le_min (by linarith) (by linarith)
  refine ⟨z,x-z,t-x,y-z,w-x-y+z,f-w+x,q-y,g-w+y,n-t-f-q-g+w,?_⟩
  repeat' apply And.intro
  all_goals linarith

def score (n t f q g r : ℝ) :=
  max (t+g-n-r*(t+f+q+g-n))
    (max (-f-r*q) (max (-q-r*f) (max (-f-r*(t+f)) (-q-r*(q+g)))))

theorem lower (n t f q g w x y r : ℝ) (ok : feasible n t f q g w x y)
    (h₀ : 0 ≤ r) (h₁ : r ≤ 1) : score n t f q g r ≤ x-y-r*w := by
  obtain ⟨_,hl,ht,hq,hx,_,_,hf,_,hy,hyw,_⟩ := ok
  unfold score
  refine max_le ?_ (max_le ?_ (max_le ?_ (max_le ?_ ?_)))
  · linarith [mul_le_mul_of_nonneg_left hl (sub_nonneg.mpr h₁)]
  · linarith [mul_le_mul_of_nonneg_left hy h₀,
      mul_le_mul_of_nonneg_left hyw (sub_nonneg.mpr h₁)]
  · linarith [mul_le_mul_of_nonneg_left hf h₀,
      mul_nonneg (sub_nonneg.mpr h₁) hx]
  · linarith [mul_le_mul_of_nonneg_left ht h₀]
  · linarith [mul_le_mul_of_nonneg_left hq h₀]

theorem attainable (n t f q g r : ℝ) (v : valid n t f q g) (h₀ : 0 ≤ r) (h₁ : r ≤ 1) :
    ∃ w x y : ℝ, feasible n t f q g w x y ∧ x-y-r*w = score n t f q g r := by
  have finish (w x y : ℝ) (h : feasible n t f q g w x y)
      (a : x-y-r*w ≤ score n t f q g r) :
      ∃ w x y : ℝ, feasible n t f q g w x y ∧ x-y-r*w = score n t f q g r :=
    ⟨w,x,y,h,le_antisymm a (lower n t f q g w x y r h h₀ h₁)⟩
  obtain ⟨ht,hf,hq,hg,h₃,h₄⟩ := v
  let L := t+f+q+g-n
  have first (h : f ≤ L) (k : q ≤ L) :
      ∃ w x y : ℝ, feasible n t f q g w x y ∧ x-y-r*w = score n t f q g r := by
    have ll : L = t+f+q+g-n := rfl
    apply finish L (L-f) q
    · unfold feasible
      repeat' apply And.intro
      all_goals linarith
    · unfold score L
      apply le_max_of_le_left
      linarith
  have ll : L = t+f+q+g-n := rfl
  rcases le_total f q with a|a
  · rcases le_total q L with b|b
    · exact first (a.trans b) b
    rcases le_total q (t+f) with c|c
    · apply finish q (q-f) q
      · unfold feasible
        repeat' apply And.intro
        all_goals linarith
      · unfold score
        apply le_max_of_le_right
        apply le_max_of_le_left
        linarith
    · apply finish (t+f) t (t+f)
      · unfold feasible
        repeat' apply And.intro
        all_goals linarith
      · unfold score
        apply le_max_of_le_right
        apply le_max_of_le_right
        apply le_max_of_le_right
        apply le_max_of_le_left
        linarith
  · rcases le_total f L with b|b
    · exact first b (a.trans b)
    rcases le_total f (q+g) with c|c
    · apply finish f 0 q
      · unfold feasible
        repeat' apply And.intro
        all_goals linarith
      · unfold score
        apply le_max_of_le_right
        apply le_max_of_le_right
        apply le_max_of_le_left
        linarith
    · apply finish (q+g) 0 q
      · unfold feasible
        repeat' apply And.intro
        all_goals linarith
      · unfold score
        apply le_max_of_le_right
        apply le_max_of_le_right
        apply le_max_of_le_right
        apply le_max_of_le_right
        linarith

theorem criterion (n t f q g r : ℝ) (v : valid n t f q g) (h₀ : 0 ≤ r) (h₁ : r ≤ 1) :
    0 < score n t f q g r ↔
      ∀ w x y : ℝ, feasible n t f q g w x y → 0 < w ∧ r < (x-y)/w := by
  constructor
  · intro hp w x y ok
    have a := hp.trans_le (lower n t f q g w x y r ok h₀ h₁)
    have hw : 0 < w := by
      obtain ⟨hw,_,_,_,_,_,hx,_,hy,_,_,_⟩ := ok
      rcases hw.eq_or_lt with h|h
      · rw [← h] at a
        linarith
      · exact h
    exact ⟨hw,(lt_div_iff₀ hw).mpr (by linarith)⟩
  · intro all
    obtain ⟨w,x,y,h,k⟩ := attainable n t f q g r v h₀ h₁
    obtain ⟨hw,ha⟩ := all w x y h
    linarith [(lt_div_iff₀ hw).mp ha]

theorem positive (n t f q g r : ℝ) (v : valid n t f q g) (hr : 0 ≤ r) :
    0 < score n t f q g r ↔ r*(t+f+q+g-n) < t+g-n := by
  obtain ⟨ht,hf,hq,hg,_,_⟩ := v
  unfold score
  have a : max (-f-r*q) (max (-q-r*f) (max (-f-r*(t+f)) (-q-r*(q+g)))) ≤ 0 := by
    refine max_le ?_ (max_le ?_ (max_le ?_ ?_))
    · linarith [mul_nonneg hr hq]
    · linarith [mul_nonneg hr hf]
    · linarith [mul_nonneg hr (add_nonneg ht hf)]
    · linarith [mul_nonneg hr (add_nonneg hq hg)]
  rw [lt_max_iff,or_iff_left (not_lt_of_ge a),sub_pos]

-- Refining the baseline into two groups can only improve the sharp bound.
theorem refinement (n t f q g N T F Q G r : ℝ) :
    score (n+N) (t+T) (f+F) (q+Q) (g+G) r ≤
       score n t f q g r + score N T F Q G r := by
  have components (a b c d e : ℝ) :
      a ≤ max a (max b (max c (max d e))) ∧ b ≤ max a (max b (max c (max d e))) ∧
      c ≤ max a (max b (max c (max d e))) ∧ d ≤ max a (max b (max c (max d e))) ∧
      e ≤ max a (max b (max c (max d e))) := by
    simp only [le_max_iff,le_refl,true_or,or_true,and_self]
  have h (n t f q g : ℝ) :
      t+g-n-r*(t+f+q+g-n) ≤ score n t f q g r ∧ -f-r*q ≤ score n t f q g r ∧
      -q-r*f ≤ score n t f q g r ∧ -f-r*(t+f) ≤ score n t f q g r ∧
      -q-r*(q+g) ≤ score n t f q g r := components _ _ _ _ _
  obtain ⟨a,b,c,d,e⟩ := h n t f q g
  obtain ⟨A,B,C,D,E⟩ := h N T F Q G
  unfold score at *
  refine max_le ?_ (max_le ?_ (max_le ?_ (max_le ?_ ?_)))
  · linarith only [a,A]
  · linarith only [b,B]
  · linarith only [c,C]
  · linarith only [d,D]
  · linarith only [e,E]

theorem random_mean (c a b m n : ℝ) :
    ((c+m+n+2*(a-m))+(c+m+n+2*(b-n)))/2 = c+a+b := by ring

theorem random_error (c a b m n A B : ℝ)
    (ha : |a-m| ≤ A) (hb : |b-n| ≤ B) (h : A+B ≤ 1) :
    |(c+m+n+2*(a-m))-(c+a+b)| ≤ 1 ∧ |(c+m+n+2*(b-n))-(c+a+b)| ≤ 1 := by
  rw [abs_le] at ha hb
  constructor <;> rw [abs_le] <;> constructor <;> linarith

end
end Intent

#print axioms Intent.projection
#print axioms Intent.fill
#print axioms Intent.lower
#print axioms Intent.attainable
#print axioms Intent.criterion
#print axioms Intent.positive
#print axioms Intent.refinement
#print axioms Intent.random_mean
#print axioms Intent.random_error

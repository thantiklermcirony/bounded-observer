import Bridge
import Mirror
import Null

namespace Synthesis
noncomputable section

def score (x y z h k l : ℝ) :=
  (l*z-h*x-k*y)^2 + x^2*(1-h^2) + y^2*(1-k^2) + z^2*(1-l^2)
    + 2*z^2*x*y*(1-h*k)

theorem equal_spacings (x z h l : ℝ) :
    score x x z h h l = Null.witness x z h l := by
  unfold score Null.witness
  ring

theorem lock {x y z h k l : ℝ} (hx : 0 < x) (hy : 0 < y) (hz : 0 < z)
    (hh : h^2 ≤ 1) (hk : k^2 ≤ 1) (hl : l^2 ≤ 1) :
    score x y z h k l = 0 ↔ z = x+y ∧ h^2 = 1 ∧ k = h ∧ l = h := by
  have m : 0 ≤ 1-h*k := by nlinarith [sq_nonneg (h-k)]
  have a := sub_nonneg.mpr hh
  have b := sub_nonneg.mpr hk
  have c := sub_nonneg.mpr hl
  have a1 : 0 ≤ x^2*(1-h^2) := by positivity
  have b1 : 0 ≤ y^2*(1-k^2) := by positivity
  have c1 : 0 ≤ z^2*(1-l^2) := by positivity
  have d1 : 0 ≤ 2*z^2*x*y*(1-h*k) := by positivity
  have e1 := sq_nonneg (l*z-h*x-k*y)
  unfold score
  constructor
  · intro e
    have ha : h^2 = 1 := by
      have w : x^2*(1-h^2) = 0 := by linarith
      linarith [(mul_eq_zero.mp w).resolve_left (by positivity)]
    have hc : l^2 = 1 := by
      have w : z^2*(1-l^2) = 0 := by linarith
      linarith [(mul_eq_zero.mp w).resolve_left (by positivity)]
    have hd : h*k = 1 := by
      have w : 2*z^2*x*y*(1-h*k) = 0 := by linarith
      linarith [(mul_eq_zero.mp w).resolve_left (by positivity)]
    have hb : k = h := by nlinarith [sq_nonneg (h-k)]
    have hlz : l*z-h*x-k*y=0 := sq_eq_zero_iff.mp (by linarith)
    rw [hb] at hlz
    have he : l = h := by
      have choices : (l-h)*(l+h) = 0 := by nlinarith
      rcases mul_eq_zero.mp choices with he|he
      · exact sub_eq_zero.mp he
      · rw [show l = -h by linarith] at hlz
        have hn : h ≠ 0 := by intro hn; rw [hn] at ha; norm_num at ha
        have en : h*(z+x+y) ≠ 0 := mul_ne_zero hn (by positivity)
        exact (en (by linarith)).elim
    rw [he] at hlz
    have hn : h ≠ 0 := by intro hn; rw [hn] at ha; norm_num at ha
    exact ⟨mul_left_cancel₀ hn (by linarith),ha,hb,he⟩
  · rintro ⟨ez,eh,ek,el⟩
    rw [ez,el,ek,eh,← sq h,eh]
    ring

def excess (f h : ℝ → ℝ) (G : ℝ → ℝ → ℝ) (a b : ℝ) :=
  G a b * (3*score (f a) (f b) (f (a+b)) (h a) (h b) (h (a+b))) /
    (8*Mirror.d (f a) (f b) (f (a+b)))

theorem detection_iff (f h : ℝ → ℝ) (G : ℝ → ℝ → ℝ)
    (hc : Continuous f) (ho : ∀ u, f (-u) = -f u)
    (hf : ∀ u, 0 < u → 0 < f u) (hh : ∀ u, 0 < u → (h u)^2 ≤ 1)
    (hg : ∀ a b, 0 < a → 0 < b → 0 < G a b) :
    (∀ a b, 0 < a → 0 < b → excess f h G a b = 0) ↔
      (∀ t, f t = t*f 1) ∧ (h 1)^2 = 1 ∧ (∀ t, 0 < t → h t = h 1) := by
  have point (a b : ℝ) (ha : 0 < a) (hb : 0 < b) :
      excess f h G a b = 0 ↔
        f (a+b) = f a + f b ∧ (h a)^2 = 1 ∧ h b = h a ∧ h (a+b) = h a := by
    have hd : 0 < Mirror.d (f a) (f b) (f (a+b)) := by unfold Mirror.d; positivity
    rw [← lock (hf a ha) (hf b hb) (hf _ (add_pos ha hb))
      (hh a ha) (hh b hb) (hh _ (add_pos ha hb))]
    unfold excess
    simp [div_eq_zero_iff, (hg a b ha hb).ne',hd.ne']
  constructor
  · intro e
    have h1 := fun t ht => (point 1 t one_pos ht).mp (e 1 t one_pos ht)
    refine ⟨(Bridge.classification hc ho).mp ?_, (h1 1 one_pos).2.1, fun t ht => (h1 t ht).2.2.1⟩
    have e0 : f 0 = 0 := by
      have h0 := ho 0
      rw [neg_zero] at h0
      linarith
    intro a b ha hb
    have add : f (a+b) = f a + f b := by
      rcases ha.eq_or_lt with h0|h0
      · simp [← h0,e0]
      rcases hb.eq_or_lt with h2|h2
      · simp [← h2,e0]
      exact ((point a b h0 h2).mp (e a b h0 h2)).1
    apply sub_eq_zero.mp
    rw [Bridge.contrast,add]
    ring
  · rintro ⟨ef,eh,ec⟩ a b ha hb
    apply (point a b ha hb).mpr
    rw [ec a ha,ec b hb,ec _ (add_pos ha hb),eh,ef (a+b),ef a,ef b,add_mul]
    simp

end
end Synthesis

#print axioms Synthesis.equal_spacings
#print axioms Synthesis.lock
#print axioms Synthesis.detection_iff

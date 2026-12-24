import Synthesis

namespace Calibration
noncomputable section

def left (a g : ℝ) := 1/8 + a/4 + g/8
def right (f g : ℝ) := 1/8 + f/4 + g/8
def cross (f k a w : ℝ) := (f+a+(2/3)*(1-k)+(2/9)*w)/4
def loss (l r b : ℝ) := 1 + 6*b - 10*(r-l)

theorem contrast (f a g : ℝ) :
    right f g - left a g = (f-a)/4 := by
  unfold right left
  ring

theorem certificate (f k a w g : ℝ) :
    loss (left a g) (right f g) (cross f k a w) =
        (1-f)+(1-k)+4*a+w/3 := by
  unfold loss left right cross
  ring

theorem locks (f k a w g : ℝ) (hf : f ≤ 1) (hk : k ≤ 1)
    (ha : 0 ≤ a) (hw : 0 ≤ w) :
    loss (left a g) (right f g) (cross f k a w) = 0 ↔
      f = 1 ∧ k = 1 ∧ a = 0 ∧ w = 0 := by
  rw [certificate]
  constructor
  · intro eq
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · rintro ⟨rfl,rfl,rfl,rfl⟩
    norm_num

theorem robust (f k a w g l r b e : ℝ) (ha : 0 ≤ a) (hw : 0 ≤ w)
    (hl : left a g ≤ l+e) (hr : r ≤ right f g + e)
    (hb : cross f k a w ≤ b+e) :
    (1-f)+(1-k) ≤ loss l r b + 26*e := by
  have h := certificate f k a w g
  unfold loss at *
  linarith

theorem permutation_floor (b : ℝ) (hb : 0 ≤ b) :
    1 ≤ loss (1/4) (1/4) b := by
  unfold loss
  linarith

def poly (v : ℝ) :=
  (9*v^6-51*v^5+46*v^4+86*v^3-23*v^2-3*v)/256

theorem deficit (v : ℝ) :
    1/4-poly v = (1-v)*(64+67*v+48*v^2+4*v^3+42*v^2*(1-v^2)+9*v^5)/256 := by
  unfold poly
  ring

theorem coherence (h : ℝ) (hh : h^2 ≤ 1) :
    1-h^2 ≤ 4*(1/4-poly (h^2)) := by
  rw [deficit]
  have h0 := sq_nonneg h
  have h1 := sub_nonneg.mpr hh
  have h2 : 0 ≤ 1-(h^2)^2 := by nlinarith
  have m : 0 ≤ (1-h^2)*(67*h^2+48*(h^2)^2+4*(h^2)^3+
      42*(h^2)^2*(1-(h^2)^2)+9*(h^2)^5) := by positivity
  linarith

theorem saturation (h : ℝ) (hh : h^2 ≤ 1) :
    poly (h^2) = 1/4 ↔ h^2 = 1 := by
  constructor
  · intro e
    linarith [coherence h hh]
  · intro e
    rw [e]
    norm_num [poly]

def readout (u v t : ℝ) := u + 2*(v-u)*t
def reconstruct (u v z : ℝ) := (z-u)/(2*(v-u))

theorem product_recovery (u v s t : ℝ) (hne : v ≠ u) :
    reconstruct u v (2*readout u v ((s+t)/2)-readout u v s) = t := by
  have h := sub_ne_zero.mpr hne
  unfold reconstruct readout
  field_simp
  ring

theorem blind (u s t : ℝ) : readout u u s = readout u u t := by
  simp [readout]

def residual (u v s base err : ℝ) :=
  2*readout u v ((s+(base+err))/2) - readout u v s - readout u v base

theorem isolate (u v s base err : ℝ) :
    residual u v s base err = 2*(v-u)*err := by
  unfold residual readout
  ring

theorem inside (f h : ℝ → ℝ) (u v s base : ℝ → ℝ → ℝ)
    (hc : Continuous f) (ho : ∀ t, f (-t) = -f t)
    (hf : ∀ t, 0 < t → 0 < f t) (hh : ∀ t, 0 < t → (h t)^2 ≤ 1)
    (hne : ∀ a b, 0 < a → 0 < b → v a b ≠ u a b) :
    (∀ a b, 0 < a → 0 < b →
      residual (u a b) (v a b) (s a b) (base a b)
        (Synthesis.excess f h (fun _ _ => 1) a b) = 0) ↔
    (∀ t, f t = t*f 1) ∧ (h 1)^2 = 1 ∧ (∀ t, 0 < t → h t = h 1) := by
  rw [← Synthesis.detection_iff f h (fun _ _ => 1) hc ho hf hh
        (fun _ _ _ _ => one_pos)]
  constructor
  · intro he a b ha hb
    have e := he a b ha hb
    rw [isolate] at e
    exact (mul_eq_zero.mp e).resolve_left
      (mul_ne_zero (by norm_num) (sub_ne_zero.mpr (hne a b ha hb)))
  · intro he a b ha hb
    rw [isolate, he a b ha hb, mul_zero]

end
end Calibration

#print axioms Calibration.contrast
#print axioms Calibration.certificate
#print axioms Calibration.locks
#print axioms Calibration.robust
#print axioms Calibration.permutation_floor
#print axioms Calibration.deficit
#print axioms Calibration.coherence
#print axioms Calibration.saturation
#print axioms Calibration.product_recovery
#print axioms Calibration.blind
#print axioms Calibration.isolate
#print axioms Calibration.inside

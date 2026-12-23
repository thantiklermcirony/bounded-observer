import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NoncommRing

namespace Selection
open Complex

noncomputable def coeff (k a b : ℂ) : ℂ := (a+b)/2 - I*k*(a-b)/2

theorem repeatedEntry (k a b : ℂ) (ha : a^2=1) (hb : b^2=1) :
    coeff k a b ^ 2 = (1-k^2)/2 + (1+k^2)/2*(a*b) := by
  unfold coeff
  calc
    _ = (1+I^2*k^2)*(a^2+b^2)/4 + (1-I^2*k^2)*(a*b)/2
      - I*k*(a^2-b^2)/2 := by ring
    _ = _ := by rw [Complex.I_sq,ha,hb]; ring

theorem twoGains (k l a : ℂ) (ha : a^2=1) :
    coeff k a (-a) * coeff l a (-a) = -(k*l) := by
  unfold coeff
  calc
    _ = I^2*a^2*(k*l) := by ring
    _ = _ := by rw [Complex.I_sq,ha]; ring

theorem compatibleEntry (k a b c d : ℂ) (ha : a^2=1) (hb : b^2=1)
    (stable : a*c=b*d) :
    coeff k a b * coeff k c d = ((1-k^2)/2)*(a*c) + ((1+k^2)/2)*(a*d) := by
  have hd : d=a*b*c := by
    calc
      _ = b*(b*d) := by linear_combination -d*hb
      _ = _ := by rw [← stable]; ring
  have he : coeff k c d = a*c*coeff k a b := by
    rw [hd]; unfold coeff
    linear_combination -c*(1-I*k)*ha/2
  rw [he]
  calc
    _ = a*c * coeff k a b ^ 2 := by ring
    _ = _ := by
      rw [repeatedEntry k a b ha hb,hd]
      ring

theorem orderObstruction (k : ℝ) : -(k^2) ≠ 1 := by
  intro h
  linarith [sq_nonneg k]

-- x is the real coherence of an equal-population two-state effect,
-- normalized so the eigenvalues are (1 + x)/2 and (1 - x)/2.
def allowed (x : ℝ) := -1 ≤ x ∧ x ≤ 1
noncomputable def twice (k x : ℝ) : ℝ := -(k^2)*x
def preserves (k : ℝ) := ∀ x, allowed x → allowed (twice k x)
def covers (k : ℝ) := ∀ y, allowed y → ∃ x, allowed x ∧ twice k x=y

theorem mapsInterval (k : ℝ) : preserves k ↔ k^2 ≤ 1 := by
  constructor
  · intro h
    have h1 := (h 1 (by unfold allowed; constructor <;> linarith)).1
    unfold twice at h1
    linarith
  · intro h x hx
    unfold allowed twice
    constructor
    · nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr hx.2)]
    · nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr hx.1)]

theorem sharpPreimage (k x : ℝ) (hx : allowed x) (hy : twice k x=1) :
    1 ≤ k^2 := by
  unfold twice at hy
  nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr hx.1)]

theorem lossless (k : ℝ) : (preserves k ∧ covers k) ↔ (k=1 ∨ k= -1) := by
  constructor
  · rintro ⟨h,r⟩
    obtain ⟨x,hx,hy⟩ := r 1 (by unfold allowed; constructor <;> linarith)
    have hh := le_antisymm ((mapsInterval k).mp h) (sharpPreimage k x hx hy)
    have hz : (k-1)*(k+1)=0 := by nlinarith
    exact (mul_eq_zero.mp hz).imp (by intro q; linarith) (by intro q; linarith)
  · intro h
    have unit : k^2=1 := by rcases h with h|h <;> rw [h] <;> norm_num
    refine ⟨(mapsInterval k).mpr (le_of_eq unit), ?_⟩
    intro y hy
    refine ⟨-y, ⟨by linarith [hy.2],by linarith [hy.1]⟩, ?_⟩
    unfold twice
    rw [unit]
    ring

theorem approximate (k x e : ℝ) (hx : allowed x)
    (bound : -1-e ≤ twice k 1) (reach : 1-e ≤ twice k x) :
    1-e ≤ k^2 ∧ k^2 ≤ 1+e := by
  unfold twice at bound reach
  constructor
  · nlinarith [mul_nonneg (sq_nonneg k) (sub_nonneg.mpr hx.1)]
  · linarith

theorem reciprocal (g h : ℝ) (identity : g*h=1)
    (hg : preserves g) (hh : preserves h) : g=h ∧ g^2=1 := by
  have pg := (mapsInterval g).mp hg
  have ph := (mapsInterval h).mp hh
  have zero : (g-h)^2=0 := by nlinarith [sq_nonneg (g-h)]
  have ge : g=h := sub_eq_zero.mp (sq_eq_zero_iff.mp zero)
  rw [← ge] at identity
  exact ⟨ge, by nlinarith⟩

theorem calibrated (k : ℂ) :
    2*((1-I*k)/2)^2-2*((1-I*k)/2)+1=(1-k^2)/2 := by
  calc
    _ = (1+I^2*k^2)/2 := by ring
    _ = _ := by rw [Complex.I_sq]; ring

theorem orderedWeight (k : ℂ) :
    ((1+k)/2)*(1-(1+k)/2)=(1-k^2)/4 := by ring

section
variable {R : Type*} [Ring R]

def mix (v a b : R) : R := v*(a*b)+(1-v)*(b*a)

theorem moveCentral (v a : R) (h : ∀ x, x*v=v*x) (x : R) :
    a*(v*x)=v*(a*x) := by rw [← mul_assoc, h a, mul_assoc]

theorem bothOrders (v a b p : R) (h : ∀ x, x*v=v*x) :
    mix v a (mix v b p) + mix v (mix v p b) a =
    a*p*b+b*p*a + (2*v^2-2*v+1)*(a*(b*p-p*b)-(b*p-p*b)*a) := by
  unfold mix
  noncomm_ring [moveCentral v a h]

theorem associator (v a b p : R) (h : ∀ x, x*v=v*x) :
    mix v (mix v a b) p - mix v a (mix v b p) =
      v*(1-v)*(b*(a*p-p*a)-(a*p-p*a)*b) := by
  unfold mix
  noncomm_ring [moveCentral v p h, moveCentral v a h]

theorem polarization (a b p : R) :
    (a+b)*p*(a+b)-(a-b)*p*(a-b)=2*(a*p*b+b*p*a) := by
  noncomm_ring

end
theorem rateContrast (a b : ℝ) (ha : 0 ≤ a ∧ a ≤ 1) (hb : 0 ≤ b ∧ b ≤ 1) :
    allowed (a-b) := by
  unfold allowed
  constructor <;> linarith [ha.1,ha.2,hb.1,hb.2]

theorem calibration {E : Type*} (m : E → E) (x : E → ℝ) (k : ℝ)
    (valid : ∀ e, allowed (x e)) (sharp : E) (contrast : x sharp=1)
    (action : ∀ e, x (m e) = twice k (x e)) (reachable : ∃ e, m e = sharp) :
    k^2=1 := by
  obtain ⟨e,he⟩ := reachable
  have high := (valid (m sharp)).1
  rw [action,contrast] at high
  have low := action e
  rw [he,contrast] at low
  have h := sharpPreimage k (x e) (valid e) low.symm
  unfold twice at high
  linarith

theorem sharedFlag (p : ℝ) : p*1+(1-p)*((-1)*(-1))=1 := by ring

theorem refreshedFlag (p : ℝ) :
    p^2+(1-p)^2-2*p*(1-p)=(2*p-1)^2 := by ring

theorem referenceGap (p : ℝ) :
    1-(2*p-1)^2=4*p*(1-p) := by ring

theorem referenceStability (r s : ℝ) :
    (1-r^2)+(1-s^2)+(r-s)^2=2*(1-r*s) := by ring

theorem calibratedPair (r s : ℝ) (hr : r^2 ≤ 1) (hs : s^2 ≤ 1)
    (perfect : r*s=1) : r=s ∧ r^2=1 := by
  exact reciprocal r s perfect ((mapsInterval r).mpr hr) ((mapsInterval s).mpr hs)
#print axioms rateContrast
#print axioms calibration
#print axioms sharedFlag
#print axioms refreshedFlag
#print axioms referenceGap
#print axioms referenceStability
#print axioms calibratedPair
#print axioms repeatedEntry
#print axioms twoGains
#print axioms compatibleEntry
#print axioms orderObstruction
#print axioms mapsInterval
#print axioms sharpPreimage
#print axioms lossless
#print axioms approximate
#print axioms reciprocal
#print axioms calibrated
#print axioms orderedWeight
#print axioms moveCentral
#print axioms bothOrders
#print axioms associator
#print axioms polarization
end Selection

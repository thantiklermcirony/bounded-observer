import Mathlib.Topology.Instances.RealVectorSpace
import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Bridge
noncomputable section

def den (x y z : ℝ) := (1+x^2)*(1+y^2)*(1+z^2)

def left (x y z : ℝ) :=
  ((x*y*z-x-y+2*z)^2 + (x*y-2*x*z+y*z-1)^2)/(4*den x y z)
def right (x y z : ℝ) :=
  ((x*y*z+2*x+2*y-z)^2 + (x*y-2*x*z+y*z-1)^2)/(4*den x y z)

def defectSq (x y z : ℝ) := 3*(x+y-z)^2/den x y z

theorem denom_pos (x y z : ℝ) : 0 < den x y z := by unfold den; positivity

theorem contrast (x y z : ℝ) :
    left x y z - right x y z = 3*(z-x-y)*(2*x*y*z+x+y+z)/(4*den x y z) := by
  unfold left right
  rw [← sub_div]
  congr 1
  ring

theorem gain_bound {x y z : ℝ} (hx : 0 ≤ x) (hy : 0 ≤ y) (hz : 0 ≤ z) :
    defectSq x y z ≤ 4 * |left x y z - right x y z| := by
  rw [contrast, abs_div, abs_of_pos (show 0 < 4 * den x y z from by
      have := denom_pos x y z; positivity), abs_mul, abs_mul, abs_of_pos (by norm_num : (0:ℝ)<3),
      abs_of_nonneg (show 0 ≤ 2*x*y*z+x+y+z from by positivity)]
  have h : |z-x-y| ≤ 2*x*y*z+x+y+z := by
    have h0 : 0 ≤ 2*x*y*z := by positivity
    rw [abs_le]; constructor <;> linarith
  unfold defectSq
  have hp := denom_pos x y z
  field_simp
  have hw := mul_le_mul_of_nonneg_left h (abs_nonneg (z-x-y))
  rw [← sq, sq_abs] at hw
  linarith

theorem equal_gap (x : ℝ) : left x x (x+x) = 1/4 := by
  have hp := denom_pos x x (x+x)
  unfold left
  apply (div_eq_div_iff (by positivity) (by norm_num)).mpr
  unfold den
  ring

def ReadsSame (f : ℝ → ℝ) := ∀ a b : ℝ, 0 ≤ a → 0 ≤ b →
  left (f a) (f b) (f (a+b)) = right (f a) (f b) (f (a+b))

variable {f : ℝ → ℝ}

theorem branches (h : ReadsSame f) {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    f (a+b) = f a + f b ∨ 2*f a*f b*f (a+b)+f a+f b+f (a+b) = 0 := by
  have eq := contrast (f a) (f b) (f (a+b))
  rw [h a b ha hb, sub_self] at eq
  have hp := denom_pos (f a) (f b) (f (a+b))
  have hz := (div_eq_zero_iff.mp eq.symm).resolve_right (by positivity)
  rcases mul_eq_zero.mp hz with hg|hg
  · left
    linarith
  · exact Or.inr hg

theorem half_zero (h : ReadsSame f) {u : ℝ} (hu : 0 ≤ u) (e : f u = 0) :
    f (u/2) = 0 := by
  have hv : 0 ≤ u/2 := by positivity
  have hh := branches h hv hv
  rw [show u/2+u/2=u by ring, e] at hh
  rcases hh with h1|h1 <;> linarith

theorem grid (h : ReadsSame f) (e0 : f 0 = 0) {u : ℝ} (hu : 0 ≤ u) (e : f u = 0)
    (k : ℕ) : f (k*u) = 0 := by
  induction k with
  | zero => simpa using e0
  | succ k ih =>
    push_cast
    rw [add_mul, one_mul]
    have hh := branches h (show (0:ℝ) ≤ k*u from by positivity) hu
    rw [ih,e] at hh
    rcases hh with h1|h1 <;> linarith

theorem no_zero (h : ReadsSame f) (hc : Continuous f) (e0 : f 0 = 0)
    {t : ℝ} (ht : 0 ≤ t) (et : f t ≠ 0) {u : ℝ} (hu : 0 < u) : f u ≠ 0 := by
  intro e
  obtain ⟨δ,hδ,H⟩ := Metric.continuousAt_iff.mp (hc.continuousAt (x := t))
    |f t| (abs_pos.mpr et)
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (div_pos hδ hu) (by norm_num : (1/2:ℝ) < 1)
  have parts (m : ℕ) : f ((1/2:ℝ)^m*u) = 0 := by
    induction m with
    | zero => simpa using e
    | succ m ih =>
      rw [pow_succ,show (1/2:ℝ)^m*(1/2)*u=(1/2:ℝ)^m*u/2 by ring]
      exact half_zero h (by positivity) ih
  let v := (1/2:ℝ)^n*u
  have hv : 0 < v := by unfold v; positivity
  have hd : v < δ := (lt_div_iff₀ hu).mp hn
  let k := ⌊t/v⌋₊
  have hlo : (k:ℝ)*v ≤ t := (le_div_iff₀ hv).mp (Nat.floor_le (div_nonneg ht hv.le))
  have hhi : t < ((k:ℝ)+1)*v := (div_lt_iff₀ hv).mp (Nat.lt_floor_add_one (t/v))
  have near : dist ((k:ℝ)*v) t < δ := by
    rw [Real.dist_eq, abs_of_nonpos (sub_nonpos.mpr hlo)]
    linarith
  have hf := H near
  rw [grid h e0 hv.le (parts n) k,Real.dist_eq,zero_sub,abs_neg] at hf
  exact (lt_irrefl _ hf)

theorem same_sign (h : ReadsSame f) (hc : Continuous f) (e0 : f 0 = 0)
    {t : ℝ} (ht : 0 < t) (et : f t ≠ 0) {u : ℝ} (hu : 0 < u) :
    0 < f t * f u := by
  by_contra! bad
  have step : (0:ℝ) ∈ Set.uIcc (f t) (f u) := by
    rcases lt_or_gt_of_ne et with ht'|ht'
    · have hl : 0 ≤ f u := le_of_not_gt fun g => (not_lt_of_ge bad) (mul_pos_of_neg_of_neg ht' g)
      exact ⟨inf_le_of_left_le ht'.le, le_sup_of_le_right hl⟩
    · have hl : f u ≤ 0 := le_of_not_gt fun g => (not_lt_of_ge bad) (mul_pos ht' g)
      exact ⟨inf_le_of_right_le hl,le_sup_of_le_left ht'.le⟩
  obtain ⟨v,hv,ev⟩ := intermediate_value_uIcc hc.continuousOn step
  exact no_zero h hc e0 ht.le et (lt_of_lt_of_le (lt_min ht hu) hv.1) ev

theorem adds (h : ReadsSame f) (hc : Continuous f) (e0 : f 0 = 0)
    {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) : f (a+b) = f a + f b := by
  rcases ha.eq_or_lt with e|ha
  · simp [← e,e0]
  rcases hb.eq_or_lt with e|hb
  · simp [← e,e0]
  by_cases ea : f a = 0
  · have eb : f b = 0 := Classical.byContradiction fun h1 => no_zero h hc e0 hb.le h1 ha ea
    have ec : f (a+b) = 0 := Classical.byContradiction fun h1 => no_zero h hc e0 (add_pos ha hb).le h1 ha ea
    rw [ea,eb,ec,zero_add]
  rcases branches h ha.le hb.le with e|e
  · exact e
  · have h1 := same_sign h hc e0 ha ea hb
    have h2 := same_sign h hc e0 ha ea (add_pos ha hb)
    have h3 := mul_pos h1 h2
    have h4 := congrArg (fun v => f a * v) e
    nlinarith only [h1,h2,h3,h4,sq_nonneg (f a)]

theorem classification (hc : Continuous f) (ho : ∀ t, f (-t) = -f t) :
    ReadsSame f ↔ ∀ t, f t = t*f 1 := by
  constructor
  · intro h
    have e0 : f 0 = 0 := by
      have := ho 0
      rw [neg_zero] at this
      linarith
    have mixed (a b : ℝ) (ha : 0 ≤ a) (hb : b ≤ 0) : f (a+b) = f a + f b := by
      rcases le_total 0 (a+b) with h1|h1
      · have h2 := adds h hc e0 h1 (neg_nonneg.mpr hb)
        rw [show a+b+-b=a by ring,ho] at h2
        linarith
      · have h2 := adds h hc e0 ha (neg_nonneg.mpr h1)
        rw [show a+-(a+b) = -b by ring,ho,ho] at h2
        linarith
    have all (a b : ℝ) : f (a+b) = f a + f b := by
      rcases le_total 0 a with ha|ha <;> rcases le_total 0 b with hb|hb
      · exact adds h hc e0 ha hb
      · exact mixed a b ha hb
      · rw [add_comm,add_comm (f a)]
        exact mixed b a hb ha
      · have h2 := adds h hc e0 (neg_nonneg.mpr ha) (neg_nonneg.mpr hb)
        rw [← neg_add,ho,ho,ho] at h2
        linarith
    let F : ℝ →+ ℝ := ⟨⟨f,e0⟩,all⟩
    intro t
    have eq := map_real_smul F (show Continuous F from hc) t 1
    change f (t*1) = t*f 1 at eq
    simpa using eq
  · intro eq a b _ _
    apply sub_eq_zero.mp
    rw [contrast, eq (a+b),eq a,eq b]
    ring

end
end Bridge

#print axioms Bridge.denom_pos
#print axioms Bridge.contrast
#print axioms Bridge.gain_bound
#print axioms Bridge.equal_gap
#print axioms Bridge.branches
#print axioms Bridge.half_zero
#print axioms Bridge.grid
#print axioms Bridge.no_zero
#print axioms Bridge.same_sign
#print axioms Bridge.adds
#print axioms Bridge.classification

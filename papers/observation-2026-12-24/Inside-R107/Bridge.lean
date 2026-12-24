import Mathlib

/- R107. Algebra linking a measured field, the two volume templates,
the finite decision and the resource estimates. Continuum, geometry
and operator arguments are given separately in the written chapters. -/
namespace BO107
noncomputable section

def score (x y z : ℝ) := (x+z)^2/(4*y^2)

theorem common_gain (x y z g : ℝ) (hg : g ≠ 0) :
    score (g*x) (g*y) (g*z) = score x y z := by
  by_cases hy : y=0
  · simp [score,hy]
  unfold score
  field_simp

theorem straight (x h : ℝ) (hx : 0 < x+h) :
    score x (x+h) (x+2*h) = 1 := by
  unfold score
  rw [div_eq_iff (by positivity : (4:ℝ)*(x+h)^2 ≠ 0)]
  ring

theorem turn_identity (l r w v : ℝ)
    (hl : l^2=1+(w-v)^2) (hr : r^2=1+(w+v)^2) :
    (l*r)^2 = (1+w^2-v^2)^2+4*v^2 := by
  rw [mul_pow,hl,hr]
  ring

theorem turn_score (l r w v p : ℝ)
    (hl : l^2=1+(w-v)^2) (hr : r^2=1+(w+v)^2)
    (hp : (l+r)^2=4*(1+w^2)*(1+p)) :
    (1+w^2)*p*((1+w^2)*p+(1+w^2)-v^2) = v^2 := by
  have h : l*r = 2*(1+w^2)*p+(1+w^2)-v^2 := by
    nlinarith only [hl,hr,hp]
  have h2 := turn_identity l r w v hl hr
  rw [h] at h2
  linarith only [h2]

theorem turn_gap (s p b : ℝ) (hs : 0 ≤ s) (hs' : s ≤ 10)
    (hp : 0 ≤ p) (hb : 4 ≤ b) (eq : s*p*(s*p+s-b)=b) :
    6/100 < p := by
  by_contra! bad
  have ht : s*p ≤ 6/10 := by nlinarith
  have hu : s*p+s-b ≤ 66/10 := by linarith
  have h := mul_le_mul_of_nonneg_left hu (mul_nonneg hs hp)
  linarith

theorem bin_rule (x z : ℝ) (hx : 0 ≤ x) (hz : 0 ≤ z) :
    4.12 < (x+z)^2 ↔
      4.12-x^2-z^2 < 0 ∨ (4.12-x^2-z^2)^2 < 4*x^2*z^2 := by
  have hxz := mul_nonneg hx hz
  constructor
  · intro h
    by_cases l : 4.12-x^2-z^2 < 0
    · exact Or.inl l
    right
    have m : 4.12-x^2-z^2 < 2*x*z := by nlinarith
    have r := pow_lt_pow_left₀ m (not_lt.mp l) (show (2:ℕ) ≠ 0 by decide)
    linarith only [r]
  · rintro (h|h)
    · nlinarith
    by_contra! bad
    have m : 2*x*z ≤ 4.12-x^2-z^2 := by nlinarith
    have r := pow_le_pow_left₀ (show 0 ≤ 2*x*z by positivity) m 2
    linarith only [h,r]

theorem decision_band (e b : ℝ)
    (he : e ≤ ((1003:ℝ)/997)^3)
    (hb : (106:ℝ)/100 ≤ b*((1003:ℝ)/997)^3) :
    e < 1.03 ∧ 1.03 < b := by constructor <;> linarith

theorem backreaction (d e : ℝ) (hd : |d| ≤ (16/1000000)/(3/8))
    (he : |e| ≤ 2/1000000) : |(d+e)/6| < 1/100000 := by
  obtain ⟨a,b⟩ := abs_le.mp hd
  obtain ⟨c,f⟩ := abs_le.mp he
  rw [abs_lt]
  constructor <;> linarith

theorem pressure (t m h : ℝ)
    (energy : 10^13 - 1+t/2 ≤ h)
    (deriv : |m| ≤ 1.5*t+2*10^12+11) :
    |m| ≤ 3*h := by linarith

theorem finite_budget (p a b c : ℝ)
    (ha : a ≤ 36/(16*(2^24)^2*((1/10000)/16)^2))
    (hb : b ≤ 13/10^9)
    (hc : c ≤ 4/10^9)
    (hp : 1-p ≤ a+b+c) : 0.99979 < p := by
  linarith

theorem calibration (gi gj d x y w : ℝ)
    (hg : 0<gi) (hh : 0<gj) (hx : 0<x) (hy : 0<y) (hw : 0<w) :
    (gi*d*x^2)*(gj*d*y^2)/(gi*gj*(x*y)^2/w^4) = d^2*w^4 := by
  field_simp

theorem additive (l r t vi vj vk u v w : ℝ)
    (a : l=vi*vj*(v-u)) (b : r=vj*vk*(w-v))
    (c : t=vi*vk*(w-u)) : t*vj=l*vk+r*vi := by
  rw [a,b,c]
  ring

theorem cross_ratio (u v w z a b c d : ℝ) :
    (a*c*(w-u))*(b*d*(z-v)) =
    (a*b*(v-u))*(c*d*(z-w)) + (a*d*(z-u))*(b*c*(w-v)) := by ring

theorem quadratic_record (a b c h t : ℝ) :
    4*a*(a*t^2+b*t+c) - (2*a*t+b)^2 =
    4*a*(a*(t+h)^2+b*(t+h)+c) - (2*a*(t+h)+b)^2 := by ring

theorem source_ambiguity (x : ℝ) :
    (x-x^2)+(x-3*x^2)=2*x*(1-2*x) := by ring

theorem energy_sign (x : ℝ) (hx : 1/2 < x) :
    (x-x^2)+(x-3*x^2) < 0 := by
  rw [source_ambiguity]
  exact mul_neg_of_pos_of_neg (by linarith) (by linarith)

theorem age_interval (a b xi xj lo hi : ℝ)
    (h₁ : lo ≤ a+b*xi) (h₂ : a+b*xj ≤ hi) :
    b*(xj-xi) ≤ hi-lo := by linarith

theorem scale_blind (x y g : ℝ) (hg : g ≠ 0) :
    (g*x)/(g*y)=x/y := by rw [mul_div_mul_left _ _ hg]


/- An envelope certificate for any index set and ordered chord relation.
   C is the minorant. A single supporting segment at a largest gap
   certifies optimality among all chord-convex records. -/
def Eligible {ι : Type*} (R : ι → ι → ι → ℝ → Prop) (y : ι → ℝ) :=
  ∀ i j k t, R i j k t → y j ≤ (1-t)*y i+t*y k

theorem chord_minimax {ι : Type*} (R : ι → ι → ι → ℝ → Prop)
    (y c : ι → ℝ) (d : ℝ)
    (hc : Eligible R c)
    (hgap : ∀ i, 0 ≤ y i-c i ∧ y i-c i ≤ d)
    (i j k : ι) (t : ℝ) (hrt : R i j k t)
    (ht : 0 ≤ t) (ht' : t ≤ 1)
    (hw : y j-((1-t)*y i+t*y k)=d) :
    (∃ z : ι → ℝ, Eligible R z ∧ ∀ l, |y l-z l| ≤ d/2) ∧
    (∀ z : ι → ℝ, Eligible R z → ∀ e : ℝ, (∀ l, |y l-z l| ≤ e) → d/2 ≤ e) := by
  constructor
  · refine ⟨fun l => c l+d/2, ?_, ?_⟩
    · intro a b f s hr
      dsimp
      linarith only [hc a b f s hr]
    · intro l
      dsimp
      obtain ⟨lo,hi⟩ := hgap l
      rw [abs_le]
      constructor <;> linarith
  · intro z hz e he
    have zi := (abs_le.mp (he i)).1
    have zk := (abs_le.mp (he k)).1
    have zj := (abs_le.mp (he j)).2
    have h1 := mul_le_mul_of_nonneg_left zi (sub_nonneg.mpr ht')
    have h2 := mul_le_mul_of_nonneg_left zk ht
    linarith only [hw,h1,h2,zj,hz i j k t hrt]

theorem three_readings (w v : ℝ) :
    (1+(w-v)^2)*(1+(w+v)^2) - (1+w^2)^2 =
      v^2*(v^2+2-2*w^2) := by ring

theorem strong_flag (w v : ℝ) (hw : w^2 ≤ 9/4) (hv : 4 ≤ v^2) :
    (1.15:ℝ)^3 * (1+w^2)^2 < (1+(w-v)^2)*(1+(w+v)^2) := by
  have h : (1+w^2)^2 ≤ (13/4:ℝ)^2 :=
    pow_le_pow_left₀ (by positivity) (by linarith) 2
  have h2 : (1.5:ℝ) ≤ v^2+2-2*w^2 := by linarith
  have h3 := mul_le_mul hv h2 (by norm_num) (sq_nonneg v)
  linarith only [h,h3,three_readings w v]

theorem running_max_bound (hi hj ei ej t : ℝ)
    (h : hi-hj ≤ t*(ei+ej)) : hi-t*ei ≤ hj+t*ej := by linarith

end
end BO107

#print axioms BO107.common_gain
#print axioms BO107.straight
#print axioms BO107.turn_identity
#print axioms BO107.turn_score
#print axioms BO107.turn_gap
#print axioms BO107.bin_rule
#print axioms BO107.decision_band
#print axioms BO107.backreaction
#print axioms BO107.pressure
#print axioms BO107.finite_budget
#print axioms BO107.calibration
#print axioms BO107.additive
#print axioms BO107.cross_ratio
#print axioms BO107.quadratic_record
#print axioms BO107.source_ambiguity
#print axioms BO107.energy_sign
#print axioms BO107.age_interval
#print axioms BO107.scale_blind
#print axioms BO107.chord_minimax
#print axioms BO107.three_readings
#print axioms BO107.strong_flag
#print axioms BO107.running_max_bound

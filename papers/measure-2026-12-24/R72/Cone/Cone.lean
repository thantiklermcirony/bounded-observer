import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic

namespace FirstArrival

-- Binary relation "all cells out to a given distance agree".
-- The argument also works for equality of reduced states on nested regions.
variable {X : Type*}

def evolve (step : ℕ → X → X) (x : X) : ℕ → X
  | 0 => x
  | n+1 => step n (evolve step x n)

theorem causalCone (R : ℕ → X → X → Prop) (f g : ℕ → X → X)
    (locality : ∀ k r x y, R (r+1) x y → R r (f k x) (g k y))
    (x y : X) (n r : ℕ) (h : R (r+n) x y) :
    R r (evolve f x n) (evolve g y n) := by
  induction n generalizing r with
  | zero => exact h
  | succ n ih =>
    apply locality
    apply ih
    rw [Nat.add_right_comm r 1 n]
    exact h

theorem firstDifference {Y : Type*} (R : ℕ → X → X → Prop) (f : ℕ → X → X)
    (locality : ∀ k r x y, R (r+1) x y → R r (f k x) (f k y))
    (read : X → Y) (here : ∀ x y, R 0 x y → read x = read y)
    (x y : X) (n : ℕ) (h : read (evolve f x n) ≠ read (evolve f y n)) :
    ¬R n x y := by
  intro same
  exact h (here _ _ (causalCone R f f locality x y n 0 (by simpa using same)))

def extrapolate (r x y : ℝ) := x + r*(y-x)

theorem freeMotion (u v z h s : ℝ) (hh : h ≠ 0) :
    extrapolate (s/h) u (u+z*v*h) = u+z*v*s := by
  unfold extrapolate
  field_simp
  ring

theorem subtractFree (u v z h s d : ℝ) (hh : h ≠ 0) :
    extrapolate (s/h) u (u+z*v*h) - (u+z*v*s-d) = d := by
  rw [freeMotion _ _ _ _ _ hh]
  ring

theorem scaledKick (a b d c s y f : ℝ) (h : 1-y = a^2*f) :
    b*(a^2*d+c*s*(1-y)) = a^2*(b*(d+c*s*f)) := by
  rw [h]
  ring

theorem scaledDrift (a u r v dp l B : ℝ) :
    u + r*v - ((u+r*(v-a^2*dp)/2) + r*((v-a^2*dp)+r*(a*l)^2*B)/2)
    = a^2*(r*dp-r^2*l^2*B/2) := by ring

theorem scaledTurn (r a l s : ℝ) :
    r*(a*l)/s^2 = a*(r*l/s^2) := by ring

noncomputable def score (x y : ℝ) := x / y^2

theorem cancelLeadingScale (a z d y : ℝ) (ha : a ≠ 0) (hz : z ≠ 0) (hy : y ≠ 0) :
    score (z*a^2*d) (z*a*y) = d/(z*y^2) := by
  unfold score
  field_simp

theorem readErrors (x y e f : ℝ) (hx : x ≠ 0) (hy : y ≠ 0) :
    score (x+e) (y+f) = score x y * (1+e/x)/(1+f/y)^2 := by
  unfold score
  rw [show 1 + e/x = (x+e)/x by field_simp, show 1 + f/y = (y+f)/y by field_simp]
  by_cases h : y+f = 0
  · simp [h]
  field_simp

theorem beforeTrigger (x : ℝ) (h : x ≤ 1/2000) : x < 1/4 := by linarith
theorem atTrigger (x e : ℝ) (h : x > 1/2) (l : -(1/2000) ≤ e) : x+e > 1/4 := by linarith

theorem identify (hit : ℕ → Prop) (n m : ℕ)
    (hn : hit n) (hm : hit m)
    (early : ∀ j, j < n → ¬hit j) (prior : ∀ j, j < m → ¬hit j) :
    n = m := by
  rcases lt_trichotomy n m with l | e | g
  · exact (prior n l hn).elim
  · exact e
  · exact (early m g hm).elim

theorem incompatible (x a b : ℝ) (h : x ≤ a) (k : b ≤ x) (gap : a < b) : False := by
  linarith

theorem copyRisk (p c t : ℝ) (h : p ≤ 15*t^2+2*c)
    (tc : t ≤ 8/10^9) (tp : 0 ≤ t) (hc : c ≤ 1/10^35) :
    p < 1/10^15 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr tc) (add_nonneg tp (show (0:ℝ) ≤ 8/10^9 by norm_num))]

end FirstArrival

#print axioms FirstArrival.causalCone
#print axioms FirstArrival.firstDifference
#print axioms FirstArrival.freeMotion
#print axioms FirstArrival.subtractFree
#print axioms FirstArrival.scaledKick
#print axioms FirstArrival.scaledDrift
#print axioms FirstArrival.scaledTurn
#print axioms FirstArrival.cancelLeadingScale
#print axioms FirstArrival.readErrors
#print axioms FirstArrival.beforeTrigger
#print axioms FirstArrival.atTrigger
#print axioms FirstArrival.identify
#print axioms FirstArrival.incompatible
#print axioms FirstArrival.copyRisk

import Relay
open Routes Shell Set Filter
open scoped Topology
noncomputable section
namespace Beats
set_option maxHeartbeats 1200000

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

-- Each edge compares two phase rates at the same velocity, against a clock.
theorem anchored {ι : Type*} (f m : ι → ℝ) (r : ℝ) (link : ι → ι → Prop)
    (test : ∀ i j, link i j → f j - f i = (m j - m i)*r)
    {a b : ι} (path : Relation.ReflTransGen link a b)
    (ref : f a = m a * r) : f b = m b * r := by
  induction path with
  | refl => exact ref
  | tail _ h ih => linarith [test _ _ h]

theorem envelope (p : ℝ → Cov V) (w : ℝ → V) (E : ℝ → ℝ)
    (q : Cov V) (u : V)
    (dp : HasDerivAt p q 0) (dw : HasDerivAt w u 0)
    (de : HasDerivAt E (q (w 0)) 0) :
    HasDerivAt (fun t => E t - p t (w t)) (-(p 0 u)) 0 := by
  have f := de.sub (dp.clm_apply dw)
  rw [show q (w 0) - (q (w 0) + p 0 u) = -(p 0 u) by ring] at f
  exact f

theorem direction (r F : ℝ → ℝ) (m h b c : ℝ)
    (dF : HasDerivAt F (-b) 0) (dr : HasDerivAt r c 0)
    (tick : HasDerivAt (fun t => r t * r t) (-2*h) 0)
    (record : ∀ᶠ t in 𝓝 (0:ℝ), F t = m * r t) :
    r 0 * b = m * h := by
  have a := dF.unique ((dr.const_mul m).congr_of_eventuallyEq record)
  have e := (dr.mul dr).unique tick
  linear_combination -(r 0) * a - (m/2) * e

theorem mass (C : Clock V) (p : Cov V) (w : V) (E r m : ℝ)
    (nr : r ≠ 0)
    (phase : E - p w = m*r)
    (tick : r^2 = 1 - C.G w w)
    (read : ∀ u, r * p u = m * C.G w u) :
    r*E = m ∧ E^2 - p (C.K p) = m^2 := by
  have e : r*E = m := by
    linear_combination r*phase + read w + m*tick
  have f : r • p = m • C.G w := by
    ext u
    exact read u
  have g := congrArg (fun z => p (C.K z)) f
  simp only [map_smul, C.left, smul_eq_mul] at g
  refine ⟨e, mul_left_cancel₀ nr ?_⟩
  linear_combination E*e - g + m*phase

theorem conjugates (x y a b r s t : ℝ) (pair : |(x+y)-(a+b)*r| ≤ s)
    (mirror : |(x-y)-(a-b)*r| ≤ t) :
    |x-a*r| ≤ (s+t)/2 ∧ |y-b*r| ≤ (s+t)/2 := by
  rw [abs_le] at pair mirror
  constructor <;> rw [abs_le] <;> constructor <;> linarith

end Beats
#print axioms Beats.anchored
#print axioms Beats.envelope
#print axioms Beats.direction
#print axioms Beats.mass
#print axioms Beats.conjugates

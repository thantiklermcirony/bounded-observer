import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Topology.Algebra.InfiniteSum.Order
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Bridge
noncomputable section

theorem axes (s p pp l : ℝ) (hs : s ≠ 0) :
    (-p/s = p * (-1/s)) ∧ (-(-pp/s^2*l) = l*(pp*(-1/s)^2)) := by
  constructor <;> field_simp

theorem inverse (V W : ℝ → ℝ) (v c d l J : ℝ)
    (hV : HasDerivAt V c (W v)) (hW : HasDerivAt W d v)
    (hi : HasDerivAt (V ∘ W) 1 v) (hj : J = l*c) (hp : J ≠ 0) :
    HasDerivAt W (l/J) v := by
  have e := (hV.comp v hW).unique hi
  have f : d = l/J := by
    apply (eq_div_iff hp).mpr
    rw [hj]
    calc
      _ = l*(c*d) := by ring
      _ = _ := by rw [e,mul_one]
  rwa [← f]

theorem energy (K W : ℝ → ℝ) (v l J A : ℝ)
    (hK : HasDerivAt K v (W v)) (hW : HasDerivAt W (l/J) v) :
    HasDerivAt (fun t => K (W t)-A) (l*v/J) v := by
  rw [show l*v/J = v*(l/J) by ring]
  exact (hK.comp v hW).sub_const A

theorem ratioUnique (f g u : ℝ → ℝ) (S : Set ℝ) (hs : Convex ℝ S)
    (a b x y : ℝ) (hx : x ∈ S) (hy : y ∈ S)
    (hf : ∀ z ∈ S, HasDerivAt f (a*u z) z)
    (hg : ∀ z ∈ S, HasDerivAt g (b*u z) z) :
    b*(f y-f x)=a*(g y-g x) := by
  let h (t : ℝ) := b*f t-a*g t
  have hz (t : ℝ) (ht : t ∈ S) : HasDerivAt h 0 t := by
    have s := ((hf t ht).const_mul b).sub ((hg t ht).const_mul a)
    rw [show b*(a*u t)-a*(b*u t)=0 by ring] at s
    exact s
  have q : ‖h y-h x‖ ≤ (0:ℝ)*‖y-x‖ := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun t ht => (hz t ht).differentiableAt)
    (fun t ht => by rw [(hz t ht).deriv,norm_zero]) hs hx hy
  rw [zero_mul, Real.norm_eq_abs, abs_nonpos_iff, sub_eq_zero] at q
  unfold h at q
  linarith

theorem intervalStability (f g : ℝ → ℝ) (S : Set ℝ) (hs : Convex ℝ S)
    (L x y : ℝ) (hx : x ∈ S) (hy : y ∈ S)
    (hf : ∀ z ∈ S, DifferentiableAt ℝ f z)
    (hg : ∀ z ∈ S, DifferentiableAt ℝ g z)
    (bound : ∀ z ∈ S, ‖deriv f z-deriv g z‖ ≤ L) :
    ‖(f y-g y)-(f x-g x)‖ ≤ L*‖y-x‖ := by
  exact Convex.norm_image_sub_le_of_norm_deriv_le (f := f-g)
    (fun z h => (hf z h).sub (hg z h))
    (fun z h => by rw [deriv_sub (hf z h) (hg z h)]; exact bound z h) hs hx hy

theorem constantClock (v w a c : ℝ) (hc : c ≠ 0) :
    (v+c*w)^2/(2*c)+a = a+v^2/(2*c)+v*w+c*w^2/2 := by
  field_simp
  ring

theorem fixedScale (g t l x : ℝ) (hg : g ≠ 0) (ht : t ≠ 0) :
    (g/t^2*x)/(g/t^3*l) = t*(x/l) := by
  by_cases h : l=0
  · simp [h]
  field_simp

theorem fake (v : ℝ) (hv : v ≠ 0) : (1/(2*v))*v=1/2 := by
  field_simp

theorem triStep (A L C x h r : ℝ) :
    ((A+L*(x+h)+C*(x+h)^2+r)+(A+L*(x-h)+C*(x-h)^2+r))/2 -
    (A+L*x+C*x^2+r) = C*h^2 := by ring

theorem third (a b c d : ℝ) : ((d+b)/2-c)-((c+a)/2-b)=(d-3*c+3*b-a)/2 := by ring

theorem hiddenBend (u : ℝ) (h : -1 ≤ u) (k : u ≤ 1) :
    1/2 ≤ 1+(u-(2*u^2-1))/4 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr k) (show 0 ≤ u+1 by linarith)]

end
end Bridge

#print axioms Bridge.axes
#print axioms Bridge.inverse
#print axioms Bridge.energy
#print axioms Bridge.ratioUnique
#print axioms Bridge.intervalStability
#print axioms Bridge.constantClock
#print axioms Bridge.fixedScale
#print axioms Bridge.fake
#print axioms Bridge.triStep
#print axioms Bridge.third
#print axioms Bridge.hiddenBend

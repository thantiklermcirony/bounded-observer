import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Positivity
import Mathlib.Algebra.BigOperators.Field

namespace RemoteLaunch

theorem separate (u v : ℝ) (h : u^2+v^2 ≤ 1)
    (a : 4/5 ≤ |u|) (b : 4/5 ≤ |v|) : False := by
  have ha : (4/5:ℝ)^2 ≤ |u|^2 := by nlinarith
  have hb : (4/5:ℝ)^2 ≤ |v|^2 := by nlinarith
  rw [sq_abs] at ha hb
  linarith

theorem travel (r s d t : ℝ) (hr : 2 ≤ r) (hs : 2 ≤ s)
    (hd : 1/20 ≤ d) (ht : t ≤ 1/25) (hp : 0 ≤ t) :
    (2*(11/10)*t)^2 < (r-s)^2 + r*s*d^2 := by
  have h : 4 ≤ r*s := by nlinarith
  have h₁ : 1/400 ≤ d^2 := by nlinarith
  have h₂ : t^2 ≤ 1/625 := by nlinarith
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr h₁),sq_nonneg (r-s)]

theorem odd_wave (t a q l : ℝ) (h : l^2=t^2-q) :
    (l+a)^4-(l-a)^4 = 8*a*l*(t^2-q+a^2) := by rw [←h]; ring

theorem full_rank (mu nu b : ℝ) (hm : 19/200 ≤ mu)
    (hn : 49/5000 ≤ nu) (hb : 0 < b) :
    0 < mu^3*(3*nu/4)*b := by
  have h₁ : 0 < mu := by linarith
  have h₂ : 0 < nu := by linarith
  positivity

/-- Pointwise conservation after differentiating the stress identity.
d is the differential of the field map, z its tension. -/
theorem onto_conservation {V W : Type*} [Zero W] (d : V → W)
    (p : Function.Surjective d) (h : W → W → ℝ)
    (definite : ∀ x, h x x = 0 → x=0) (z : W)
    (conserved : ∀ v, h z (d v)=0) : z=0 := by
  obtain ⟨v,hv⟩ := p z
  apply definite
  simpa only [hv] using conserved v

/-- Two surjective presentations of a measured bilinear form with
the same kernel give a pointwise isometry via any right inverse. -/
theorem two_realizations {V W Y : Type*} (X : V → W) (Z : V → Y)
    (s : W → V) (hs : Function.RightInverse s X)
    (g : W → W → ℝ) (h : Y → Y → ℝ)
    (he : ∀ u v, g (X u) (X v)=h (Z u) (Z v)) (u v : W) :
    g u v=h (Z (s u)) (Z (s v)) := by
  simpa only [hs u,hs v] using he (s u) (s v)

theorem common_report (x y d : ℝ) (h : |x-y| ≤ 2*d) :
    |(x+y)/2-x| ≤ d ∧ |(x+y)/2-y| ≤ d := by
  rcases abs_le.mp h with ⟨hx,hy⟩
  constructor <;> rw [abs_le] <;> constructor <;> linarith

end RemoteLaunch
#print axioms RemoteLaunch.separate
#print axioms RemoteLaunch.travel
#print axioms RemoteLaunch.odd_wave
#print axioms RemoteLaunch.full_rank
#print axioms RemoteLaunch.onto_conservation
#print axioms RemoteLaunch.two_realizations
#print axioms RemoteLaunch.common_report

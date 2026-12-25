import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

namespace Writer
noncomputable section

theorem clockForm (b n m y z : ℝ) (hb : 1-b ≠ 0) :
    (n+b*m)*((y-z)/(1-b)) + (n+m)*((z-b*y)/(1-b)) = n*y+m*z := by
  field_simp
  ring

theorem conversion (b n m u : ℝ) (hb : 1-b ≠ 0) :
    (n+u/(1-b))+(m-u/(1-b)) = n+m ∧
    (n+u/(1-b))+b*(m-u/(1-b)) = n+b*m+u ∧
    (1-b)*(m-u/(1-b)) = (1-b)*m-u := by
  refine ⟨by ring, ?_, ?_⟩ <;> field_simp
  ring

theorem supply (b n m q a k : ℝ) (h : k=q+n+b*m+a) :
    k+(1-b)*m=q+(n+m)+a := by rw [h]; ring

theorem pulseRate (W K : ℝ → ℝ) (v c z t : ℝ)
    (hW : HasDerivAt W z t) (hK : HasDerivAt K v (W t))
    (h : HasDerivAt (K ∘ W) (c*v) t) (hv : v ≠ 0) :
    HasDerivAt W c t := by
  have a := (hK.comp t hW).unique h
  rw [mul_comm c] at a
  rwa [← mul_left_cancel₀ hv a]

theorem scaledClock (Y V : ℝ → ℝ) (t c b : ℝ)
    (hY : HasDerivAt Y (b-c*Y t) t) (hV : HasDerivAt V (c*V t) t) :
    HasDerivAt (fun u => Y u * V u) (b*V t) t := by
  convert hY.mul hV using 1
  ring

theorem flat (f : ℝ → ℝ) (S : Set ℝ) (hs : Convex ℝ S)
    (x y : ℝ) (hx : x ∈ S) (hy : y ∈ S) (hf : ∀ z ∈ S, HasDerivAt f 0 z) :
    f y=f x := by
  have k : ‖f y-f x‖ ≤ (0:ℝ)*‖y-x‖ := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun t ht => (hf t ht).differentiableAt)
    (fun t ht => by rw [(hf t ht).deriv,norm_zero]) hs hx hy
  rwa [zero_mul, Real.norm_eq_abs, abs_nonpos_iff, sub_eq_zero] at k

theorem pulseEndpoint (W I : ℝ → ℝ) (S : Set ℝ) (hs : Convex ℝ S)
    (x y h : ℝ) (hx : x ∈ S) (hy : y ∈ S)
    (hi : I y-I x=1)
    (hf : ∀ z ∈ S, ∃ r, HasDerivAt W (h*r) z ∧ HasDerivAt I r z) :
    W y-W x=h := by
  have k := flat (fun t => W t-h*I t) S hs x y hx hy (by
    intro z hz
    obtain ⟨r,p,q⟩ := hf z hz
    have r' := p.sub (q.const_mul h)
    rw [sub_self] at r'
    exact r')
  linarith [congrArg (fun u => h*u) hi]

theorem originRatio (u v a b r t c : ℝ) (hv : v ≠ 0)
    (h : r*v=a*u+c) (j : t*v=b*u+c) : r-t=(a-b)*(u/v) := by
  field_simp
  linarith

theorem coordinateDeriv (A B F G : ℝ → ℝ) (t u v x y : ℝ)
    (ha : HasDerivAt A x t) (hb : HasDerivAt B y t)
    (hf : HasDerivAt F (1/v) (A t)) (hg : HasDerivAt G (1/u) (B t)) :
    HasDerivAt (fun z => F (A z) - G (B z)) (x/v - y/u) t := by
  rw [show x/v-y/u=1/v*x-1/u*y by ring]
  exact (hf.comp t ha).sub (hg.comp t hb)

theorem shiftTest (u v σ τ a b : ℝ) (hu : u ≠ 0) (hv : v ≠ 0)
    (hs : σ*a=1) (ht : τ = -σ*b) :
    (a/v-1/u=0 ∧ (1+b)/v-1/u=0) ↔ (σ*v=u ∧ τ=σ-1) := by
  have x : a/v-1/u=0 ↔ σ*v=u := by
    rw [sub_eq_zero,div_eq_div_iff hv hu,one_mul]
    constructor
    · intro e
      rw [← e,← mul_assoc,hs,one_mul]
    · intro e
      rw [← e,← mul_assoc,mul_comm a,hs,one_mul]
  rw [x]
  constructor
  · rintro ⟨e,k⟩
    rw [sub_eq_zero,div_eq_div_iff hv hu,one_mul,← e,mul_left_comm] at k
    have j := mul_right_cancel₀ hv (show σ*(1+b)*v=1*v by rw [mul_assoc,k,one_mul])
    exact ⟨e,by linarith⟩
  · rintro ⟨e,k⟩
    refine ⟨e,?_⟩
    rw [sub_eq_zero,div_eq_div_iff hv hu,one_mul,← e,← mul_assoc]
    rw [show (1+b)*σ = 1 by linarith, one_mul]

theorem rectangle (f : ℝ → ℝ → ℝ) (S T : Set ℝ)
    (hs : Convex ℝ S) (ht : Convex ℝ T)
    (hd : ∀ x ∈ S, ∀ y ∈ T, HasDerivAt (f x) 0 y)
    (hq : ∀ x ∈ S, ∀ y ∈ T, HasDerivAt (fun z => f z y) 0 x)
    (a b q d : ℝ) (ha : a ∈ S) (hb : b ∈ T) (h : q ∈ S) (k : d ∈ T) :
    f q d=f a b := by
  exact (flat (f q) T ht b d hb k (hd q h)).trans
    (flat (fun z => f z b) S hs a q ha h (fun z hz => hq z hz b hb))

theorem sampled (w h : ℝ) :
    (((w+h)^2/2+(w-h)^2/2)/2-w^2/2)=h^2/2 := by ring

theorem values :
    ((2:ℝ)+1/2)^2/2-2=9/8 ∧ ((2:ℝ)-1/2)^2/2-2= -7/8 ∧
    (2:ℝ)/(2+1/2)=4/5 ∧ (2:ℝ)/(2-1/2)=4/3 := by norm_num

end
end Writer

#print axioms Writer.clockForm
#print axioms Writer.conversion
#print axioms Writer.supply
#print axioms Writer.pulseRate
#print axioms Writer.scaledClock
#print axioms Writer.flat
#print axioms Writer.pulseEndpoint
#print axioms Writer.originRatio
#print axioms Writer.coordinateDeriv
#print axioms Writer.shiftTest
#print axioms Writer.rectangle
#print axioms Writer.sampled
#print axioms Writer.values

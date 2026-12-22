import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.LinearAlgebra.FiniteDimensional.Basic
import Mathlib.LinearAlgebra.Dimension.Finrank
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace Constraint

variable {X W V : Type*} [AddCommGroup X] [Module ℝ X]
  [AddCommGroup W] [Module ℝ W] [AddCommGroup V] [Module ℝ V]

theorem pressureRank [FiniteDimensional ℝ X] [FiniteDimensional ℝ W]
    (F : X →ₗ[ℝ] W) (P : Submodule ℝ W) (h : P ≤ F.range)
    (d : Module.finrank ℝ X = Module.finrank ℝ P) :
    P = F.range := by
  apply Submodule.eq_of_le_of_finrank_le h
  rw [← d]
  exact LinearMap.finrank_range_le F

theorem normalFlux [FiniteDimensional ℝ X] [FiniteDimensional ℝ W]
    (F : X →ₗ[ℝ] W) (N : W →ₗ[ℝ] V) (h : N.ker ≤ F.range)
    (d : Module.finrank ℝ X = Module.finrank ℝ N.ker) (x : X) :
    N (F x) = 0 := by
  change F x ∈ N.ker
  rw [pressureRank F N.ker h d]
  exact ⟨x,rfl⟩

theorem zeroOnSpan (f : X →ₗ[ℝ] W) (s : Set X)
    (hs : Submodule.span ℝ s = ⊤) (hf : ∀ x ∈ s, f x = 0) : f = 0 := by
  have h : Submodule.span ℝ s ≤ f.ker := Submodule.span_le.mpr hf
  rw [hs] at h
  exact LinearMap.ker_eq_top.mp (top_unique h)

theorem twoSpans (H : X →ₗ[ℝ] X →ₗ[ℝ] W) (s : Set X)
    (hs : Submodule.span ℝ s = ⊤)
    (h : ∀ x ∈ s, ∃ t : Set X, Submodule.span ℝ t = ⊤ ∧ ∀ y ∈ t, H x y = 0) :
    H = 0 := by
  apply zeroOnSpan H s hs
  intro x hx
  obtain ⟨t,ht,hf⟩ := h x hx
  exact zeroOnSpan (H x) t ht hf

theorem pairedRates (L : X →ₗ[ℝ] W) (x y : X) (h : L x = 0) (k : L y = 0) :
    L (x-y) = 0 := by rw [map_sub,h,k,sub_zero]

theorem fourCovectors (B : X →ₗ[ℝ] W) (a b c d : X)
    (hs : Submodule.span ℝ ({a,b,c,d} : Set X) = ⊤)
    (ha : B a = 0) (hb : B b = 0) (hc : B c = 0) (hd : B d = 0) : B = 0 := by
  apply zeroOnSpan B _ hs
  intro x hx
  simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hx
  rcases hx with rfl|rfl|rfl|rfl <;> assumption

theorem cubic (a b : ℝ) :
    2*(a^3-b^3)-3*(a-b)*(a^2+b^2) = -(a-b)^3 := by ring

theorem streamRotation (u v c s : ℝ) (h : c^2+s^2=1) :
    (c*u+s*v)^2+(c*v-s*u)^2 = u^2+v^2 := by
  linear_combination (u^2+v^2)*h

theorem crossFromEdges (a b x y z : ℝ)
    (hx : x=a^2) (hy : y=b^2) (hz : z=(a-b)^2) : 2*a*b=x+y-z := by
  rw [hx,hy,hz]
  ring

theorem pressureChange (a b c : ℝ) :
    (a+b+c)-a=b+c ∧ (a+b+c)-b=a+c ∧ (a+b+c)-c=a+b := by
  constructor
  · ring
  constructor <;> ring

theorem traceReversal (a b c p q r : ℝ)
    (h1 : p=b+c) (h2 : q=a+c) (h3 : r=a+b) :
    a=(q+r-p)/2 ∧ b=(p+r-q)/2 ∧ c=(p+q-r)/2 := by
  constructor
  · linarith
  constructor <;> linarith

theorem weights (d x y z : ℝ) (ha : d > x) (hb : x ≥ y) (hc : y ≥ z)
    (hd : z > -d) :
    let a := (d+z)/2
    let b := (y-z)/2
    let c := (x-y)/2
    let f := (d-x)/2
    0 < a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 < f ∧ a+b+c+f=d ∧
      a+b+c-f=x ∧ a+b-c-f=y ∧ a-b-c-f=z := by
  dsimp
  repeat' apply And.intro
  all_goals linarith

theorem mixedError (a e : ℝ) (h : |a-22661/432| ≤ e) (k : |a-350149/6912| ≤ e) :
    12427/13824 ≤ e := by
  obtain ⟨h1,h2⟩ := abs_le.mp h
  obtain ⟨k1,k2⟩ := abs_le.mp k
  linarith

theorem propagates (H K U V C g w : ℝ) :
    let D := H+2*K
    let X := g*U^2-D*H
    let Y := g*C^2-D*K
    let B := -H*U-w*V
    let E := -D*V+w*U
    let Z := -K*C
    2*(X*K+H*Y+K*Y)-g*(U*B+V*E+2*C*Z) =
    -2*D*(2*H*K+K^2-g*(U^2+V^2+2*C^2)/2) := by
  dsimp
  ring

theorem sameEnergyRate (H K U V w : ℝ) :
    U*(-H*U-w*V)+V*(-(H+2*K)*V+w*U) =
       -H*U^2-(H+2*K)*V^2 := by ring

theorem differentJerk (H U V w g : ℝ) :
    2*g*U*(-H*U+w*V)-2*g*U*(-H*U-w*V)=4*g*U*w*V := by ring

theorem echoTiming (p q : ℝ)
    (hp : p ≤ 40805171470/1000000000000)
    (hq : 40805811368/1000000000000 ≤ q) :
    p+3/10000000 < 4080549/100000000 ∧ 4080549/100000000 < q-3/10000000 := by
  constructor <;> linarith

theorem echoFrequency (p q : ℝ) (h : 59110369/1000000000000 ≤ p-q) :
    q+29/1000000 < p-29/1000000 := by linarith

end Constraint

#print axioms Constraint.pressureRank
#print axioms Constraint.normalFlux
#print axioms Constraint.zeroOnSpan
#print axioms Constraint.twoSpans
#print axioms Constraint.pairedRates
#print axioms Constraint.fourCovectors
#print axioms Constraint.cubic
#print axioms Constraint.streamRotation
#print axioms Constraint.crossFromEdges
#print axioms Constraint.pressureChange
#print axioms Constraint.traceReversal
#print axioms Constraint.weights
#print axioms Constraint.mixedError
#print axioms Constraint.propagates
#print axioms Constraint.sameEnergyRate
#print axioms Constraint.differentJerk
#print axioms Constraint.echoTiming
#print axioms Constraint.echoFrequency

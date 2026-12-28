import Mathlib.Analysis.Matrix.Order
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

namespace Switch323
open Matrix
open scoped ComplexOrder
noncomputable section

variable {R : Type} [Ring R]

def br (a b : R) := a*b-b*a

structure Box (R : Type) where
  u : R
  v : R
  w : R
  z : R

def step (f h : R) (b : Box R) : Box R :=
  ⟨br f b.u + b.w - b.v, f*b.v - b.v*h + b.z - b.u,
    h*b.w - b.w*f + b.u - b.z, br h b.z + b.v - b.w⟩

def pair (a b : R) : Box R := ⟨a,0,0,b⟩

theorem step_one (f h a b : R) :
    (step f h (pair a b)).u = br f a := by simp [step,pair]

theorem step_two (f h a b : R) :
    (step f h (step f h (pair a b))).u = br f (br f a) - 2 * (b-a) := by
  simp only [step,pair,br]
  noncomm_ring

theorem step_three (f h r : R) :
    (step f h (step f h (step f h (pair 0 r)))).u = -3 * br (f+h) r := by
  simp only [step,pair,br]
  noncomm_ring

theorem first_diagonal (f h a : R) (ha : br f a = 0) :
    step f h (pair a a) = pair 0 (br h a) := by
  simp [step,pair,ha]

theorem matching_three (f h a : R) (ha : br f a = 0) :
    (step f h (step f h (step f h (pair a a)))).u = -2 * br h a := by
  rw [first_diagonal _ _ _ ha,step_two]
  simp [br]

theorem matching_four (f h a : R) (ha : br f a = 0) :
    (step f h (step f h (step f h (step f h (pair a a))))).u =
    -3 * br (f+h) (br h a) := by
  rw [first_diagonal _ _ _ ha,step_three]

theorem frozen (f h a : R) (ha : br f a = 0) (hb : br h a = 0) :
    step f h (pair a a) = pair 0 0 := by rw [first_diagonal _ _ _ ha,hb]

variable {ι : Type} [Fintype ι] [DecidableEq ι]
local notation "Mat" => Matrix ι ι ℂ

theorem energy (k u ρ : Mat) (h : k*u = u*k) (hu : uᴴ*u = 1) :
    trace (k * (u*ρ*uᴴ)) = trace (k*ρ) := by
  rw [← mul_assoc,← mul_assoc,h, mul_assoc u k ρ, trace_mul_cycle, hu,one_mul]

theorem trace_swap (a h c : Mat) :
    trace (a * br h c) = trace ((a*h-h*a)*c) := by
  unfold br
  rw [mul_sub,sub_mul,trace_sub,trace_sub,← mul_assoc,← mul_assoc,trace_mul_cycle a c h]

theorem double_zero (a h : Mat) (ha : aᴴ=a) (hh : hᴴ=h)
    (hz : trace (a * br h (br h a)) = 0) : br h a = 0 := by
  rw [trace_swap] at hz
  apply trace_conjTranspose_mul_self_eq_zero_iff.mp
  have he : (br h a)ᴴ = a*h-h*a := by
    unfold br
    rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_mul,ha,hh]
  rw [he]
  exact hz

theorem tested_limit (a f h : Mat) (ha : aᴴ=a) (hh : hᴴ=h)
    (hf : br f a = 0)
    (hz : trace (a * br (f+h) (br h a)) = 0) : br h a = 0 := by
  apply double_zero a h ha hh
  rw [trace_swap] at hz ⊢
  have hu : a*(f+h)-(f+h)*a = a*h-h*a := by
    have he : f*a=a*f := sub_eq_zero.mp hf
    rw [mul_add,add_mul,he]
    abel
  rwa [hu] at hz

omit [DecidableEq ι] in
theorem block_balance (f h s y z : Mat) (x : ℂ)
    (he : trace (f*y)+trace (h*z)+x = trace (f*s)) :
    trace (f*(y-s))+trace (h*z) = -x := by
  rw [mul_sub,trace_sub,← he]
  ring

theorem measured_uniqueness {V W : Type}
    [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
    (L : V →ₗ[ℝ] W) (a b : V) (h : L.ker = ⊥) (ha : L a=L b) :
    a=b := (LinearMap.ker_eq_bot.mp h) ha

theorem stability (s e r x y : ℝ) (h : e<s)
    (hl : s*y ≤ r+e*(x+y)) : y ≤ (r+e*x)/(s-e) := by
  apply (le_div_iff₀ (sub_pos.mpr h)).mpr
  nlinarith

theorem extract_second {V : Type} [AddCommGroup V] [Module ℝ V]
    (a b c d : V) (t : ℝ) :
    (a + t • b + t^2 • c + t^3 • d) -
    (a + (2*t) • b + (2*t)^2 • c + (2*t)^3 • d)
        = (-t) • b - (3*t^2) • c - (7*t^3) • d := by module

omit [Fintype ι] [DecidableEq ι] in
theorem two_times (e c : Mat)
    (hu : e = (-3/2 : ℂ) • c) :
    (-1/2 : ℂ) • e - (3/8 : ℂ) • c = (3/8 : ℂ) • c := by
  rw [hu]
  module

theorem rank_cost (d : ℕ) (hd : 2 ≤ d) : d*d < 2*d*d-1 := by
  have he : 4 ≤ d*d := by nlinarith
  rw [mul_assoc]
  omega

theorem aligned (f h : R) : br f (-h) = br h f := by
  simp only [br]
  noncomm_ring


end

#print axioms step_one
#print axioms step_two
#print axioms step_three
#print axioms first_diagonal
#print axioms matching_three
#print axioms matching_four
#print axioms frozen
#print axioms energy
#print axioms trace_swap
#print axioms double_zero
#print axioms tested_limit
#print axioms block_balance
#print axioms measured_uniqueness
#print axioms stability
#print axioms extract_second
#print axioms two_times
#print axioms rank_cost
#print axioms aligned

end Switch323

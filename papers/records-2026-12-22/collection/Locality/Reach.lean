import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

/-!
Block bounds for two freshly prepared inputs. c is the blind fraction.
Conditional on each preparation, the total mean is c*u + (1-c)*v.
-/

namespace Reach

open Finset

theorem centered {X : Type*} [Fintype X] (w a : X → ℝ) (u m : ℝ)
    (mean : ∑ i, w i * (a i - u) = 0) :
    (∑ i, w i * (a i - m)^2) =
      (∑ i, w i * (a i - u)^2) + (∑ i, w i) * (u-m)^2 := by
  calc
    _ = ∑ i, (w i * (a i-u)^2 + w i * (a i-u)*(2*(u-m)) + w i * (u-m)^2) := by
      refine sum_congr rfl (fun i _ => ?_)
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, ← sum_mul, ← sum_mul, mean]
      ring

theorem block_identity {m c u v : ℝ} (h : m = c*u + (1-c)*v) :
    (1-c) * (c*(u-m)^2 + (1-c)*(v-m)^2) = c*(m-u)^2 := by
  rw [h]
  ring

theorem two_inputs {c u w m n v z signal leak : ℝ}
    (hm : m = c*u + (1-c)*v) (hn : n = c*w + (1-c)*z)
    (hc : c ≤ 1) (h : 0 ≤ c)
    (hi : signal ≤ m) (lo : n ≤ -signal) (hu : u-w ≤ 2*leak)
    (hv : v ≤ 1) (hz : -1 ≤ z) :
    signal ≤ c*leak + (1-c) := by
  have p := mul_le_mul_of_nonneg_left hu h
  have q := mul_le_mul_of_nonneg_left (show v-z ≤ 2 by linarith) (sub_nonneg.mpr hc)
  linarith

theorem variance_test {c u w m n v z signal leak D : ℝ}
    (hm : m = c*u + (1-c)*v) (hn : n = c*w + (1-c)*z)
    (hc : c ≤ 1) (h : 0 ≤ c)
    (hi : signal ≤ m) (lo : n ≤ -signal) (hu : u-w ≤ 2*leak)
    (hp : leak ≤ signal)
    (hD : c*(u-m)^2 + (1-c)*(v-m)^2 ≤ D)
    (hE : c*(w-n)^2 + (1-c)*(z-n)^2 ≤ D) :
    c*(signal-leak)^2 ≤ (1-c)*D := by
  have arg : signal-leak ≤ m-u ∨ signal-leak ≤ w-n := by
    by_cases e : signal-leak ≤ m-u
    · exact Or.inl e
    · exact Or.inr (by linarith)
  rcases arg with pos | neg
  · apply le_trans _ (mul_le_mul_of_nonneg_left hD (sub_nonneg.mpr hc))
    rw [block_identity hm]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sub_nonneg.mpr hp) pos 2) h
  · apply le_trans _ (mul_le_mul_of_nonneg_left hE (sub_nonneg.mpr hc))
    rw [block_identity hn, ← neg_sq (n-w), neg_sub]
    exact mul_le_mul_of_nonneg_left (pow_le_pow_left₀ (sub_nonneg.mpr hp) neg 2) h

theorem test_gap {p q m n t d : ℝ}
    (hu : p-m ≤ t) (hv : n-q ≤ t) (h : m-n ≤ d) :
    (p-q-d)/2 ≤ t := by linarith

theorem agreement_contrast (f g : ℝ) :
    ((17/25:ℝ)*f + g/2) - (1/5*f + g/2) = 12/25*f := by ring

theorem score_window {f : ℝ} (hf : (98509/100000 : ℝ) ≤ f) :
    (7364216/10000000 : ℝ) ≤ 1/2 + (6/25)*f := by linarith

theorem leak_min {p m s a b d l : ℝ}
    (ha : 4/5-p ≤ d) (hb : m-1/5 ≤ d)
    (hc : p-s ≤ a) (he : s-m ≤ b) (ht : a+b ≤ l)
    (hs : 3/5 ≤ s) (hn : 0 ≤ a) :
    (3/5-2*d ≤ l) ∧ (2/5-d ≤ l) := by constructor <;> linarith

theorem separation {p q d : ℝ} (hp : 3/5-d ≤ p)
    (hq : q ≤ 1/5+d) (hd : d < 1/5) : q < p := by linarith

end Reach

#print axioms Reach.centered
#print axioms Reach.block_identity
#print axioms Reach.two_inputs
#print axioms Reach.variance_test
#print axioms Reach.test_gap
#print axioms Reach.agreement_contrast
#print axioms Reach.score_window
#print axioms Reach.leak_min
#print axioms Reach.separation

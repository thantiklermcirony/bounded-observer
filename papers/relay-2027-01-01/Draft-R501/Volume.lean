import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum


namespace Volume501

def mass : List ℝ → ℝ
  | [] => 0
  | x :: xs => x + mass xs

def loss : List ℝ → ℝ
  | [] => 0
  | x :: xs => x * (1-x) + loss xs

theorem integerLoss (xs : List ℝ) (h : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1) (m : ℤ) :
    (mass xs - m)*(1 - (mass xs - m)) ≤ loss xs := by
  induction xs generalizing m with
  | nil =>
    simp only [mass, loss]
    rcases le_or_gt 0 m with hm | hm
    · have hm' : (0 : ℝ) ≤ m := by exact_mod_cast hm
      nlinarith [sq_nonneg (m : ℝ)]
    · have hm' : (m : ℝ) ≤ -1 := by exact_mod_cast (show m ≤ -1 by omega)
      nlinarith [mul_nonneg (show 0 ≤ -(m : ℝ) by linarith) (show 0 ≤ -(m : ℝ)-1 by linarith)]
  | cons x xs ih =>
    have hx := h x (by simp)
    have ht : ∀ y ∈ xs, 0 ≤ y ∧ y ≤ 1 := fun y hy => h y (by simp [hy])
    simp only [mass,loss]
    rcases le_total (m : ℝ) (mass xs) with hm | hm
    · nlinarith [ih ht m, mul_nonneg hx.1 (sub_nonneg.mpr hm)]
    · have prev := ih ht (m-1)
      push_cast at prev
      nlinarith [mul_nonneg (sub_nonneg.mpr hx.2) (sub_nonneg.mpr hm)]

theorem equalLoss (xs : List ℝ) (c : ℝ) :
    loss xs ≤ (1-2*c)*mass xs + xs.length*c^2 := by
  induction xs with
  | nil => simp [mass, loss]
  | cons x xs ih =>
    simp only [mass,loss,List.length_cons]
    push_cast
    nlinarith [sq_nonneg (x-c)]

theorem upper (xs : List ℝ) (h : ∀ x ∈ xs, 0 ≤ x ∧ x ≤ 1)
    (m : ℤ) (k rho v : ℝ) (hv : k*v = k*(1-rho^2)-8*loss xs) :
    k*v ≤ k*(1-rho^2)-8*(mass xs - m)*(1 - (mass xs - m)) := by
  linarith [integerLoss xs h m]

theorem lower (xs : List ℝ) (k u rho v c : ℝ) (hk : 0 < k)
    (hu : u ≤ 1) (hn : 2*(xs.length : ℝ) = k*(1-u))
    (hs : 4*mass xs = k*(1-rho)) (hc : 2*(1-u)*c = 1-rho)
    (hv : k*v = k*(1-rho^2)-8*loss xs) :
    u*(1-rho)^2 ≤ (1-u)*v := by
  have bound : k*(u*(1-rho)^2) ≤ k*((1-u)*v) := by
    have h1 := mul_le_mul_of_nonneg_left (equalLoss xs c) (sub_nonneg.mpr hu)
    have h2 := congrArg (fun t : ℝ => t*(1-u)*(1-2*c)) hs
    have h3 := congrArg (fun t : ℝ => t*(1-u)*c^2) hn
    have h4 := congrArg (fun t : ℝ => t*(1-u)) hv
    have h6 := congrArg (fun t : ℝ => k*t^2) hc
    have h7 := congrArg (fun t : ℝ => k*t*(1-rho)) hc
    linarith only [h1,h2,h3,h4,h6,h7]
  exact le_of_mul_le_mul_left bound hk

theorem rigid (u rho v : ℝ) (hu : 0 < u)
    (hl : u*(1-rho)^2 ≤ (1-u)*v) (hv : v = 0) : rho = 1 := by
  by_contra bad
  have pos := mul_pos hu (sq_pos_of_ne_zero (show 1-rho ≠ 0 by exact sub_ne_zero.mpr (Ne.symm bad)))
  rw [hv] at hl
  linarith

end Volume501

#print axioms Volume501.integerLoss
#print axioms Volume501.equalLoss
#print axioms Volume501.upper
#print axioms Volume501.lower
#print axioms Volume501.rigid

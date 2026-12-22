import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.GCongr
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing

namespace ObserverTrace

theorem ordered {R : Type*} [Ring R] (f b g s : R)
    (h : f * b = b * f) :
    f*g*f - b*b*s = f*g*(f-b) + b*f*(g-s) + b*(f-b)*s +
      f*(g*b-b*g) := by
  rw [mul_sub b f b, ← h]
  noncomm_ring

theorem split_gate {R : Type*} [Ring R] (f b g s : R)
    (h : f * b = b * f) (v : g * b = b * g) :
    f*g*f - b*b*s = f*g*(f-b) + b*f*(g-s) + b*(f-b)*s := by
  simpa only [v, sub_self, mul_zero, add_zero] using ordered f b g s h

theorem recoil (p x u a b : ℝ) :
    -p*a*((x+u)^2-u^2)/2 + (p+b)*a*x^2/2 =
    -p*a*x*u + b*a*x^2/2 := by ring

theorem growth (x y e : ℝ) (he : x^2+y^2 ≤ 2*e) :
    2.62*x*y+0.904*y^2+0.00363*e ≤ 3.7*e := by
  nlinarith [sq_nonneg (x-0.71*y), sq_nonneg (x-0.7*y), sq_nonneg y]

theorem input_scale (x : ℝ) (h : 0.0009 ≤ |x|) :
    0.00000081 ≤ x^2 := by
  have l : (0.0009:ℝ)^2 ≤ |x|^2 := by gcongr
  rw [sq_abs] at l
  linarith

theorem light (a m q : ℝ) (h : 0.00000081 ≤ a)
    (hm : m ≤ 1.0003^2*a)
    (hq : 0.00468*a - 0.000000000017 ≤ -q) :
    0.000000000001 ≤ -q - 0.00465*m := by linarith

theorem heavy (a m q : ℝ) (h : 0.00000081 ≤ a)
    (hm : 0.9997^2*a ≤ m)
    (hq : -q ≤ 0.00462*a + 0.000000000017) :
    -q - 0.00465*m ≤ -0.000000000001 := by linarith

theorem register (e d : ℝ) (he : 0 ≤ e) (hd : 0 ≤ d)
    (he' : e ≤ 0.00555) (hd' : d ≤ 0.001365) :
    (e+d)^2 < 0.000048 := by
  have h : (e+d)^2 ≤ (0.00555+0.001365:ℝ)^2 := by gcongr
  linarith

theorem cells (t f : ℝ) (ht : t ≤ 0.000006125)
    (hf : f ≤ 0.00003058) :
    t+f ≤ 0.00004 := by linarith

theorem distributed (e d : ℝ) (he : 0 ≤ e) (hd : 0 ≤ d)
    (he' : e ≤ 0.00004) (hd' : d ≤ 0.00329) :
    (e+d)^2 < 0.000012 := by
  have h : (e+d)^2 ≤ (0.00004+0.00329:ℝ)^2 := by gcongr
  linarith

#print axioms ordered
#print axioms split_gate
#print axioms recoil
#print axioms growth
#print axioms input_scale
#print axioms light
#print axioms heavy
#print axioms register
#print axioms cells
#print axioms distributed
end ObserverTrace

namespace ObserverTrace

theorem survives (r t l : ℝ) (hr : 0 ≤ r) (ht : 0 ≤ t) (hl : 0 ≤ l)
    (hr' : r ≤ 0.00004+0.00329) (ht' : t ≤ 20) (hl' : l ≤ 0.0003) :
    (r+t*l)^2 < 0.0001 := by
  have u : (r+t*l)^2 ≤ ((0.00004+0.00329)+20*0.0003:ℝ)^2 := by gcongr
  linarith

theorem survives_shared (r t l : ℝ) (hr : 0 ≤ r) (ht : 0 ≤ t) (hl : 0 ≤ l)
    (hr' : r ≤ 0.00555+0.001365) (ht' : t ≤ 4) (hl' : l ≤ 0.0003) :
    (r+t*l)^2 < 0.0001 := by
  have u : (r+t*l)^2 ≤ ((0.00555+0.001365)+4*0.0003:ℝ)^2 := by gcongr
  linarith

#print axioms survives
#print axioms survives_shared
end ObserverTrace

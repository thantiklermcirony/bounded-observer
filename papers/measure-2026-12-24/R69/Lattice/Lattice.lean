import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset

namespace WindingPacket

variable {ι : Type*} [Fintype ι]

theorem schurIdentity (a x : ℝ) (c y : ι → ℝ) (m : ι → ι → ℝ)
    (ha : 0 < a) :
    a*x^2 + 2*x*(∑ i, c i*y i) + (∑ i, ∑ j, m i j*y i*y j) =
    a*(x+(∑ i, c i*y i)/a)^2 +
      (∑ i, ∑ j, (m i j - c i*c j/a)*y i*y j) := by
  have sub : (∑ i, ∑ j, (m i j - c i*c j/a)*y i*y j) =
      (∑ i, ∑ j, m i j*y i*y j) - (∑ i, c i*y i)^2/a := by
    simp only [pow_two, Finset.sum_mul, Finset.mul_sum, div_eq_mul_inv,
      ← Finset.sum_sub_distrib]
    apply Finset.sum_congr rfl
    intro i _
    apply Finset.sum_congr rfl
    intro j _
    ring
  rw [sub]
  field_simp
  ring

theorem schurFloor (a x s : ℝ) (ha : 0<a) (hs : 0≤s) :
    0 ≤ a*x^2+s := add_nonneg (mul_nonneg ha.le (sq_nonneg _)) hs

theorem tailExpansion (r d u : ℝ) (hr : 0 ≤ r) (hd : r ≤ d+u) :
    r^2 ≤ d^2+2*d*u+u^2 := by nlinarith

theorem receiverTrace (p₀ p₁ p₂ d₀ d₁ d₂ D e : ℝ)
    (h₀ : p₀ ≤ d₀+e) (h₁ : p₁ ≤ d₁+e) (h₂ : p₂ ≤ d₂+e)
    (ht : d₀+d₁+d₂ ≤ D) : (p₀+p₁+p₂)/3 ≤ D/3+e := by linarith

theorem balance (x y u v : ℝ) :
    (x*v-y*u) + (-v)*x + y*u=0 ∧ (-v)*y + y*v=0 := by
  constructor <;> ring

theorem calibratedRate (a b c : ℝ) (h : 0<a+b+c) :
    (2*a/(a+b+c)+2*b/(a+b+c)+2*c/(a+b+c))/3 = 2/3 := by
  field_simp

theorem overlapLoss (x : ℝ) :
    1-x^2 ≤ 2*(1-x) := by nlinarith [sq_nonneg (1-x)]

theorem ageRate (f g a : ℝ) (hf : 0<f) (hg : 0<g) (ha : 0<a) :
    (2*a/g-a/f)/((1/f+1/g)/a)=a^2*(2*f-g)/(f+g) := by
  field_simp
  ring

theorem rationalizedRate (f g a : ℝ)
    (hf : 0<f) (hg : 0<g)
    (h₁ : f^2=1+a^2) (h₂ : g^2=1+4*a^2) :
    a^2*(2*f-g)/(f+g) = 3*a^2/((f+g)*(2*f+g)) := by
  field_simp
  linear_combination a^2*(4*h₁-h₂)

theorem jointFloor (a p e q : ℝ)
    (ha : 990485/1000000 ≤ a) (hp : 999571/1000000 ≤ p)
    (he : e ≤ 602/100000000) (hq : a*p-e ≤ q) :
    99005/100000 < q := by
  nlinarith [mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr hp)]

theorem needThree (s d e : ℝ)
    (he : e ≤ 602/100000000) (hs : s ≤ d/3+e) (hgoal : 99/100 ≤ s) :
    2 < d := by linarith

theorem doubleArc (x y m : ℝ) (hx : |x| ≤ m) (hy : |y| ≤ m) :
    |x+y| ≤ 2*m := by
  rw [abs_le] at hx hy ⊢
  constructor <;> linarith

end WindingPacket

#print axioms WindingPacket.schurIdentity
#print axioms WindingPacket.schurFloor
#print axioms WindingPacket.tailExpansion
#print axioms WindingPacket.receiverTrace
#print axioms WindingPacket.balance
#print axioms WindingPacket.calibratedRate
#print axioms WindingPacket.overlapLoss
#print axioms WindingPacket.ageRate
#print axioms WindingPacket.rationalizedRate
#print axioms WindingPacket.jointFloor
#print axioms WindingPacket.needThree
#print axioms WindingPacket.doubleArc

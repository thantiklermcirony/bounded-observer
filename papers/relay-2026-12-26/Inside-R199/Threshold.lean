import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp

namespace Threshold

theorem charged {S b c t : ℝ} (ht : 0 < t) (curved : b^2 < c) :
    (S+b*t)^2 < S^2+2*S*b*t+c*t^2 := by
  nlinarith [mul_pos (sub_pos.mpr curved) (pow_pos ht 2)]

theorem neutral {l q : ℝ} (qpos : 0 < q) (costly : q < l) : q^2/l < l := by
  rw [div_lt_iff₀ (by linarith : 0 < l)]
  nlinarith

theorem finite {m R S q l : ℝ} (rm : 0 < R) (qs : 0 < q)
    (ls : 0 < l) (_ss : 0 < S) (mass : S^2=m^2+R^2)
    (soft : R*q ≤ S*l) (pair : R*l ≤ S*q) :
    R^2*(q^2-l^2) ≤ m^2*l^2 ∧ R^2*(l^2-q^2) ≤ m^2*q^2 := by
  have a := mul_self_le_mul_self (mul_pos rm qs).le soft
  have b := mul_self_le_mul_self (mul_pos rm ls).le pair
  rw [show S*l*(S*l)=S^2*l^2 by ring,mass] at a
  rw [show S*q*(S*q)=S^2*q^2 by ring,mass] at b
  constructor <;> linarith

theorem bounded {d k : ℝ} (k0 : 0 ≤ k)
    (all : ∀ R : ℝ, 0 < R → R^2*d ≤ k) : d ≤ 0 := by
  by_contra! pos
  have kp : 0 ≤ k/d := div_nonneg k0 pos.le
  have h := all (k/d+1) (by linarith)
  have huge : k/d < (k/d+1)^2 := by nlinarith [sq_nonneg (k/d)]
  rw [div_lt_iff₀ pos] at huge
  linarith

theorem common {m q l : ℝ} (q0 : 0 < q) (l0 : 0 < l)
    (all : ∀ R : ℝ, 0 < R → ∃ S : ℝ, 0 < S ∧ S^2=m^2+R^2 ∧ R*q ≤ S*l ∧ R*l ≤ S*q) :
    l = q := by
  have win : ∀ R : ℝ, 0 < R →
      R^2*(q^2-l^2) ≤ m^2*l^2 ∧ R^2*(l^2-q^2) ≤ m^2*q^2 := by
    intro R h
    obtain ⟨S,hs,hf,ha,hb⟩ := all R h
    exact finite h q0 l0 hs hf ha hb
  have a := bounded (mul_nonneg (sq_nonneg m) (sq_nonneg l)) (fun R h => (win R h).1)
  have b := bounded (mul_nonneg (sq_nonneg m) (sq_nonneg q)) (fun R h => (win R h).2)
  nlinarith

theorem readings {r a d h A B C Z U W e t : ℝ}
    (rpos : 0 < r) (apos : 0 < a)
    (charged : r*d+U-e ≤ A) (before : B ≤ (r-a)*d+W+e)
    (increment : A-B ≤ a*h)
    (first : A ≤ r*d+U+e) (second : C ≤ r*d+U+e)
    (neutralLow : 2*r*h-t ≤ Z) (compose : Z ≤ A+C) :
    (U-W-2*e)/a ≤ h-d ∧ h-d ≤ (U+e+t/2)/r := by
  rw [div_le_iff₀ apos,le_div_iff₀ rpos]
  constructor <;> linarith

#print axioms charged
#print axioms neutral
#print axioms finite
#print axioms bounded
#print axioms common
#print axioms readings
end Threshold

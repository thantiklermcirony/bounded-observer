import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/- Sector arithmetic and finite probability guarantees. The continuum
   dynamics, chosen quantization and analytic tail estimates are external. -/
namespace Meter
open Finset

theorem target_det (B W c D : ℝ) (hc : c^2=B*(B+W)/4-D) :
    (B/2+W/4+c)*(B/2+W/4-c)-(-W/4)^2=D := by
  linear_combination -hc

theorem sectors (B W c d n : ℝ) :
    (B/2+W/4+c)*n^2+(B/2+W/4-c)*n^2+2*(-W/4)*n*n+2*d*n^2
      = (B+2*d)*n^2 ∧
    (B/2+W/4+c)*n^2+(B/2+W/4-c)*(-n)^2+2*(-W/4)*n*(-n)+2*d*n^2
      = (B+2*d+W)*n^2 := by
  constructor <;> ring

theorem two_records (x y r s : ℝ) (flat : x^2+y^2+r^2+s^2=1) :
    ((1-x)^2+y^2+r^2+s^2)/4=(1-x)/2 ∧
    ((1+x)^2+y^2+r^2+s^2)/4=(1+x)/2 := by
  constructor <;> linear_combination flat/4

theorem calibration (x p a : ℝ) (h : x*(p^2+a^2)=p^2-a^2) :
    (1-x)/2*(p^2+a^2)=a^2 := by
  linear_combination -h/2

theorem injective (p q a y : ℝ) (hp : 0 < p) (hq : 0 < q) (ha : 0 < a)
    (f : y*(p^2+a^2)=a^2) (g : y*(q^2+a^2)=a^2) : p=q := by
  have t : y ≠ 0 := by
    intro r
    rw [r,zero_mul] at f
    nlinarith
  have h := mul_left_cancel₀ t (f.trans g.symm)
  nlinarith

theorem scale_gap (A B X Y : ℝ) (hA : 1/4 < A) (hB : B ≤ 1)
    (hX : 0 < X) (hY : 4*X ≤ Y) :
    B*(X+A)<A*(Y+B) := by
  have u:=mul_pos (show 0<4*A-B by linarith) hX
  have v:=mul_le_mul_of_nonneg_left hY (show 0 ≤ A by linarith)
  nlinarith only [u,v]

theorem base (s t p r : ℝ) (hs : 84/100 ≤ s) (ht : t ≤ 119/100)
    (hp : 0 ≤ p) (eq : 2*p*(s+t)=s) (cut : p-r ≤ 1/400) :
    204/1000 ≤ r := by
  by_contra z
  have u:=mul_nonneg (show 0 ≤ 413/1000-2*p by linarith) (show 0 ≤ s-84/100 by linarith)
  have v:=mul_le_mul_of_nonneg_left ht hp
  nlinarith only [u,v,eq,z,cut]

theorem scaled (s t p r : ℝ) (hs : s ≤ 1) (ht : 259/100 ≤ t)
    (hp : 0 ≤ p) (hu : p ≤ 1/2) (eq : 2*p*(s+t)=s)
    (cut : r-p ≤ 1/400) : r ≤ 142/1000 := by
  by_contra z
  have u:=mul_nonneg (show 0 ≤ 1-2*p by linarith) (show 0 ≤ 1-s by linarith)
  have v:=mul_le_mul_of_nonneg_left ht hp
  nlinarith only [u,v,eq,z,cut]

theorem separate {ι κ : Type} [Fintype ι] [Fintype κ]
    (a r : ι → ℝ) (b t : κ → ℝ)
    (ha : ∀ i, 0 ≤ a i) (hb : ∀ i, 0 ≤ b i)
    (p : ∑ i, a i = 1) (q : ∑ i, b i = 1)
    (u : ∀ i, 204/1000 ≤ r i) (v : ∀ i, t i ≤ 142/1000) :
    62/1000 ≤ (∑ i, a i*r i)-(∑ i, b i*t i) := by
  have h : ∑ i, a i*(204/1000) ≤ ∑ i, a i*r i :=
    sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (u i) (ha i))
  have g : ∑ i, b i*t i ≤ ∑ i, b i*(142/1000) :=
    sum_le_sum (fun i _ => mul_le_mul_of_nonneg_left (v i) (hb i))
  rw [← sum_mul,p] at h
  rw [← sum_mul,q] at g
  linarith

#print axioms target_det
#print axioms sectors
#print axioms two_records
#print axioms calibration
#print axioms injective
#print axioms scale_gap
#print axioms base
#print axioms scaled
#print axioms separate
end Meter

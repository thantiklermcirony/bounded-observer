import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Basic.Real.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

import Mathlib.Tactic.NormNum
open Finset
namespace Record295
noncomputable section
set_option maxHeartbeats 1000000

def t2 (x : ℝ) : ℝ := 2*x^2-1
def t3 (x : ℝ) : ℝ := 4*x^3-3*x
def t4 (x : ℝ) : ℝ := 8*x^4-8*x^2+1
def t6 (x : ℝ) : ℝ := 32*x^6-48*x^4+18*x^2-1
def s (b : ℝ) : ℝ := 3/(4*b)+1/(4*(1+b))
def d (b : ℝ) : ℝ := -(3/b^2+1/(1+b)^2)/(16*b)
def c2 (b : ℝ) : ℝ := (s b-t2 b*d b)/2
def c1 (b : ℝ) : ℝ := 1/2-d b/4
def c3 (b : ℝ) : ℝ := d b/4
def c0 (b : ℝ) : ℝ := 1/2-c2 b
def q (b x : ℝ) : ℝ := c0 b + c1 b*t2 x + c2 b*t4 x + c3 b*t6 x
def rem (b x : ℝ) : ℝ :=
  8*b^3*x+6*b^3+4*b^2*x^2+16*b^2*x+12*b^2+6*b*x^2+12*b*x+6*b+3*x^2+3*x

theorem factor (b x : ℝ) (hb : 0 < b) :
    q b x-t3 x=x*(1-x)*(x-b)^2*rem b x/(2*b^3*(1+b)^2) := by
  have h : 0 < 1+b := by linarith
  unfold q c0 c1 c3 c2 s d t2 t3 t4 t6
  unfold rem
  field_simp
  ring

theorem majorant (b x : ℝ) (hb : 0 < b) (hx : 0 ≤ x) (hu : x ≤ 1) :
    t3 x ≤ q b x := by
  rw [← sub_nonneg, factor b x hb]
  have h : 0 ≤ 1-x := by linarith
  unfold rem
  positivity

theorem signs (b : ℝ) (hb : 0 < b) (hv : 0 ≤ t2 b) :
    0 < c1 b ∧ 0 < c2 b ∧ c3 b < 0 := by
  have hs : 0 < s b := by unfold s; positivity
  have hd : d b < 0 := by
    unfold d
    rw [neg_div]
    exact neg_neg_of_pos (by positivity)
  unfold c1 c2 c3
  have h := mul_nonpos_of_nonneg_of_nonpos hv hd.le
  constructor
  · linarith
  constructor <;> linarith

theorem three_contacts (b : ℝ) (hb : 0 < b) :
    q b 0=t3 0 ∧ q b b=t3 b ∧ q b 1=t3 1 := by
  have z := factor b 0 hb
  have y := factor b b hb
  have x := factor b 1 hb
  simp at z y x
  exact ⟨sub_eq_zero.mp z,sub_eq_zero.mp y,sub_eq_zero.mp x⟩

theorem finite_moments {ι : Type*} (l : Finset ι) (x w : ι → ℝ)
    (b t : ℝ) (hb : 0 < b) (hv : 0 ≤ t2 b)
    (xx : ∀ i ∈ l, 0 ≤ x i ∧ x i ≤ 1)
    (hw : ∀ i ∈ l, 0 ≤ w i) (hs : ∑ i ∈ l, w i=1)
    (h1 : ∑ i ∈ l, w i*t2 (x i) ≤ t)
    (h2 : ∑ i ∈ l, w i*t4 (x i) ≤ t)
    (h3 : -t ≤ ∑ i ∈ l, w i*t6 (x i)) :
    ∑ i ∈ l, w i*t3 (x i) ≤ c0 b+(c1 b+c2 b-c3 b)*t := by
  obtain ⟨a,u,v⟩ := signs b hb hv
  have hq : ∑ i ∈ l, w i*q b (x i) =
      c0 b*(∑ i ∈ l, w i)+c1 b*(∑ i ∈ l, w i*t2 (x i))+
      c2 b*(∑ i ∈ l, w i*t4 (x i))+c3 b*(∑ i ∈ l, w i*t6 (x i)) := by
    simp only [mul_sum, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    unfold q
    ring
  calc
    _ ≤ ∑ i ∈ l, w i*q b (x i) := by
      exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_left
        (majorant b (x i) hb (xx i hi).1 (xx i hi).2) (hw i hi)
    _ ≤ _ := by
      rw [hq,hs]
      linarith [mul_le_mul_of_nonneg_left h1 a.le,mul_le_mul_of_nonneg_left h2 u.le,
        mul_le_mul_of_nonpos_left h3 v.le]

theorem four_tests (y m t g : ℝ) (hu : y ≤ -g + m*t)
    (hl : -t ≤ y) : g ≤ (1+m)*t := by linarith

theorem weighted_square (a b x y : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    (a*x+b*y)^2 ≤ (a+b)*(a*x^2+b*y^2) := by
  nlinarith [mul_nonneg (mul_nonneg ha hb) (sq_nonneg (x-y))]

theorem finite_weighted_floor {ι : Type*} (l : Finset ι) (x w : ι → ℝ)
    (t : ℝ) (hw : ∀ i ∈ l, 0 ≤ w i) (hs : ∑ i ∈ l, w i=1)
    (ht : 0 ≤ t) (hl : t ≤ ∑ i ∈ l, w i*x i) :
    t^2 ≤ ∑ i ∈ l, w i*(x i)^2 := by
  have h : 0 ≤ ∑ i ∈ l, w i*((x i)^2-2*t*x i+t^2) := by
    apply sum_nonneg
    intro i hi
    exact mul_nonneg (hw i hi) (by nlinarith [sq_nonneg (x i-t)])
  have he : ∑ i ∈ l, w i*((x i)^2-2*t*x i+t^2) =
      (∑ i ∈ l, w i*(x i)^2)-2*t*(∑ i ∈ l, w i*x i)+t^2*(∑ i ∈ l, w i) := by
    simp only [mul_sum, ← sum_add_distrib, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    ring
  rw [he,hs] at h
  nlinarith [mul_le_mul_of_nonneg_left hl ht]

theorem minimax_poly (t : ℝ) :
    (1+4*t-13*t^2)^2-2*(1-t)^3*(1-3*t)^2 =
    (2*t-1)*(1+t)*(9*t^3+47*t^2-25*t+1) := by ring

theorem root_unique (x y : ℝ) (ha : 0 ≤ x) (hb : x<y) (hc : y ≤ 1/10) :
    9*y^3+47*y^2-25*y+1 < 9*x^3+47*x^2-25*x+1 := by
  have h1 : (9*(y^2+y*x+x^2)+47*(y+x)-25) < 0 := by
    nlinarith [mul_nonneg ha (sub_nonneg.mpr hb.le),
      mul_nonneg (show 0 ≤ y by linarith) (sub_nonneg.mpr hc),
      mul_nonneg ha (show 0 ≤ 1/10-x by linarith)]
  nlinarith [mul_neg_of_pos_of_neg (sub_pos.mpr hb) h1]

theorem node_moments (t : ℝ) (ht : t < 1/2) :
    (1-t^2)/4+(1-t)^3/(2*(1-2*t))+(1-5*t^2)/(4*(1-2*t))=1 ∧
    -(1-t^2)/4+(1-t)^3/(2*(1-2*t))*(t/(1-t))+(1-5*t^2)/(4*(1-2*t))=t := by
  have h1 : 0 < 1-2*t := by linarith
  have h2 : 0 < 1-t := by linarith
  generalize he : 1-2*t = r at h1 ⊢
  constructor <;> field_simp <;> rw [← he] <;> ring

theorem force_support (l b g h j x : ℝ) (hl : l ≤ x) (hu : x ≤ 1)
    (hp : 0 < g*x^2+h*x+j) (hz : (x-l)*(1-x)*(x-b)^2*(g*x^2+h*x+j)=0) :
    x=l ∨ x=1 ∨ x=b := by
  by_contra! bad
  have h0 : 0 < x-l := sub_pos.mpr (lt_of_le_of_ne hl (Ne.symm bad.1))
  have h1 : 0 < 1-x := sub_pos.mpr (lt_of_le_of_ne hu bad.2.1)
  have h2 : 0 < (x-b)^2 := sq_pos_of_ne_zero (sub_ne_zero.mpr bad.2.2)
  exact (ne_of_gt (mul_pos (mul_pos (mul_pos h0 h1) h2) hp)) hz

theorem tail_cost (r a b f c : ℝ) (hc : 0 < c)
    (h : f ≤ -c*r + a + c*b) : r-(a-f)/c ≤ b := by
  rw [sub_le_comm, le_div_iff₀ hc]
  linarith


end

#print axioms factor
#print axioms majorant
#print axioms signs
#print axioms three_contacts
#print axioms finite_moments
#print axioms four_tests
#print axioms weighted_square
#print axioms finite_weighted_floor
#print axioms minimax_poly
#print axioms root_unique
#print axioms node_moments
#print axioms force_support
#print axioms tail_cost
end Record295

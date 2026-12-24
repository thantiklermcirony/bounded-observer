import Mathlib

namespace BO100.Delay
open Finset
noncomputable section

structure Meter (ι : Type*) [Fintype ι] where
  w : ι → ℝ
  x : ι → ℝ
  z : ι → ℝ
  pos : ∀ i, 0 ≤ w i
  ball : ∀ i, x i ^ 2 + z i ^ 2 ≤ w i ^ 2
  norm : ∑ i, w i = 1
  xsum : ∑ i, x i = 0
  zsum : ∑ i, z i = 0

variable {ι : Type*} [Fintype ι]

def early (h b k : ℝ) (E : Meter ι) : ℝ :=
  ∑ i, max |h * E.z i| |b * E.w i + k * E.x i|

theorem two_clues (a b : ℝ) :
    (|a+b|+|a-b|)/2 = max |a| |b| := by
  simp only [abs_eq_max_neg, max_def]
  split_ifs <;> linarith

theorem dual_one {w x z h b k u l : ℝ} (hw : 0 ≤ w)
    (ball : x^2+z^2 ≤ w^2) (_hu : 0 ≤ u) (hl : 0 ≤ l)
    (hk : l ≤ k) (hb : k ≤ b) (cover : b+k ≤ u+l)
    (circ : u^2=h^2+l^2) :
    max |h*z| |b*w+k*x| ≤ u*w+l*x := by
  have hx : -w ≤ x ∧ x ≤ w := by constructor <;> nlinarith [sq_nonneg z]
  have hul : l ≤ u := by nlinarith [sq_nonneg h]
  have hp : 0 ≤ u*w+l*x := by nlinarith [mul_nonneg hl (show 0 ≤ w+x by linarith)]
  have hf : 0 ≤ b*w+k*x := by
    have h0 := hl.trans hk
    nlinarith [mul_nonneg h0 (show 0 ≤ w+x by linarith)]
  apply max_le
  · have bound : (h*z)^2 ≤ (u*w+l*x)^2 := by
      have t := mul_le_mul_of_nonneg_left ball (sq_nonneg h)
      have eq : (u*w+l*x)^2 - (h*z)^2 =
          (l*w+u*x)^2 + h^2*(w^2-x^2-z^2) := by
        linear_combination (w^2-x^2)*circ
      nlinarith [sq_nonneg (l*w+u*x)]
    exact abs_le.mpr (by constructor <;> nlinarith)
  · rw [abs_of_nonneg hf]
    nlinarith [mul_le_mul_of_nonneg_right cover hw,
      mul_nonneg (sub_nonneg.mpr hk) (sub_nonneg.mpr hx.2)]

theorem dual {h b k u l : ℝ} (E : Meter ι)
    (hu : 0 ≤ u) (hl : 0 ≤ l) (hk : l ≤ k) (hb : k ≤ b)
    (cover : b+k ≤ u+l) (circ : u^2=h^2+l^2) :
    early h b k E ≤ u := by
  unfold early
  calc
    _ ≤ ∑ i, (u * E.w i + l * E.x i) :=
      sum_le_sum fun i _ => dual_one (E.pos i) (E.ball i) hu hl hk hb cover circ
    _ = u := by rw [sum_add_distrib,← mul_sum,← mul_sum,E.norm,E.xsum,mul_one,mul_zero,add_zero]

theorem before (E : Meter ι) : (1 + early 45 45 36 E / 125)/2 ≤ 89/125 := by
  have q : early 45 45 36 E ≤ 53 :=
    dual (l:=28) E (by norm_num) (by norm_num) (by norm_num) (by norm_num)
      (by norm_num) (by norm_num)
  linarith

def optimal : Meter (Fin 3) where
  w := ![53/162,53/162,28/81]
  x := ![-14/81,-14/81,28/81]
  z := ![5/18,-5/18,0]
  pos := by intro i; fin_cases i <;> norm_num
  ball := by intro i; fin_cases i <;> norm_num
  norm := by norm_num [Fin.sum_univ_succ]
  xsum := by norm_num [Fin.sum_univ_succ]
  zsum := by norm_num [Fin.sum_univ_succ]

theorem attained : (1 + early 45 45 36 optimal / 125)/2 = 89/125 := by
  norm_num [early,optimal,Fin.sum_univ_succ,max_def]

theorem after (x z : ℝ) (h : x^2+z^2 ≤ 1) :
    (36*x+45*z)^2 ≤ (36:ℝ)^2+45^2 := by
  nlinarith [sq_nonneg (45*x-36*z)]

theorem advantage (E : Meter ι) :
    let x : ℝ := 3/5
    let z : ℝ := 4/5
    x^2+z^2=1 ∧ (1 + (36*x+45*z)/125)/2 - (1 + early 45 45 36 E/125)/2 ≥ 23/1250 := by
  dsimp
  constructor
  · norm_num
  · linarith [before E]

#print axioms two_clues
#print axioms dual_one
#print axioms dual
#print axioms before
#print axioms attained
#print axioms after
#print axioms advantage
end
end BO100.Delay

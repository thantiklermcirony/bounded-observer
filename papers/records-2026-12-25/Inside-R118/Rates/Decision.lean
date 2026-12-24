import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

/- Exact finite certificate for two equal signs and clock width eight.
   Error here means the optimum sign-decision error for the stated probabilities. -/
namespace ClockEight

noncomputable def loss (p0 p1 p2 p3 p4 p5 p6 p7 p8 : ℝ) : ℝ :=
  (1 - (Real.sqrt (p0*((0+p1)/2)) +
    Real.sqrt (p1*((p0+p2)/2)) +
    Real.sqrt (p2*((p1+p3)/2)) +
    Real.sqrt (p3*((p2+p4)/2)) +
    Real.sqrt (p4*((p3+p5)/2)) +
    Real.sqrt (p5*((p4+p6)/2)) +
    Real.sqrt (p6*((p5+p7)/2)) +
    Real.sqrt (p7*((p6+p8)/2)) +
    Real.sqrt (p8*((p7+0)/2))))/2

theorem row (p m A B : ℝ) (hp : 0 ≤ p) (hm : 0 ≤ m)
    (ha : 0 < A) (hb : 0 < B) (hab : 1 ≤ A*B) :
    2 * Real.sqrt (p*m) ≤ A*p+B*m := by
  have h0 := Real.sq_sqrt (mul_nonneg hp hm)
  have h1 := add_nonneg (mul_nonneg ha.le hp) (mul_nonneg hb.le hm)
  have h2 : (2*Real.sqrt (p*m))^2 ≤ (A*p+B*m)^2 := by
    nlinarith only [h0,mul_le_mul_of_nonneg_right hab (mul_nonneg hp hm),sq_nonneg (A*p-B*m)]
  nlinarith only [h1,h2]

theorem any_clock (p0 p1 p2 p3 p4 p5 p6 p7 p8 : ℝ)
    (h0 : 0 ≤ p0) (h1 : 0 ≤ p1) (h2 : 0 ≤ p2) (h3 : 0 ≤ p3) (h4 : 0 ≤ p4) (h5 : 0 ≤ p5) (h6 : 0 ≤ p6) (h7 : 0 ≤ p7) (h8 : 0 ≤ p8)
    (hs : p0 + p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8 = 1) :
    (5402521174376:ℝ)/1000000000000000 ≤ loss p0 p1 p2 p3 p4 p5 p6 p7 p8 := by
  unfold loss
  have r0 := row p0 ((0+p1)/2) (15492602961712038855285/10000000000000000000000) (6454693265369095493218/10000000000000000000000) h0 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r1 := row p1 ((p0+p2)/2) (11651491244351187172916/10000000000000000000000) (8582592382625825508870/10000000000000000000000) h1 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r2 := row p2 ((p1+p3)/2) (10193552574919956827961/10000000000000000000000) (9810122551978423805516/10000000000000000000000) h2 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r3 := row p3 ((p2+p4)/2) (9435652871809887751999/10000000000000000000000) (10598100773584162938313/10000000000000000000000) h3 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r4 := row p4 ((p3+p5)/2) (9185798379440788478897/10000000000000000000000) (10886370010451697235363/10000000000000000000000) h4 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r5 := row p5 ((p4+p6)/2) (9435652871809887751999/10000000000000000000000) (10598100773584162938313/10000000000000000000000) h5 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r6 := row p6 ((p5+p7)/2) (10193552574919956827961/10000000000000000000000) (9810122551978423805516/10000000000000000000000) h6 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r7 := row p7 ((p6+p8)/2) (11651491244351187172916/10000000000000000000000) (8582592382625825508870/10000000000000000000000) h7 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  have r8 := row p8 ((p7+0)/2) (15492602961712038855285/10000000000000000000000) (6454693265369095493218/10000000000000000000000) h8 (by linarith) (by norm_num) (by norm_num) (by norm_num)
  linarith only [hs,h0,h1,h2,h3,h4,h5,h6,h7,h8,r0,r1,r2,r3,r4,r5,r6,r7,r8]

theorem feasible :
    ∃ p0 p1 p2 p3 p4 p5 p6 p7 p8 : ℝ, 0 ≤ p0 ∧ 0 ≤ p1 ∧ 0 ≤ p2 ∧ 0 ≤ p3 ∧ 0 ≤ p4 ∧ 0 ≤ p5 ∧ 0 ≤ p6 ∧ 0 ≤ p7 ∧ 0 ≤ p8 ∧
      p0 + p1 + p2 + p3 + p4 + p5 + p6 + p7 + p8 = 1 ∧
      loss p0 p1 p2 p3 p4 p5 p6 p7 p8 ≤ (5402521174377:ℝ)/1000000000000000 := by
  refine ⟨4175536299983626420879360/417692794661511781152718848,20044306797640934026641408/417692794661511781152718848,50247662365394307895001088/417692794661511781152718848,84378891867737019851472896/417692794661511781152718848,100000000000000004764729344/417692794661511781152718848,84378891867737019851472896/417692794661511781152718848,50247662365394307895001088/417692794661511781152718848,20044306797640934026641408/417692794661511781152718848,4175536299983626420879360/417692794661511781152718848,
      by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, by norm_num, ?_⟩
  unfold loss
  have w0 : (154874412186797770722:ℝ)/10000000000000000000000 ≤ Real.sqrt ((4175536299983626420879360/417692794661511781152718848)*(((0/417692794661511781152718848)+(20044306797640934026641408/417692794661511781152718848))/2)) := by
    apply Real.le_sqrt_of_sq_le
    norm_num
  have w1 : (559133574092563539902:ℝ)/10000000000000000000000 ≤ Real.sqrt ((20044306797640934026641408/417692794661511781152718848)*(((4175536299983626420879360/417692794661511781152718848)+(50247662365394307895001088/417692794661511781152718848))/2)) := by
    apply Real.le_sqrt_of_sq_le
    norm_num
  have w2 : (1226265318997303076563:ℝ)/10000000000000000000000 ≤ Real.sqrt ((50247662365394307895001088/417692794661511781152718848)*(((20044306797640934026641408/417692794661511781152718848)+(84378891867737019851472896/417692794661511781152718848))/2)) := by
    apply Real.le_sqrt_of_sq_le
    norm_num
  have w3 : (1906113640330199628464:ℝ)/10000000000000000000000 ≤ Real.sqrt ((84378891867737019851472896/417692794661511781152718848)*(((50247662365394307895001088/417692794661511781152718848)+(100000000000000004764729344/417692794661511781152718848))/2)) := by
    apply Real.le_sqrt_of_sq_le
    norm_num
  have w4 : (2199175685298746779451:ℝ)/10000000000000000000000 ≤ Real.sqrt ((100000000000000004764729344/417692794661511781152718848)*(((84378891867737019851472896/417692794661511781152718848)+(84378891867737019851472896/417692794661511781152718848))/2)) := by
    apply Real.le_sqrt_of_sq_le
    norm_num
  norm_num at w0 w1 w2 w3 w4 ⊢
  linarith only [w0,w1,w2,w3,w4]

end ClockEight
#print axioms ClockEight.row
#print axioms ClockEight.any_clock
#print axioms ClockEight.feasible

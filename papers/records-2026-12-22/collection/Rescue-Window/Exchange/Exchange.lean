import Mathlib

namespace Exchange
open Matrix
noncomputable section

abbrev Q := Matrix (Fin 2) (Fin 2) ℂ
def antisym (A B : Q) := (trace A * trace B - trace (A*B))/2

theorem two (A B : Q) (s t : ℂ) :
    (s • A + t • B).det =
    s^2*A.det + 2*s*t*antisym A B + t^2*B.det := by
  simp [det_fin_two, antisym, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  ring

theorem same (A : Q) : antisym A A = A.det := by
  simp [det_fin_two, antisym, trace_fin_two, Matrix.mul_apply, Fin.sum_univ_two]
  ring

theorem filter (A B K : Q) :
    antisym (K*A*Kᴴ) (K*B*Kᴴ) = K.det * star K.det * antisym A B := by
  have h (U V : Q) : (U+V).det = U.det + 2*antisym U V + V.det := by
    simpa using two U V 1 1
  have g := h (K*A*Kᴴ) (K*B*Kᴴ)
  rw [← add_mul, ← mul_add] at g
  simp only [det_mul, det_conjTranspose,h] at g
  linear_combination -g/2

theorem floorShift (A B : Q) (x : ℂ) (ha : trace A = 1) (hb : trace B = 1) :
    antisym (A + x • (1 : Q)) (B + x • (1 : Q)) = antisym A B + x + x^2 := by
  simp [antisym, add_mul,mul_add,ha,hb]
  ring

def body (a b c u v : ℝ) : Matrix (Fin 3) (Fin 3) ℝ := !![a,u,v;u,b,0;v,0,c]
theorem three (a b c u v x : ℝ) :
    (body (a+x) (b+x) (c+x) u v).det =
    x^3 + (a+b+c)*x^2 + (a*b+a*c+b*c-u^2-v^2)*x +
    (a*b*c-u^2*c-v^2*b) := by
  simp [body,det_fin_three]
  ring

theorem hidden (a b c u v : ℝ) (tr : a+b+c=1)
    (quad : a*b+a*c+b*c=1/4) (arm : u^2+v^2=1/16) :
    let A := body a b c u v
    let B := body a b c (-u) (-v)
    trace A = 1 ∧ trace B = 1 ∧ trace (A*A) = 5/8 ∧ trace (B*B) = 5/8 ∧
    trace (A*B) = 3/8 := by
  have norm : a^2+b^2+c^2=1/2 := by nlinarith
  simp [body,trace,Fin.sum_univ_succ]
  constructor
  · linarith
  repeat' first | constructor | linarith

theorem interpolate {p q r h c : ℝ}
    (hp : p+h ≠ 0) (hq : p ≠ 0)
    (left : r*(p+h)=q+h*c) :
    r = q/p + (c-q/p)*(h/(p+h)) := by
  field_simp
  linear_combination p*left

theorem leakBound {x y a b c : ℝ} (h0 : 0 < a)
    (h1 : 0 ≤ b) (h2 : b ≤ 1) (h3 : 0 ≤ c) (h4 : c ≤ 1)
    (h5 : 0 ≤ x) (h6 : y = b + (c-b)*(x/(a+x))) :
    |y-b| ≤ x/a := by
  rw [h6, add_sub_cancel_left,abs_mul,abs_of_nonneg (by positivity : 0 ≤ x/(a+x))]
  calc
    _ ≤ 1*(x/(a+x)) := mul_le_mul_of_nonneg_right
      (abs_le.mpr ⟨by linarith, by linarith⟩) (by positivity)
    _ ≤ x/a := by rw [one_mul]; gcongr; linarith

theorem clock {a b : ℝ} (hab : a+b ≤ 1) :
    min (a*(1-a)) (b*(1-b)) = min a b*(1-min a b) := by
  rcases le_total a b with h|h
  · rw [min_eq_left h, min_eq_left (by nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hab)] : a*(1-a) ≤ b*(1-b))]
  · rw [min_eq_right h, min_eq_right (by nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hab)] : b*(1-b) ≤ a*(1-a))]

#print axioms two
#print axioms same
#print axioms filter
#print axioms floorShift
#print axioms three
#print axioms hidden
#print axioms interpolate
#print axioms leakBound
#print axioms clock
end
end Exchange

import Mathlib
namespace BO96.Rank
open Polynomial

theorem interpolate (n : ℕ) (N D P Q : ℂ[X]) (s : Finset ℂ) (k : ℕ)
    (hc : k + 4*n < s.card)
    (hn : N.natDegree ≤ k) (hd : D.natDegree ≤ 4*n)
    (hp : P.natDegree ≤ k) (hq : Q.natDegree ≤ 4*n)
    (eq : ∀ w ∈ s, N.eval w * Q.eval w = P.eval w * D.eval w) :
    N*Q = P*D := by
  apply eq_of_natDegree_lt_card_of_eval_eq' _ _ s
  · intro w hw
    simp only [eval_mul]
    exact eq w hw
  · have t := natDegree_mul_le (p := N) (q := Q)
    have u := natDegree_mul_le (p := P) (q := D)
    omega

theorem daughter {a k h : ℝ} (ha : 0 < a) (hk : 0 < k) (hu : 0 < k+h) (hd : 0 < k-h) :
    let u := Real.sqrt (a*(k+h)^2/k)
    let v := Real.sqrt (a*(k-h)^2/k)
    (u+v)^2/4=a*k ∧ (u^2-v^2)/4=a*h := by
  have hu' : Real.sqrt (a*(k+h)^2/k) = Real.sqrt (a/k)*(k+h) := by
    rw [show a*(k+h)^2/k=a/k*(k+h)^2 by ring,Real.sqrt_mul (by positivity),Real.sqrt_sq hu.le]
  have hd' : Real.sqrt (a*(k-h)^2/k) = Real.sqrt (a/k)*(k-h) := by
    rw [show a*(k-h)^2/k=a/k*(k-h)^2 by ring,Real.sqrt_mul (by positivity),Real.sqrt_sq hd.le]
  dsimp only
  rw [hu',hd']
  have key : (Real.sqrt (a/k))^2*k=a := by
    rw [Real.sq_sqrt (by positivity)]
    field_simp
  constructor
  · linear_combination k * key
  · linear_combination h * key

theorem peak {x t : ℝ} (ht : t ≤ 1) (hx : 0 < x) (hl : x < 1) :
    let v := 2*x/(1+x^2)
    v*(1-t^2)/(2*(1-v*t))=x-x*(t-x)^2/(1+x^2-2*x*t) := by
  have hp : 0 < 1+x^2-2*x*t := by
    nlinarith [sq_pos_of_pos (sub_pos.mpr hl)]
  have hz : 0 < 1+x^2 := by positivity
  dsimp only
  rw [show 1-2*x/(1+x^2)*t=(1+x^2-2*x*t)/(1+x^2) by field_simp]
  set A := 1+x^2-2*x*t
  field_simp
  unfold A
  ring

theorem bits (x y : ℝ) :
    let p := fun t : ℝ => (1+t)/2
    p x*p y + p (-x)*p (-y) - p x*p (-y) - p (-x)*p y = x*y := by
  dsimp only
  ring

def stencil (f : ℝ → ℝ → ℂ) (x y h k : ℝ) :=
  (f (x+h) (y+k) + f (x+h) (y-k) - 2*f (x+h) y) +
  (f (x-h) (y+k) + f (x-h) (y-k) - 2*f (x-h) y) -
  2*(f x (y+k) + f x (y-k) - 2*f x y)

theorem nuisance (f g : ℝ → ℂ) (a : ℂ) (x y h k : ℝ) :
    stencil (fun u v => f u + g v + a*u*v) x y h k = 0 := by
  unfold stencil
  push_cast
  ring

theorem stencilFactor (f g : ℝ → ℂ) (x y h k : ℝ) :
    stencil (fun u v => f u * g v) x y h k =
      (f (x+h) + f (x-h) - 2*f x) * (g (y+k) + g (y-k) - 2*g y) := by
  unfold stencil
  ring

theorem cost {w s : ℝ} (hs : 0 < s) (hm : w^2 ≤ s/128) :
    (w / Real.sqrt s)^2 ≤ 1/128 := by
  rw [div_pow,Real.sq_sqrt hs.le]
  exact (div_le_iff₀ hs).mpr (by linarith)

#print axioms interpolate
#print axioms daughter
#print axioms peak
#print axioms bits
#print axioms nuisance
#print axioms stencilFactor
#print axioms cost
end BO96.Rank

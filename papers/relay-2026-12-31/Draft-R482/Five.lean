import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Five482
/-- Real trace coordinates before choosing a spatial basis. -/
structure Record where
  pairs : Fin 3 → ℝ
  k : ℝ
  t : ℝ
inductive Entry where
  | unit | swap (i : Fin 3) | cycle | odd
open Entry

noncomputable def tab (d : ℝ) (u : Record) : Entry → Entry → ℝ
  | unit, unit => d^3
  | unit, swap _ | swap _, unit => d^2
  | unit, cycle | cycle, unit => d
  | swap i, swap j => if i=j then d*u.pairs i else d
  | swap i, cycle | cycle, swap i => u.pairs i
  | cycle, cycle => (u.t+u.k)/2
  | odd, odd => (u.t-u.k)/2
  | _,_ => 0

theorem enough (d : ℝ) (u v : Record) :
    (∀ i j, tab d u i j = tab d v i j) ↔ u=v := by
  constructor
  · intro h
    have a : u.pairs=v.pairs := funext fun i => h (swap i) cycle
    have b := h cycle cycle
    have c := h odd odd
    simp only [tab] at b c
    have e : u.k=v.k := by linarith
    have f : u.t=v.t := by linarith
    cases u
    cases v
    simp_all
  · rintro rfl i j
    rfl

theorem fewer (d : ℝ) (u v : Record) :
    (∀ i j, i ≠ odd → j ≠ odd → tab d u i j = tab d v i j) ↔
    u.pairs=v.pairs ∧ u.t+u.k=v.t+v.k := by
  constructor
  · intro h
    have e := h cycle cycle (by simp) (by simp)
    simp only [tab] at e
    exact ⟨funext fun i => h (swap i) cycle (by simp) (by simp),by linarith⟩
  · rintro ⟨a,b⟩ i j hi hj
    cases i <;> cases j <;> simp_all [tab]

noncomputable def memory (d sum k t : ℝ) := d^3-5*d+d*sum+2*t-k

theorem blind (d sum k t r : ℝ) :
    (t+r)+(k-r)=t+k ∧ memory d sum (k-r) (t+r) - memory d sum k t = 3*r := by
  unfold memory
  constructor <;> ring

theorem restore (d k t s h q : ℝ) (p : t+k = 2*d^3*h) (e : t-k=q) :
    2 * memory d s k t = 2*(d^3-5*d+d*s+d^3*h)+3*q := by
  unfold memory
  linarith


theorem product_gap (r s a : ℝ) :
    let p := (1+s*a)*(1-s*a)+(s*a)^2
    let z := (1-s*a)*(s*a)-(1+s*a)*(s*a)
    (p*r-z*s)-(p*(-r)-z*s) = 2*r := by
  dsimp only
  ring

theorem qubit (x y z w : ℝ)
    (g : ℝ) (h : g=1-x^2-y^2-z^2+2*w) :
    (2-4*g)+8*w = -2+4*(x^2+y^2+z^2) ∧
    memory 2 (4*(x^2+y^2+z^2)) (2-4*g) (8*w) =
      4*(x^2+y^2+z^2+6*w) := by
  rw [h]
  unfold memory
  constructor <;> ring

theorem sign_rescue (t p q x y z : ℝ)
    (m : x*y*z=p*q) (f : x*y*z=t*q) (k : q≠0) : t=p :=
  mul_right_cancel₀ k (f.symm.trans m)

theorem near_zero (t p q k h l : ℝ)
    (x : k*l=(k-4*h)*t) (e : p=k*l) (a : q=k-4*h) (u : q≠0) :
    t=p/q := by
  apply (eq_div_iff u).2
  rw [a,e,x,mul_comm]

end Five482


#print axioms Five482.enough
#print axioms Five482.fewer
#print axioms Five482.blind
#print axioms Five482.restore
#print axioms Five482.product_gap
#print axioms Five482.qubit
#print axioms Five482.sign_rescue
#print axioms Five482.near_zero

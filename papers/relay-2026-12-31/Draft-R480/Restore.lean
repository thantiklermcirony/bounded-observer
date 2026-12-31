import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

/-! Rigidity of a common right history and the coefficient obstruction to reversal. -/
namespace Restore480

theorem three_roots (a b c x y z : ℝ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (h : a*x^2+b*x+c=0) (k : a*y^2+b*y+c=0) (l : a*z^2+b*z+c=0) :
    a=0 ∧ b=0 ∧ c=0 := by
  have d : (x-y)*(a*(x+y)+b)=0 := by linarith
  have e : (x-z)*(a*(x+z)+b)=0 := by linarith
  have f := (mul_eq_zero.mp d).resolve_left (sub_ne_zero.mpr xy)
  have g := (mul_eq_zero.mp e).resolve_left (sub_ne_zero.mpr xz)
  have j : a*(y-z)=0 := by linarith
  have ha := (mul_eq_zero.mp j).resolve_right (sub_ne_zero.mpr yz)
  subst a
  simp at f
  subst b
  simp_all

theorem affine_cosine (p q r x y z : ℝ) (xy : x ≠ y) (xz : x ≠ z) (yz : y ≠ z)
    (rn : r ≠ 0)
    (h : (p+q*x)^2+r^2*(1-x^2)=1)
    (k : (p+q*y)^2+r^2*(1-y^2)=1)
    (l : (p+q*z)^2+r^2*(1-z^2)=1) :
    p=0 ∧ q^2=1 ∧ r^2=1 := by
  obtain ⟨a,b,c⟩ := three_roots (q^2-r^2) (2*p*q) (p^2+r^2-1) x y z xy xz yz
    (by linarith) (by linarith) (by linarith)
  have qn : q ≠ 0 := by
    intro t
    rw [t] at a
    nlinarith [sq_pos_of_ne_zero rn]
  have hp := (mul_eq_zero.mp b).resolve_right qn
  have u : p=0 := by linarith
  exact ⟨u,by nlinarith,by nlinarith⟩

theorem multiple (u v : ℂ) (t : ℕ) (nz : u ≠ 0)
    (h : ∀ j : ℕ, 0 < j → u ^ j ≠ 1) (n : 2 ≤ t)
    (phase : v = u ^ t) : v^2 ≠ u^2 := by
  rw [phase]
  intro he
  have e : u^(2*t-2) * u^2 = 1*u^2 := by
    rw [← pow_add,Nat.sub_add_cancel (by omega : 2 ≤ 2*t),Nat.mul_comm, pow_mul,he,one_mul]
  exact h _ (by omega : 0 < 2*t-2) (mul_right_cancel₀ (pow_ne_zero 2 nz) e)

theorem route_split (a b c d : ℂ)
    (h : a+b=c+d) (g : a-b=c-d) : a=c ∧ b=d := by
  constructor
  · apply sub_eq_zero.mp
    linear_combination (h+g)/2
  · apply sub_eq_zero.mp
    linear_combination (h-g)/2

theorem agreed_scalar (x y : ℝ) (s : ℂ) (nx : x ≠ 0)
    (h : (y:ℂ)=s*x) (norm : s.re^2+s.im^2=1) :
    s.im=0 ∧ s.re^2=1 := by
  have hz := congrArg Complex.im h
  simp at hz
  have a : s.im=0 := by
    by_contra ne
    exact ne (hz.resolve_right nx)
  exact ⟨a,by rw [a] at norm; linarith⟩

variable {J : Type*}

def symbol (side present : Bool) : ℕ :=
  if present then (if side then 1 else 2) else 0

def history (side : Bool) (s : J → Bool) : J → ℕ := fun j => symbol side (s j)

theorem same_history (a b : J → Bool) (side : Bool) :
    history side a = history side b ↔ a=b := by
  refine ⟨fun h => ?_, by rintro rfl; rfl⟩
  funext j
  have e := congrFun h j
  simp only [history,symbol] at e
  cases side <;> cases ha : a j <;> cases hb : b j <;> simp_all

theorem shared_history (a b : J → Bool) :
    history true a = history false b ↔ (∀ j, a j = false) ∧ (∀ j, b j = false) := by
  constructor
  · intro h
    constructor <;> intro j <;> have e := congrFun h j <;>
      simp only [history,symbol] at e <;>
      cases ha : a j <;> cases hb : b j <;> simp_all
  · rintro ⟨u,v⟩
    funext j
    simp [history,u,v,symbol]

theorem unique_tag (a : J → Bool) (hit : ∃ j, a j = true) (b : J → Bool) :
    history true a ≠ history false b := by
  obtain ⟨j,h⟩ := hit
  intro e
  exact Bool.noConfusion (h.symm.trans (((shared_history _ _).mp e).1 j))

theorem coefficient [Fintype J] [DecidableEq J] (a : J → Bool) (hit : ∃ j, a j = true)
    (u v : (J → Bool) → ℂ)
    (agree : ∀ l : J → ℕ,
      ∑ x, (if history true x = l then u x else 0) =
      ∑ x, (if history false x = l then v x else 0)) :
    u a = 0 := by
  have h := agree (history true a)
  have miss : ∀ x, history false x ≠ history true a := fun x => (unique_tag a hit x).symm
  simpa [same_history,miss] using h

theorem exact_upper (p q f : ℝ) (hp : 0 ≤ p) (hf : f ≤ 1) (h : q=p*f) : q ≤ p := by
  rw [h]
  nlinarith

theorem bell (d₁ d₂ c s f : ℝ) (a : d₁ ≤ 1) (b : d₂ ≤ 1)
    (t : c ≤ s) (e : 4*f=d₁+d₂+2*c) : f ≤ (1+s)/2 := by linarith

theorem record_flag (f p : ℝ) (h : 2*f=1+p) : 2*(1-f)=1-p := by linarith

end Restore480

#print axioms Restore480.three_roots
#print axioms Restore480.affine_cosine
#print axioms Restore480.multiple
#print axioms Restore480.route_split
#print axioms Restore480.agreed_scalar
#print axioms Restore480.same_history
#print axioms Restore480.shared_history
#print axioms Restore480.unique_tag
#print axioms Restore480.coefficient
#print axioms Restore480.exact_upper
#print axioms Restore480.bell
#print axioms Restore480.record_flag

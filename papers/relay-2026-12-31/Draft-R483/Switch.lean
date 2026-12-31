import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace Switch483
variable {V E : Type} {s t : E → V} {a b : E → ℝ}

/-- Steps on a named edge in either direction. -/
inductive Walk (s t : E → V) (a b : E → ℝ) : V → V → ℝ → ℝ → Prop
| stay (x : V) : Walk s t a b x x 1 1
| edge (e : E) : Walk s t a b (s e) (t e) (a e) (b e)
| flip {x y : V} {p q : ℝ} : Walk s t a b x y p q → Walk s t a b y x p q
| join {x y z : V} {p q r l : ℝ} :
    Walk s t a b x y p q → Walk s t a b y z r l → Walk s t a b x z (p*r) (q*l)

def Same (s t : E → V) (a b : E → ℝ) : Prop :=
  ∀ ⦃x p q⦄, Walk s t a b x x p q → p = q
def Signs (s t : E → V) (a b : E → ℝ) (g : V → ℝ) : Prop :=
  (∀ v, g v * g v = 1) ∧ ∀ e, b e = g (s e) * a e * g (t e)

theorem transport {g : V → ℝ} (h : Signs s t a b g) {x y : V} {p q : ℝ}
    (w : Walk s t a b x y p q) : q = g x * p * g y := by
  induction w with
  | stay v => simpa using (h.1 v).symm
  | edge e => exact h.2 e
  | flip w ih => rw [ih]; ring
  | @join x y z p q r l u v h₁ h₂ =>
    rw [h₁,h₂]
    calc
      _ = g x * (p*r) * g z * (g y*g y) := by ring
      _ = _ := by rw [h.1,mul_one]

theorem invariant {g : V → ℝ} (h : Signs s t a b g) : Same s t a b := by
  intro x p q w
  rw [transport h w, mul_right_comm,h.1,one_mul]

theorem squares (h : Same s t a b) {x y : V} {p q : ℝ}
    (w : Walk s t a b x y p q) : p*p = q*q :=
  h (w.join w.flip)

def connected (s t : E → V) (a b : E → ℝ) : Setoid V where
  r x y := ∃ p q, Walk s t a b x y p q ∧ p ≠ 0
  iseqv := by
    constructor
    · exact fun v => ⟨1,1,.stay v,one_ne_zero⟩
    · rintro x y ⟨p,q,w,d⟩
      exact ⟨p,q,w.flip,d⟩
    · rintro x y z ⟨p,q,w,d⟩ ⟨r,l,u,k⟩
      exact ⟨_,_,w.join u,mul_ne_zero d k⟩

noncomputable def root (s t : E → V) (a b : E → ℝ) (x : V) : V :=
  (Quotient.mk (connected s t a b) x).out

theorem reaches (s t : E → V) (a b : E → ℝ) (x : V) :
    ∃ p q, Walk s t a b (root s t a b x) x p q ∧ p ≠ 0 := by
  exact Quotient.exact (Quotient.out_eq (Quotient.mk (connected s t a b) x))

theorem sameRoot (e : E) (d : a e ≠ 0) :
    root s t a b (s e) = root s t a b (t e) := by
  unfold root
  have l : (connected s t a b).r (s e) (t e) := ⟨_,_,.edge e,d⟩
  rw [Quotient.sound l]

theorem recover (h : Same s t a b) : ∃ g, Signs s t a b g := by
  choose p q u using reaches s t a b
  have unit (v : V) := squares h (u v).1
  have nz (v : V) := (u v).2
  refine ⟨fun v => q v / p v, ?_, ?_⟩
  · intro v
    dsimp
    rw [div_mul_div_comm, ← unit, div_self (mul_ne_zero (nz v) (nz v))]
  · intro e
    dsimp
    by_cases d : a e = 0
    · have r := squares h (.edge e)
      rw [d,zero_mul] at r
      have z := mul_eq_zero.mp r.symm
      rw [d, mul_zero,zero_mul]
      exact z.elim id id
    have w := (u (t e)).1
    rw [← sameRoot (s:=s) (t:=t) (b:=b) e d] at w
    have m := h (((u (s e)).1.join (.edge e)).join w.flip)
    have k := nz (s e)
    have l := nz (t e)
    field_simp
    apply mul_left_cancel₀ (mul_ne_zero k l)
    calc
      _ = (p (s e)*a e*p (t e)) * (q (s e)*q (t e)) := by
        rw [m]
        have e₁ := unit (s e)
        have e₂ := unit (t e)
        rw [show q (s e)*b e*q (t e) * (q (s e)*q (t e)) =
          b e*(q (s e)*q (s e))*(q (t e)*q (t e)) by ring,← e₁,← e₂]
        ring
      _ = _ := by ring

theorem criterion : Same s t a b ↔ ∃ g, Signs s t a b g :=
  ⟨recover,fun ⟨_,h⟩ => invariant h⟩

end Switch483

#print axioms Switch483.transport
#print axioms Switch483.invariant
#print axioms Switch483.squares
#print axioms Switch483.reaches
#print axioms Switch483.sameRoot
#print axioms Switch483.recover
#print axioms Switch483.criterion

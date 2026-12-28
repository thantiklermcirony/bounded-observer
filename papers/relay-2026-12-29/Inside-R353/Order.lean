import Mathlib.Algebra.Ring.Basic
import Mathlib.Algebra.Ring.Commute
import Mathlib.Tactic.Abel
import Mathlib.Algebra.Star.Basic
import Mathlib.Data.List.Perm.Basic

/-! R353. Fixed ticks with exactly two complementary outcomes.
The calculation holds in any ring of operators, with multiplication in
composition order. The rightmost operation acts first. A true bit codes
an agreement, a false bit a change. The initial projection is included.
The exact sign law assumes only idempotence of P and commutation of U
squared with P. The final effect formula also uses unitarity and self-adjoint P. -/

namespace Order353
noncomputable section

variable {R : Type*} [Ring R] {P U : R}

def side (P : R) : Bool → R
  | true => P
  | false => 1-P

def nextSide (i : Bool) : Bool → Bool
  | true => i
  | false => !i

def history (P U : R) (i : Bool) : List Bool → R
  | [] => side P i
  | b :: bs => history P U (nextSide i b) bs * U * side P i

/-- Inversions relative to the canonical word of changes followed by agreements. -/
def invs : List Bool → ℕ
  | [] => 0
  | true :: xs => xs.count false + invs xs
  | false :: xs => invs xs

theorem complete (P : R) (i : Bool) : side P i + side P (!i) = 1 := by
  cases i <;> simp [side]

theorem idem (proj : P*P=P) (i : Bool) : side P i * side P i = side P i := by
  cases i with
  | true => exact proj
  | false =>
    change (1-P)*(1-P) = 1-P
    rw [mul_sub,mul_one,sub_mul,one_mul,proj,sub_self,sub_zero]

theorem orth (proj : P*P=P) (i : Bool) : side P (!i) * side P i = 0 := by
  cases i <;> simp [side, mul_sub, sub_mul, proj]

theorem both (tick : U*U*P=P*(U*U)) (i : Bool) :
    U*U*side P i = side P i*(U*U) := by
  cases i with
  | true => exact tick
  | false =>
    change U*U*(1-P) = (1-P)*(U*U)
    rw [mul_sub,sub_mul,one_mul,mul_one,tick]

theorem support (proj : P*P=P) (U : R) (i : Bool) (xs : List Bool) :
    history P U i xs * side P i = history P U i xs := by
  cases xs with
  | nil => exact idem proj i
  | cons b bs => rw [history,mul_assoc,idem proj]

theorem unread (proj : P*P=P) (tick : U*U*P=P*(U*U)) (i : Bool) (xs : List Bool) :
    history P U (!i) xs * (U*U) * side P i = 0 := by
  rw [mul_assoc,both tick,← mul_assoc,← support proj U (!i) xs]
  rw [mul_assoc _ (side P (!i)) (side P i),orth proj,mul_zero,zero_mul]

theorem swap (proj : P*P=P) (tick : U*U*P=P*(U*U)) (i : Bool) (xs : List Bool) :
    history P U i (true :: false :: xs) = -history P U i (false :: true :: xs) := by
  apply add_eq_zero_iff_eq_neg.mp
  simp only [history,nextSide]
  rw [← add_mul,← add_mul,← mul_add,complete,mul_one,mul_assoc _ U U]
  exact unread proj tick i xs

theorem signed_swap (proj : P*P=P) (tick : U*U*P=P*(U*U)) (i : Bool) (xs : List Bool) :
    (-1)^invs (true :: false :: xs) * history P U i (true :: false :: xs) =
    (-1)^invs (false :: true :: xs) * history P U i (false :: true :: xs) := by
  rw [swap proj tick]
  simp only [invs,List.count_cons_self,Nat.add_right_comm (xs.count false) 1,
    pow_succ,mul_neg_one,neg_mul_neg]

theorem signed_perm (proj : P*P=P) (tick : U*U*P=P*(U*U))
    (i : Bool) {xs ys : List Bool} (perm : xs.Perm ys) :
    (-1)^invs xs * history P U i xs = (-1)^invs ys * history P U i ys := by
  induction perm generalizing i with
  | nil => rfl
  | @cons b xs ys h ih =>
    cases b with
    | false =>
      simp only [history,invs,nextSide,← mul_assoc]
      rw [ih]
    | true =>
      simp only [history,invs,nextSide,h.count_eq false,pow_add]
      simpa only [mul_assoc] using
        congrArg (fun z : R => (-1)^(ys.count false) * z * U * side P i) (ih i)
  | swap a b xs =>
    cases a <;> cases b
    · rfl
    · exact signed_swap proj tick i xs
    · exact (signed_swap proj tick i xs).symm
    · rfl
  | trans _ _ ih₁ ih₂ => exact (ih₁ i).trans (ih₂ i)

theorem counts (xs : List Bool) : xs.count true + xs.count false = xs.length := by
  induction xs with
  | nil => rfl
  | cons a xs ih =>
    cases a <;> simp [Nat.add_right_comm _ 1,← Nat.add_assoc,ih]

theorem perm_of_counts {xs ys : List Bool}
    (steps : xs.length=ys.length) (agreements : xs.count true=ys.count true) :
    xs.Perm ys := by
  apply List.perm_iff_count.mpr
  intro a
  cases a with
  | true => exact agreements
  | false =>
    apply Nat.add_left_cancel (n:=xs.count true)
    rw [counts,steps,agreements,counts]

theorem binary (R : Type*) [Ring R] (n : ℕ) : (-1 : R)^n = 1 ∨ (-1 : R)^n = -1 := by
  induction n with
  | zero => exact Or.inl (pow_zero _)
  | succ n ih =>
    rw [pow_succ]
    rcases ih with h|h <;> simp [h]

theorem exact_sign (proj : P*P=P) (tick : U*U*P=P*(U*U))
    (i : Bool) {xs ys : List Bool}
    (steps : xs.length=ys.length) (agreements : xs.count true=ys.count true) :
    history P U i xs = (-1)^(invs xs + invs ys) * history P U i ys := by
  have e := signed_perm proj tick i (perm_of_counts steps agreements)
  rw [pow_add,mul_assoc,← e]
  rcases binary R (invs xs) with h|h <;> simp [h]

theorem same_up_to_sign (proj : P*P=P) (tick : U*U*P=P*(U*U))
    (i : Bool) {xs ys : List Bool}
    (steps : xs.length=ys.length) (agreements : xs.count true=ys.count true) :
    history P U i xs = history P U i ys ∨ history P U i xs = -history P U i ys := by
  rw [exact_sign proj tick i steps agreements]
  rcases binary R (invs xs+invs ys) with h|h <;> simp [h]

/-- Already the signed two-step relation on the two initial sides captures
    precisely the square condition. With equality only of probabilities this
    converse is not asserted. -/
theorem converse (P U : R)
    (cancel : ∀ i, history P U i [true,false] = -history P U i [false,true]) :
    U*U*P=P*(U*U) := by
  have diag (i : Bool) : side P (!i) * (U*U) * side P i = 0 := by
    have h := add_eq_zero_iff_eq_neg.mpr (cancel i)
    simp only [history,nextSide] at h
    rw [← add_mul,← add_mul,← mul_add,complete,mul_one,mul_assoc _ U U] at h
    exact h
  have a : (1-P)*(U*U)*P=0 := diag true
  have b : P*(U*U)*(1-P)=0 := diag false
  rw [sub_mul,one_mul,sub_mul,sub_eq_zero] at a
  rw [mul_sub,mul_one,sub_eq_zero] at b
  exact a.trans b.symm

theorem characterization (proj : P*P=P) (U : R) :
    U*U*P=P*(U*U) ↔ ∀ (i : Bool) (xs ys : List Bool),
      xs.length=ys.length → xs.count true=ys.count true →
      history P U i xs = (-1)^(invs xs + invs ys) * history P U i ys := by
  constructor
  · intro h i xs ys steps agreements
    exact exact_sign proj h i steps agreements
  · intro h
    apply converse
    intro i
    have a := h i [true,false] [false,true] rfl rfl
    change _ = (-1 : R)^1 * history P U i [false,true] at a
    simpa using a

section Star
variable [StarRing R]

/-- Equality of the effects gives the same probability for every input state. -/
theorem same_effect (proj : P*P=P) (tick : U*U*P=P*(U*U))
    (i : Bool) {xs ys : List Bool}
    (steps : xs.length=ys.length) (agreements : xs.count true=ys.count true) :
    star (history P U i xs) * history P U i xs =
    star (history P U i ys) * history P U i ys := by
  rcases same_up_to_sign proj tick i steps agreements with h|h <;> simp [h]

/-- Even a later measurement of the object cannot separate these individual
    branches by their unnormalised output state. The record labels differ. -/
theorem same_branch (proj : P*P=P) (tick : U*U*P=P*(U*U))
    (i : Bool) {xs ys : List Bool}
    (steps : xs.length=ys.length) (agreements : xs.count true=ys.count true)
    (rho : R) :
    history P U i xs * rho * star (history P U i xs) =
    history P U i ys * rho * star (history P U i ys) := by
  rcases same_up_to_sign proj tick i steps agreements with h|h <;> simp [h]

end Star

/-- The two projectors compared over a tick need not commute. -/
def axis (P Q : R) := P+Q-1

theorem align {Q : R} (proj : P*P=P) :
    axis P Q * P = Q*P := by
  unfold axis
  rw [sub_mul,add_mul,proj,one_mul,add_comm,add_sub_cancel_right]

theorem align_left {Q : R} (proj : P*P=P) :
    P * axis P Q = P*Q := by
  unfold axis
  rw [mul_sub,mul_add,proj,mul_one,add_comm,add_sub_cancel_right]

theorem exchange (P Q : R) : axis P Q = axis Q P := by
  unfold axis
  rw [add_comm]

theorem sandwich {Q : R} (proj : P*P=P) (projQ : Q*Q=Q) :
    (axis P Q)^2 * P = P * Q * P := by
  rw [sq,mul_assoc,align proj,←mul_assoc,exchange P Q,align projQ]

theorem symmetric {Q : R} (proj : P*P=P) (projQ : Q*Q=Q) :
    Commute ((axis P Q)^2) P := by
  show _ * P = P * _
  rw [sandwich proj projQ,sq,←mul_assoc P,align_left proj,mul_assoc P Q (axis P Q),
    exchange P Q,align_left projQ,mul_assoc]

theorem either_side {Q : R} (proj : P*P=P) (projQ : Q*Q=Q) (i : Bool) :
    (axis P Q)^2 * side P i = side P i * side Q i * side P i := by
  cases i with
  | true => exact sandwich proj projQ
  | false =>
    have neg : axis (side P false) (side Q false) = -axis P Q := by
      simp only [side,axis]
      abel
    have h := sandwich (idem proj false) (idem projQ false)
    rw [neg, sq,neg_mul_neg,← sq] at h
    exact h

theorem commute_side {D : R} (h : Commute D P) (i : Bool) :
    Commute D (side P i) := by
  cases i with
  | true => exact h
  | false => exact (Commute.one_right D).sub_right h

def weight (C : R) (xs : List Bool) := C^(xs.count true) * (1-C)^(xs.count false)

theorem weight_comm {C D : R} (h : Commute C D) (xs : List Bool) :
    Commute (weight C xs) D :=
  (h.pow_left _).mul_left (((Commute.one_left D).sub_left h).pow_left _)

theorem weight_cons (C : R) (b : Bool) (xs : List Bool) :
    weight C (b::xs) = side C b * weight C xs := by
  cases b with
  | true =>
    simp only [weight,List.count_cons_self,List.count_cons_of_ne (by decide : true ≠ false),
      pow_succ',side,mul_assoc]
  | false =>
    have h : Commute (1-C) (C^xs.count true) :=
      ((Commute.one_left C).sub_left (Commute.refl C)).pow_right _
    simp only [weight,List.count_cons_self,List.count_cons_of_ne (by decide : false ≠ true),
      pow_succ',side]
    rw [← mul_assoc, ← h.eq,mul_assoc]

section Formula
variable [StarRing R]

def shifted (P U : R) := star U * P * U

def bias (P U : R) := (axis P (shifted P U))^2

theorem shifted_idem (proj : P*P=P) (right : U*star U=1) :
    shifted P U * shifted P U = shifted P U := by
  unfold shifted
  simp only [mul_assoc]
  rw [← mul_assoc U (star U),right,one_mul,← mul_assoc P P,proj]

theorem bias_side (proj : P*P=P) (right : U*star U=1) (i : Bool) :
    Commute (bias P U) (side P i) :=
  commute_side (symmetric proj (shifted_idem proj right)) i

theorem bias_tick (tick : U*U*P=P*(U*U)) (left : star U*U=1) (right : U*star U=1) :
    Commute (bias P U) U := by
  have a : shifted P U * U = U * P := by
    unfold shifted
    rw [mul_assoc, mul_assoc, ← tick, ← mul_assoc, ← mul_assoc,left,one_mul]
  have b : U * shifted P U = P * U := by
    unfold shifted
    rw [← mul_assoc,← mul_assoc,right,one_mul]
  apply Commute.pow_left
  unfold Commute SemiconjBy axis
  rw [sub_mul,mul_sub,add_mul,mul_add,one_mul,mul_one,a,b,add_comm]

theorem star_side (sharp : star P=P) (i : Bool) : star (side P i) = side P i := by
  cases i <;> simp [side,sharp]

theorem shift_side (P : R) (left : star U*U=1) (i : Bool) :
    star U * side P i * U = side (shifted P U) i := by
  cases i with
  | true => rfl
  | false =>
    change star U * (1-P) * U = 1 - star U * P * U
    rw [mul_sub,mul_one,sub_mul,left]

theorem one_step (proj : P*P=P) (left : star U*U=1) (right : U*star U=1)
    (i b : Bool) :
    side P i * star U * side P (nextSide i b) * U * side P i =
    side P i * side (bias P U) b := by
  have stay : side P i * star U * side P i * U * side P i =
      side P i * bias P U := by
    rw [mul_assoc (side P i) (star U),mul_assoc (side P i) _ U,shift_side P left,
      ← (bias_side proj right i).eq]
    exact (either_side proj (shifted_idem proj right) i).symm
  cases b with
  | true => exact stay
  | false =>
    have h := complete P i
    have off : side P (!i) = 1 - side P i := eq_sub_of_add_eq' h
    change side P i * star U * side P (!i) * U * side P i = side P i * (1 - bias P U)
    rw [off,mul_sub,mul_one,sub_mul,sub_mul,stay,mul_assoc (side P i) (star U) U,
        left,mul_one,idem proj,mul_sub,mul_one]

/-- The entire pre-measurement effect is a polynomial of one operator.
    This is an operator identity, with no scalar bias or independent ticks assumed. -/
theorem effect_formula (proj : P*P=P) (sharp : star P=P) (tick : U*U*P=P*(U*U))
    (left : star U*U=1) (right : U*star U=1) (i : Bool) (xs : List Bool) :
    star (history P U i xs) * history P U i xs = side P i * weight (bias P U) xs := by
  induction xs generalizing i with
  | nil => simp [history,star_side sharp,idem proj,weight]
  | cons b xs ih =>
    let p := side P i
    let q := side P (nextSide i b)
    let k := history P U (nextSide i b) xs
    let w := weight (bias P U) xs
    have hw : Commute w U := weight_comm (bias_tick tick left right) _
    have hp : Commute w p := weight_comm (bias_side proj right i) _
    rw [history,star_mul,star_mul,star_side sharp,weight_cons]
    calc
      p * (star U * star k) * (k * U * p) =
          p * star U * (star k * k) * U * p := by simp only [mul_assoc]
      _ = p * star U * (q * w) * U * p := by
        rw [show star k * k = q*w from ih (nextSide i b)]
      _ = p * star U * q * U * p * w := by
        rw [← mul_assoc (p * star U) q w, mul_assoc _ w U,hw.eq,
          ← mul_assoc _ U w,mul_assoc _ w p,hp.eq,mul_assoc _ p w]
      _ = p * (side (bias P U) b * w) := by
        rw [show p * star U * q * U * p = p * side (bias P U) b from
          one_step proj left right i b,mul_assoc]

theorem history_effect (proj : P*P=P) (sharp : star P=P) (tick : U*U*P=P*(U*U))
    (left : star U*U=1) (right : U*star U=1) (i : Bool) (xs : List Bool) :
    let C := (P + star U * P * U - 1)^2
    let j := xs.count true
    star (history P U i xs) * history P U i xs =
      side P i * (C^j * (1-C)^(xs.length-j)) := by
  have v : xs.length - xs.count true = xs.count false := by
    rw [← counts xs, Nat.add_sub_cancel_left]
  dsimp only
  rw [v]
  exact effect_formula proj sharp tick left right i xs

end Formula

end
end Order353
#print axioms Order353.complete
#print axioms Order353.idem
#print axioms Order353.orth
#print axioms Order353.both
#print axioms Order353.support
#print axioms Order353.unread
#print axioms Order353.swap
#print axioms Order353.signed_swap
#print axioms Order353.signed_perm
#print axioms Order353.counts
#print axioms Order353.perm_of_counts
#print axioms Order353.binary
#print axioms Order353.exact_sign
#print axioms Order353.same_up_to_sign
#print axioms Order353.converse
#print axioms Order353.characterization
#print axioms Order353.same_effect
#print axioms Order353.same_branch
#print axioms Order353.align
#print axioms Order353.align_left
#print axioms Order353.exchange
#print axioms Order353.sandwich
#print axioms Order353.symmetric
#print axioms Order353.either_side
#print axioms Order353.commute_side
#print axioms Order353.weight_comm
#print axioms Order353.weight_cons
#print axioms Order353.shifted_idem
#print axioms Order353.bias_side
#print axioms Order353.bias_tick
#print axioms Order353.star_side
#print axioms Order353.shift_side
#print axioms Order353.one_step
#print axioms Order353.effect_formula
#print axioms Order353.history_effect

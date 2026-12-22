import Mathlib
namespace Shared
noncomputable section
variable {G : Type} [AddCommGroup G] [DecidableEq G]

def diff (x y : G) : ℝ := if x = y then 0 else 1
def row (p q : ℝ) (a b c d : G) : ℝ :=
  p^2 * diff a b + q^2 * diff c d +
    p*q*(diff a c + diff a d + diff b c + diff b d)
def small (p q : ℝ) := q^2 + 2*p*q
def large (p q : ℝ) := p^2 + 2*p*q
def both (p q : ℝ) (s : G) := 4*p*q + q^2*diff s (-s)

omit [AddCommGroup G] in
theorem basic (x y : G) : 0 ≤ diff x y ∧ diff x y ≤ 1 := by
  unfold diff
  split <;> norm_num
omit [AddCommGroup G] in
theorem tri (x y z : G) (h : x ≠ y) : 1 ≤ diff x z + diff y z := by
  unfold diff
  split_ifs <;> first | norm_num; done | grind
omit [AddCommGroup G] in
theorem pos (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (a b c d : G) :
    0 ≤ row p q a b c d := by
  have h : 0 ≤ p := hq.trans hp
  have := (basic a b).1
  have := (basic c d).1
  have := (basic a c).1
  have := (basic a d).1
  have := (basic b c).1
  have := (basic b d).1
  unfold row
  positivity
omit [AddCommGroup G] in
theorem heavy (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (a b c d : G) (ne : a ≠ b) :
    large p q ≤ row p q a b c d := by
  have cap : 2 ≤ diff a c + diff a d + diff b c + diff b d := by
    linarith [tri a b c ne,tri a b d ne]
  have eq : diff a b = 1 := ite_eq_right ne
  unfold large row
  rw [eq]
  linarith [mul_le_mul_of_nonneg_left cap (mul_nonneg (hq.trans hp) hq),
    mul_nonneg (sq_nonneg q) (basic c d).1]
omit [AddCommGroup G] in
theorem light (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (a c d : G)
    (ne : ¬(c=a ∧ d=a)) : small p q ≤ row p q a a c d := by
  have pq : 0 ≤ p*q := mul_nonneg (hq.trans hp) hq
  have t := mul_le_mul_of_nonneg_right hp hq
  unfold row small
  by_cases hc : c=a
  · subst c
    have hd : a ≠ d := by grind
    simp [diff,hd]
    linarith
  by_cases hd : d=a
  · subst d
    simp [diff,hc,Ne.symm hc]
    linarith
  have g := mul_nonneg (sq_nonneg q) (basic c d).1
  simp [diff,Ne.symm hc,Ne.symm hd] at g ⊢
  linarith

def pair (p q : ℝ) (s a g c e h f : G) :=
  row p q a g c e + row p q (e-s) (h-s) f g

theorem conflict (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (s a g c e h f : G) (hs : s ≠ 0) :
    small p q ≤ pair p q s a g c e h f ∧
    (¬ (a=g ∧ e=h) → large p q ≤ pair p q s a g c e h f) := by
  have x := pos p q hq hp a g c e
  have y := pos p q hq hp (e-s) (h-s) f g
  have ord : small p q ≤ large p q := by
    unfold small large
    nlinarith
  unfold pair
  by_cases u : a=g
  · by_cases v : e=h
    · subst g
      subst h
      refine ⟨?_,fun bad => False.elim (bad ⟨rfl,rfl⟩)⟩
      by_cases k : c=a ∧ e=a
      · have w : ¬ (f=e-s ∧ a=e-s) := by
          rintro ⟨_,j⟩
          apply hs
          rw [k.2] at j
          exact sub_eq_self.mp j.symm
        linarith [light p q hq hp (e-s) f a w]
      linarith [light p q hq hp a c e k]
    have t := heavy p q hq hp (e-s) (h-s) f g (by simpa)
    exact ⟨by linarith,fun _ => by linarith⟩
  have t := heavy p q hq hp a g c e u
  exact ⟨by linarith,fun _ => by linarith⟩

theorem twoShift (p q : ℝ) (s a : G) (hs : s ≠ 0) :
    row p q (a-s) (a-s) (a-s-s) a = both p q s := by
  have eq : diff (a-s-s) a = diff s (-s) := by
    have h : (a-s-s=a) ↔ (s= -s) := by
      constructor <;> intro t <;> linear_combination (norm := abel) -t
    simp only [diff,h]
  have eq1 : a-s ≠ a-s-s := by simpa using (show a ≠ a-s from fun h => hs (sub_eq_self.mp h.symm))
  have eq2 : a-s ≠ a := by simpa
  unfold both row
  rw [eq]
  simp [diff,eq1,eq2]
  ring

theorem folded (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (s a c b f : G) (hs : s ≠ 0)
    (tr : a + a + f + a - b - c - b - b = -(s+s)) :
    both p q s ≤ pair p q s a a c b b f := by
  unfold pair
  by_cases h : c=a ∧ b=a
  · obtain ⟨hc,hb⟩ := h
    subst c b
    have hf : f = a - s - s := by linear_combination (norm := abel) tr
    rw [hf,twoShift p q s a hs]
    linarith [pos p q hq hp a a a a]
  by_cases k : f=b-s ∧ a=b-s
  · obtain ⟨hf,ha⟩ := k
    subst f a
    have hc : c = b-s-s := by linear_combination (norm := abel) -tr
    rw [hc,twoShift p q s b hs]
    linarith [pos p q hq hp (b-s) (b-s) (b-s) (b-s)]
  have v := light p q hq hp a c b h
  have u := light p q hq hp (b-s) f a k
  unfold both
  unfold small at v u
  linarith [mul_le_mul_of_nonneg_left (basic s (-s)).2 (sq_nonneg q),sq_nonneg q]

def loss (p q : ℝ) (s a b c d e f g h : G) :=
  pair p q s a g c e h f + pair p q s a d c b h f

theorem unrestricted (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (s a b c d e f g h : G)
    (hs : s ≠ 0) : 2*small p q ≤ loss p q s a b c d e f g h := by
  unfold loss
  linarith [(conflict p q hq hp s a g c e h f hs).1,
    (conflict p q hq hp s a d c b h f hs).1]

theorem localBound (p q : ℝ) (hq : 0 ≤ q) (hp : q ≤ p) (s a b c d e f g h : G)
    (hs : s ≠ 0) (tr : a+d+f+g-b-c-e-h = -(s+s)) :
    min (large p q + small p q) (2*both p q s) ≤ loss p q s a b c d e f g h := by
  unfold loss
  obtain ⟨x,u⟩ := conflict p q hq hp s a g c e h f hs
  obtain ⟨y,v⟩ := conflict p q hq hp s a d c b h f hs
  by_cases k : a=g ∧ e=h
  · by_cases l : a=d ∧ b=h
    · obtain ⟨ag,eh⟩ := k
      obtain ⟨ad,bh⟩ := l
      subst g d e b
      apply le_trans (min_le_right _ _)
      linarith [folded p q hq hp s a c h f hs tr]
    exact le_trans (min_le_left _ _) (by linarith [v l])
  exact le_trans (min_le_left _ _) (by linarith [u k])

theorem optimalFree (p q : ℝ) (s : G) (hs : s ≠ 0) :
    loss p q s 0 0 0 0 0 (-s) 0 0 = 2*small p q := by
  simp [loss,pair,row,diff,small,hs]
  ring

theorem optimalFirst (p q : ℝ) (s : G) (hs : s ≠ 0) :
    loss p q s 0 0 0 (-s) 0 (-s) 0 0 = large p q + small p q := by
  simp [loss,pair,row,diff,large,small,hs]
  ring

theorem optimalSecond (p q : ℝ) (s : G) (hs : s ≠ 0) :
    loss p q s 0 s (-s) 0 s 0 0 s = 2*both p q s := by
  simp [loss,pair,row,diff,both,hs,Ne.symm hs,show (-s=s) ↔ (s= -s) from eq_comm]
  ring

theorem threeToOne (s a b c d e f g h : G) (hs : s ≠ 0)
    (tr : a+d+f+g-b-c-e-h = -(s+s)) :
    1 - loss (3/4) (1/4) s a b c d e f g h / 8 ≤ 53/64 := by
  have z := localBound (3/4) (1/4) (by norm_num) (by norm_num) s a b c d e f g h hs tr
  have hz := (basic s (-s)).1
  unfold large small both at z
  rcases min_le_iff.mp z with r|r <;> linarith

end
end Shared
#print axioms Shared.basic
#print axioms Shared.tri
#print axioms Shared.pos
#print axioms Shared.heavy
#print axioms Shared.light
#print axioms Shared.conflict
#print axioms Shared.twoShift
#print axioms Shared.folded
#print axioms Shared.unrestricted
#print axioms Shared.localBound
#print axioms Shared.optimalFree
#print axioms Shared.optimalFirst
#print axioms Shared.optimalSecond
#print axioms Shared.threeToOne

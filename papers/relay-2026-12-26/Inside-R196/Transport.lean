import Single
import TwoRadii

namespace Transport
open Window

theorem correction {m c t w : ℝ} (hc : 0 < c) (hw : 0 ≤ w)
    (eq : w^2 = m^2 + (c*t)^2) :
    c*t ≤ w ∧ t*(w - c*t) ≤ m^2/(2*c) := by
  have low : c*t ≤ w := by nlinarith [sq_nonneg m]
  refine ⟨low, (le_div_iff₀ (by linarith only [hc] : 0 < 2*c)).mpr ?_⟩
  nlinarith only [eq,sq_nonneg (w-c*t)]

def Reading (E T : ℝ) : Prop := Window.Test E T ∨ Single.Test E T

theorem under {E T : ℝ} (h : Reading E T) : E ≤ T :=
  h.elim Window.ceiling Single.ceiling

theorem one {t a b E L D A B : ℝ} (pt : 0 < t)
    (floor : 3*t*a ≤ E) (recoil : t*(L-t*a) ≤ A)
    (emission : t*(D-t*b) ≤ B)
    (reading : Reading E (L+2*D)) :
    2*t^2*(a-b) ≤ A+2*B := by
  have h := floor.trans (under reading)
  linarith only [mul_le_mul_of_nonneg_left h pt.le,recoil,emission]

def Sequence (a b : ℝ) : Prop :=
  ∃ A B : ℝ, ∀ k : ℝ, ∃ t E L D : ℝ,
    0 < t ∧ k < t^2 ∧ 3*t*a ≤ E ∧ t*(L-t*a) ≤ A ∧ t*(D-t*b) ≤ B ∧
    Reading E (L+2*D)

theorem limit {a b : ℝ} (h : Sequence a b) : a ≤ b := by
  obtain ⟨A,B,test⟩ := h
  by_contra! bad
  obtain ⟨_,_,_,_,pt,big,low,l,d,u⟩ := test ((A+2*B)/(2*(a-b)))
  have hi := (div_lt_iff₀ (mul_pos (by linarith : (0:ℝ) < 2) (sub_pos.mpr bad))).mp big
  linarith only [hi,one pt low l d u]

variable {S : Type*} {R : S → S → Prop}

theorem path {s : S → ℝ} (edges : ∀ i j, R i j → Sequence (s i) (s j))
    {i j : S} (p : Relation.ReflTransGen R i j) : s i ≤ s j := by
  induction p with
  | refl => exact le_rfl
  | tail _ step ih => exact ih.trans (limit (edges _ _ step))

def Connected (r : S → S → Prop) : Prop := ∀ i j, Relation.ReflTransGen r i j

theorem signed {d c : S → ℝ} {r : S → S → Prop}
    (forward : Connected R) (back : Connected r)
    (pos : ∀ i j, R i j → Sequence (d i+c i) (d j+c j))
    (neg : ∀ i j, r i j → Sequence (-d i+c i) (-d j+c j))
    (i j : S) : d i = d j ∧ c i = c j := by
  have p := le_antisymm (path (s:=fun x => d x+c x) pos (forward i j))
    (path (s:=fun x => d x+c x) pos (forward j i))
  have n := le_antisymm (path (s:=fun x => -d x+c x) neg (back i j))
    (path (s:=fun x => -d x+c x) neg (back j i))
  constructor <;> linarith

theorem shared {d c : S → ℝ} {r : S → S → Prop}
    (forward : Connected R) (back : Connected r)
    (pos : ∀ i j, R i j → Sequence (d i+c i) (d j+c j))
    (neg : ∀ i j, r i j → Sequence (-d i+c i) (-d j+c j))
    (i j : S) {I J : Type*} [Fintype I] [Fintype J] {A : I → ℝ} {B : J → ℝ}
    {t u v w : ℝ} (h : 0 < t^2) (k : t^2 < u^2) (m : 0 < v^2) (n : v^2 < w^2)
    (al : TwoRadii.factored A ((c i)^2) t) (ah : TwoRadii.factored A ((c i)^2) u)
    (bl : TwoRadii.factored B ((c j)^2) v) (bh : TwoRadii.factored B ((c j)^2) w) :
    d i = d j ∧ ∀ p q, (A p)^2 = (B q)^2 := by
  have eq := signed forward back pos neg i j
  have sa := TwoRadii.recover h k (TwoRadii.combine al) (TwoRadii.combine ah)
  have sb := TwoRadii.recover m n (TwoRadii.combine bl) (TwoRadii.combine bh)
  exact ⟨eq.1,fun p q => (sa p).trans ((congrArg (fun z : ℝ => z^2) eq.2).trans (sb q).symm)⟩

end Transport

#print axioms Transport.correction
#print axioms Transport.under
#print axioms Transport.one
#print axioms Transport.limit
#print axioms Transport.path
#print axioms Transport.signed
#print axioms Transport.shared

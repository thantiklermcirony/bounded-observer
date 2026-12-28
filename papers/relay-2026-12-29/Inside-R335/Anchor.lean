import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Module

/-!
R335. An order constraint on the mean of three comparison vectors.
Real inner products suffice by realification. The final theorem makes
the comparison identities and order assumption explicit.
-/

namespace Anchor335
noncomputable section
open scoped RealInnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def avg (x y z : H) : H := (1/3 : ℝ) • (x+y+z)
def E (x y z : H) : ℝ := (‖x‖^2+‖y‖^2+‖z‖^2)/3

theorem centred (x y z : H) :
    E (x-avg x y z) (y-avg x y z) (z-avg x y z) =
    E x y z - ‖avg x y z‖^2 := by
  simp only [E, avg, norm_sub_sq_real, norm_add_sq_real, inner_add_left,
    inner_add_right, real_inner_self_eq_norm_sq, real_inner_smul_right, norm_smul, Real.norm_eq_abs, sq_abs, mul_pow]
  rw [real_inner_comm y x, real_inner_comm z x, real_inner_comm z y]
  ring

theorem young (k : ℝ) (x y : H) :
    2*k*⟪x,y⟫ ≤ k^2*‖x‖^2+‖y‖^2 := by
  have h := sq_nonneg ‖k • x-y‖
  rw [norm_sub_sq_real,real_inner_smul_left,norm_smul,Real.norm_eq_abs,mul_pow,sq_abs] at h
  linarith

theorem anchor (a b c x y z : H) :
    2*(⟪a,x⟫+⟪b,y⟫+⟪c,z⟫)/3 ≤
      E a b c - (7/8)*‖avg a b c‖^2 + E x y z + 7*‖avg x y z‖^2 := by
  have h := centred (a-x) (b-y) (c-z)
  rw [show avg (a-x) (b-y) (c-z) = avg a b c - avg x y z by
    unfold avg
    module] at h
  have hp : 0 ≤ E (a-x) (b-y) (c-z) - ‖avg a b c - avg x y z‖^2 := by
    rw [← h]
    unfold E
    positivity
  unfold E at hp ⊢
  simp only [norm_sub_sq_real] at hp
  linarith only [hp,young (1/8) (avg a b c) (avg x y z)]

theorem difference (a b c : H) : E (b-c) (c-a) (a-b) ≤ 3*E a b c := by
  have h := sq_nonneg ‖a+b+c‖
  simp only [E,norm_sub_sq_real,norm_add_sq_real,inner_add_left] at h ⊢
  rw [real_inner_comm a c]
  linarith

theorem step (x y : H) :
    7*‖(1/2 : ℝ) • (x+y)‖^2 ≤ 2*‖x‖^2 + 14*‖y‖^2 := by
  rw [norm_smul,Real.norm_eq_abs,mul_pow,sq_abs,norm_add_sq_real]
  linarith only [young (1/7) x y]

theorem cycle (a b c x y z r s t : H)
    (hr : r = (1/2 : ℝ) • ((b-c) - (y+z)))
    (hs : s = (1/2 : ℝ) • ((c-a) - (z+x)))
    (ht : t = (1/2 : ℝ) • ((a-b) - (x+y))) :
    7*E r s t + 7*‖avg r s t‖^2 ≤ 6*E a b c + 14*E x y z := by
  have hm : avg r s t = -(avg x y z) := by
    rw [hr,hs,ht]
    unfold avg
    module
  have u := centred r s t
  have v := centred x y z
  rw [show r-avg r s t = (1/2 : ℝ) • ((b-c)+(x-avg x y z)) by
        rw [hr,hs,ht]
        unfold avg
        module,
      show s-avg r s t = (1/2 : ℝ) • ((c-a)+(y-avg x y z)) by
        rw [hr,hs,ht]
        unfold avg
        module,
      show t-avg r s t = (1/2 : ℝ) • ((a-b)+(z-avg x y z)) by
        rw [hr,hs,ht]
        unfold avg
        module] at u
  have d := difference a b c
  rw [hm,norm_neg] at u ⊢
  unfold E at u v d ⊢
  linarith only [u,v,d,step (b-c) (x-avg x y z),step (c-a) (y-avg x y z),
    step (a-b) (z-avg x y z)]

def compareSign (a b : ℝ) : ℝ := if a < b then -1 else if b < a then 1 else 0

/-- Pointwise order constraint at the common large setting, including ties. -/
theorem order (a b c : ℝ) :
    let x := compareSign b c
    let y := compareSign c a
    let z := compareSign a b
    (x^2+y^2+z^2)/3 - (7/8)*((x+y+z)/3)^2 ≤ 65/72 := by
  dsimp only [compareSign]
  split_ifs <;> linarith

/-- S and L count ties of the distinguished input with exactly one of the
other two. τ is the average cross-setting pair tie probability. -/
theorem ceiling (a b c x y z r s t i j k : H) (Z V S L τ : ℝ)
    (hr : r = (1/2 : ℝ) • ((b-c) - (y+z)))
    (hs : s = (1/2 : ℝ) • ((c-a) - (z+x)))
    (ht : t = (1/2 : ℝ) • ((a-b) - (x+y)))
    (hord : E i j k - (7/8)*‖avg i j k‖^2 ≤ 65/72)
    (hsmall : E r s t = Z+S/4)
    (hmixed : (⟪i,r⟫+⟪j,s⟫+⟪k,t⟫)/3 = Z+S/2)
    (hlarge : E x y z = V+L/4)
    (hpair : E a b c + E x y z = 1-τ)
    (hsingle : L ≤ 2*τ) :
    (1+Z-V)/2 ≤ 1073/1152 - τ/8 - 5*S/32 := by
  have p := cycle a b c x y z r s t hr hs ht
  have q := anchor i j k r s t
  linarith only [p,q,hord,hsmall,hmixed,hlarge,hpair,hsingle]

#print axioms centred
#print axioms young
#print axioms anchor
#print axioms difference
#print axioms step
#print axioms cycle
#print axioms order
#print axioms ceiling

end
end Anchor335

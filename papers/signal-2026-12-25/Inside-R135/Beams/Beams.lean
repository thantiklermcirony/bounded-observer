import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Beams
noncomputable section

/-- An entry represents a nonzero transfer seen from a reference lab.
    d and l are independent directional calibrations in the final rest lab. -/
structure Entry where
  x : ℝ
  y : ℝ
  d : ℝ
  l : ℝ
  outPos : 0 < y
  loss : y < x
  right : d*x=y
  left : l*y=x

def time (i : Entry) := (i.l+i.d)/2
def travel (i : Entry) := (i.l-i.d)/2
def delta (i : Entry) := 1/i.y-1/i.x
def mass (i : Entry) := 2*i.x*i.y/(i.x-i.y)
def K (i : Entry) := i.x-i.y
def P (i : Entry) := i.x+i.y

def cross (i j : Entry) : Prop :=
  j.d*(j.x-i.x)=i.l*(j.y-i.y)

theorem input (i : Entry) : 0 < i.x := lt_trans i.outPos i.loss

theorem inverse (i : Entry) : i.d*i.l = 1 := by
  apply mul_right_cancel₀ (input i).ne'
  rw [mul_assoc,mul_comm i.l,← mul_assoc,i.right,mul_comm i.y,i.left,one_mul]

theorem interval (i : Entry) : time i ^ 2 - travel i ^ 2 = 1 := by
  unfold time travel
  linarith [inverse i]

theorem audit (x y u v d l : ℝ) :
    x*y*(u-v)-u*v*(x-y) =
    u*y*(d*(u-x)-l*(v-y))-y*(u-x)*(d*u-v)+u*(v-y)*(l*y-x) := by
  ring

theorem contrast (i j : Entry) :
    (delta j-delta i) * (i.x*j.y) = j.d*(j.x-i.x)-i.l*(j.y-i.y) := by
  have h := audit i.x i.y j.x j.y j.d i.l
  rw [j.right,i.left] at h
  have a := i.outPos
  have b := j.outPos
  have c := input i
  have d := input j
  unfold delta
  field_simp
  linarith

theorem shift_iff (i j : Entry) : cross i j ↔ delta i=delta j := by
  have h := contrast i j
  unfold cross
  constructor
  · intro e
    rw [e,sub_self] at h
    exact (sub_eq_zero.mp ((mul_eq_zero.mp h).resolve_right
      (mul_pos (input i) j.outPos).ne')).symm
  · intro e
    rw [e,sub_self,zero_mul] at h
    exact sub_eq_zero.mp h.symm

theorem pos (i : Entry) : 0 < mass i :=
  div_pos (mul_pos (mul_pos (by norm_num) (input i)) i.outPos) (sub_pos.mpr i.loss)

theorem normalize (i : Entry) : mass i*delta i=2 := by
  have a := i.outPos
  have b := input i
  have c := sub_pos.mpr i.loss
  unfold mass delta
  field_simp

theorem common (i j : Entry) : cross i j ↔ mass i=mass j := by
  rw [shift_iff]
  have h : 0 < delta i := by
    by_contra! n
    have := mul_nonpos_of_nonneg_of_nonpos (pos i).le n
    linarith [normalize i]
  constructor
  · intro e
    apply mul_right_cancel₀ h.ne'
    rw [normalize,e,normalize]
  · intro e
    apply mul_left_cancel₀ (pos j).ne'
    rw [normalize,← e,normalize]

theorem components (i : Entry) :
    K i = mass i*(time i-1) ∧ P i = mass i*travel i := by
  have h := sub_pos.mpr i.loss
  have a : i.d = i.y/i.x := (eq_div_iff (input i).ne').mpr i.right
  have b : i.l = i.x/i.y := (eq_div_iff i.outPos.ne').mpr i.left
  have c := input i
  have e := i.outPos
  unfold K P mass time travel
  rw [a,b]
  constructor <;> field_simp <;> ring

theorem shell (i : Entry) : (K i+mass i)^2-(P i)^2=(mass i)^2 := by
  rw [(components i).1,(components i).2]
  linear_combination (mass i)^2 * interval i

theorem scaled (i : Entry) (s : ℝ) (h : mass i=s) :
    (K i+s)^2-(P i)^2=s^2 ∧ P i=s*travel i ∧ K i=s*(time i-1) := by
  rw [← h]
  exact ⟨shell i,(components i).2,(components i).1⟩


/-- A finite walk permits either orientation on each tested comparison. -/
inductive Walk {I : Type} (edge : I → I → Prop) (s : I) : I → ℕ → Prop where
  | start : Walk edge s s 0
  | step {i j : I} {n : ℕ} : Walk edge s i n → (edge i j ∨ edge j i) → Walk edge s j (n+1)

variable {I : Type} (row : I → Entry) (edge : I → I → Prop)

theorem transport (test : ∀ i j, edge i j → cross (row i) (row j))
    {s j : I} {n : ℕ} (w : Walk edge s j n) : mass (row s)=mass (row j) := by
  induction w with
  | start => rfl
  | step _ e ih =>
    apply ih.trans
    rcases e with e|e
    · exact (common _ _).mp (test _ _ e)
    · exact ((common _ _).mp (test _ _ e)).symm

theorem drift (ε : ℝ)
    (test : ∀ i j, edge i j → |delta (row j)-delta (row i)| ≤ ε)
    {s j : I} {n : ℕ} (w : Walk edge s j n) :
    |delta (row j)-delta (row s)| ≤ n*ε := by
  induction w with
  | start => simp
  | @step i j n _ e ih =>
    have h : |delta (row j)-delta (row i)| ≤ ε := by
      rcases e with e|e
      · exact test i j e
      · rw [abs_sub_comm]; exact test j i e
    rw [Nat.cast_succ,abs_le]
    constructor <;> linarith [abs_le.mp ih,abs_le.mp h]

theorem allFrames (s : I) (conn : ∀ i : I, ∃ n, Walk edge s i n)
    (test : ∀ i j, edge i j → cross (row i) (row j)) :
    ∃ M : ℝ, 0 < M ∧
      (∀ i, (K (row i)+M)^2-(P (row i))^2=M^2 ∧
        P (row i)=M*travel (row i) ∧ K (row i)=M*(time (row i)-1)) ∧
      (∀ i j k, P (row i)=P (row j)+P (row k) →
        travel (row i)=travel (row j)+travel (row k)) ∧
      (∀ i j, cross (row i) (row j)) := by
  let M := mass (row s)
  have u (i : I) : mass (row i)=M := by
    obtain ⟨n,w⟩ := conn i
    exact (transport row edge test w).symm
  refine ⟨M,pos _,fun i => scaled _ _ (u i),?_,?_⟩
  · intro i j k p
    apply mul_left_cancel₀ (show M ≠ 0 from (pos _).ne')
    rw [mul_add,← (scaled _ _ (u i)).2.1,← (scaled _ _ (u j)).2.1,
      ← (scaled _ _ (u k)).2.1]
    exact p
  · intro i j
    exact (common _ _).mpr ((u i).trans (u j).symm)

theorem station (i : Entry) : (K i + mass i)*time i - P i*travel i = mass i := by
  rw [(components i).1,(components i).2]
  linear_combination mass i * interval i


end
end Beams

#print axioms Beams.input
#print axioms Beams.inverse
#print axioms Beams.interval
#print axioms Beams.audit
#print axioms Beams.contrast
#print axioms Beams.shift_iff
#print axioms Beams.pos
#print axioms Beams.normalize
#print axioms Beams.common
#print axioms Beams.components
#print axioms Beams.shell
#print axioms Beams.scaled
#print axioms Beams.transport
#print axioms Beams.drift
#print axioms Beams.allFrames
#print axioms Beams.station

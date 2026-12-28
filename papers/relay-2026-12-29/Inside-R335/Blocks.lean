import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-!
R335. A binary tree of averages in an arbitrary real inner product space.
Only nodes at depths d ≤ h and indices i < 2^d enter the hypotheses.
The bound concerns the squared norm of the difference of two siblings.
-/

namespace Blocks335
open scoped RealInnerProductSpace

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℝ H]

def Averages (x : ℕ → ℕ → H) (h : ℕ) : Prop :=
  ∀ d < h, ∀ i < 2^d,
    x d i = (1/2 : ℝ) • (x (d+1) (2*i) + x (d+1) (2*i+1))

def gap (x : ℕ → ℕ → H) (d i : ℕ) : ℝ :=
  ‖x (d+1) (2*i) - x (d+1) (2*i+1)‖^2

theorem splitEnergy {u v w : H} (h : u = (1/2 : ℝ) • (v+w)) :
    4*‖u‖^2 + ‖v-w‖^2 = 2*(‖v‖^2 + ‖w‖^2) := by
  rw [h,norm_smul,Real.norm_eq_abs,abs_of_pos (by norm_num : (0:ℝ) < 1/2),
    mul_pow,norm_add_sq_real,norm_sub_sq_real]
  ring

theorem increase {u v w : H} {δ : ℝ}
    (h : u = (1/2 : ℝ) • (v+w)) (sep : 4*δ < ‖v-w‖^2) :
    ‖u‖^2 + δ < ‖v‖^2 ∨ ‖u‖^2 + δ < ‖w‖^2 := by
  by_contra! hbad
  linarith [splitEnergy h,hbad.1,hbad.2]

/-- If every gap exceeds 4δ, following a higher energy child at each
step reaches a node whose squared norm has increased by more than nδ. -/
theorem climb {x : ℕ → ℕ → H} {h : ℕ} {δ : ℝ}
    (avg : Averages x h) (sep : ∀ d < h, ∀ i < 2^d, 4*δ < gap x d i)
    (n : ℕ) (hn : 0 < n) (nh : n ≤ h) :
    ∃ i < 2^n, ‖x 0 0‖^2 + (n:ℝ)*δ < ‖x n i‖^2 := by
  induction n with
  | zero => omega
  | succ n ih =>
    have prev : ∃ i < 2^n, ‖x 0 0‖^2 + (n:ℝ)*δ ≤ ‖x n i‖^2 := by
      rcases Nat.eq_zero_or_pos n with rfl | hp
      · exact ⟨0,by simp,by simp⟩
      · obtain ⟨i,hi,he⟩ := ih hp (by omega)
        exact ⟨i,hi,he.le⟩
    obtain ⟨i,hi,he⟩ := prev
    have nd : n < h := by omega
    rw [pow_succ,Nat.cast_succ]
    rcases increase (avg n nd i hi) (sep n nd i hi) with hL | hR
    · exact ⟨2*i,by omega,by linarith⟩
    · exact ⟨2*i+1,by omega,by linarith⟩

/-- The available energy is the leaf budget less the squared root norm. -/
theorem budget {x : ℕ → ℕ → H} {h : ℕ} {B : ℝ}
    (hh : 0 < h) (avg : Averages x h) (leaves : ∀ i < 2^h, ‖x h i‖^2 ≤ B) :
    ∃ d < h, ∃ i < 2^d, gap x d i ≤ 4*(B-‖x 0 0‖^2)/(h:ℝ) := by
  by_contra! bad
  have hp : 0 < (h:ℝ) := by exact_mod_cast hh
  let δ := (B-‖x 0 0‖^2)/(h:ℝ)
  have sep : ∀ d < h, ∀ i < 2^d, 4*δ < gap x d i := by
    intro d hd i hi
    unfold δ
    rw [← mul_div_assoc]
    exact bad d hd i hi
  obtain ⟨i,hi,he⟩ := climb avg sep h hh le_rfl
  unfold δ at he
  rw [mul_div_cancel₀ _ hp.ne'] at he
  linarith [leaves i hi]

theorem siblings {x : ℕ → ℕ → H} {h : ℕ}
    (hh : 0 < h) (avg : Averages x h) (leaves : ∀ i < 2^h, ‖x h i‖^2 ≤ 3) :
    ∃ d < h, ∃ i < 2^d,
      ‖x (d+1) (2*i) - x (d+1) (2*i+1)‖^2 ≤ 12/(h:ℝ) := by
  obtain ⟨d,hd,i,hi,he⟩ := budget hh avg leaves
  have hp : 0 ≤ (h:ℝ) := by positivity
  exact ⟨d,hd,i,hi,he.trans (div_le_div_of_nonneg_right
    (by linarith [sq_nonneg ‖x 0 0‖]) hp)⟩

#print axioms splitEnergy
#print axioms increase
#print axioms climb
#print axioms budget
#print axioms siblings

end Blocks335

import Mathlib

/-!
R375. Forward Toeplitz scores for a contraction with an explicit loss map.
The loss space need not be the state space.
-/
namespace Loss375
open Finset
open scoped InnerProductSpace
noncomputable section

variable {𝕜 V W : Type*} [RCLike 𝕜]
    [NormedAddCommGroup V] [InnerProductSpace 𝕜 V]
    [NormedAddCommGroup W] [InnerProductSpace 𝕜 W]

def Split (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) : Prop :=
  ∀ x y, ⟪U x,U y⟫_𝕜 + ⟪E x,E y⟫_𝕜 = ⟪x,y⟫_𝕜

def z (U : Module.End 𝕜 V) : List V → V
  | [] => 0
  | x :: l => x + U (z U l)

def score (U : Module.End 𝕜 V) : List V → ℝ
  | [] => 0
  | x :: l => ‖x‖^2 + 2 * RCLike.re ⟪x,U (z U l)⟫_𝕜 + score U l

/-- One loss per proper suffix. The empty suffix has zero loss. -/
def losses (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) : List V → ℝ
  | [] => 0
  | _ :: l => ‖E (z U l)‖^2 + losses U E l

variable {U : Module.End 𝕜 V} {E : V →ₗ[𝕜] W}

theorem split_norm (h : Split U E) (x : V) :
    ‖U x‖^2 + ‖E x‖^2 = ‖x‖^2 := by
  have hh := congrArg RCLike.re (h x x)
  rwa [map_add,inner_self_eq_norm_sq,inner_self_eq_norm_sq,inner_self_eq_norm_sq] at hh

theorem z_sum (U : Module.End 𝕜 V) (l : List V) :
    z U l = ∑ i ∈ range l.length, (U^i) (l[i]?.getD 0) := by
  induction l with
  | nil => simp [z]
  | cons a l ih =>
    rw [z,ih,List.length_cons,sum_range_succ',map_sum]
    simp only [List.getElem?_cons_zero,Option.getD_some,pow_zero,one_apply_eq_self,
      List.getElem?_cons_succ,pow_succ',mul_apply_eq_comp,add_comm]

/-- Each recursive row requires only forward cross moments. -/
theorem score_row (U : Module.End 𝕜 V) (x : V) (l : List V) :
    score U (x :: l) = ‖x‖^2 +
      2 * RCLike.re (∑ i ∈ range l.length, ⟪x,(U^(i+1)) (l[i]?.getD 0)⟫_𝕜) +
      score U l := by
  rw [score,z_sum,map_sum,inner_sum]
  simp only [pow_succ',mul_apply_eq_comp]

theorem decompose (h : Split U E) (l : List V) :
    score U l = ‖z U l‖^2 + losses U E l := by
  induction l with
  | nil => simp [score,z,losses]
  | cons x l ih =>
    rw [score,ih,z,losses,norm_add_sq (𝕜 := 𝕜)]
    linarith only [split_norm h (z U l)]

theorem losses_nonneg (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) (l : List V) :
    0 ≤ losses U E l := by
  induction l with
  | nil => exact le_rfl
  | cons x l ih =>
    rw [losses]
    exact add_nonneg (sq_nonneg _) ih

theorem score_nonneg (h : Split U E) (l : List V) : 0 ≤ score U l := by
  rw [decompose h]
  exact add_nonneg (sq_nonneg _) (losses_nonneg _ _ _)

theorem append_le (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) (a b : List V) :
    losses U E b ≤ losses U E (a ++ b) := by
  induction a with
  | nil => exact le_rfl
  | cons x a ih =>
    rw [List.cons_append,losses]
    exact ih.trans (le_add_of_nonneg_left (sq_nonneg _))

/-- Any proper suffix contributes its loss, along with all shorter losses. -/
theorem suffix_bound (h : Split U E) (a : List V) (x : V) (b : List V) :
    ‖E (z U b)‖^2 + losses U E b ≤ score U (a ++ x :: b) := by
  rw [decompose h]
  apply le_trans _ (le_add_of_nonneg_left (sq_nonneg _))
  exact append_le U E a (x :: b)

theorem terminal_loss (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) (a : List V) (x w : V) :
    ‖E w‖^2 ≤ losses U E (a ++ [x,w]) := by
  have hh := append_le U E a [x,w]
  simpa [losses,z] using hh

/-- At least two list entries are required. -/
theorem terminal_bound (h : Split U E) (a : List V) (x w : V) :
    ‖E w‖^2 ≤ score U (a ++ [x,w]) := by
  rw [decompose h]
  exact (terminal_loss U E a x w).trans (le_add_of_nonneg_left (sq_nonneg _))

theorem terminal_zero (h : Split U E) {a : List V} {x w : V}
    (hz : score U (a ++ [x,w]) = 0) : E w = 0 := by
  have he := terminal_bound h a x w
  rw [hz] at he
  exact norm_eq_zero.mp (sq_eq_zero_iff.mp (le_antisymm he (sq_nonneg _)))

/-- If equality holds at the terminal bound, every proper suffix with
at least two entries has zero loss at its own accumulated vector. -/
theorem sharp_suffix (h : Split U E) {a b : List V} {x y w : V}
    (he : score U (a ++ x :: (b ++ [y,w])) = ‖E w‖^2) :
    E (z U (b ++ [y,w])) = 0 := by
  have hh := suffix_bound h a x (b ++ [y,w])
  rw [he] at hh
  rw [← norm_eq_zero,← sq_eq_zero_iff]
  linarith only [hh,terminal_loss U E b y w,sq_nonneg ‖E (z U (b ++ [y,w]))‖]

def Clear (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) (l : List V) :=
  ∀ (a : List V) (x : V) (b : List V), l = a ++ x :: b → E (z U b) = 0

theorem no_losses (U : Module.End 𝕜 V) (E : V →ₗ[𝕜] W) (l : List V) :
    losses U E l = 0 ↔ Clear U E l := by
  constructor
  · rintro hz a x b rfl
    have he := append_le U E a (x :: b)
    rw [hz,losses] at he
    rw [← norm_eq_zero,← sq_eq_zero_iff]
    linarith only [he,losses_nonneg U E b,sq_nonneg ‖E (z U b)‖]
  · induction l with
    | nil => exact fun _ => rfl
    | cons x l ih =>
      intro hc
      have ht : Clear U E l := by
        intro a y b hb
        exact hc (x :: a) y b (by rw [hb,List.cons_append])
      rw [losses,hc [] x l rfl,ih ht,norm_zero]
      norm_num

theorem zero_iff (h : Split U E) (l : List V) :
    score U l = 0 ↔ z U l = 0 ∧ Clear U E l := by
  rw [decompose h,← no_losses]
  constructor
  · intro hz
    have hn := losses_nonneg U E l
    have hp := sq_nonneg ‖z U l‖
    constructor
    · rw [← norm_eq_zero,← sq_eq_zero_iff]
      linarith only [hz,hn,hp]
    · linarith only [hz,hn,hp]
  · rintro ⟨he,hl⟩
    simp [he,hl]

#print axioms split_norm
#print axioms z_sum
#print axioms score_row
#print axioms decompose
#print axioms losses_nonneg
#print axioms score_nonneg
#print axioms append_le
#print axioms suffix_bound
#print axioms terminal_loss
#print axioms terminal_bound
#print axioms terminal_zero
#print axioms sharp_suffix
#print axioms no_losses
#print axioms zero_iff

end
end Loss375

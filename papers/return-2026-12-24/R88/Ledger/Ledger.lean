import Sharp
import BoundedObserver.Einstein
open BoundedObserver
noncomputable section
namespace Ledger
open Horizon
def A (h : ℕ) : ℝ := Nat.fib (h+2)
def B (h : ℕ) : ℝ := Nat.fib (h+1)
def D (h : ℕ) : ℝ := A h ^ 2 + B h ^ 2
def J (h : ℕ) : ℝ := A h ^ 2 + 4 * A h * B h - B h ^ 2
def z (h : ℕ) : ℝ := J h / (Real.sqrt 5 * D h)
def v : ℝ := Real.sqrt 5 / 3
def phi : ℝ := (1 + Real.sqrt 5) / 2

theorem population (h : ℕ) :
    ((↑((words (h+1)).filter (fun w => showBit w = false)).card : ℝ) = A h) ∧
    (↑(Fintype.card (Space h)) : ℝ) = A h + B h := by
  constructor
  · rw [zeroSet, Finset.card_image_of_injective _ (show Function.Injective (@List.cons Bool false)
      from fun _ _ e => (List.cons.inj e).2), count]
    rfl
  · rw [(sharp h).1, Nat.fib_add_two (n:=h+1), Nat.cast_add, add_comm]
    rfl

theorem move (h : ℕ) : A (h+1) = A h + B h ∧ B (h+1) = A h := by
  constructor
  · unfold A B
    rw [Nat.fib_add_two (n:=h+1),Nat.cast_add,add_comm]
  · rfl

theorem positive (h : ℕ) : 0 < D h := by
  have aux : 0 < A h ∧ 0 < B h := by
    induction h with
    | zero => norm_num [A,B,Nat.fib]
    | succ h ih =>
      rw [(move h).1, (move h).2]
      exact ⟨add_pos ih.1 ih.2,ih.1⟩
  exact add_pos (pow_pos aux.1 _) (pow_pos aux.2 _)

theorem boost (h : ℕ) :
    2*D (h+1) = 3*D h + J h ∧ 2*J (h+1) = 5*D h + 3*J h := by
  unfold D J
  rw [(move h).1,(move h).2]
  constructor <;> ring

theorem invariant (h : ℕ) : 5 * D h ^ 2 - J h ^ 2 = 4 := by
  induction h with
  | zero => norm_num [D,J,A,B,Nat.fib]
  | succ h ih =>
    have a := (boost h).1
    have b := (boost h).2
    rw [show D (h+1) = (3 * D h + J h)/2 by linarith,
        show J (h+1) = (5 * D h + 3*J h)/2 by linarith]
    linear_combination ih

theorem delta (h : ℕ) : 5 * D h^2 * (1 - z h^2) = 4 := by
  have hd := positive h
  unfold z
  rw [div_pow,mul_pow,Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5),mul_sub,mul_one,
      mul_div_cancel₀ _ (by positivity : 5*D h^2 ≠ 0)]
  exact invariant h

theorem inside (h : ℕ) : -1 < z h ∧ z h < 1 := by
  have hd := positive h
  have hz := pos_of_mul_pos_right (show 0 < 5 * D h^2 * (1-z h^2) by rw [delta]; norm_num)
    (show 0 ≤ 5 * D h^2 by positivity)
  constructor <;> nlinarith [sq_nonneg (z h - 1),sq_nonneg (z h + 1)]

theorem speed : -1 < v ∧ v < 1 := by
  have e := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  unfold v
  constructor <;> nlinarith [Real.sqrt_nonneg 5]

theorem law (h : ℕ) : z (h+1) = eadd (z h) v := by
  unfold eadd
  apply (eq_div_iff (one_add_mul_pos (inside h).1 (inside h).2 speed.1 speed.2).ne').mpr
  have hd := positive h
  have he := positive (h+1)
  have hs : (0:ℝ) < Real.sqrt 5 := by positivity
  have e := Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  unfold z v
  field_simp
  rw [show D (h+1) = (3 * D h + J h)/2 by linarith [(boost h).1],
      show J (h+1) = (5 * D h + 3*J h)/2 by linarith [(boost h).2]]
  ring_nf
  simp [e]
  ring

theorem increment : rap v = 2 * Real.log phi := by
  have hp : 0 < phi := by unfold phi; positivity
  have ident : 1+v = (1-v)*phi^4 := by
    unfold v phi
    linear_combination (Real.sqrt 5 ^ 3 + Real.sqrt 5 ^ 2 - 1 * Real.sqrt 5 - 9) / 48 *
      Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5)
  unfold rap
  rw [ident, Real.log_mul (sub_pos.mpr speed.2).ne' (pow_pos hp 4).ne',Real.log_pow]
  push_cast
  ring

theorem connection (h : ℕ) :
    Fintype.card (Space h) = Nat.fib (h+3) ∧
    (∃ M : Machine (Space h), works M h) ∧
    (∀ (S : Type) [Fintype S] (M : Machine S), works M h → Fintype.card (Space h) ≤ Fintype.card S) ∧
    (↑(Fintype.card (Space h)) : ℝ) = A h + B h ∧
    5 * D h^2 * (1-z h^2) = 4 ∧
    z (h+1) = eadd (z h) v ∧
    rap (z (h+1)) = rap (z h) + 2 * Real.log phi ∧
    eadd (z (h+1)) (-v) = z h := by
  refine ⟨(sharp h).1,(sharp h).2.1,(sharp h).2.2,(population h).2,delta h,law h,?_,?_⟩
  · rw [law,rap_eadd (inside h).1 (inside h).2 speed.1 speed.2,increment]
  · rw [law,eadd_assoc (inside h).1 (inside h).2 speed.1 speed.2
      (by linarith [speed.2]) (by linarith [speed.1]),eadd_neg,eadd_zero]

theorem reconstruct {h k : ℕ} (same : z h = z k) :
    h = k ∧ Fintype.card (Space h) = Fintype.card (Space k) := by
  have hp : 1 < phi := by
    unfold phi
    nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 5),Real.sqrt_nonneg 5]
  have mono : StrictMono (fun n => rap (z n)) := by
    apply strictMono_nat_of_lt_succ
    intro n
    change rap (z n) < rap (z (n+1))
    rw [law,rap_eadd (inside n).1 (inside n).2 speed.1 speed.2,increment]
    exact lt_add_of_pos_right _ (mul_pos (by norm_num) (Real.log_pos hp))
  have eq := mono.injective (show rap (z h) = rap (z k) from congrArg rap same)
  exact ⟨eq, congrArg (fun n => Fintype.card (Space n)) eq⟩

end Ledger
#print axioms Ledger.population
#print axioms Ledger.move
#print axioms Ledger.positive
#print axioms Ledger.boost
#print axioms Ledger.invariant
#print axioms Ledger.delta
#print axioms Ledger.inside
#print axioms Ledger.speed
#print axioms Ledger.law
#print axioms Ledger.increment
#print axioms Ledger.connection
#print axioms Ledger.reconstruct

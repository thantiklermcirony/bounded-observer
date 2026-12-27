import Mathlib.Tactic.NoncommRing
import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record259
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/- Exact finite-dimensional coefficient tests. -/
open Finset
open scoped Matrix

theorem width_bound {r d : ℕ} (A : Matrix (Fin d) (Fin r) ℂ)
    (h : Aᴴ*A=1) : r ≤ d := by
  have hm := Matrix.rank_mul_le_left Aᴴ A
  have hl := Matrix.rank_le_width Aᴴ
  rw [h, Matrix.rank_one, Fintype.card_fin] at hm
  exact hm.trans hl

theorem frame_exact (r d : ℕ) :
    (∃ A : Matrix (Fin d) (Fin r) ℂ, Aᴴ*A=1) ↔ r ≤ d := by
  constructor
  · rintro ⟨A,h⟩
    exact width_bound A h
  intro hr
  let f : Fin r → Fin d := Fin.castLE hr
  have hf : Function.Injective f := by
    intro i j hij
    exact Fin.ext (congrArg (fun x : Fin d => x.val) hij)
  let A : Matrix (Fin d) (Fin r) ℂ := fun i j => if i=f j then 1 else 0
  refine ⟨A, ?_⟩
  ext i j
  rw [Matrix.mul_apply, Finset.sum_eq_single (f i)]
  · rw [Matrix.conjTranspose_apply]
    simp [A, Matrix.one_apply,hf.eq_iff]
  · intro b _ hb
    rw [Matrix.conjTranspose_apply]
    simp [A,hb]
  · simp

theorem joint_frames {s : Type*} (K : ℕ) (r d : s → ℕ) :
    (∀ j, ∃ A : Matrix (Fin (d j)) (Fin (K*r j)) ℂ, Aᴴ*A=1) ↔
    ∀ j, K*r j ≤ d j := by simp only [frame_exact]

theorem word_frames {s : Type*} (K : ℕ) (d : s → ℕ) :
    (∀ j, ∃ A : Matrix (Fin (d j)) (Fin K) ℂ, Aᴴ*A=1) ↔
    ∀ j, K ≤ d j := by simp only [frame_exact]

theorem count_frames {s : Type*} (K : ℕ) (r d : s → ℕ) :
    (∀ j, ∃ A : Matrix (Fin (r j*d j)) (Fin K) ℂ, Aᴴ*A=1) ↔
    ∀ j, K ≤ r j*d j := by simp only [frame_exact]

theorem joint_to_word (k r d : ℕ) (hr : 1 ≤ r) (h : k*r ≤ d) :
    k ≤ d := by
  exact le_trans (by simpa using Nat.mul_le_mul_left k hr) h

theorem word_to_count (k r d : ℕ) (hr : 1 ≤ r) (h : k ≤ d) :
    k ≤ r*d := by
  exact le_trans h (by simpa using Nat.mul_le_mul_right d hr)

theorem saturation (n : ℕ) : Nat.choose n n = 1 := Nat.choose_self n

theorem at_last (n r K : ℕ) (hr : 1 < r) (hk : 1 ≤ K) :
    ¬ K*r ≤ Nat.choose n n := by
  rw [saturation]
  have h := Nat.mul_le_mul_right r hk
  omega

theorem no_full_at_four : ¬ ∃ A : Matrix (Fin 1) (Fin 4) ℂ, Aᴴ*A=1 := by
  rw [frame_exact]
  omega

theorem lost_rank_cost (mass k r d : ℝ) (hk : 0 < k) (loss : ℝ)
    (h : mass*(k*r-d) ≤ k*loss) :
    mass*(r-d/k) ≤ loss := by
  rw [← mul_div_cancel_right₀ r hk.ne', ← sub_div, ← mul_div_assoc]
  exact (div_le_iff₀ hk).2 (by nlinarith)

theorem missed_three (δ : ℝ) (h : 4/220 - 1/220 ≤ δ) :
    3/220 ≤ δ := by linarith

theorem routing_cost (K r d A : ℕ) (h1 : K*r ≤ d) (h2 : d ≤ A) :
    K*r ≤ A := le_trans h1 h2

theorem one_word_bound (p : ℝ) :
    (1:ℝ)/2 ≤ max p (1-p) := by
  rcases le_total p (1-p) with a | a
  · rw [max_eq_right a]; linarith
  · rw [max_eq_left a]; linarith

theorem mixed_count (n t : ℕ) :
    Nat.choose n (t+1) * (t+1) = Nat.choose n t * (n-t) := by
  exact Nat.choose_succ_right_eq n t

theorem observer_frames {s : Type*} (K : ℕ) (a b d : s → ℕ) :
    (∀ j, ∃ A : Matrix (Fin (b j*d j)) (Fin (K*a j)) ℂ, Aᴴ*A=1) ↔
    ∀ j, K*a j ≤ b j*d j := by simp only [frame_exact]

theorem local_probe_classes (k : ℕ) :
    ((k*1 ≤ 4*1) ↔ k ≤ 4) ∧ ((k*1 ≤ 1*1) ↔ k ≤ 1) ∧
    ((k*4 ≤ 1*1) ↔ k = 0) := by omega

theorem web_factor {k b : ℕ} (A : Matrix (Fin k) (Fin b) ℂ)
    (B : Matrix (Fin b) (Fin k) ℂ) (h : A*B=1) : k ≤ b := by
  have hm := Matrix.rank_mul_le_left A B
  rw [h, Matrix.rank_one, Fintype.card_fin] at hm
  exact hm.trans (Matrix.rank_le_width A)

theorem trace_flat (x y p q : ℝ) (h : x + y = p + q) (hy : y = 0) :
    (x-p)^2=q^2 := by rw [hy,add_zero] at h; rw [h]; ring

def missed (m : ℕ) : ℕ :=
  217^m + 3*m*217^(m-1) + 3*(m*(m-1)/2)*217^(m-2) +
    (m*(m-1)*(m-2)/6)*217^(m-3)

theorem below_95 : 220^404 < 20*missed 404 := by decide +kernel
theorem above_95 : 20*missed 405 ≤ 220^405 := by decide +kernel

theorem power_polynomial (x : ℚ) :
    (x+1)*(x+2)*(x+3)/6 =
    1+3*x+3*x*(x-1)/2+x*(x-1)*(x-2)/6 := by ring

theorem double_hit : (4/220:ℚ)^2*(3/8) = 3/24200 := by norm_num

theorem six_hits : 1-(84:ℚ)/4^6 = 1003/1024 := by norm_num

theorem measured_sectors (r a : ℕ) (h : r ≤ a) (s : ℕ) :
    (a-r)*s+r*s=a*s := by rw [← Nat.add_mul,Nat.sub_add_cancel h]

theorem joint_fails_if_empty (K r : ℕ) (hk : 0 < K) (hr : 1 < r) :
    ¬ ∃ A : Matrix (Fin 1) (Fin (K*r)) ℂ, Aᴴ*A=1 := by
  rw [frame_exact]
  have h := Nat.mul_le_mul_right r hk
  omega

end

#print axioms width_bound
#print axioms frame_exact
#print axioms joint_frames
#print axioms word_frames
#print axioms count_frames
#print axioms joint_to_word
#print axioms word_to_count
#print axioms saturation
#print axioms at_last
#print axioms no_full_at_four
#print axioms lost_rank_cost
#print axioms missed_three
#print axioms routing_cost
#print axioms one_word_bound
#print axioms mixed_count
#print axioms observer_frames
#print axioms local_probe_classes
#print axioms web_factor
#print axioms trace_flat
#print axioms below_95
#print axioms above_95
#print axioms power_polynomial
#print axioms double_hit
#print axioms six_hits
#print axioms measured_sectors
#print axioms joint_fails_if_empty
end Record259

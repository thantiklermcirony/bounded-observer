import InsideKernel.Law
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.Complex.Order
import Mathlib.Analysis.RCLike.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.Tactic.Ring

/-!
Finite clock, three slots. A and J are the first and middle relative
unitaries. S is a factor of the clock state rho = S Sᴴ. The probe L is
the adjoint of a later relative unitary. The two experimental paths give
the two complex traces in contrast_formula. The linear map extends their
difference to the span of the probes.
-/

namespace Replay347
noncomputable section
open Matrix
open scoped ComplexOrder

variable {ι : Type*} [Fintype ι]

abbrev Mat (ι : Type*) := Matrix ι ι ℂ

def gram (X Y : Mat ι) : ℂ := (Xᴴ * Y).trace

def contrast (A J S : Mat ι) : Mat ι →ₗ[ℂ] ℂ where
  toFun L := (L * (J * A * (S * Sᴴ) * Jᴴ - A * (S * Sᴴ))).trace
  map_add' X Y := by rw [add_mul, trace_add]
  map_smul' z X := by rw [smul_mul_assoc, trace_smul]; rfl

theorem contrast_formula (A J S L : Mat ι) :
    contrast A J S L =
      (L * J * A * (S * Sᴴ) * Jᴴ).trace - (L * A * (S * Sᴴ)).trace := by
  change (L * (_ - _)).trace = _
  rw [mul_sub, trace_sub]
  simp only [Matrix.mul_assoc]

theorem span_zero {A J S L : Mat ι} {P : Set (Mat ι)}
    (h : ∀ X ∈ P, contrast A J S X = 0) (hL : L ∈ Submodule.span ℂ P) :
    contrast A J S L = 0 := by
  have hker : Submodule.span ℂ P ≤ LinearMap.ker (contrast A J S) :=
    Submodule.span_le.mpr fun X hX => LinearMap.mem_ker.mpr (h X hX)
  exact LinearMap.mem_ker.mp (hker hL)

theorem gram_symm (X Y : Mat ι) : gram Y X = star (gram X Y) := by
  unfold gram
  rw [← trace_conjTranspose, conjTranspose_mul, conjTranspose_conjTranspose]

theorem gram_sub (X Y : Mat ι) :
    gram (X - Y) (X - Y) = gram X X - gram Y X - (gram X Y - gram Y Y) := by
  unfold gram
  rw [conjTranspose_sub, mul_sub, sub_mul, sub_mul, trace_sub, trace_sub, trace_sub]

theorem gram_zero (X : Mat ι) : gram X X = 0 ↔ X = 0 :=
  Matrix.trace_conjTranspose_mul_self_eq_zero_iff

variable [DecidableEq ι] {A J S : Mat ι}

theorem gram_isometry (hA : Aᴴ * A = 1) (X : Mat ι) : gram (A * X) (A * X) = gram X X := by
  unfold gram
  rw [conjTranspose_mul, Matrix.mul_assoc, ← Matrix.mul_assoc Aᴴ A, hA, one_mul]

theorem overlap (hA : Aᴴ * A = 1) (J S : Mat ι) :
    contrast A J S Aᴴ = gram (A * J * S) (J * A * S) - gram S S := by
  rw [contrast_formula]
  unfold gram
  rw [hA, one_mul, trace_mul_comm S Sᴴ, trace_mul_comm _ Jᴴ]
  rw [conjTranspose_mul, conjTranspose_mul, Matrix.mul_assoc Sᴴ,
    trace_mul_comm Sᴴ (Jᴴ * Aᴴ * (J * A * S))]
  simp only [Matrix.mul_assoc]

theorem two_re (hA : Aᴴ * A = 1) (hJ : Jᴴ * J = 1) (S : Mat ι) :
    gram ((A * J - J * A) * S) ((A * J - J * A) * S) =
      -(contrast A J S Aᴴ + star (contrast A J S Aᴴ)) := by
  rw [sub_mul, gram_sub, overlap hA, star_sub, ← gram_symm, ← gram_symm]
  rw [Matrix.mul_assoc A J S, Matrix.mul_assoc J A S]
  rw [gram_isometry hA, gram_isometry hJ, gram_isometry hJ, gram_isometry hA]
  ring

theorem half_square (hA : Aᴴ * A = 1) (hJ : Jᴴ * J = 1) (S : Mat ι) :
    (contrast A J S Aᴴ).re =
      -(gram ((A * J - J * A) * S) ((A * J - J * A) * S)).re / 2 := by
  rw [two_re hA hJ]
  simp only [Complex.neg_re, Complex.add_re, Complex.star_def, Complex.conj_re]
  ring

theorem on_support (hA : Aᴴ * A = 1) (hJ : Jᴴ * J = 1)
    {P : Set (Mat ι)} (h : ∀ X ∈ P, contrast A J S X = 0)
    (hspan : Aᴴ ∈ Submodule.span ℂ P) : (A * J - J * A) * S = 0 := by
  rw [← gram_zero, two_re hA hJ, span_zero h hspan]
  simp

theorem commute (hA : Aᴴ * A = 1) (hJ : Jᴴ * J = 1)
    {P : Set (Mat ι)} (h : ∀ X ∈ P, contrast A J S X = 0)
    (hspan : Aᴴ ∈ Submodule.span ℂ P) {T : Mat ι} (hinv : S * T = 1) :
    A * J = J * A := by
  have e := congrArg (fun X : Mat ι => X * T) (on_support hA hJ h hspan)
  change (A * J - J * A) * S * T = 0 * T at e
  rw [Matrix.mul_assoc, hinv, mul_one, zero_mul] at e
  exact sub_eq_zero.mp e

/-! The probes need not literally repeat. A block of future probes spans
the first probe for every injective linear evolution in finite dimension. -/

section Orbit

variable {V : Type*} [AddCommGroup V] [Module ℂ V]

def window (z : ℕ → V) (start len : ℕ) : Set V :=
  {x | ∃ n < len, z (start+n) = x}

def reach (z : ℕ → V) (start len : ℕ) := Submodule.span ℂ (window z start len)

theorem grow (z : ℕ → V) (start : ℕ) {a b : ℕ} (hab : a ≤ b) :
    reach z start a ≤ reach z start b := by
  apply Submodule.span_mono
  rintro _ ⟨n,hn,rfl⟩
  exact ⟨n,lt_of_lt_of_le hn hab,rfl⟩

variable [FiniteDimensional ℂ V]

theorem stop (z : ℕ → V) (start : ℕ) :
    ∃ m ≤ Module.finrank ℂ V, reach z start m = reach z start (m+1) := by
  by_contra h
  have bound : ∀ t ≤ Module.finrank ℂ V + 1, t ≤ Module.finrank ℂ (reach z start t) := by
    intro t
    induction t with
    | zero => exact fun _ => Nat.zero_le _
    | succ t ih =>
      intro ht
      have neq : reach z start t ≠ reach z start (t+1) :=
        fun he => h ⟨t, Nat.le_of_succ_le_succ ht, he⟩
      have step := Submodule.finrank_lt_finrank_of_lt
        (lt_of_le_of_ne (grow z start (Nat.le_succ t)) neq)
      exact Nat.succ_le_of_lt (lt_of_le_of_lt (ih ((Nat.le_succ t).trans ht)) step)
  exact Nat.not_succ_le_self _ ((bound _ le_rfl).trans (Submodule.finrank_le _))

theorem window_span (z : ℕ → V) (F : V →ₗ[ℂ] V) (hf : Function.Injective F)
    (hz : ∀ n, F (z n) = z (n+1)) (start t : ℕ) :
    z t ∈ reach z start (Module.finrank ℂ V) := by
  obtain ⟨m, hm, eq⟩ := stop z start
  have forward : (reach z start m).map F ≤ reach z start m := by
    apply (Submodule.map_span_le F (window z start m) _).mpr
    rintro _ ⟨i,hi,rfl⟩
    rw [eq, hz, Nat.add_assoc]
    exact Submodule.subset_span ⟨i+1, Nat.succ_lt_succ hi, rfl⟩
  have inv : (reach z start m).map F = reach z start m :=
    Submodule.eq_of_le_of_finrank_eq forward
      (Submodule.equivMapOfInjective F hf _).finrank_eq.symm
  have back : ∀ n, z n ∈ reach z start m → z 0 ∈ reach z start m := by
    intro n
    induction n with
    | zero => exact id
    | succ n ih =>
      intro hn
      rw [← hz, ← inv] at hn
      obtain ⟨x,hx,he⟩ := hn
      apply ih
      rw [← hf he]
      exact hx
  apply grow z start hm
  induction t with
  | zero =>
    apply back start
    rw [eq]
    exact Submodule.subset_span ⟨0, Nat.succ_pos m, by simp⟩
  | succ n ih => exact forward ⟨z n,ih,hz n⟩

end Orbit

def turn (B : Mat ι) : Mat ι →ₗ[ℂ] Mat ι where
  toFun X := Bᴴ * X * B
  map_add' X Y := by rw [mul_add, add_mul]
  map_smul' z X := by rw [mul_smul_comm, smul_mul_assoc]; rfl

theorem turn_injective {B : Mat ι} (hB : B * Bᴴ = 1) : Function.Injective (turn B) := by
  have undo : ∀ X, B * turn B X * Bᴴ = X := by
    intro X
    change B * (Bᴴ * X * B) * Bᴴ = X
    rw [← Matrix.mul_assoc, ← Matrix.mul_assoc, hB, one_mul, Matrix.mul_assoc, hB, mul_one]
  intro X Y h
  simpa only [undo] using congrArg (fun M : Mat ι => B * M * Bᴴ) h

theorem future_probes (W : ℕ → Mat ι) {B : Mat ι} (hB : B * Bᴴ = 1)
    (hw : ∀ n, W (n+1) = Bᴴ * W n * B) (start : ℕ) :
    (W 0)ᴴ ∈ Submodule.span ℂ
      (window (fun n => (W n)ᴴ) start (Fintype.card ι * Fintype.card ι)) := by
  have shift : ∀ n, turn B ((W n)ᴴ) = (W (n+1))ᴴ := by
    intro n
    change Bᴴ * (W n)ᴴ * B = _
    rw [hw, conjTranspose_mul, conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc]
  have e := window_span (fun n => (W n)ᴴ) (turn B) (turn_injective hB) shift start 0
  simpa only [reach, Mat, Module.finrank_matrix, Module.finrank_self, mul_one] using e

/-- A block of d² future observations suffices for a fixed middle slot.
No assumption of a literal return of a probe is needed. -/
theorem finite_replay (W : ℕ → Mat ι) {B : Mat ι} (hB : B * Bᴴ = 1)
    (hw : ∀ n, W (n+1) = Bᴴ * W n * B) (j : ℕ)
    (h0 : (W 0)ᴴ * W 0 = 1) (hj : (W j)ᴴ * W j = 1)
    (h : ∀ n < Fintype.card ι * Fintype.card ι,
      contrast (W 0) (W j) S (W (j+1+n))ᴴ = 0)
    {T : Mat ι} (hinv : S * T = 1) :
    W 0 * W j = W j * W 0 := by
  refine commute h0 hj ?_ (future_probes W hB hw (j+1)) hinv
  rintro _ ⟨n, hn, rfl⟩
  exact h n hn

end
end Replay347

#print axioms Replay347.contrast_formula
#print axioms Replay347.span_zero
#print axioms Replay347.gram_symm
#print axioms Replay347.gram_sub
#print axioms Replay347.gram_zero
#print axioms Replay347.gram_isometry
#print axioms Replay347.overlap
#print axioms Replay347.two_re
#print axioms Replay347.half_square
#print axioms Replay347.on_support
#print axioms Replay347.commute
#print axioms Replay347.grow
#print axioms Replay347.stop
#print axioms Replay347.window_span
#print axioms Replay347.turn_injective
#print axioms Replay347.future_probes
#print axioms Replay347.finite_replay

/-! Recover commuting relative returns directly from a finite list of tests
on the original whole. The reference tick and the relative kick are
specified reversible paths. A whole trace is used, not an arbitrary state. -/
namespace Replay347
noncomputable section
open Matrix InsideKernel.Reconstruction

variable {M : Type*} [Monoid M] [StarMul M]

def pulse (b w : M) : ℕ → M
  | 0 => w
  | n+1 => star b * pulse b w n * b

def check (F : M → ℂ) (b w : M) (j k : ℕ) : Prop :=
  F (star (pulse b w k) * pulse b w j * w * star (pulse b w j)) =
  F (star (pulse b w k) * w)

def Reversible (a : M) := star a * a = 1 ∧ a * star a = 1

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

def diff (A : Mat ι) : Mat ι →ₗ[ℂ] Mat ι where
  toFun X := A * X - X * A
  map_add' X Y := by rw [mul_add, add_mul, add_sub_add_comm]
  map_smul' z X := by rw [mul_smul_comm, smul_mul_assoc, smul_sub]; rfl

theorem initial_commute (W : ℕ → Mat ι) {B : Mat ι} (hB : B * Bᴴ = 1)
    (hw : ∀ n, W (n+1) = Bᴴ * W n * B)
    (h : ∀ n < Fintype.card ι * Fintype.card ι, W 0 * W n = W n * W 0) :
    ∀ t, W 0 * W t = W t * W 0 := by
  have inker : reach W 0 (Fintype.card ι * Fintype.card ι) ≤
      LinearMap.ker (diff (W 0)) := by
    apply Submodule.span_le.mpr
    rintro _ ⟨n, hn, rfl⟩
    rw [Nat.zero_add]
    exact LinearMap.mem_ker.mpr (sub_eq_zero.mpr (h n hn))
  intro t
  have mem : W t ∈ reach W 0 (Fintype.card ι * Fintype.card ι) := by
    have e := window_span W (turn B) (turn_injective hB) (fun n => (hw n).symm) 0 t
    simpa only [Mat, Module.finrank_matrix, Module.finrank_self, mul_one] using e
  exact sub_eq_zero.mp (LinearMap.mem_ker.mp (inker mem))

theorem shift_both {B X Y : Mat ι} (hB : B * Bᴴ = 1) (e : X * Y = Y * X) :
    Bᴴ * X * B * (Bᴴ * Y * B) = Bᴴ * Y * B * (Bᴴ * X * B) := by
  have step (S T : Mat ι) : Bᴴ*S*B*(Bᴴ*T*B) = Bᴴ*(S*T)*B := by
    simp only [Matrix.mul_assoc]
    rw [← Matrix.mul_assoc B Bᴴ, hB, one_mul]
  rw [step, step Y X, e]

theorem orbit_commute (W : ℕ → Mat ι) {B : Mat ι} (hB : B * Bᴴ = 1)
    (hw : ∀ n, W (n+1) = Bᴴ * W n * B)
    (h : ∀ n < Fintype.card ι * Fintype.card ι, W 0 * W n = W n * W 0) :
    ∀ i j, W i * W j = W j * W i := by
  have hi := initial_commute W hB hw h
  intro i
  induction i with
  | zero => exact hi
  | succ i ih =>
    intro j
    cases j with
    | zero => exact (hi _).symm
    | succ j => rw [hw i, hw j]; exact shift_both hB (ih j)

theorem unit_image {d : ℕ} (Q : QuantumWeb M d) {a : M} (h : Reversible a) :
    (Q.act a)ᴴ * Q.act a = 1 ∧ Q.act a * (Q.act a)ᴴ = 1 := by
  rw [← Q.echo, ← map_mul, ← map_mul, h.1, h.2, map_one]
  exact ⟨rfl,rfl⟩

theorem conjugate_unit {B X : Mat ι}
    (h : B * Bᴴ = 1) (g : Bᴴ * B = 1) (e : Xᴴ * X = 1) :
    (Bᴴ * X * B)ᴴ * (Bᴴ * X * B) = 1 := by
  simp only [conjTranspose_mul, conjTranspose_conjTranspose, Matrix.mul_assoc]
  rw [← Matrix.mul_assoc B Bᴴ, h, one_mul, ← Matrix.mul_assoc Xᴴ X, e, one_mul, g]

theorem test_whole {F : M → ℂ} {b w : M} {d : ℕ}
    (hb : Reversible b) (hw : Reversible w)
    (Q : QuantumWeb M d) (hQ : ∀ g, (Q.act g).trace = F g)
    (tests : ∀ j < d*d, ∀ n < d*d, check F b w j (j+1+n)) :
    ∀ i j, Q.act (pulse b w i) * Q.act (pulse b w j) =
      Q.act (pulse b w j) * Q.act (pulse b w i) := by
  let B := Q.act b
  let W := fun t => Q.act (pulse b w t)
  have hB : B * Bᴴ = 1 := (unit_image Q hb).2
  have rot : ∀ n, W (n+1) = Bᴴ * W n * B := by
    intro n
    simp only [W, B, pulse, map_mul, Q.echo]
  have hu : ∀ n, (W n)ᴴ * W n = 1 := by
    intro n
    induction n with
    | zero => exact (unit_image Q hw).1
    | succ n ih =>
      rw [rot n]
      exact conjugate_unit hB (unit_image Q hb).1 ih
  apply orbit_commute W hB rot
  intro j hj
  rw [Fintype.card_fin] at hj
  apply finite_replay (S := 1) W hB rot j (hu 0) (hu j) _ (one_mul 1)
  intro n hn
  rw [Fintype.card_fin] at hn
  have hyp := tests j hj n hn
  unfold check at hyp
  rw [← hQ, ← hQ] at hyp
  simp only [map_mul, Q.echo] at hyp
  rw [contrast_formula, conjTranspose_one, one_mul, mul_one, mul_one]
  exact sub_eq_zero.mpr hyp

theorem law_finite_test {F : M → ℂ} (law : Law F) {b w : M}
    (hb : Reversible b) (hw : Reversible w) :
    ∃ (d : ℕ) (Q : QuantumWeb M d), F 1 = d ∧ (∀ g, (Q.act g).trace = F g) ∧
      ((∀ j < d*d, ∀ n < d*d, check F b w j (j+1+n)) →
      ∀ i j, Q.act (pulse b w i) * Q.act (pulse b w j) =
        Q.act (pulse b w j) * Q.act (pulse b w i)) := by
  obtain ⟨d,Q,hQ⟩ := (one_law_iff_quantum F).mp law
  refine ⟨d,Q,?_,hQ,test_whole hb hw Q hQ⟩
  rw [← hQ, map_one, trace_one, Fintype.card_fin]

end
end Replay347

#print axioms Replay347.initial_commute
#print axioms Replay347.shift_both
#print axioms Replay347.orbit_commute
#print axioms Replay347.unit_image
#print axioms Replay347.conjugate_unit
#print axioms Replay347.test_whole
#print axioms Replay347.law_finite_test

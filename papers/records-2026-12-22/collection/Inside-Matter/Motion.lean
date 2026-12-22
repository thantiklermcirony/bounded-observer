import Crossing
noncomputable section
open Matrix NormedSpace InsideKernel.Reconstruction ObserverClosure Fresh
namespace Motion

variable {H K : Type*} [Fintype H] [Fintype K] [DecidableEq H] [DecidableEq K]

omit [DecidableEq H] [DecidableEq K] in
def left (V : Matrix H K ℂ) : Matrix K K ℂ →L[ℂ] Matrix H K ℂ where
  toFun x := V * x
  map_add' _ _ := Matrix.mul_add _ _ _
  map_smul' _ _ := Matrix.mul_smul _ _ _
  cont := continuous_const.matrix_mul continuous_id

omit [DecidableEq H] [DecidableEq K] in
def right (V : Matrix H K ℂ) : Matrix H H ℂ →L[ℂ] Matrix H K ℂ where
  toFun x := x * V
  map_add' _ _ := Matrix.add_mul _ _ _
  map_smul' _ _ := Matrix.smul_mul _ _ _
  cont := continuous_id.matrix_mul continuous_const

theorem powered (A : Matrix H H ℂ) (B : Matrix K K ℂ) (V : Matrix H K ℂ)
    (h : A * V = V * B) (k : ℕ) : A^k * V = V * B^k := by
  induction k with
  | zero => rw [pow_zero,pow_zero,Matrix.one_mul,Matrix.mul_one]
  | succ k ih => rw [pow_succ,pow_succ,Matrix.mul_assoc,h,← Matrix.mul_assoc,ih,Matrix.mul_assoc]

open scoped Matrix.Norms.Operator in
theorem propagate (A : Matrix H H ℂ) (B : Matrix K K ℂ) (V : Matrix H K ℂ)
    (h : A * V = V * B) (z : ℂ) : exp (z • A) * V = V * exp (z • B) := by
  have r := (expSeries_hasSum_exp (𝕂 := ℂ) (z • A)).mapL (right V)
  have l := (expSeries_hasSum_exp (𝕂 := ℂ) (z • B)).mapL (left V)
  have e : z • A * V = V * (z • B) := by rw [Matrix.smul_mul,Matrix.mul_smul,h]
  have t : (fun k => right V (expSeries ℂ _ k fun _ => z • A)) =
      (fun k => left V (expSeries ℂ _ k fun _ => z • B)) := by
    funext k
    change expSeries ℂ _ k (fun _ => z • A) * V = V * expSeries ℂ _ k (fun _ => z • B)
    rw [expSeries_apply_eq,expSeries_apply_eq,Matrix.smul_mul,Matrix.mul_smul,powered _ _ _ e]
  refine r.tsum_eq.symm.trans (Eq.trans ?_ l.tsum_eq)
  exact congrArg (fun f : ℕ → Matrix H K ℂ => ∑' i, f i) t

/-- Energy is paid on the visited links and remains on complementary cells. -/
theorem matched (ε : K → ℝ) (s : Finset K) :
    (∑ i ∈ s, ε i) + (∑ i ∈ sᶜ, ε i) = ∑ i, ε i := by
  exact Finset.sum_add_sum_compl s ε

variable {n : ℕ} {Z X : Type*} [Fintype Z]
    {M : Type*} [Monoid M] [StarMul M] {Q : QuantumWeb M n} {W : M → ℂ}

/-- Terminal modes of the full physical dynamics. A is the full
Hamiltonian, B the reduced clock and V embeds its travelling states.
The endpoint map E exposes the charge pair and link, with spectator
coordinates X on the right. I is the prepared source. -/
structure Path (T : Hop n Z) (H K X : Type*) [Fintype H] [Fintype K] where
  A : Matrix H H ℂ
  B : Matrix K K ℂ
  V : Matrix H K ℂ
  E : Matrix (Pair n × Z) H ℂ
  before : Matrix (Pair n) K ℂ
  init : Matrix K X ℂ
  invariant : A * V = V * B
  arrival : E * V = carry T before

omit [DecidableEq K] in
def done {T : Hop n Z} (P : Path T H K X) (z : ℂ) :=
  P.E * (exp (z • P.A) * (P.V * P.init))

omit [DecidableEq H] in
def envelope {T : Hop n Z} (P : Path T H K X) (z : ℂ) :=
  P.before * (exp (z • P.B) * P.init)

omit [Fintype Z] [DecidableEq K] in
theorem carry_mul (T : Hop n Z) (B : Matrix (Pair n) K ℂ) (C : Matrix K X ℂ) :
    carry T B * C = carry T (B * C) := by
  ext i x
  simp only [Matrix.mul_apply,carry,Matrix.of_apply,Finset.sum_mul,Finset.mul_sum,mul_assoc]
  rw [Finset.sum_comm]

omit [Fintype Z] in
theorem reduction {T : Hop n Z} (P : Path T H K X) (z : ℂ) :
    done P z = carry T (envelope P z) := by
  rw [done,← Matrix.mul_assoc (exp _),propagate P.A P.B P.V P.invariant,
    Matrix.mul_assoc P.V,← Matrix.mul_assoc,P.arrival,carry_mul,envelope]

variable [Fintype X]

def mass {I : Type*} [Fintype I] (A : Matrix I X ℂ) : ℝ := (trace (Aᴴ * A)).re

omit [DecidableEq K] in
def yes {T : Hop n Z} (P : Path T H K X) (z : ℂ) :=
  singlet (amplitude n) (done P z)

/-- One result for all times and all histories in the invariant sector.
The count is certified only if some mass is actually received. -/
theorem inside (hw : Law W) (w0 : W 1 ≠ 0) :
    ∃ (n : ℕ) (Q : QuantumWeb M n), 0 < n ∧ W 1 = (n : ℂ) ∧
      (∀ g, (Q.act g).trace = W g) ∧
      (faithful (plain n (amplitude n)) ∧ localSymmetry Q (plain n (amplitude n))) ∧
      (full W n → ∀ (T : Hop n Z), faithful T → localSymmetry Q T →
        n^2 ≤ Fintype.card Z ∧
        ∀ (P : Path T H K X) (z : ℂ),
          mass (done P z) = mass (envelope P z) ∧
          (yes P z)ᴴ * yes P z = ((n : ℂ)⁻¹ ^ 2) • ((done P z)ᴴ * done P z) ∧
          mass (yes P z) = mass (done P z) / (n : ℝ)^2 ∧
          (0 < mass (done P z) → mass (yes P z) / mass (done P z) = 1/(n : ℝ)^2)) := by
  obtain ⟨n,Q,hn,en,hQ,model,q⟩ := fresh_link (Z := Z) (X := X) hw w0
  refine ⟨n,Q,hn,en,hQ,model,?_⟩
  intro f T iT c
  obtain ⟨l,_,id⟩ := q f T iT c
  refine ⟨l,?_⟩
  intro P z
  obtain ⟨b,s⟩ := id (envelope P z)
  have gram : (yes P z)ᴴ * yes P z = ((n : ℂ)⁻¹ ^ 2) • ((done P z)ᴴ * done P z) := by
    rw [yes,reduction,b,s]
  have e : mass (yes P z) = mass (done P z) / (n : ℝ)^2 := by
    rw [mass,gram,trace_smul,smul_eq_mul,mass,← Complex.ofReal_natCast,
      ← Complex.ofReal_inv,← Complex.ofReal_pow,Complex.re_ofReal_mul,inv_pow,div_eq_mul_inv,
      mul_comm]
  refine ⟨?_,gram,e,?_⟩
  · rw [mass,reduction,b,mass]
  · intro p
    rw [e,div_right_comm,div_self p.ne']

end Motion

#print axioms Motion.powered
#print axioms Motion.propagate
#print axioms Motion.matched
#print axioms Motion.carry_mul
#print axioms Motion.reduction
#print axioms Motion.inside

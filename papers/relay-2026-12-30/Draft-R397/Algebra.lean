import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Tactic.NoncommRing

/-! R397. A normal form for one terminal sign and its derivative.
The ring argument uses no dimension, amplitudes or spectral bound. -/
open scoped InnerProductSpace
namespace Algebra397

variable {R : Type*} [Ring R]
variable {B Q M K H L S : R}

def bracket (X Y : R) := X * Y - Y * X

theorem firstDerivative (hbq : B * Q = -(Q * B)) (hmq : M * Q = Q * M)
    (hkq : K * Q = Q * K) :
    bracket (B + M + K) Q = 2 * B * Q := by
  have hqb : Q * B = -(B * Q) := by rw [hbq, neg_neg]
  unfold bracket
  rw [add_mul, add_mul, mul_add, mul_add, hmq, hkq, hqb]
  noncomm_ring

theorem centralWithB (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B)) :
    B * (Q * M) = Q * M * B := by
  rw [← mul_assoc, hbq, neg_mul, mul_assoc Q B, hbm, mul_neg, neg_neg, mul_assoc]

theorem centralWithQ (hmq : M * Q = Q * M) : Q * (Q * M) = Q * M * Q := by
  rw [mul_assoc Q M, hmq]

theorem centralWithK (hkq : K * Q = Q * K) (hkm : K * M = M * K) :
    K * (Q * M) = Q * M * K := by
  rw [← mul_assoc, hkq, mul_assoc Q K, hkm, mul_assoc]

theorem centralSquare (hq : Q * Q = 1) (hmq : M * Q = Q * M) :
    Q * M * (Q * M) = M * M := by
  rw [mul_assoc Q M, ← mul_assoc M Q, hmq, mul_assoc Q M, ← mul_assoc Q Q, hq, one_mul]

theorem terminalSquare (hb : B * B = 1) (hq : Q * Q = 1)
    (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B)) (hmq : M * Q = Q * M) :
    B * M * Q * (B * M * Q) = M * M := by
  rw [mul_assoc B M Q, hmq, mul_assoc B (Q * M), ← mul_assoc (Q * M) B,
    ← centralWithB hbq hbm, mul_assoc B (Q * M), ← mul_assoc B B, hb, one_mul,
    centralSquare hq hmq]

theorem middleSign (hb : B * B = 1) (hq : Q * Q = 1)
    (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B)) (hmq : M * Q = Q * M)
    (hl : L = B * M * Q) (hll : L * L = 1) : M * M = 1 := by
  rw [hl, terminalSquare hb hq hbq hbm hmq] at hll
  exact hll

theorem terminalWithB (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B))
    (hmq : M * Q = Q * M) : bracket B (B * M * Q) = 0 := by
  unfold bracket
  rw [mul_assoc B M Q, hmq, mul_assoc B (Q * M) B, ← centralWithB hbq hbm, sub_self]

theorem terminalWithM (hbm : B * M = -(M * B)) (hmq : M * Q = Q * M)
    (hm : M * M = 1) : bracket M (B * M * Q) = -(2 * B * Q) := by
  have hmb : M * B = -(B * M) := by rw [hbm, neg_neg]
  have h1 : M * (B * M * Q) = -(B * Q) := by
    rw [← mul_assoc, ← mul_assoc, hmb, neg_mul, neg_mul, mul_assoc B M M, hm, mul_one]
  have h2 : B * M * Q * M = B * Q := by
    rw [mul_assoc _ Q M, ← hmq, ← mul_assoc, mul_assoc B M M, hm, mul_one]
  unfold bracket
  rw [h1, h2]
  noncomm_ring

theorem terminalWithK (hbk : B * K = K * B) (hkq : K * Q = Q * K) :
    bracket K (B * M * Q) = B * bracket K M * Q := by
  unfold bracket
  rw [← mul_assoc K _ Q, ← mul_assoc K B M, ← hbk, mul_assoc _ Q K, ← hkq]
  noncomm_ring

/-- After the involution test the derivative discrepancy contains just one bracket. -/
theorem derivativeResidual (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B))
    (hbk : B * K = K * B) (hmq : M * Q = Q * M) (hkq : K * Q = Q * K)
    (hm : M * M = 1) (hh : H = B + M + K) (hl : L = B * M * Q) :
    bracket H L + bracket H Q = B * bracket K M * Q := by
  have hd : bracket (B + M + K) L = bracket B L + bracket M L + bracket K L := by
    unfold bracket
    noncomm_ring
  rw [hh, hd, hl, terminalWithB hbq hbm hmq, terminalWithM hbm hmq hm,
    terminalWithK hbk hkq, firstDerivative hbq hmq hkq]
  noncomm_ring

theorem cancelEnds (hb : B * B = 1) (hq : Q * Q = 1)
    (h : B * bracket K M * Q = 0) : K * M = M * K := by
  have clear : bracket K M = 0 := by
    calc
      _ = B * (B * bracket K M * Q) * Q := by
        rw [← mul_assoc B _ Q, ← mul_assoc B B, hb, one_mul, mul_assoc, hq, mul_one]
      _ = 0 := by rw [h, mul_zero, zero_mul]
  exact sub_eq_zero.mp clear

theorem endpointIff (hb : B * B = 1) (hq : Q * Q = 1)
    (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B))
    (hbk : B * K = K * B) (hmq : M * Q = Q * M) (hkq : K * Q = Q * K)
    (hh : H = B + M + K) (hl : L = B * M * Q) :
    (L * L = 1 ∧ bracket H L = -(bracket H Q)) ↔ (M * M = 1 ∧ K * M = M * K) := by
  constructor
  · rintro ⟨hs,hd⟩
    have hm := middleSign hb hq hbq hbm hmq hl hs
    refine ⟨hm,cancelEnds hb hq ?_⟩
    rw [← derivativeResidual hbq hbm hbk hmq hkq hm hh hl, hd, neg_add_cancel]
  · rintro ⟨hm,hkm⟩
    constructor
    · rw [hl, terminalSquare hb hq hbq hbm hmq, hm]
    · apply eq_neg_of_add_eq_zero_left
      have hc : bracket K M = 0 := sub_eq_zero.mpr hkm
      rw [derivativeResidual hbq hbm hbk hmq hkq hm hh hl, hc, mul_zero, zero_mul]

/-- The central sign is determined uniquely by Q and the middle term. -/
theorem normalForm (hb : B * B = 1) (hq : Q * Q = 1)
    (hbq : B * Q = -(Q * B)) (hbm : B * M = -(M * B))
    (hbk : B * K = K * B) (hmq : M * Q = Q * M) (hkq : K * Q = Q * K)
    (hh : H = B + M + K) (hl : L = B * M * Q) :
    (L * L = 1 ∧ bracket H L = -(bracket H Q)) ↔
    ∃! S : R, S * S = 1 ∧ Q * S = S * Q ∧ B * S = S * B ∧ K * S = S * K
      ∧ M = Q * S ∧ L = B * S ∧ H = B + Q * S + K := by
  rw [endpointIff hb hq hbq hbm hbk hmq hkq hh hl]
  constructor
  · rintro ⟨hm,hkm⟩
    have repr : M = Q * (Q * M) := by rw [← mul_assoc, hq, one_mul]
    refine ⟨Q * M, ⟨(centralSquare hq hmq).trans hm, centralWithQ hmq,
      centralWithB hbq hbm, centralWithK hkq hkm, repr, ?_, ?_⟩, ?_⟩
    · rw [hl, mul_assoc, hmq]
    · rw [hh, ← repr]
    · rintro S ⟨_, _, _, _, hs, _, _⟩
      rw [hs, ← mul_assoc, hq, one_mul]
  · rintro ⟨S,⟨hs,hqs,_,hks,hms,_,_⟩,_⟩
    rw [hms]
    exact ⟨(centralSquare hq hqs.symm).trans hs, centralWithK hkq hks⟩

theorem converse (hb : B * B = 1) (hq : Q * Q = 1)
    (hbq : B * Q = -(Q * B)) (hbk : B * K = K * B) (hkq : K * Q = Q * K)
    (hs : S * S = 1) (hqs : Q * S = S * Q) (hbs : B * S = S * B)
    (hks : K * S = S * K) (hh : H = B + Q * S + K) (hl : L = B * S) :
    L * L = 1 ∧ bracket H L = -(bracket H Q) := by
  have hbm : B * (Q * S) = -(Q * S * B) := by
    rw [← mul_assoc, hbq, neg_mul, mul_assoc Q B, hbs, mul_assoc]
  have hmq := (centralWithQ hqs.symm).symm
  have hterminal : L = B * (Q * S) * Q := by
    rw [hl, mul_assoc B _ Q, hmq, ← mul_assoc Q Q, hq, one_mul]
  apply (endpointIff hb hq hbq hbm hbk hmq hkq hh hterminal).mpr
  exact ⟨(centralSquare hq hqs.symm).trans hs, centralWithK hkq hks⟩

/-- With Hermitian input signs, the extracted central sign is Hermitian. -/
theorem symmetricSign {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    {P T : Module.End ℂ E} (hP : P.IsSymmetric) (hT : T.IsSymmetric)
    (htp : T * P = P * T) : (P * T).IsSymmetric := by
  intro v w
  rw [mul_apply_eq_comp, hP, hT, ← mul_apply_eq_comp T P, htp]

theorem acceleration (hb : B * B = 1) (hbq : B * Q = -(Q * B))
    (hbm : B * M = -(M * B)) (hbk : B * K = K * B) (hmq : M * Q = Q * M)
    (hkq : K * Q = Q * K) (hh : H = B + M + K) :
    bracket H (bracket H Q) = 4 * (Q - B * M * Q) := by
  have hmb : M * B = -(B * M) := by rw [hbm, neg_neg]
  have hqb : Q * B = -(B * Q) := by rw [hbq, neg_neg]
  have f : B * (B * Q) = Q := by rw [← mul_assoc, hb, one_mul]
  have f' : B * Q * B = -Q := by rw [mul_assoc, hqb, mul_neg, f]
  have m : M * (B * Q) = -(B * M * Q) := by rw [← mul_assoc, hmb, neg_mul]
  have m' : B * Q * M = B * M * Q := by rw [mul_assoc, ← hmq, mul_assoc]
  have k : K * (B * Q) = B * Q * K := by
    rw [← mul_assoc, ← hbk, mul_assoc, hkq, mul_assoc]
  rw [hh, firstDerivative hbq hmq hkq]
  unfold bracket
  calc
    _ = 2 * (B * (B * Q) + M * (B * Q) + K * (B * Q)
           - (B * Q * B + B * Q * M + B * Q * K)) := by noncomm_ring
    _ = _ := by rw [f, f', m, m', k]; noncomm_ring

/-- The normalized second derivative supplies the terminal product, with
no assumption of a bound on H. -/
theorem productFromAcceleration [Algebra ℂ R]
    (hb : B * B = 1) (hbq : B * Q = -(Q * B))
    (hbm : B * M = -(M * B)) (hbk : B * K = K * B) (hmq : M * Q = Q * M)
    (hkq : K * Q = Q * K) (hh : H = B + M + K)
    (measured : bracket H (bracket H Q) = 4 * (Q - L)) : L = B * M * Q := by
  have h : 4 * (Q - L) = 4 * (Q - B * M * Q) :=
    measured.symm.trans (acceleration hb hbq hbm hbk hmq hkq hh)
  have he : (4 : ℂ) • (Q - L) = (4 : ℂ) • (Q - B * M * Q) := by
    simpa only [Algebra.smul_def, map_ofNat] using h
  apply_fun (fun z : R => (4 : ℂ)⁻¹ • z) at he
  simp only [inv_smul_smul₀ (by norm_num : (4 : ℂ) ≠ 0)] at he
  exact sub_right_inj.mp he

end Algebra397
#print axioms Algebra397.firstDerivative
#print axioms Algebra397.centralWithB
#print axioms Algebra397.centralWithQ
#print axioms Algebra397.centralWithK
#print axioms Algebra397.centralSquare
#print axioms Algebra397.terminalSquare
#print axioms Algebra397.middleSign
#print axioms Algebra397.terminalWithB
#print axioms Algebra397.terminalWithM
#print axioms Algebra397.terminalWithK
#print axioms Algebra397.derivativeResidual
#print axioms Algebra397.cancelEnds
#print axioms Algebra397.endpointIff
#print axioms Algebra397.normalForm
#print axioms Algebra397.converse
#print axioms Algebra397.symmetricSign
#print axioms Algebra397.acceleration
#print axioms Algebra397.productFromAcceleration

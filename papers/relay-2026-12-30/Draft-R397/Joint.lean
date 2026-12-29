import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith

/-! R397. Joint changes from the even and odd parts of two moving signs.
The harmonic form of the trajectories and the measurement rules are inputs. -/
namespace Joint397
variable {R : Type*} [Ring R] {Q W A B C P U V D E F G : R}

def flip (Q A : R) := Q*A*Q
def sumFour (Q W A : R) := A + flip Q A + flip W A + flip Q (flip W A)

theorem flipEven (hq : Q*Q = 1) (ha : Q*A = A*Q) : flip Q A = A := by
  unfold flip
  rw [ha, mul_assoc, hq, mul_one]

theorem flipOdd (hq : Q*Q = 1) (ha : Q*A = -(A*Q)) : flip Q A = -A := by
  unfold flip
  rw [ha, neg_mul, mul_assoc, hq, mul_one]

theorem flipAdd (Q A B : R) : flip Q (A+B) = flip Q A + flip Q B := by
  unfold flip
  rw [mul_add, add_mul]

theorem flipNeg (Q A : R) : flip Q (-A) = - flip Q A := by
  unfold flip
  rw [mul_neg, neg_mul]

theorem flipProduct (hq : Q*Q = 1) (A B : R) :
    flip Q (A*B) = flip Q A * flip Q B := by
  unfold flip
  calc
    _ = Q*A*(Q*Q)*B*Q := by rw [hq]; noncomm_ring
    _ = _ := by noncomm_ring

theorem squareProduct (hqc : Q*C = -(C*Q)) (hp : P = -(C*C)) :
    C*Q * -(C*W) = -(P*(Q*W)) := by
  rw [mul_neg, mul_assoc C Q, ← mul_assoc Q C, hqc, neg_mul, mul_neg, hp]
  noncomm_ring

/-- Singly odd contributions have different parities and disappear.
Only the two even factors and the two doubly odd factors survive. -/
theorem survivingProduct (hq : Q*Q = 1) (hw : W*W = 1)
    (qe : flip Q E = E) (we : flip W E = E)
    (qu : flip Q U = -U) (wu : flip W U = U)
    (qd : flip Q D = -D) (wd : flip W D = -D)
    (qf : flip Q F = F) (wf : flip W F = F)
    (qv : flip Q V = V) (wv : flip W V = -V)
    (qg : flip Q G = -G) (wg : flip W G = -G) :
    sumFour Q W ((E+U+D)*(F+V+G)) = 4 * (E*F + D*G) := by
  unfold sumFour
  simp only [flipProduct hq, flipProduct hw, flipAdd, flipNeg,
    qe, we, qu, wu, qd, wd, qf, wf, qv, wv, qg, wg]
  noncomm_ring

theorem survivingLeft
    (qe : flip Q E = E) (we : flip W E = E)
    (qu : flip Q U = -U) (wu : flip W U = U)
    (qd : flip Q D = -D) (wd : flip W D = -D) :
    sumFour Q W (E+U+D) = 4*E := by
  unfold sumFour
  simp only [flipAdd, flipNeg, qe, we, qu, wu, qd, wd]
  noncomm_ring

theorem survivingRight
    (qf : flip Q F = F) (wf : flip W F = F)
    (qv : flip Q V = V) (wv : flip W V = -V)
    (qg : flip Q G = -G) (wg : flip W G = -G) :
    sumFour Q W (F+V+G) = 4*F := by
  unfold sumFour
  simp only [flipAdd, flipNeg, qf, wf, qv, wv, qg, wg]
  noncomm_ring

variable [Algebra ℝ R]

noncomputable def dephase (Q W A : R) := (4 : ℝ)⁻¹ • sumFour Q W A

theorem normalize (h : sumFour Q W A = 4*B) : dephase Q W A = B := by
  unfold dephase
  have four : (4 : ℝ) • B = 4*B := by rw [Algebra.smul_def, map_ofNat]
  rw [h, ← four, inv_smul_smul₀ (by norm_num : (4 : ℝ) ≠ 0)]

theorem flipScale (Q A : R) (a : ℝ) : flip Q (a • A) = a • flip Q A := by
  unfold flip
  rw [mul_smul_comm, smul_mul_assoc]

theorem commutatorParity (hq : Q*Q = 1)
    (ha : Q*A = -(A*Q)) (hb : Q*B = B*Q)
    (hc : C = (2 : ℝ)⁻¹ • (A*B - B*A)) : flip Q C = -C := by
  rw [hc, flipScale, sub_eq_add_neg, flipAdd, flipNeg, flipProduct hq, flipProduct hq,
    flipOdd hq ha, flipEven hq hb, neg_mul, mul_neg, neg_neg]
  rw [← smul_neg]
  congr 1
  abel

theorem doubleOddProduct (hqc : Q*C = -(C*Q)) (hp : P = -(C*C))
    (W : R) (a b : ℝ) :
    (a • Q) * (a • W) + (b • (C*Q)) * (b • -(C*W))
      = (a^2 • (1 : R) - b^2 • P) * (Q*W) := by
  rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc b, mul_smul_comm b, squareProduct hqc hp,
    smul_smul, smul_smul, sub_mul, smul_mul_assoc, smul_mul_assoc, one_mul,
    smul_neg, sq, sq, sub_eq_add_neg]

/-- The moving signs are aQ + U + bCQ and aW + V - bCW.
U and V collect the terms odd in exactly one question. -/
theorem jointDephasing (hq : Q*Q = 1) (hw : W*W = 1) (hqw : Q*W = W*Q)
    (hqc : Q*C = -(C*Q)) (hwc : W*C = -(C*W)) (hp : P = -(C*C))
    (hqu : Q*U = -(U*Q)) (hwu : W*U = U*W)
    (hqv : Q*V = V*Q) (hwv : W*V = -(V*W))
    (a b : ℝ) (ha : A = a • Q + U + b • (C*Q))
    (hb : B = a • W + V + b • -(C*W)) :
    dephase Q W A = a • Q ∧ dephase Q W B = a • W ∧
    dephase Q W (A*B) = (a^2 • (1 : R) - b^2 • P) * (Q*W) := by
  have qe : flip Q (a • Q) = a • Q := by rw [flipScale, flipEven hq rfl]
  have we : flip W (a • Q) = a • Q := by rw [flipScale, flipEven hw hqw.symm]
  have qf : flip Q (a • W) = a • W := by rw [flipScale, flipEven hq hqw]
  have wf : flip W (a • W) = a • W := by rw [flipScale, flipEven hw rfl]
  have qd : flip Q (b • (C*Q)) = -(b • (C*Q)) := by
    rw [flipScale, flipProduct hq, flipOdd hq hqc, flipEven hq rfl, neg_mul, smul_neg]
  have wd : flip W (b • (C*Q)) = -(b • (C*Q)) := by
    rw [flipScale, flipProduct hw, flipOdd hw hwc, flipEven hw hqw.symm, neg_mul, smul_neg]
  have qg : flip Q (b • -(C*W)) = -(b • -(C*W)) := by
    rw [flipScale, flipNeg, flipProduct hq, flipOdd hq hqc, flipEven hq hqw, neg_mul, smul_neg]
  have wg : flip W (b • -(C*W)) = -(b • -(C*W)) := by
    rw [flipScale, flipNeg, flipProduct hw, flipOdd hw hwc, flipEven hw rfl, neg_mul, smul_neg]
  have qu := flipOdd hq hqu
  have wu := flipEven hw hwu
  have qv := flipEven hq hqv
  have wv := flipOdd hw hwv
  rw [ha,hb]
  refine ⟨normalize (survivingLeft qe we qu wu qd wd),
    normalize (survivingRight qf wf qv wv qg wg), ?_⟩
  rw [← doubleOddProduct hqc hp W a b]
  exact normalize (survivingProduct hq hw qe we qu wu qd wd qf wf qv wv qg wg)

/-- Four times the joint change effect from the two sign indicators. -/
noncomputable def changeEffect (Q W A B : R) :=
  1 - dephase Q W A * Q - dephase Q W B * W + dephase Q W (A*B) * (Q*W)

theorem collapse (hq : Q*Q = 1) (hw : W*W = 1) (hqw : Q*W = W*Q)
    (a : ℝ) (h1 : dephase Q W A = a • Q) (h2 : dephase Q W B = a • W)
    (h12 : dephase Q W (A*B) = (a^2 • (1 : R) - (1-a)^2 • P) * (Q*W)) :
    changeEffect Q W A B = (1-a)^2 • (1-P) := by
  have hf : Q*W*(Q*W) = 1 := by
    rw [mul_assoc Q W, ← mul_assoc W Q, ← hqw, mul_assoc Q W W, hw, mul_one, hq]
  unfold changeEffect
  rw [h1, h2, h12, smul_mul_assoc, smul_mul_assoc, hq, hw, mul_assoc _ (Q*W), hf,
    mul_one, smul_sub]
  have scalar : (1 : R) - a • (1 : R) - a • (1 : R) + a^2 • (1 : R)
      = (1-a)^2 • (1 : R) := by
    rw [show (1-a)^2 = 1-a-a+a^2 by ring, add_smul, sub_smul, sub_smul, one_smul]
  rw [← scalar]
  abel

theorem jointEffect (hq : Q*Q = 1) (hw : W*W = 1) (hqw : Q*W = W*Q)
    (hqc : Q*C = -(C*Q)) (hwc : W*C = -(C*W)) (hp : P = -(C*C))
    (hqu : Q*U = -(U*Q)) (hwu : W*U = U*W)
    (hqv : Q*V = V*Q) (hwv : W*V = -(V*W))
    (a : ℝ) (ha : A = a • Q + U + (1-a) • (C*Q))
    (hb : B = a • W + V + (1-a) • -(C*W)) :
    changeEffect Q W A B = (1-a)^2 • (1-P) := by
  obtain ⟨h1,h2,h12⟩ := jointDephasing hq hw hqw hqc hwc hp hqu hwu hqv hwv a (1-a) ha hb
  exact collapse hq hw hqw a h1 h2 h12

theorem jointExpectation (state : R →ₗ[ℝ] ℝ) (norm : state 1 = 1) (a h : ℝ)
    (measurement : 4*h = state (changeEffect Q W A B))
    (effect : changeEffect Q W A B = (1-a)^2 • (1-P)) :
    4*h = (1-a)^2 * (1-state P) := by
  rw [measurement, effect, map_smul, map_sub, norm, smul_eq_mul]

theorem diagnostic (linear quadratic third half : ℝ)
    (short₁ : third = linear * (1/2) + quadratic * (1/2)^2)
    (short₂ : half = linear + quadratic) :
    4*third - half = linear := by
  rw [short₁, short₂]
  ring

theorem noDirectChange (linear quadratic third half : ℝ)
    (short₁ : third = linear * (1/2) + quadratic * (1/2)^2)
    (short₂ : half = linear + quadratic) :
    4*third = half ↔ linear = 0 := by
  rw [← diagnostic linear quadratic third half short₁ short₂, sub_eq_zero]

theorem heldOut (p h read phase : ℝ)
    (joint : 4*h = (1-(0:ℝ))^2 * (1-p))
    (sign : phase = p) (unread : 2*read = phase) : 2*read + 4*h = 1 := by
  rw [joint, unread, sign]
  ring

omit [Algebra ℝ R] in
theorem recoverOdd (hq : Q*Q = 1) (ha : flip Q A = -A) :
    Q*A = -(A*Q) := by
  have h : flip Q A * Q = Q*A := by unfold flip; rw [mul_assoc _ Q Q, hq, mul_one]
  rw [ha, neg_mul] at h
  exact h.symm

theorem crossParity (hq : Q*Q = 1) (hw : W*W = 1)
    (hqa : Q*A = -(A*Q)) (hwa : W*A = A*W)
    (hqb : Q*B = B*Q) (hwb : W*B = -(B*W))
    (hc : C = (2 : ℝ)⁻¹ • (A*B - B*A)) :
    Q*C = -(C*Q) ∧ W*C = -(C*W) := by
  refine ⟨recoverOdd hq (commutatorParity hq hqa hqb hc), ?_⟩
  have reverse : -C = (2 : ℝ)⁻¹ • (B*A - A*B) := by rw [hc, ← smul_neg, neg_sub]
  have h := recoverOdd hw (commutatorParity hw hwb hwa reverse)
  rw [mul_neg, neg_mul, neg_neg] at h
  exact neg_eq_iff_eq_neg.mp h

omit [Algebra ℝ R] in
/-- At the half period L = U + CQ. W commutes with U. The squared
commutator therefore has no dependence on the singly odd part. -/
theorem phaseSquare (hq : Q*Q = 1) (hw : W*W = 1) (hqw : Q*W = W*Q)
    (hqc : Q*C = -(C*Q)) (hwc : W*C = -(C*W)) (hp : P = -(C*C))
    (hwu : W*U = U*W) (ha : A = U + C*Q) :
    -((W*A - A*W)*(W*A - A*W)) = 4 * P := by
  have h1 : W*(C*Q) = -(C*Q*W) := by
    rw [← mul_assoc, hwc, neg_mul, mul_assoc C W, ← hqw, mul_assoc]
  have h2 : C*Q*(C*Q) = -(C*C) := by
    rw [mul_assoc C Q, ← mul_assoc Q C, hqc, neg_mul, mul_neg, mul_assoc C Q, hq, mul_one]
  have h3 : C*Q*W*(C*Q*W) = C*C := by
    rw [mul_assoc (C*Q) W, ← mul_assoc W, h1, neg_mul, mul_neg, mul_assoc _ W W,
      hw, mul_one, h2, neg_neg]
  have h4 : W*A - A*W = -(2 * (C*Q*W)) := by
    rw [ha, mul_add, add_mul, hwu, h1]
    noncomm_ring
  rw [h4]
  calc
    _ = -(4 * (C*Q*W*(C*Q*W))) := by noncomm_ring
    _ = _ := by rw [h3, hp, mul_neg]

section Inner
open scoped InnerProductSpace
variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H]
variable {S T : Module.End ℂ H}

theorem commutatorNorm (hs : S.IsSymmetric) (ht : T.IsSymmetric) (x : H) :
    ‖(S*T-T*S) x‖ ^ 2 =
      RCLike.re ⟪x, (-((S*T-T*S)*(S*T-T*S))) x⟫_ℂ := by
  have skew (y : H) : ⟪(S*T-T*S) x, y⟫_ℂ = ⟪x, -(S*T-T*S) y⟫_ℂ := by
    rw [LinearMap.sub_apply, LinearMap.sub_apply, mul_apply_eq_comp, mul_apply_eq_comp,
      mul_apply_eq_comp, mul_apply_eq_comp, inner_sub_left, hs, ht, ht, hs,
      neg_sub, inner_sub_right]
  rw [norm_sq_eq_re_inner (𝕜 := ℂ), skew, LinearMap.neg_apply, mul_apply_eq_comp]

theorem phaseWeight (hs : S.IsSymmetric) (ht : T.IsSymmetric) (P : Module.End ℂ H)
    (square : -((S*T-T*S)*(S*T-T*S)) = 4 * P) (x : H) :
    ‖(S*T-T*S) x‖ ^ 2 / 4 = RCLike.re ⟪x,P x⟫_ℂ := by
  rw [commutatorNorm hs ht, square, show 4 * P = (4 : ℂ) • P by
    rw [Algebra.smul_def, map_ofNat], LinearMap.smul_apply, inner_smul_right]
  norm_num
end Inner

end Joint397
#print axioms Joint397.flipEven
#print axioms Joint397.flipOdd
#print axioms Joint397.flipAdd
#print axioms Joint397.flipNeg
#print axioms Joint397.flipProduct
#print axioms Joint397.squareProduct
#print axioms Joint397.survivingProduct
#print axioms Joint397.survivingLeft
#print axioms Joint397.survivingRight
#print axioms Joint397.normalize
#print axioms Joint397.flipScale
#print axioms Joint397.commutatorParity
#print axioms Joint397.doubleOddProduct
#print axioms Joint397.jointDephasing
#print axioms Joint397.collapse
#print axioms Joint397.jointEffect
#print axioms Joint397.jointExpectation
#print axioms Joint397.diagnostic
#print axioms Joint397.noDirectChange
#print axioms Joint397.heldOut
#print axioms Joint397.recoverOdd
#print axioms Joint397.crossParity
#print axioms Joint397.phaseSquare
#print axioms Joint397.commutatorNorm
#print axioms Joint397.phaseWeight

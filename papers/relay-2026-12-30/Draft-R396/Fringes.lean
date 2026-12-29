import Mathlib.Analysis.InnerProductSpace.Symmetric
import Mathlib.Tactic.NoncommRing

/-! R396. Extracting involutions and algebraic relations from two fringes.
All identities are in thermal units after the single-fringe rate has been normalized. -/
open scoped InnerProductSpace
namespace Fringes396
variable {R : Type*} [Ring R]

def bracket (A B : R) := A * B - B * A
def accel (H Q : R) := bracket H (bracket H Q)

variable {Q B C W A D F U V K L : R}

theorem cancelTwo [Algebra ℂ R] (h : 2 * U = 2 * V) : U = V := by
  have he : (2 : ℂ) • U = (2 : ℂ) • V := by
    rw [two_smul, two_smul, ← two_mul, ← two_mul, h]
  apply_fun (fun z : R => (2 : ℂ)⁻¹ • z) at he
  simpa only [inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0)] using he

theorem cancelFour [Algebra ℂ R] (h : 4 * U = 4 * V) : U = V := by
  apply cancelTwo
  apply cancelTwo
  calc
    _ = 4 * U := by noncomm_ring
    _ = 4 * V := h
    _ = _ := by noncomm_ring

theorem cancelSign (hQ : Q * Q = 1) (h : U * Q = V * Q) : U = V := by
  calc
    U = U * Q * Q := by rw [mul_assoc, hQ, mul_one]
    _ = V * Q * Q := by rw [h]
    _ = V := by rw [mul_assoc, hQ, mul_one]

theorem evenProduct (hu : Q * U = U * Q) (hv : Q * V = V * Q) :
    Q * (U * V) = U * V * Q := by
  rw [← mul_assoc, hu, mul_assoc U, hv, mul_assoc]

theorem oddProduct (hu : Q * U = U * Q) (hv : Q * V = -(V * Q)) :
    Q * (U * V) = -(U * V * Q) := by
  rw [← mul_assoc, hu, mul_assoc U, hv, mul_neg, mul_assoc]

theorem productOdd (hu : Q * U = -(U * Q)) (hv : Q * V = V * Q) :
    Q * (U * V) = -(U * V * Q) := by
  rw [← mul_assoc, hu, neg_mul, mul_assoc U, hv, mul_assoc]

theorem squareEven (hu : Q * U = -(U * Q)) : Q * (U * U) = U * U * Q := by
  rw [← mul_assoc, hu, neg_mul, mul_assoc U, hu, mul_neg, neg_neg, mul_assoc]

theorem bracketOdd (hu : Q * U = U * Q) (hv : Q * V = -(V * Q)) :
    Q * bracket U V = -(bracket U V * Q) := by
  unfold bracket
  rw [mul_sub, sub_mul, oddProduct hu hv, productOdd hv hu]
  noncomm_ring

theorem oddBracket (hu : Q * U = -(U * Q)) (hv : Q * V = V * Q) :
    Q * bracket U V = -(bracket U V * Q) := by
  unfold bracket
  rw [mul_sub, sub_mul, productOdd hu hv, oddProduct hv hu]
  noncomm_ring

theorem bracketEven (hu : Q * U = U * Q) (hv : Q * V = V * Q) :
    Q * bracket U V = bracket U V * Q := by
  unfold bracket
  rw [mul_sub, sub_mul, evenProduct hu hv, evenProduct hv hu]

theorem firstFringe (hc : Q * C = C * Q) (hb : Q * B = -(B * Q)) :
    bracket (C + B) Q = 2 * B * Q := by
  unfold bracket
  rw [mul_add, hc, hb]
  noncomm_ring

theorem secondFringe (hc : Q * C = C * Q) (hb : Q * B = -(B * Q)) :
    accel (C + B) Q = (2 * bracket C B + 4 * (B * B)) * Q := by
  unfold accel
  rw [firstFringe hc hb]
  unfold bracket
  rw [mul_assoc (2 * B) Q, mul_add Q, hc, hb]
  noncomm_ring

theorem parityZero [Algebra ℂ R] (hq : Q * Q = 1) (hu : Q * U = U * Q)
    (hv : Q * V = -(V * Q)) (he : U = V) : V = 0 := by
  rw [he] at hu
  apply cancelSign hq
  apply cancelTwo
  rw [zero_mul, mul_zero, two_mul, add_eq_zero_iff_eq_neg]
  exact hu.symm.trans hv

/-- The single second derivative fixes the strength and the commuting remainder. -/
theorem singleExtraction [Algebra ℂ R] (hq : Q * Q = 1)
    (hc : Q * C = C * Q) (hb : Q * B = -(B * Q))
    (hs : accel (C + B) Q = 4 * Q) :
    B * B = 1 ∧ C * B = B * C := by
  rw [secondFringe hc hb] at hs
  have he := cancelSign hq hs
  have hv : 2 * (1 - B * B) = bracket C B := by
    apply cancelTwo
    rw [← mul_assoc, show (2 : R) * 2 = 4 by norm_num, mul_sub, mul_one]
    exact (eq_sub_of_add_eq he).symm
  have hu : Q * (2 * (1 - B * B)) = 2 * (1 - B * B) * Q := by
    rw [two_mul, mul_add, mul_sub, mul_one, squareEven hb]
    noncomm_ring
  have hn := parityZero hq hu (bracketOdd hc hb) hv
  constructor
  · have h1 : 1 - B * B = 0 := cancelTwo (by rw [hv, hn, mul_zero])
    exact (sub_eq_zero.mp h1).symm
  · exact sub_eq_zero.mp hn

/-- A second contact adds exactly one mixed term. Here A is its even part
and F its part odd under the second sign. -/
theorem pairedFringe (hc : Q * C = C * Q) (hb : Q * B = -(B * Q))
    (ha : Q * A = A * Q) (hf : Q * F = F * Q)
    (hs : accel (C + B) Q = 4 * Q) :
    accel (C + B + (A + F)) Q =
    4 * Q + 2 * (bracket A B + bracket F B) * Q := by
  have h : Q * (C + (A + F)) = (C + (A + F)) * Q := by
    rw [mul_add, mul_add, hc, ha, hf, add_mul, add_mul]
  rw [add_right_comm C B, secondFringe h hb, ← hs, secondFringe hc hb]
  unfold bracket
  noncomm_ring

theorem oddProjection (hw : W * W = 1) (hwq : W * Q = Q * W)
    (hwb : W * B = B * W) (hwa : W * A = A * W) (hwf : W * F = -(F * W))
    (hs : D = 4 * Q + 2 * (bracket A B + bracket F B) * Q) :
    D - W * D * W = 4 * bracket F B * Q := by
  have h1 : W * Q * W = Q := by rw [hwq, mul_assoc, hw, mul_one]
  have h2 : W * (bracket A B * Q) * W = bracket A B * Q := by
    rw [evenProduct (bracketEven hwa hwb) hwq, mul_assoc _ W W, hw, mul_one]
  have h3 : W * (bracket F B * Q) * W = -(bracket F B * Q) := by
    rw [productOdd (oddBracket hwf hwb) hwq, neg_mul, mul_assoc _ W W, hw, mul_one]
  calc
    _ = (4 * Q + 2 * (bracket A B + bracket F B) * Q)
        - (4 * (W * Q * W) + 2 * (W * (bracket A B * Q) * W)
            + 2 * (W * (bracket F B * Q) * W)) := by rw [hs]; noncomm_ring
    _ = _ := by rw [h1, h2, h3]; noncomm_ring

theorem dephase [Algebra ℂ R] (hq : Q * Q = 1) (hw : W * W = 1)
    (hwq : W * Q = Q * W) (hwb : W * B = B * W)
    (hwa : W * A = A * W) (hwf : W * F = -(F * W))
    (hs : D = 4 * Q + 2 * (bracket A B + bracket F B) * Q)
    (half : 4 * U = 4 * Q - D) (dark : U + W * U * W = 0) :
    A * B = B * A ∧ 2 * U = -(bracket F B * Q) := by
  have odd := oddProjection hw hwq hwb hwa hwf hs
  have h1 : W * Q * W = Q := by rw [hwq, mul_assoc, hw, mul_one]
  have showU : 2 * U = -(bracket F B * Q) := by
    apply cancelFour
    calc
      _ = 4 * U - W * (4 * U) * W := by
        have h : W * U * W = -U := eq_neg_of_add_eq_zero_left (by rw [add_comm, dark])
        calc
          _ = 4 * U - 4 * (W * U * W) := by rw [h]; noncomm_ring
          _ = _ := by noncomm_ring
      _ = 4 * (Q - W * Q * W) - (D - W * D * W) := by rw [half]; noncomm_ring
      _ = _ := by rw [h1, odd]; noncomm_ring
  refine ⟨?_, showU⟩
  suffices bracket A B = 0 from sub_eq_zero.mp this
  apply cancelSign hq
  apply cancelTwo
  calc
    _ = (D - 4 * Q) + 2 * (-(bracket F B * Q)) := by rw [hs]; noncomm_ring
    _ = _ := by rw [← showU, show 2 * (2 * U) = 4 * U by noncomm_ring, half]; noncomm_ring

/-- Squaring the returning sign yields the maximal commutator equation. -/
theorem squareBracket (hq : Q * Q = 1) (hu : U * U = 1)
    (hk : Q * K = -(K * Q)) (he : 2 * U = -(K * Q)) :
    K * K = -4 := by
  have h : -(K * K) = 4 := by
    calc
      _ = -(K * K * (Q * Q)) := by rw [hq, mul_one]
      _ = -(K * Q) * -(K * Q) := by
        rw [neg_mul_neg, mul_assoc K Q, ← mul_assoc Q, hk, neg_mul, mul_neg]
        noncomm_ring
      _ = 4 * (U * U) := by rw [← he]; noncomm_ring
      _ = _ := by rw [hu, mul_one]
  exact neg_eq_iff_eq_neg.mp h

theorem antiSquare (hb : B * B = 1) (hf : F * F = 1)
    (hk : bracket F B * bracket F B = -4) :
    (F * B + B * F) * (F * B + B * F) = 0 := by
  have h1 : F * B * (B * F) = 1 := by rw [mul_assoc, ← mul_assoc B B, hb, one_mul, hf]
  have h2 : B * F * (F * B) = 1 := by rw [mul_assoc, ← mul_assoc F F, hf, one_mul, hb]
  calc
    _ = bracket F B * bracket F B + 2 * (F * B * (B * F)) + 2 * (B * F * (F * B)) := by
        unfold bracket
        noncomm_ring
    _ = _ := by rw [hk, h1, h2, mul_one]; norm_num

section Hilbert
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {M N : Module.End ℂ E}

theorem symmetricZero (hs : M.IsSymmetric) (hm : M * M = 0) : M = 0 := by
  apply LinearMap.ext
  intro x
  change M x = 0
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  rw [hs, ← mul_apply_eq_comp, hm, LinearMap.zero_apply, inner_zero_right]

theorem symmetricAnti (hm : M.IsSymmetric) (hn : N.IsSymmetric) :
    (M * N + N * M).IsSymmetric := by
  intro x y
  rw [LinearMap.add_apply, LinearMap.add_apply, inner_add_left, inner_add_right,
    mul_apply_eq_comp, mul_apply_eq_comp, mul_apply_eq_comp, mul_apply_eq_comp,
    hm, hn, hn, hm, add_comm]

theorem antiFromSquare (hm : M.IsSymmetric) (hn : N.IsSymmetric)
    (hm2 : M * M = 1) (hn2 : N * N = 1)
    (hk : bracket M N * bracket M N = -4) : M * N = -(N * M) := by
  exact eq_neg_of_add_eq_zero_left (symmetricZero (symmetricAnti hm hn)
    (antiSquare hn2 hm2 hk))

/-- Two single-contact second derivatives and the dephased joint half-period
force both calibrated odd parts, and their anticommutation. Here Q,W are
the questions, B,F the odd parts, C,A the even parts and U the returned sign. -/
theorem twoFringes (Q W B F C A D U : Module.End ℂ E)
    (hq : Q * Q = 1) (hw : W * W = 1) (hwq : W * Q = Q * W)
    (hqd : Q * D = D * Q) (hwd : W * D = D * W)
    (hqc : Q * C = C * Q) (hwa : W * A = A * W) (hqa : Q * A = A * Q)
    (hqb : Q * B = -(B * Q)) (hwf : W * F = -(F * W))
    (hwb : W * B = B * W) (hqf : Q * F = F * Q)
    (hb : B.IsSymmetric) (hf : F.IsSymmetric)
    (hit1 : accel (D + (C + B)) Q = 4 * Q)
    (hit2 : accel (D + (A + F)) W = 4 * W)
    (half : 4 * U = 4 * Q - accel (D + (C + B) + (A + F)) Q)
    (dark : U + W * U * W = 0) (sign : U * U = 1) :
    B * B = 1 ∧ F * F = 1 ∧ (D+C) * B = B * (D+C) ∧ (D+A) * F = F * (D+A)
      ∧ A * B = B * A ∧ F * B = -(B * F) := by
  have h1 : Q * (D + C) = (D + C) * Q := by rw [mul_add, hqd, hqc, add_mul]
  have h2 : W * (D + A) = (D + A) * W := by rw [mul_add, hwd, hwa, add_mul]
  rw [← add_assoc] at hit1 hit2
  rw [← add_assoc D C B] at half
  obtain ⟨hb2,hcb⟩ := singleExtraction hq h1 hqb hit1
  obtain ⟨hf2,haf⟩ := singleExtraction hw h2 hwf hit2
  have paired := pairedFringe h1 hqb hqa hqf hit1
  obtain ⟨hab,handle⟩ := dephase hq hw hwq hwb hwa hwf paired half dark
  have sq := squareBracket hq sign (bracketOdd hqf hqb) handle
  exact ⟨hb2,hf2,hcb,haf,hab,antiFromSquare hf hb hf2 hb2 sq⟩

end Hilbert

end Fringes396
#print axioms Fringes396.cancelTwo
#print axioms Fringes396.cancelFour
#print axioms Fringes396.cancelSign
#print axioms Fringes396.evenProduct
#print axioms Fringes396.oddProduct
#print axioms Fringes396.productOdd
#print axioms Fringes396.squareEven
#print axioms Fringes396.bracketOdd
#print axioms Fringes396.oddBracket
#print axioms Fringes396.bracketEven
#print axioms Fringes396.firstFringe
#print axioms Fringes396.secondFringe
#print axioms Fringes396.parityZero
#print axioms Fringes396.singleExtraction
#print axioms Fringes396.pairedFringe
#print axioms Fringes396.oddProjection
#print axioms Fringes396.dephase
#print axioms Fringes396.squareBracket
#print axioms Fringes396.antiSquare
#print axioms Fringes396.symmetricZero
#print axioms Fringes396.symmetricAnti
#print axioms Fringes396.antiFromSquare
#print axioms Fringes396.twoFringes

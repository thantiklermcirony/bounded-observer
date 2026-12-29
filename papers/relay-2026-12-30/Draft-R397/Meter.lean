import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module
import Mathlib.Tactic.Linarith

/-! R397. A finite algebra for the meter and stability of the inversion. -/
namespace Meter397

variable {R : Type*} [Ring R] {A B C X Y : R}

theorem tailSquare (hx : X*X = 1) (hxb : X*B = B*X) : B*X*(B*X) = B*B := by
  rw [mul_assoc B X, ← mul_assoc X B, hxb, mul_assoc B X, hx, mul_one]

theorem tailAnti (hab : A*B = -(B*A)) (hxa : X*A = A*X) :
    A*(B*X) = -(B*X*A) := by
  rw [← mul_assoc, hab, neg_mul, mul_assoc B X, hxa, mul_assoc]

theorem mixedAnti (hxy : X*Y = -(Y*X)) (hbc : B*C = C*B)
    (hxc : X*C = C*X) (hyb : Y*B = B*Y) :
    B*X*(C*Y) = -(C*Y*(B*X)) := by
  calc
    _ = B*(X*C)*Y := by noncomm_ring
    _ = B*C*(X*Y) := by rw [hxc]; noncomm_ring
    _ = -(C*(B*Y)*X) := by rw [hbc, hxy]; noncomm_ring
    _ = _ := by rw [← hyb]; noncomm_ring

theorem addSquare (hab : A*B = -(B*A)) :
    (A+B)*(A+B) = A*A + B*B := by
  rw [add_mul, mul_add, mul_add, hab]
  abel

theorem threeSquare (hab : A*B = -(B*A)) (hac : A*C = -(C*A))
    (hbc : B*C = -(C*B)) :
    (A+B+C)*(A+B+C) = A*A + B*B + C*C := by
  have h : (A+B)*C = -(C*(A+B)) := by
    rw [add_mul, mul_add, hac, hbc, neg_add]
  rw [addSquare h, addSquare hab]

theorem weave (h : B*C = C*B) (U V : R) : U*B*(C*V) = U*C*(B*V) := by
  rw [mul_assoc U B, ← mul_assoc B C, h, mul_assoc C B, mul_assoc U C]

variable [Algebra ℝ R]

theorem scaleSquare (A : R) (s : ℝ) : (s • A)*(s • A) = s^2 • (A*A) := by
  rw [smul_mul_assoc, mul_smul_comm, smul_smul, sq]

theorem scaleAnti (hab : A*B = -(B*A)) (s t : ℝ) :
    (s • A)*(t • B) = -((t • B)*(s • A)) := by
  rw [smul_mul_assoc, mul_smul_comm, smul_mul_assoc t, mul_smul_comm s, hab,
    smul_neg, smul_neg, smul_comm]

theorem bodySquare (hx : X*X = 1) (hy : Y*Y = 1) (hxy : X*Y = -(Y*X))
    (hxa : X*A = A*X) (hxb : X*B = B*X) (hxc : X*C = C*X)
    (hya : Y*A = A*Y) (hyb : Y*B = B*Y) (hyc : Y*C = C*Y)
    (hab : A*B = -(B*A)) (hac : A*C = -(C*A)) (hbc : B*C = C*B)
    (hac2 : C*C = A*A) (hab2 : A*A + B*B = 4)
    {c s : ℝ} (circle : c^2 + s^2 = 1) :
    (c • A + B*X + s • (C*Y)) * (c • A + B*X + s • (C*Y)) = 4 := by
  have h1 := scaleAnti (tailAnti hab hxa) c 1
  have h2 := scaleAnti (tailAnti hac hya) c s
  have h3 := scaleAnti (mixedAnti hxy hbc hxc hyb) 1 s
  rw [one_smul] at h1 h3
  rw [threeSquare h1 h2 h3, scaleSquare, scaleSquare, tailSquare hx hxb,
    tailSquare hy hyc, hac2, add_right_comm, ← add_smul, circle, one_smul, hab2]

theorem meterSquare (hx : X*X = 1) (hy : Y*Y = 1) (hxy : X*Y = -(Y*X))
    (hxa : X*A = A*X) (hxb : X*B = B*X) (hxc : X*C = C*X)
    (hya : Y*A = A*Y) (hyb : Y*B = B*Y) (hyc : Y*C = C*Y)
    (hab : A*B = -(B*A)) (hac : A*C = -(C*A)) (hbc : B*C = C*B)
    (hac2 : C*C = A*A) (hab2 : A*A + B*B = 4)
    {c s : ℝ} (circle : c^2 + s^2 = 1) {D : R}
    (hd : D = (c/2) • (c • A + B*X + s • (C*Y))) :
    D*D = c^2 • (1 : R) := by
  rw [hd, scaleSquare, bodySquare hx hy hxy hxa hxb hxc hya hyb hyc hab hac hbc hac2 hab2 circle]
  have hf : (4 : ℝ) • (1 : R) = 4 := by rw [Algebra.smul_def, map_ofNat, mul_one]
  rw [← hf, smul_smul, show (c/2)^2 * 4 = c^2 by ring]


section Words
variable {U V M N : R}

/-- U,V,M,N represent ZZ,XX,XZ,ZX. Only UV = -MN is needed in
place of the convention for the separate Y axes. -/
theorem signedSquare (hu : U*U = 1) (hv : V*V = 1) (huv : U*V = V*U)
    {u v : ℝ} (hu2 : u^2 = 1) (hv2 : v^2 = 1) :
    (u • U + v • V)*(u • U + v • V) = 2 + (2*u*v) • (U*V) := by
  rw [add_mul, mul_add, mul_add, scaleSquare, scaleSquare, hu, hv, hu2, hv2, one_smul,
    smul_mul_assoc, mul_smul_comm, smul_mul_assoc v, mul_smul_comm u, ← huv,
    smul_smul, smul_smul, mul_comm v u, mul_assoc, mul_smul (2:ℝ) (u*v), two_smul,
    show (2 : R) = 1+1 by norm_num]
  abel

theorem signedAnti (hum : U*M = -(M*U)) (hun : U*N = -(N*U))
    (hvm : V*M = -(M*V)) (hvn : V*N = -(N*V)) (u v m n : ℝ) :
    (u • U + v • V) * (m • M + n • N) = -((m • M + n • N) * (u • U + v • V)) := by
  rw [add_mul, mul_add, mul_add, scaleAnti hum, scaleAnti hun, scaleAnti hvm,
    scaleAnti hvn, add_mul, mul_add, mul_add]
  abel

theorem signedCommute (hmn : M*N = N*M) (v : ℝ) :
    (M + v • N) * (v • M - N) = (v • M - N) * (M + v • N) := by
  rw [add_mul, mul_sub, mul_sub, sub_mul, mul_add, mul_add]
  simp only [smul_mul_assoc, mul_smul_comm, hmn]
  abel

theorem wordRelations (hu : U*U = 1) (hv : V*V = 1) (hm : M*M = 1) (hn : N*N = 1)
    (huv : U*V = V*U) (hmn : M*N = N*M) (hc : U*V = -(M*N))
    (hum : U*M = -(M*U)) (hun : U*N = -(N*U))
    (hvm : V*M = -(M*V)) (hvn : V*N = -(N*V))
    {v : ℝ} (h : v^2 = 1) (ha : A = U + v • V) (hb : B = M + v • N)
    (hC : C = v • M - N) :
    A*B = -(B*A) ∧ A*C = -(C*A) ∧ B*C = C*B ∧ C*C = A*A ∧ A*A + B*B = 4 := by
  have ha2 := signedSquare hu hv huv (one_pow 2 : (1:ℝ)^2 = 1) h
  have hb2 := signedSquare hm hn hmn (one_pow 2 : (1:ℝ)^2 = 1) h
  have hc2 := signedSquare hm hn hmn h (show (-1:ℝ)^2=1 by norm_num)
  rw [one_smul, mul_one, hc, smul_neg] at ha2
  rw [one_smul, mul_one] at hb2
  rw [neg_smul, one_smul, ← sub_eq_add_neg, mul_neg, mul_one, neg_smul] at hc2
  rw [ha,hb,hC]
  refine ⟨?_, ?_, signedCommute hmn v, hc2.trans ha2.symm, ?_⟩
  · simpa only [one_smul] using signedAnti hum hun hvm hvn 1 v 1 v
  · simpa only [one_smul, neg_smul, sub_eq_add_neg] using signedAnti hum hun hvm hvn 1 v v (-1)
  · rw [ha2,hb2, show (4 : R) = 2+2 by norm_num]
    abel


/-- Generate the body relations directly from two pairs of Pauli signs
on commuting sites, with a real choice of orientation v = ±1. -/
theorem twoSites (P Q S T : R) (hp : P*P = 1) (hq : Q*Q = 1)
    (hs : S*S = 1) (ht : T*T = 1) (hpq : P*Q = -(Q*P)) (hst : S*T = -(T*S))
    (hps : P*S = S*P) (hpt : P*T = T*P) (hqs : Q*S = S*Q) (hqt : Q*T = T*Q)
    {v : ℝ} (h : v^2 = 1)
    (ha : A = P*S + v • (Q*T)) (hb : B = Q*S + v • (P*T))
    (hc : C = v • (Q*S) - P*T) :
    A*B = -(B*A) ∧ A*C = -(C*A) ∧ B*C = C*B ∧ C*C = A*A ∧ A*A + B*B = 4 := by
  refine wordRelations ((tailSquare hs hps.symm).trans hp)
    ((tailSquare ht hqt.symm).trans hq) ((tailSquare hs hqs.symm).trans hq)
    ((tailSquare ht hpt.symm).trans hp) ?_ ?_ ?_ ?_ ?_ ?_ ?_ h ha hb hc
  · rw [weave hqs.symm, weave hpt.symm, hpq, hst, neg_mul_neg]
  · rw [weave hps.symm, weave hqt.symm, hst, hpq, mul_neg, neg_mul]
  · rw [weave hqs.symm, weave hps.symm, hpq, neg_mul]
  · rw [weave hqs.symm, weave hps.symm, hpq, neg_mul]
  · rw [weave hps.symm, weave hpt.symm, hst, mul_neg]
  · rw [weave hqt.symm, weave hqs.symm, hst, mul_neg, neg_neg]
  · rw [weave hpt.symm, weave hqt.symm, hpq, neg_mul, neg_neg]

theorem untouched (R₀ P Q S T : R)
    (hp : R₀*P = P*R₀) (hq : R₀*Q = Q*R₀) (hs : R₀*S = S*R₀) (ht : R₀*T = T*R₀)
    (v : ℝ) (ha : A = P*S + v • (Q*T)) (hb : B = Q*S + v • (P*T))
    (hc : C = v • (Q*S) - P*T) :
    R₀*A = A*R₀ ∧ R₀*B = B*R₀ ∧ R₀*C = C*R₀ := by
  have h (U V : R) (hu : R₀*U = U*R₀) (hv : R₀*V = V*R₀) :
      R₀*(U*V) = U*V*R₀ := by rw [← mul_assoc, hu, mul_assoc U, hv, mul_assoc]
  rw [ha, hb, hc]
  constructor
  · rw [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, h _ _ hp hs, h _ _ hq ht]
  constructor
  · rw [mul_add, add_mul, mul_smul_comm, smul_mul_assoc, h _ _ hq hs, h _ _ hp ht]
  · rw [mul_sub, sub_mul, mul_smul_comm, smul_mul_assoc, h _ _ hq hs, h _ _ hp ht]

theorem pauliMeter (P Q S T : R) (hp : P*P = 1) (hq : Q*Q = 1)
    (hs : S*S = 1) (ht : T*T = 1) (hpq : P*Q = -(Q*P)) (hst : S*T = -(T*S))
    (hps : P*S = S*P) (hpt : P*T = T*P) (hqs : Q*S = S*Q) (hqt : Q*T = T*Q)
    (hx : X*X = 1) (hy : Y*Y = 1) (hxy : X*Y = -(Y*X))
    (hxp : X*P = P*X) (hxq : X*Q = Q*X) (hxs : X*S = S*X) (hxt : X*T = T*X)
    (hyp : Y*P = P*Y) (hyq : Y*Q = Q*Y) (hys : Y*S = S*Y) (hyt : Y*T = T*Y)
    {v c s : ℝ} (h : v^2 = 1) (circle : c^2 + s^2 = 1)
    (ha : A = P*S + v • (Q*T)) (hb : B = Q*S + v • (P*T))
    (hc : C = v • (Q*S) - P*T) {D : R}
    (hd : D = (c/2) • (c • A + B*X + s • (C*Y))) :
    D*D = c^2 • (1 : R) := by
  obtain ⟨hab,hac,hbc,hac2,hab2⟩ :=
    twoSites P Q S T hp hq hs ht hpq hst hps hpt hqs hqt h ha hb hc
  obtain ⟨hxa,hxb,hxc⟩ := untouched X P Q S T hxp hxq hxs hxt v ha hb hc
  obtain ⟨hya,hyb,hyc⟩ := untouched Y P Q S T hyp hyq hys hyt v ha hb hc
  exact meterSquare hx hy hxy hxa hxb hxc hya hyb hyc hab hac hbc hac2 hab2 circle hd

end Words

theorem blockIdentity {D V : R} {c s : ℝ} (circle : c^2 + s^2 = 1)
    (hV : V*V - 1 = D) (hsq : D*D = c^2 • (1 : R)) :
    1 - (V*V - 1)*(V*V - 1) = s^2 • (1 : R) := by
  rw [hV, hsq, show s^2 = 1 - c^2 by linarith, sub_smul, one_smul]

theorem commutingEndpoint (ha : A*A = (1/2 : ℝ) • (1 : R))
    (hb : B*B = (1/2 : ℝ) • (1 : R)) (hc : A*B = B*A) :
    1 - ((A+B)*(A+B) - 1)*((A+B)*(A+B) - 1) = (0:R) := by
  have h1 : A*A + B*B = 1 := by
    rw [ha, hb, ← add_smul, show (1/2 : ℝ) + 1/2 = 1 by norm_num, one_smul]
  have h2 : (A+B)*(A+B) - 1 = (2 : ℝ) • (A*B) := by
    rw [add_mul, mul_add, mul_add, hc, two_smul, ← h1]
    abel
  have h3 : A*B*(A*B) = A*A*(B*B) := weave hc.symm A B
  rw [h2, scaleSquare, h3, ha, hb, smul_mul_assoc, mul_smul_comm,
    one_mul, smul_smul, smul_smul]
  norm_num

theorem anticommutingEndpoint (ha : A*A = (1/2 : ℝ) • (1 : R))
    (hb : B*B = (1/2 : ℝ) • (1 : R)) (hc : A*B = -(B*A)) :
    1 - ((A+B)*(A+B) - 1)*((A+B)*(A+B) - 1) = (1:R) := by
  rw [addSquare hc, ha, hb, ← add_smul, show (1/2 : ℝ) + 1/2 = 1 by norm_num,
    one_smul, sub_self, mul_zero, sub_zero]

def decode (x : ℝ) := 1 - (x^2 - 1)^2

theorem polynomial (x : ℝ) : decode x = 2*x^2 - x^4 := by
  unfold decode
  ring

theorem eigenRead {E : Type*} [AddCommGroup E] [Module ℝ E] (V : Module.End ℝ E)
    {x p : ℝ} {e : E} (hne : e ≠ 0) (he : V e = x • e)
    (hi : 1 - (V*V - 1)*(V*V - 1) = p • (1 : Module.End ℝ E)) :
    decode x = p := by
  have h1 : (V*V - 1) e = (x^2 - 1) • e := by
    rw [LinearMap.sub_apply, one_apply_eq_self, mul_apply_eq_comp, he, map_smul,
      he, smul_smul, sub_smul, sq, one_smul]
  have h2 := congrArg (fun T : Module.End ℝ E => T e) hi
  change (1 - (V*V - 1)*(V*V - 1)) e = (p • (1 : Module.End ℝ E)) e at h2
  rw [LinearMap.sub_apply, mul_apply_eq_comp, h1, map_smul, h1,
    LinearMap.smul_apply, one_apply_eq_self, smul_smul] at h2
  apply smul_left_injective ℝ hne
  change decode x • e = p • e
  rw [decode, sub_smul, one_smul, sq (x^2 - 1), h2]

theorem recover {x c s : ℝ} (circle : c^2 + s^2 = 1)
    (reading : (x^2 - 1)^2 = c^2) : decode x = s^2 := by
  unfold decode
  linarith

theorem interval {x : ℝ} (hx : |x| ≤ Real.sqrt 2) : 0 ≤ decode x ∧ decode x ≤ 1 := by
  have hs := (sq_le_sq₀ (abs_nonneg _) (Real.sqrt_nonneg _)).mpr hx
  rw [sq_abs, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)] at hs
  constructor
  · rw [polynomial]
    linarith [mul_nonneg (sq_nonneg x) (sub_nonneg.mpr hs)]
  · unfold decode
    linarith [sq_nonneg (x^2 - 1)]

theorem sharpBound {x y : ℝ} (hx : |x| ≤ Real.sqrt 2) (hy : |y| ≤ Real.sqrt 2) :
    |decode x - decode y| ≤ 4 * Real.sqrt 2 * |x-y| := by
  have square {z : ℝ} (hz : |z| ≤ Real.sqrt 2) : z^2 ≤ 2 := by
    have hs := (sq_le_sq₀ (abs_nonneg _) (Real.sqrt_nonneg _)).mpr hz
    rwa [sq_abs, Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)] at hs
  have hs : |x+y| ≤ 2 * Real.sqrt 2 := by
    linarith [abs_add_le x y]
  have hd : |2-x^2-y^2| ≤ 2 := by
    rw [abs_le]
    constructor <;> linarith [square hx, square hy, sq_nonneg x, sq_nonneg y]
  rw [show decode x - decode y = (x+y)*(2-x^2-y^2)*(x-y) by unfold decode; ring,
    abs_mul, abs_mul]
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  exact (mul_le_mul hs hd (abs_nonneg _) (by positivity)).trans (by linarith)

theorem sixBound {x y : ℝ} (hx : |x| ≤ Real.sqrt 2) (hy : |y| ≤ Real.sqrt 2) :
    |decode x - decode y| ≤ 6 * |x-y| := by
  apply (sharpBound hx hy).trans
  apply mul_le_mul_of_nonneg_right _ (abs_nonneg _)
  nlinarith [Real.sq_sqrt (by norm_num : (0:ℝ) ≤ 2)]

end Meter397
#print axioms Meter397.tailSquare
#print axioms Meter397.tailAnti
#print axioms Meter397.mixedAnti
#print axioms Meter397.addSquare
#print axioms Meter397.threeSquare
#print axioms Meter397.weave
#print axioms Meter397.scaleSquare
#print axioms Meter397.scaleAnti
#print axioms Meter397.bodySquare
#print axioms Meter397.meterSquare
#print axioms Meter397.signedSquare
#print axioms Meter397.signedAnti
#print axioms Meter397.signedCommute
#print axioms Meter397.wordRelations
#print axioms Meter397.twoSites
#print axioms Meter397.untouched
#print axioms Meter397.pauliMeter
#print axioms Meter397.blockIdentity
#print axioms Meter397.commutingEndpoint
#print axioms Meter397.anticommutingEndpoint
#print axioms Meter397.polynomial
#print axioms Meter397.eigenRead
#print axioms Meter397.recover
#print axioms Meter397.interval
#print axioms Meter397.sharpBound
#print axioms Meter397.sixBound

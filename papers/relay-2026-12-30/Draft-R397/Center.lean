import Mathlib.Analysis.InnerProductSpace.Spectrum
import Mathlib.Tactic.NoncommRing

/-! R397. Central square in the two-question setting. -/
open scoped InnerProductSpace
namespace Center397

section Ring
variable {R : Type*} [Ring R] {T L N W : R}

theorem antiProduct (hn : N*T = -(T*N)) (hl : L*T = -(T*L)) :
    N*L*T = T*(N*L) := by
  rw [mul_assoc N L, hl, mul_neg, ← mul_assoc N T, hn, neg_mul, neg_neg, mul_assoc]

theorem antiBracket (hn : N*T = -(T*N)) (hl : L*T = -(T*L)) :
    (N*L-L*N)*T = T*(N*L-L*N) := by
  rw [sub_mul, mul_sub, antiProduct hn hl, antiProduct hl hn]

theorem antiSquare (hl : L*T = -(T*L)) : L*(T*T) = T*T*L := by
  rw [← mul_assoc, hl, neg_mul, mul_assoc T L, hl, mul_neg, neg_neg, mul_assoc]

theorem commuteSquare (hl : L*T = T*L) : L*(T*T) = T*T*L := by
  rw [← mul_assoc, hl, mul_assoc T L, hl, mul_assoc]
end Ring


section Parity
variable {R : Type*} [Ring R] {W L T N K J X Z : R}

theorem reflectEven (hw : W*W = 1) (hl : W*L = L*W) : W*L*W = L := by
  rw [hl, mul_assoc, hw, mul_one]

theorem reflectOdd (hw : W*W = 1) (ht : W*T = -(T*W)) : W*T*W = -T := by
  rw [ht, neg_mul, mul_assoc, hw, mul_one]

theorem reflectSum (hw : W*W = 1) (hl : W*L = L*W) (ht : W*T = -(T*W)) :
    W*(L+T)*W = L-T := by
  rw [mul_add, add_mul, reflectEven hw hl, reflectOdd hw ht, sub_eq_add_neg]

theorem reflectProduct (hw : W*W = 1) (A B : R) :
    W*A*W * (W*B*W) = W*(A*B)*W := by
  calc
    _ = W*A*(W*W)*B*W := by noncomm_ring
    _ = _ := by rw [hw, mul_one]; noncomm_ring

theorem twiceCancel [Algebra ℂ R] (h : 2 * L = 0) : L = 0 := by
  have he : (2 : ℂ) • L = 0 := by rw [two_smul, ← two_mul, h]
  apply_fun (fun z : R => (2 : ℂ)⁻¹ • z) at he
  simpa only [inv_smul_smul₀ (by norm_num : (2 : ℂ) ≠ 0), smul_zero] using he

theorem separateSquare [Algebra ℂ R] (hw : W*W = 1)
    (hl : W*L = L*W) (ht : W*T = -(T*W)) (hs : (L+T)*(L+T) = 1) :
    L*T = -(T*L) ∧ L*L + T*T = 1 := by
  have hminus : (L-T)*(L-T) = 1 := by
    rw [← reflectSum hw hl ht, reflectProduct hw, hs, mul_one, hw]
  have ha : L*T + T*L = 0 := by
    apply twiceCancel
    calc
      _ = (L+T)*(L+T) - (L-T)*(L-T) := by noncomm_ring
      _ = _ := by rw [hs, hminus, sub_self]
  refine ⟨eq_neg_of_add_eq_zero_left ha, ?_⟩
  calc
    _ = (L+T)*(L+T) - (L*T + T*L) := by noncomm_ring
    _ = _ := by rw [hs, ha, sub_zero]

theorem oddFromCommutation [Algebra ℂ R] (hw : W*W = 1)
    (hl : W*L = L*W) (ht : W*T = -(T*W)) (hj : W*J = J*W) (hn : W*N = -(N*W))
    (hks : (J+N)*(L+T) = (L+T)*(J+N)) :
    J*T - T*J = -(N*L - L*N) := by
  have hminus : (J-N)*(L-T) = (L-T)*(J-N) := by
    rw [← reflectSum hw hl ht, ← reflectSum hw hj hn, reflectProduct hw,
      reflectProduct hw, hks]
  apply eq_neg_of_add_eq_zero_left
  apply twiceCancel
  calc
    _ = ((J+N)*(L+T) - (L+T)*(J+N)) - ((J-N)*(L-T) - (L-T)*(J-N)) := by noncomm_ring
    _ = _ := by rw [hks, hminus, sub_self, sub_self, sub_self]

/-- The square of the second odd part, extracted by reflection in X. -/
theorem secondSquare [Algebra ℂ R] (hx : X*X = 1) (hz : Z*Z = 1)
    (hxz : X*Z = -(Z*X)) (hxt : X*T = T*X) (hxn : X*N = N*X)
    (hzt : Z*T = T*Z) (hzn : Z*N = N*Z)
    (h2 : (Z*T+N)*(Z*T+N) = 1) :
    N*T = -(T*N) ∧ N*N + T*T = 1 := by
  have ho : X*(Z*T) = -(Z*T*X) := by
    rw [← mul_assoc, hxz, neg_mul, mul_assoc Z X, hxt, mul_assoc]
  rw [add_comm (Z*T) N] at h2
  obtain ⟨ha, hm⟩ := separateSquare hx hxn ho h2
  have he : Z*T*(Z*T) = T*T := by
    rw [mul_assoc Z T, ← mul_assoc T Z, ← hzt, mul_assoc Z T T, ← mul_assoc Z Z, hz, one_mul]
  rw [he] at hm
  refine ⟨?_,hm⟩
  have hf : Z * (N*T) = -(Z*(T*N)) := by
    rw [← mul_assoc, hzn, mul_assoc N, ha, mul_assoc Z]
  calc
    _ = Z * (Z * (N*T)) := by rw [← mul_assoc Z Z, hz, one_mul]
    _ = _ := by rw [hf, mul_neg, ← mul_assoc Z Z, hz, one_mul]
end Parity

section Spectral
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {J T D N L : Module.End ℂ E}

/-- A commutator with T that commutes with T vanishes on each eigenvector.
No division by an eigenvalue is used. -/
theorem eigenZero (hs : T.IsSymmetric) (hd : D = J*T - T*J) (hc : D*T = T*D)
    {v : E} {t : ℝ} (hv : T v = (t : ℂ) • v) : D v = 0 := by
  have ht : T (D v) = (t : ℂ) • D v := by
    rw [← mul_apply_eq_comp, ← hc, mul_apply_eq_comp, hv, map_smul]
  have he : D v = (t : ℂ) • J v - T (J v) := by
    rw [hd, LinearMap.sub_apply, mul_apply_eq_comp, mul_apply_eq_comp, hv, map_smul]
  apply (inner_self_eq_zero (𝕜 := ℂ)).mp
  calc
    _ = ⟪(t : ℂ) • J v - T (J v), D v⟫_ℂ := congrArg (fun x => ⟪x,D v⟫_ℂ) he
    _ = 0 := by
      rw [inner_sub_left, inner_smul_left, hs, ht, inner_smul_right, Complex.conj_ofReal, sub_self]

variable [FiniteDimensional ℂ E]

theorem spectralCancel (hs : T.IsSymmetric) (hd : D = J*T - T*J) (hc : D*T = T*D) :
    D = 0 := by
  apply (hs.eigenvectorBasis rfl).toBasis.ext
  intro i
  rw [OrthonormalBasis.coe_toBasis, LinearMap.zero_apply]
  exact eigenZero hs hd hc (hs.apply_eigenvectorBasis rfl i)

/-- The odd bracket already commutes with T itself. This proves the stronger
vanishing of both terms even when T has a kernel. -/
theorem oddVanish (hs : T.IsSymmetric) (hn : N*T = -(T*N)) (hl : L*T = -(T*L))
    (odd : J*T - T*J = -(N*L - L*N)) : J*T = T*J ∧ N*L = L*N := by
  have hc : (J*T - T*J)*T = T*(J*T - T*J) := by
    rw [odd, neg_mul, mul_neg, antiBracket hn hl]
  have h : J*T - T*J = 0 := spectralCancel hs rfl hc
  refine ⟨sub_eq_zero.mp h, ?_⟩
  rw [odd, neg_eq_zero] at h
  exact sub_eq_zero.mp h

theorem centralSquare (hs : T.IsSymmetric) (hn : N*T = -(T*N)) (hl : L*T = -(T*L))
    (odd : J*T - T*J = -(N*L - L*N)) :
    J*(T*T) = T*T*J ∧ L*(T*T) = T*T*L ∧ N*(T*T) = T*T*N ∧ T*(T*T) = T*T*T := by
  exact ⟨commuteSquare (oddVanish hs hn hl odd).1, antiSquare hl, antiSquare hn,
    (mul_assoc T T T).symm⟩


/-- Centrality under every displayed generator. The odd relation and
the two anticommutations are consequences of the input signs. -/
theorem normalCenter (X Z W L T J N : Module.End ℂ E)
    (hx : X*X = 1) (hz : Z*Z = 1) (hw : W*W = 1) (hxz : X*Z = -(Z*X))
    (hxt : X*T = T*X) (hxn : X*N = N*X) (hzt : Z*T = T*Z) (hzn : Z*N = N*Z)
    (hl : W*L = L*W) (ht : W*T = -(T*W)) (hj : W*J = J*W) (hn : W*N = -(N*W))
    (hs : (L+T)*(L+T) = 1) (h2 : (Z*T+N)*(Z*T+N) = 1)
    (hks : (J+N)*(L+T) = (L+T)*(J+N)) (hself : T.IsSymmetric) :
    J*T = T*J ∧ N*L = L*N ∧ L*L = N*N ∧
    X*(T*T) = T*T*X ∧ Z*(T*T) = T*T*Z ∧ W*(T*T) = T*T*W ∧
    L*(T*T) = T*T*L ∧ T*(T*T) = T*T*T ∧ J*(T*T) = T*T*J ∧ N*(T*T) = T*T*N := by
  obtain ⟨hlt, hll⟩ := separateSquare hw hl ht hs
  obtain ⟨hnt, hnn⟩ := secondSquare hx hz hxz hxt hxn hzt hzn h2
  have odd := oddFromCommutation hw hl ht hj hn hks
  obtain ⟨hjt, hnl⟩ := oddVanish hself hnt hlt odd
  have same : L*L = N*N := add_right_cancel (hll.trans hnn.symm)
  exact ⟨hjt, hnl, same, commuteSquare hxt, commuteSquare hzt, antiSquare ht,
    antiSquare hlt, (mul_assoc T T T).symm, commuteSquare hjt, antiSquare hnt⟩

end Spectral

section Order
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
variable {T L : Module.End ℂ E}

/-- The square parameter has numerical range in the closed unit interval. -/
theorem centralBounds (ht : T.IsSymmetric) (hl : L.IsSymmetric)
    (hs : L*L + T*T = 1) (v : E) :
    0 ≤ RCLike.re ⟪v, (T*T) v⟫_ℂ ∧ RCLike.re ⟪v, (T*T) v⟫_ℂ ≤ ‖v‖ ^ 2 := by
  have hT : RCLike.re ⟪v, (T*T) v⟫_ℂ = ‖T v‖ ^ 2 := by
    rw [mul_apply_eq_comp, ← ht, norm_sq_eq_re_inner (𝕜 := ℂ)]
  have hL : RCLike.re ⟪v, (L*L) v⟫_ℂ = ‖L v‖ ^ 2 := by
    rw [mul_apply_eq_comp, ← hl, norm_sq_eq_re_inner (𝕜 := ℂ)]
  have sum : ‖L v‖ ^ 2 + ‖T v‖ ^ 2 = ‖v‖ ^ 2 := by
    rw [← hT, ← hL, ← map_add, ← inner_add_right, ← LinearMap.add_apply,
      hs, one_apply_eq_self, norm_sq_eq_re_inner (𝕜 := ℂ)]
  rw [hT]
  exact ⟨sq_nonneg _, sum ▸ le_add_of_nonneg_left (sq_nonneg _)⟩
end Order


end Center397
#print axioms Center397.antiProduct
#print axioms Center397.antiBracket
#print axioms Center397.antiSquare
#print axioms Center397.commuteSquare
#print axioms Center397.reflectEven
#print axioms Center397.reflectOdd
#print axioms Center397.reflectSum
#print axioms Center397.reflectProduct
#print axioms Center397.twiceCancel
#print axioms Center397.separateSquare
#print axioms Center397.oddFromCommutation
#print axioms Center397.secondSquare
#print axioms Center397.eigenZero
#print axioms Center397.spectralCancel
#print axioms Center397.oddVanish
#print axioms Center397.centralSquare
#print axioms Center397.normalCenter
#print axioms Center397.centralBounds

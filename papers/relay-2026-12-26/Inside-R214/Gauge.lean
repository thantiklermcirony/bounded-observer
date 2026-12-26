import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Prod
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Convert

namespace Gauge214
noncomputable section

abbrev Point := ℝ × ℝ
abbrev Force := Point → ℝ

def row (a b : ℝ) : Point →L[ℝ] ℝ :=
  a • ContinuousLinearMap.fst ℝ ℝ ℝ + b • ContinuousLinearMap.snd ℝ ℝ ℝ

-- w = p v + q u + r. The first coordinate is observed.
def old (p q r u w : ℝ) : Point := (u, (w - q*u - r)/p)

def observed (F : Force) (p q r u w : ℝ) : ℝ := F (old p q r u w)

def hidden (F G : Force) (p q r u w : ℝ) : ℝ :=
  p * G (old p q r u w) + q * F (old p q r u w)

-- Equality of the mixed derivatives in the transformed coordinates.
def Reciprocal (F G : Force) (p q r u w : ℝ) : Prop :=
  deriv (fun y => observed F p q r u y) w =
  deriv (fun x => hidden F G p q r x w) u

def Constraint (p q H R : ℝ) : Prop :=
  p*q*H + (p^2 - q^2 - 1)*R = 0

variable {p q r u v w a b R : ℝ} {F G : Force}

theorem old_of_new (hp : p ≠ 0) (q r u v : ℝ) :
    old p q r u (p*v + q*u + r) = (u, v) := by
  unfold old
  rw [show p*v + q*u + r - q*u - r = p*v by ring, mul_div_cancel_left₀ _ hp]

theorem observed_partial (hF : HasFDerivAt F (row a R) (old p q r u w)) :
    HasDerivAt (fun y => observed F p q r u y) (R/p) w := by
  have h : HasDerivAt (fun y => old p q r u y) (0, 1/p) w :=
    (hasDerivAt_const w u).prodMk
      ((((hasDerivAt_id' w).sub_const (q*u)).sub_const r).div_const p)
  have hh := hF.comp_hasDerivAt w h
  convert hh using 1
  · rfl
  simp [row]
  ring

theorem hidden_partial (hp : p ≠ 0)
    (hF : HasFDerivAt F (row a R) (old p q r u w))
    (hG : HasFDerivAt G (row R b) (old p q r u w)) :
    HasDerivAt (fun x => hidden F G p q r x w) (p*R + q*(a-b) - q^2*R/p) u := by
  have h : HasDerivAt (fun x => old p q r x w) (1, (0-q*1)/p) u :=
    (hasDerivAt_id' u).prodMk
      ((((hasDerivAt_const u w).sub ((hasDerivAt_id' u).const_mul q)).sub_const r).div_const p)
  have hh := ((hG.comp_hasDerivAt u h).const_mul p).add ((hF.comp_hasDerivAt u h).const_mul q)
  convert hh using 1
  · rfl
  simp [row]
  field_simp
  ring

theorem reciprocal_iff (hp : p ≠ 0)
    (hF : HasFDerivAt F (row a R) (old p q r u w))
    (hG : HasFDerivAt G (row R b) (old p q r u w)) :
    Reciprocal F G p q r u w ↔ Constraint p q (a-b) R := by
  unfold Reciprocal Constraint
  rw [(observed_partial hF).deriv, (hidden_partial hp hF hG).deriv]
  field_simp
  constructor <;> intro h <;> linarith only [h]

-- The left-hand side of this identity is p q times the only
-- independent entry of the commutator of two symmetric Hessians.
theorem determinant_zero {H₁ R₁ H₂ R₂ : ℝ}
    (h1 : Constraint p q H₁ R₁) (h2 : Constraint p q H₂ R₂) :
    p*q*(H₁*R₂ - H₂*R₁) = 0 := by
  unfold Constraint at h1 h2
  calc
    _ = (p*q*H₁ + (p^2 - q^2 - 1)*R₁)*R₂ -
      (p*q*H₂ + (p^2 - q^2 - 1)*R₂)*R₁ := by ring
    _ = 0 := by rw [h1, h2]; ring

theorem shear_commutes (hp : p ≠ 0) (hq : q ≠ 0) {H₁ R₁ H₂ R₂ : ℝ}
    (h1 : Constraint p q H₁ R₁) (h2 : Constraint p q H₂ R₂) :
    H₁*R₂ = H₂*R₁ := by
  exact sub_eq_zero.mp ((mul_eq_zero.mp (determinant_zero h1 h2)).resolve_left
    (mul_ne_zero hp hq))

theorem no_shear_sign {H : ℝ} (hq : q = 0) (hr : R ≠ 0)
    (h : Constraint p q H R) : p = 1 ∨ p = -1 := by
  unfold Constraint at h
  rw [hq, mul_zero, zero_mul, zero_add, zero_pow (by decide : 2 ≠ 0), sub_zero] at h
  have hs := (mul_eq_zero.mp h).resolve_right hr
  have z : (p-1)*(p+1) = 0 := by linarith only [hs]
  exact (mul_eq_zero.mp z).imp sub_eq_zero.mp eq_neg_of_add_eq_zero_left

theorem rigid (hp : p ≠ 0) {H₁ R₁ H₂ R₂ : ℝ}
    (h1 : Constraint p q H₁ R₁) (h2 : Constraint p q H₂ R₂)
    (hn : H₁*R₂ - H₂*R₁ ≠ 0) : q = 0 ∧ (p = 1 ∨ p = -1) := by
  have hq := (mul_eq_zero.mp ((mul_eq_zero.mp (determinant_zero h1 h2)).resolve_right hn)).resolve_left hp
  refine ⟨hq, ?_⟩
  by_cases hr : R₁ = 0
  · exact no_shear_sign hq (fun hz => hn (by rw [hr, hz]; ring)) h2
  · exact no_shear_sign hq hr h1

theorem signs_pass {H R : ℝ} (hq : q = 0) (hs : p = 1 ∨ p = -1) :
    Constraint p q H R := by
  unfold Constraint
  rcases hs with rfl | rfl <;> rw [hq] <;> ring

-- Converse at the level of mixed derivatives. When some R is nonzero
-- and all Hessians commute with that one, a genuine shear passes.
theorem dependent_shear {H₀ R₀ : ℝ} (hr : R₀ ≠ 0) :
    ∃ p q : ℝ, 0 < p ∧ q ≠ 0 ∧
      ∀ H R : ℝ, H*R₀ = H₀*R → Constraint p q H R := by
  let m := H₀/R₀
  obtain ⟨k, hk, hd⟩ : ∃ k : ℝ, k ≠ 0 ∧ 0 < 1-k^2+k*m := by
    rcases le_total 0 m with h | h
    · exact ⟨1/2, by norm_num, by linarith⟩
    · exact ⟨-1/2, by norm_num, by linarith⟩
  let d := 1-k^2+k*m
  let p := Real.sqrt (1/d)
  have hi : 0 < 1/d := div_pos one_pos hd
  have hp : 0 < p := Real.sqrt_pos.2 hi
  have hs : p^2*d = 1 := by
    unfold p
    rw [Real.sq_sqrt hi.le, div_mul_cancel₀ _ hd.ne']
  refine ⟨p, k*p, hp, mul_ne_zero hk hp.ne', ?_⟩
  intro H R he
  have h : H = m*R := by
    unfold m
    rw [div_mul_eq_mul_div]
    exact (eq_div_iff hr).2 he
  unfold Constraint
  rw [h]
  calc
    _ = (p^2*d - 1)*R := by unfold d; ring
    _ = 0 := by rw [hs, sub_self, zero_mul]

-- The quartic example V(u,v) = c u^2 v^2 / 2, including its derivatives.
def potential (c : ℝ) (x : Point) : ℝ := c*x.1^2*x.2^2/2
def first (c : ℝ) (x : Point) : ℝ := c*x.1*x.2^2
def second (c : ℝ) (x : Point) : ℝ := c*x.1^2*x.2

theorem quartic_gradient (c : ℝ) (x : Point) :
    HasFDerivAt (potential c) (row (first c x) (second c x)) x := by
  have dx := hasFDerivAt_fst (𝕜 := ℝ) (p := x)
  have dy := hasFDerivAt_snd (𝕜 := ℝ) (p := x)
  have h := ((dx.mul dx).mul (dy.mul dy)).const_mul (c/2)
  convert h using 1
  · funext y
    simp only [potential, Pi.mul_apply]
    ring
  · apply ContinuousLinearMap.ext
    intro y
    simp [row, first, second]
    ring

theorem quartic_first (c : ℝ) (x : Point) :
    HasFDerivAt (first c) (row (c*x.2^2) (2*c*x.1*x.2)) x := by
  have dx := hasFDerivAt_fst (𝕜 := ℝ) (p := x)
  have dy := hasFDerivAt_snd (𝕜 := ℝ) (p := x)
  have h := (dx.mul (dy.mul dy)).const_mul c
  convert h using 1
  · funext y
    simp only [first, Pi.mul_apply]
    ring
  · apply ContinuousLinearMap.ext
    intro y
    simp [row]
    ring

theorem quartic_second (c : ℝ) (x : Point) :
    HasFDerivAt (second c) (row (2*c*x.1*x.2) (c*x.1^2)) x := by
  have dx := hasFDerivAt_fst (𝕜 := ℝ) (p := x)
  have dy := hasFDerivAt_snd (𝕜 := ℝ) (p := x)
  have h := ((dx.mul dx).mul dy).const_mul c
  convert h using 1
  · funext y
    simp only [second, Pi.mul_apply]
    ring
  · apply ContinuousLinearMap.ext
    intro y
    simp [row]
    ring

theorem quartic_reciprocal (hp : p ≠ 0) (c q r u v : ℝ) :
    Reciprocal (first c) (second c) p q r u (p*v + q*u + r) ↔
      Constraint p q (c*v^2 - c*u^2) (2*c*u*v) := by
  apply reciprocal_iff hp
  · rw [old_of_new hp]
    exact quartic_first c (u,v)
  · rw [old_of_new hp]
    exact quartic_second c (u,v)

theorem quartic_determinant (c : ℝ) :
    (c*1^2 - c*1^2)*(2*c*1*2) - (c*2^2 - c*1^2)*(2*c*1*1) = -6*c^2 := by
  ring

theorem quartic_rigid (hp : p ≠ 0) {c : ℝ} (hc : c ≠ 0) (q r : ℝ) :
    (Reciprocal (first c) (second c) p q r 1 (p*1 + q*1 + r) ∧
     Reciprocal (first c) (second c) p q r 1 (p*2 + q*1 + r)) ↔
      q = 0 ∧ (p = 1 ∨ p = -1) := by
  rw [quartic_reciprocal hp, quartic_reciprocal hp]
  constructor
  · rintro ⟨h1, h2⟩
    apply rigid hp h1 h2
    rw [quartic_determinant]
    exact mul_ne_zero (by norm_num) (pow_ne_zero _ hc)
  · rintro ⟨hq, hs⟩
    exact ⟨signs_pass hq hs, signs_pass hq hs⟩

end
end Gauge214

#print axioms Gauge214.old_of_new
#print axioms Gauge214.observed_partial
#print axioms Gauge214.hidden_partial
#print axioms Gauge214.reciprocal_iff
#print axioms Gauge214.determinant_zero
#print axioms Gauge214.shear_commutes
#print axioms Gauge214.no_shear_sign
#print axioms Gauge214.rigid
#print axioms Gauge214.signs_pass
#print axioms Gauge214.dependent_shear
#print axioms Gauge214.quartic_gradient
#print axioms Gauge214.quartic_first
#print axioms Gauge214.quartic_second
#print axioms Gauge214.quartic_reciprocal
#print axioms Gauge214.quartic_determinant
#print axioms Gauge214.quartic_rigid

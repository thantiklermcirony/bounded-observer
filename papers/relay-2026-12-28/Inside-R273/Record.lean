import Mathlib.Tactic.NoncommRing
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.LinearAlgebra.Matrix.Rank
import Mathlib.Analysis.InnerProductSpace.PiL2
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.FieldSimp
open Matrix
namespace Record273
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000

/-! Selected algebraic implications, independent of any experimental data. -/

section
variable {R : Type*} [Ring R]

def anti (x y : R) := x*y + y*x

theorem anomaly_commutator (x y z : R) :
    anti x y * z - z * anti x y =
    x * anti y z - anti y z * x + (y * anti x z - anti x z * y) := by
  unfold anti
  noncomm_ring

theorem mixed_gives_commutation (x y z : R)
    (h : x * anti y z = anti y z * x) (k : y * anti x z = anti x z * y) :
    anti x y * z = z * anti x y := by
  apply sub_eq_zero.mp
  rw [anomaly_commutator, h, k, sub_self, sub_self, add_zero]

theorem commuting_products (v x y : R) (hx : v*x = x*v) (hy : v*y = y*v) :
    v * anti x y = anti x y * v := by
  unfold anti
  rw [mul_add, add_mul, ← mul_assoc, ← mul_assoc v y, hx, hy,
      mul_assoc x v, mul_assoc y v, hy, hx, mul_assoc x y, mul_assoc y x]

theorem exchange_sign (x y : R) : x*y - anti y x = -(y*x) := by
  unfold anti
  noncomm_ring

theorem vanish_mask (x terms diag : R) (h : x = 0) (y : R) :
    x*y - terms - diag = -terms - diag := by rw [h, zero_mul, zero_sub]

end

section
variable {E : Type*} [AddCommGroup E] [Module ℂ E]

theorem isolate_lag (A B D : E) (c k r w : ℂ)
    (h : -(c • A) - B - k • D = w • D)
    (hb : B = r • D) (hc : c ≠ 0) :
    A = (c⁻¹ * (-w - r - k)) • D := by
  have h' : c • A = (-w - r - k) • D := by
    rw [hb] at h
    rw [sub_smul, sub_smul, neg_smul]
    rw [sub_eq_iff_eq_add, sub_eq_iff_eq_add] at h
    rw [← neg_neg (c • A), h]
    abel
  rw [mul_smul, ← h', inv_smul_smul₀ hc]

theorem scalar_lag_recurrence (v D : E) (a z : ℂ) (ha : a ≠ 0)
    (h : a • v + z • D = 0) : v = (a⁻¹ * -z) • D := by
  rw [mul_smul, neg_smul, ← eq_neg_of_add_eq_zero_left h, inv_smul_smul₀ ha]

end

section
variable {R : Type*} [Monoid R] {V : Type*} [AddMonoid V] [DistribMulAction R V]

theorem guard_ideal (S : Set R) (closed : ∀ x ∈ S, ∀ y ∈ S, x*y ∈ S)
    (l : V → Prop) (r : V) (x u v : R)
    (hu : u ∈ S) (hv : v ∈ S)
    (hx : ∀ a ∈ S, ∀ b ∈ S, l ((a*x*b) • r)) :
    ∀ a ∈ S, ∀ b ∈ S, l ((a*(u*x*v)*b) • r) := by
  intro a ha b hb
  simpa only [mul_assoc] using hx (a*u) (closed a ha u hu) (v*b) (closed v hv b hb)

end

section
open scoped ComplexOrder
variable {ι : Type*} [DecidableEq ι] [Fintype ι]

theorem normal_square_zero (A : Matrix ι ι ℂ) (hn : Commute Aᴴ A)
    (hz : A*A=0) : A=0 := by
  apply conjTranspose_mul_self_eq_zero.mp
  apply conjTranspose_mul_self_eq_zero.mp
  rw [conjTranspose_mul, conjTranspose_conjTranspose, mul_assoc, ← mul_assoc A,
    ← hn.eq, mul_assoc Aᴴ A, hz, mul_zero, mul_zero]

theorem normal_nilpotent (A : Matrix ι ι ℂ) (hn : Commute Aᴴ A)
    (t : ℕ) (hz : A^(t+1) = 0) : A = 0 := by
  induction t with
  | zero => simpa using hz
  | succ t ih =>
    apply ih
    apply normal_square_zero
    · rw [conjTranspose_pow]
      exact (hn.pow_right _).pow_left _
    · rw [← pow_add, show t+1+(t+1)=t+1+1+t by omega, pow_add _ (t+1+1), hz, zero_mul]

theorem anomalies_zero (x y : Matrix ι ι ℂ)
    (hc : ∀ z ∈ ({xᴴ,yᴴ} : Set (Matrix ι ι ℂ)),
      x * anti y z = anti y z * x ∧ y * anti x z = anti x z * y)
    (t : ℕ) (h : (anti x y)^(t+1) = 0) : anti x y = 0 := by
  have c1 := hc xᴴ (by simp)
  have c2 := hc yᴴ (by simp)
  have hn := commuting_products (anti x y) yᴴ xᴴ
    (mixed_gives_commutation _ _ _ c2.1 c2.2)
    (mixed_gives_commutation _ _ _ c1.1 c1.2)
  have eq : (anti x y)ᴴ = anti yᴴ xᴴ := by
    simp only [anti, conjTranspose_add, conjTranspose_mul]
  rw [← eq] at hn
  exact normal_nilpotent _ hn.symm t h
end

section
variable {E : Type*} [Ring E] [Algebra ℂ E]
open Finset

theorem masked_sum {ι : Type*} (s : Finset ι) (x p loss : ι → E)
    (b : ι → ℂ) (y : E)
    (h : ∑ i ∈ s, b i • x i = 0)
    (hp : ∀ i ∈ s, p i = x i * y - loss i) :
    ∑ i ∈ s, b i • p i = -(∑ i ∈ s, b i • loss i) := by
  calc
    _ = ∑ i ∈ s, (b i • x i * y - b i • loss i) := by
      apply sum_congr rfl
      intro i hi
      rw [hp i hi, smul_sub, smul_mul_assoc]
    _ = _ := by rw [sum_sub_distrib, ← sum_mul, h, zero_mul, zero_sub]
end

theorem self_calibration (w b a : ℂ) (hb : b ≠ 0) (h : w = -(b*a)/2) :
    -2*w/b = a := by rw [h]; field_simp

theorem raw_dark (w p x y : ℝ) (hw : w ≠ 0) :
    (p-w*((x/w)^2+(y/w)^2)) = w*(p/w-((x/w)^2+(y/w)^2)) := by
  field_simp

theorem guard_plateau {E : Type*} [AddCommGroup E] [Module ℂ E]
    (L : E ≃ₗ[ℂ] E) (K : Submodule ℂ E) [FiniteDimensional ℂ K]
    (h : K.map L.toLinearMap ≤ K) : K.map L.toLinearMap = K := by
  exact Submodule.eq_of_le_of_finrank_eq h (LinearEquiv.finrank_map_eq L K)

theorem plateau_by_bound (f : ℕ → ℕ) (B : ℕ) (h0 : 1 ≤ f 0)
    (hB : ∀ i, f i ≤ B) (mono : Monotone f) :
    ∃ i < B, f i = f (i+1) := by
  by_contra! hn
  have h : ∀ i ≤ B, i + 1 ≤ f i := by
    intro i
    induction i with
    | zero => intro; exact h0
    | succ i ih =>
      intro hi
      have hi' := ih (by omega)
      have le := mono (show i ≤ i+1 by omega)
      have ne := hn i hi
      omega
  have := h B le_rfl
  have := hB B
  omega

theorem gain_from_tap (c : ℝ) (h : -1 < c) :
    (2-2*(1-c)/(1+c))/(2+2*(1-c)/(1+c))=c := by
  have : 1+c ≠ 0 := by linarith
  have : 2+2*(1-c)/(1+c) ≠ 0 := by
    intro he
    field_simp at he
    linarith
  field_simp
  ring

theorem guard_zero {ι : Type*} [Fintype ι] (p : ι → ℝ)
    (hp : ∀ i, 0 ≤ p i) (h : ∑ i, p i = 0) (i : ι) : p i = 0 := by
  exact (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => hp j)).mp h i (Finset.mem_univ i)

theorem mixed_swap (a : ℝ) (h : a ≠ 0) :
    a^6 * (2*(1-a)/a)^2 / 2 = 2*a^4*(1-a)^2 := by field_simp

theorem vacuum_swap (a c : ℝ) (h : c = 2*a-1) :
    (1-c^2) * (2*(1-a)*a^2)^2 = 16*a^5*(1-a)^3 := by rw [h]; ring

theorem chain_unique (p s x y : ℝ) (hs : s ≠ 0)
    (h : p + s*x = p+s*y) : x=y :=
  mul_left_cancel₀ hs (add_left_cancel h)

/- A lower bound built from simultaneous intervals cannot reject the free
   inequality on the coverage event. The intervals are assumptions here. -/
theorem count_certificate (p q s v e pl ql su vu eu : ℝ)
    (hp : 0 < pl) (hp' : pl ≤ p) (hq : ql ≤ q) (hs : 0 ≤ s) (hs' : s ≤ su)
    (hv : 0 ≤ v) (hv' : v ≤ vu) (he : 0 ≤ e) (he' : e ≤ eu)
    (free : q - s / p ≤ e * v) : ql - su / pl - eu * vu ≤ 0 := by
  have t : s / p ≤ su / pl := by
    exact div_le_div₀ (le_trans hs hs') hs' hp hp'
  have u := mul_le_mul he' hv' hv (he.trans he')
  linarith

theorem scalar_fit (q x y p r t : ℝ) (hp : 0 < p) :
    q - (x^2+y^2)/p ≤ q - 2*r*x - 2*t*y + p*(r^2+t^2) := by
  field_simp
  nlinarith [sq_nonneg (x-p*r),sq_nonneg (y-p*t)]

theorem transfer_bound (α η R d : ℝ) (h : 0 ≤ α) (hR : R ≤ η^2*d) :
    α * R ≤ η * (α * η * d) := by
  calc
    _ ≤ α * (η^2*d) := mul_le_mul_of_nonneg_left hR h
    _ = _ := by ring

end

#print axioms anomaly_commutator
#print axioms mixed_gives_commutation
#print axioms commuting_products
#print axioms exchange_sign
#print axioms vanish_mask
#print axioms isolate_lag
#print axioms scalar_lag_recurrence
#print axioms guard_ideal
#print axioms normal_square_zero
#print axioms normal_nilpotent
#print axioms anomalies_zero
#print axioms masked_sum
#print axioms self_calibration
#print axioms raw_dark
#print axioms guard_plateau
#print axioms plateau_by_bound
#print axioms gain_from_tap
#print axioms guard_zero
#print axioms mixed_swap
#print axioms vacuum_swap
#print axioms chain_unique
#print axioms count_certificate
#print axioms scalar_fit
#print axioms transfer_bound
end Record273

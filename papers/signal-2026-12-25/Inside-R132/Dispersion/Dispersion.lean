import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

namespace Dispersion
noncomputable section

-- Counts normalized by the number of channels. Shift errors from the two
-- ends are taken in opposite directions. Only one floor unit is lost.
theorem band_count (m n x y l u : ℝ)
    (hl : x-l-1 ≤ m) (hu : m ≤ x+u)
    (kl : y-l-1 ≤ n) (ku : n ≤ y+u) :
    (y-x)-(l+u+1) ≤ n-m ∧ n-m ≤ (y-x)+(l+u+1) := by
  constructor <;> linarith

-- A = D times the band integral, v = D times (s-1)^(-r).
theorem relative_budget (A v : ℝ) (hg : 4095*v ≤ 2*A)
    (ha : 32768 ≤ A) : 6*v+1 ≤ A/320 := by
  linarith

-- A unit eigenstate has squared high-mode tail t. The squared residual
-- at the spectral gap is at most 16, from the norm of G.
theorem leakage (t : ℝ) (hr : (12287 : ℝ)^2 * t ≤ 16) :
    t ≤ 1/1000000 := by
  linarith

def a : ℝ := (1-1/320)*(1-1/1000000)
def b : ℝ := 1+1/320

theorem weighted (N Y A v : ℝ)
    (hg : 4095*v ≤ 2*A) (ha : 32768 ≤ A)
    (hl : A-(6*v+1) ≤ N) (hu : N ≤ A+(6*v+1))
    (hL : (1-1/1000000)*N ≤ Y) (hU : Y ≤ N) :
    a*A ≤ Y ∧ Y ≤ b*A := by
  have he := relative_budget A v hg ha
  unfold a b
  constructor <;> linarith

-- t is the model ratio, A the common amplitude.
theorem odds (L H A t : ℝ) (ht : 0 ≤ t) (hp : 0 < L)
    (lo : a*A ≤ L ∧ L ≤ b*A) (hi : a*(t*A) ≤ H ∧ H ≤ b*(t*A)) :
    a*t/b ≤ H/L ∧ H/L ≤ b*t/a := by
  have hb : 0 < b := by unfold b; norm_num
  have ha : 0 < a := by unfold a; norm_num
  constructor
  · apply (div_le_div_iff₀ hb hp).mpr
    calc
      a*t*L ≤ a*t*(b*A) := mul_le_mul_of_nonneg_left lo.2 (mul_nonneg ha.le ht)
      _ = a*(t*A)*b := by ring
      _ ≤ H*b := mul_le_mul_of_nonneg_right hi.1 hb.le
  · apply (div_le_div_iff₀ hp ha).mpr
    calc
      H*a ≤ b*(t*A)*a := mul_le_mul_of_nonneg_right hi.2 ha.le
      _ = b*t*(a*A) := by ring
      _ ≤ b*t*L := mul_le_mul_of_nonneg_left lo.1 (mul_nonneg hb.le ht)

theorem square_root_case (L H t : ℝ) (ht : 0 ≤ t) (hs : t^2 = 2)
    (hp : 0 < L) (hc : 0 < H+L) (ho : a*t/b ≤ H/L) :
    58/100 < H/(H+L) := by
  have hr : 1414/1000 ≤ t := by nlinarith
  have h : (7:ℝ)/5 ≤ a*t/b := by
    unfold a b
    apply (le_div_iff₀ (by norm_num : (0:ℝ) < 1+1/320)).mpr
    linarith
  have hu := (le_div_iff₀ hp).mp (h.trans ho)
  apply (lt_div_iff₀ hc).mpr
  linarith

theorem logarithmic_case (L H : ℝ)
    (hp : 0 < L) (hc : 0 < H+L) (ho : H/L ≤ b*1/a) :
    H/(H+L) < 51/100 := by
  have h : b*1/a ≤ (101:ℝ)/100 := by unfold a b; norm_num
  have hu := (div_le_iff₀ hp).mp (ho.trans h)
  apply (div_lt_iff₀ hc).mpr
  linarith

-- A grid with two neighboring amplitude weights of the indicated
-- squares preserves unit mass. This is an approximate constraint.
theorem adjacent_grid (t h : ℝ) :
    (1-t)+t = 1 ∧ (1-t)*(t*h)^2+t*((1-t)*h)^2 ≤ h^2/4 := by
  constructor
  · ring
  · nlinarith [sq_nonneg ((t-1/2)*h)]

-- Unknown relative selection of the two bands defeats any such flag.
theorem efficiency (L H p : ℝ) (hl : 0 < L) (hh : 0 < H)
    (hp : 0 < p) (hq : p < 1) :
    ∃ u v : ℝ, 0 < u ∧ u ≤ 1 ∧ 0 < v ∧ v ≤ 1 ∧
      v*H/(u*L+v*H)=p := by
  have h : 0 < L+H := by linarith
  refine ⟨(1-p)*H/(L+H), p*L/(L+H), ?_, ?_, ?_, ?_, ?_⟩
  · exact div_pos (mul_pos (by linarith) hh) h
  · apply (div_le_iff₀ h).mpr
    nlinarith
  · exact div_pos (mul_pos hp hl) h
  · apply (div_le_iff₀ h).mpr
    nlinarith
  · have he : (1-p)*H/(L+H)*L + p*L/(L+H)*H = L*H/(L+H) := by ring
    rw [he]
    apply (div_eq_iff (div_pos (mul_pos hl hh) h).ne').mpr
    ring

-- One launch with random signs. Orthogonal compression of a projection
-- has squared Frobenius norm at most its trace T. This is the scalar
-- variance and second moment bookkeeping after that estimate.
theorem signs_budget (T V p : ℝ) (ht : 0 < T) (hv : V ≤ 2*T)
    (hp : p*(T/10000)^2 ≤ V) : p*T ≤ 200000000 := by
  apply le_of_mul_le_mul_right _ ht
  linarith

-- Relative changes of at most one in ten thousand in both masses.
theorem bit_stability (H L h l : ℝ) (hh : 0 < H) (hl : 0 < L)
    (hh₀ : 9999*H ≤ 10000*h) (hh₁ : 10000*h ≤ 10001*H)
    (hl₀ : 9999*L ≤ 10000*l) (hl₁ : 10000*l ≤ 10001*L) :
    h/(h+l) ≤ H/(H+L)+1/9000 ∧ H/(H+L) ≤ h/(h+l)+1/9000 := by
  have hc : 0 < h+l := by linarith
  have hd : 0 < H+L := by linarith
  have ha := mul_le_mul_of_nonneg_right hh₀ hl.le
  have hb := mul_le_mul_of_nonneg_right hh₁ hl.le
  have he := mul_le_mul_of_nonneg_right hl₀ hh.le
  have hf := mul_le_mul_of_nonneg_right hl₁ hh.le
  have hg := mul_le_mul_of_nonneg_right
    (show 9999*(H+L) ≤ 10000*(h+l) by linarith) hd.le
  constructor <;> field_simp <;> nlinarith [sq_nonneg (H-L)]

-- Probability of at least one all-wrong triple in five independent
-- conditional estimates. The union bound contributes ten triples.
theorem majority (p : ℝ) (hp : 0 ≤ p) (hu : p ≤ 1/30) :
    10*p^3 ≤ 1/2700 := by
  have h := pow_le_pow_left₀ hp hu 3
  linarith

theorem final_budget : (1 : ℝ)/2700+1/9000 < 1/2000 := by
  norm_num

-- Reparametrizing a continuous mode number by a strictly increasing
-- map fixing all integers gives exactly the same finite-box operator.
theorem index_alias (F u : ℝ → ℝ) (hu : StrictMono u)
    (hf : ∀ n : ℕ, u n = n) (x : ℝ) (n : ℕ) :
    u (F x) = (n : ℝ) ↔ F x = (n : ℝ) := by
  constructor
  · intro h
    exact hu.injective (h.trans (hf n).symm)
  · intro h
    rw [h, hf n]

-- This is the coordinatewise order comparison after min-max.
theorem cut_sandwich (k z t : ℝ) (h₀ : k-4 ≤ z) (h₁ : z ≤ k) :
    (k ≤ t-1 → z ≤ t-1) ∧ (z ≤ t+1 → k ≤ t+5) := by
  constructor <;> intro h <;> linarith

-- Replacing q by a bounded positive pencil. U and V bound the true
-- multiplicities, and the reader sees between 3/64 and one per root.
theorem pencil (L H U V : ℝ) (hp : 0 < L) (hc : 0 < H+L)
    (hl : 3/64*U ≤ L ∧ L ≤ U) (hh : 3/64*V ≤ H ∧ H ≤ V) :
    (32768*U ≤ 5*V → 996/1000 < H/(H+L)) ∧
    (12*V ≤ 33*U → H/(H+L) < 984/1000) := by
  constructor
  · intro h
    apply (lt_div_iff₀ hc).mpr
    linarith
  · intro h
    apply (div_lt_iff₀ hc).mpr
    linarith

theorem pencil_tail (c t : ℝ) (hc : 1/4 ≤ c) (ht : t ≤ c/4) :
    3/64 ≤ (c-t)/4 := by
  linarith

end
end Dispersion

#print axioms Dispersion.band_count
#print axioms Dispersion.relative_budget
#print axioms Dispersion.leakage
#print axioms Dispersion.weighted
#print axioms Dispersion.odds
#print axioms Dispersion.square_root_case
#print axioms Dispersion.logarithmic_case
#print axioms Dispersion.adjacent_grid
#print axioms Dispersion.efficiency
#print axioms Dispersion.signs_budget
#print axioms Dispersion.bit_stability
#print axioms Dispersion.majority
#print axioms Dispersion.final_budget
#print axioms Dispersion.index_alias
#print axioms Dispersion.cut_sandwich
#print axioms Dispersion.pencil
#print axioms Dispersion.pencil_tail

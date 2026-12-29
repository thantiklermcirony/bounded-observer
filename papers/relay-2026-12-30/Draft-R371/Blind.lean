import Mathlib

/-!
R371. A stable path with a blind quarter. Indices 0 through n-1 denote
clock drops. The path energy links consecutive indices exactly once.
The response equations are scaled by b and b² to avoid denominators.
-/

namespace Blind371
open Finset

noncomputable section

def sizeSq (n : ℕ) (h : ℕ → ℝ) := ∑ i ∈ range n, h i ^ 2

def pathEnergy (n : ℕ) (h : ℕ → ℝ) :=
  ∑ i ∈ range (n-1), (h (i+1)-h i)^2

def mean (n : ℕ) (h : ℕ → ℝ) := (∑ i ∈ range n, h i) / n

theorem mean_zero {n : ℕ} (hn : 0 < n) (h : ℕ → ℝ) :
    ∑ i ∈ range n, (h i - mean n h) = 0 := by
  have hn' : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  rw [sum_sub_distrib,sum_const,card_range,nsmul_eq_mul,mean,mul_div_cancel₀ _ hn',sub_self]

theorem center_identity {n : ℕ} (hn : 0 < n) (h : ℕ → ℝ) (t : ℝ) :
    sizeSq n (fun i => h i-t) =
      sizeSq n (fun i => h i-mean n h) + n*(mean n h-t)^2 := by
  have he (i : ℕ) : (h i-t)^2 = (h i-mean n h)^2 +
      (2*(mean n h-t))*(h i-mean n h) + (mean n h-t)^2 := by ring
  unfold sizeSq
  simp only [he,sum_add_distrib,← mul_sum,mean_zero hn,mul_zero,add_zero,
    sum_const,card_range,nsmul_eq_mul]

theorem path_difference {n i : ℕ} (hi : i < n) (h : ℕ → ℝ) :
    (h i-h 0)^2 ≤ n * pathEnergy n h := by
  have hc := sum_mul_sq_le_sq_mul_sq (range i) (fun _ => (1:ℝ))
    (fun j => h (j+1) - h j)
  simp only [one_mul,one_pow,sum_const,card_range,nsmul_eq_mul,mul_one,
    sum_range_sub] at hc
  apply hc.trans
  apply mul_le_mul
  · exact_mod_cast hi.le
  · apply sum_le_sum_of_subset_of_nonneg (range_mono (show i ≤ n-1 by omega))
    exact fun _ _ _ => sq_nonneg _
  · exact sum_nonneg (fun _ _ => sq_nonneg _)
  · positivity

/-- A direct finite Poincare bound via telescoping from the first index. -/
theorem poincare {n : ℕ} (hn : 0 < n) (h : ℕ → ℝ) :
    sizeSq n (fun i => h i-mean n h) ≤ (n:ℝ)^2 * pathEnergy n h := by
  have hs : sizeSq n (fun i => h i-h 0) ≤ ∑ _i ∈ range n, (n:ℝ)*pathEnergy n h :=
    sum_le_sum (fun i hi => path_difference (mem_range.mp hi) h)
  rw [center_identity hn,sum_const,card_range,nsmul_eq_mul,← mul_assoc,← pow_two] at hs
  exact (le_add_of_nonneg_right (show 0 ≤ (n:ℝ)*(mean n h-h 0)^2 by positivity)).trans hs

/-- The bilinear form of b²G. S is the blind subset. -/
def scaled (n : ℕ) (S : Finset ℕ) (b : ℝ) (z h : ℕ → ℝ) :=
  b^2 * (∑ i ∈ range (n-1), (z (i+1)-z i)*(h (i+1)-h i)) +
    ∑ i ∈ range n \ S, 2 * (z i*h i)

def signAt (S : Finset ℕ) (i : ℕ) : ℝ := if i ∈ S then -1 else 1

def drops (S : Finset ℕ) (i : ℕ) : ℝ := if i ∈ S then 0 else 2

/-- First equation times b. The second is tested against every h
and multiplied by b². These scalings preserve solutions for b ≠ 0. -/
def Solves (n : ℕ) (S : Finset ℕ) (b : ℝ) (y z : ℕ → ℝ) : Prop :=
  (∀ i < n, b*(y i - 1) = signAt S i * z i) ∧
    ∀ h, scaled n S b z h = ∑ i ∈ range n, b * signAt S i * y i * h i

theorem blind_solution (n : ℕ) (S : Finset ℕ) (b : ℝ) :
    Solves n S b (drops S) (fun _ => b) := by
  constructor
  · intro i _
    by_cases hi : i ∈ S <;> simp [drops,signAt,hi]
    ring
  · intro h
    simp only [scaled,sub_self,zero_mul,sum_const_zero,mul_zero,zero_add]
    calc
      _ = ∑ i ∈ range n \ S, b * signAt S i * drops S i * h i := by
        apply sum_congr rfl
        intro i hi
        simp only [drops,signAt,ite_eq_right (mem_sdiff.mp hi).2]
        ring
      _ = _ := by
        apply sum_subset sdiff_subset
        intro i hi hn
        have hs : i ∈ S := by
          by_contra h'
          exact hn (mem_sdiff.mpr ⟨hi,h'⟩)
        simp [drops,hs]

variable {n : ℕ} {S : Finset ℕ} {b : ℝ}

theorem charge_lower (sub : S ⊆ range n) (quarter : 4*S.card = n) (h : ℕ → ℝ) :
    (9/8:ℝ)*n*(mean n h)^2 - 6 * sizeSq n (fun i => h i-mean n h) ≤
      ∑ i ∈ range n \ S, 2 * (h i*h i) := by
  have he : ∑ i ∈ range n \ S, ((3/2:ℝ)*(mean n h)^2 - 6*(h i-mean n h)^2) ≤
      ∑ i ∈ range n \ S, 2 * (h i*h i) := by
    apply sum_le_sum
    intro i _
    nlinarith only [sq_nonneg (4*h i-3*mean n h)]
  rw [sum_sub_distrib,sum_const,nsmul_eq_mul,← mul_sum] at he
  have hsum : ∑ i ∈ range n \ S, (h i-mean n h)^2 ≤
      sizeSq n (fun i => h i-mean n h) :=
    sum_le_sum_of_subset_of_nonneg sdiff_subset (fun _ _ _ => sq_nonneg _)
  have hc : (4:ℝ)*(range n \ S).card = 3*(n:ℝ) := by
    exact_mod_cast (show 4*(range n \ S).card = 3*n by
      rw [card_sdiff_of_subset sub,card_range]; omega)
  linarith only [he,hsum,congrArg (fun a => a*(mean n h)^2) hc]

/-- Uniform coercivity. The proof yields 9/8, a little above 10/9. -/
theorem stability (hn : 0 < n) (sub : S ⊆ range n) (quarter : 4*S.card = n)
    (hb : b = 8*(n:ℝ)) (h : ℕ → ℝ) :
    (9/8:ℝ)*sizeSq n h ≤ scaled n S b h h := by
  have he : scaled n S b h h = 64*((n:ℝ)^2 * pathEnergy n h) +
      ∑ i ∈ range n \ S, 2*(h i*h i) := by
    unfold scaled pathEnergy
    simp only [hb,pow_two]
    ring
  have hz := center_identity hn h 0
  simp only [sub_zero] at hz
  have hp := poincare hn h
  have ht := charge_lower sub quarter h
  have hv : 0 ≤ sizeSq n (fun i => h i-mean n h) := sum_nonneg (fun _ _ => sq_nonneg _)
  linarith only [he,hz,hp,ht,hv]

theorem requested_margin (hn : 0 < n) (sub : S ⊆ range n) (quarter : 4*S.card = n)
    (hb : b = 8*(n:ℝ)) (h : ℕ → ℝ) :
    (10/9:ℝ)*sizeSq n h ≤ scaled n S b h h := by
  have hv : 0 ≤ sizeSq n h := sum_nonneg (fun _ _ => sq_nonneg _)
  linarith only [stability hn sub quarter hb h,hv]

theorem signs (S : Finset ℕ) (i : ℕ) : signAt S i * signAt S i = 1 := by
  by_cases hi : i ∈ S <;> simp [signAt,hi]

theorem scaled_sub (n : ℕ) (S : Finset ℕ) (b : ℝ) (z Z h : ℕ → ℝ) :
    scaled n S b (fun i => z i-Z i) h = scaled n S b z h - scaled n S b Z h := by
  have he (i : ℕ) : z (i+1)-Z (i+1)-(z i-Z i) =
      (z (i+1)-z i)-(Z (i+1)-Z i) := by ring
  simp only [scaled,he,sub_mul,mul_sub,sum_sub_distrib]
  ring

theorem difference_equation {y z Y Z : ℕ → ℝ}
    (h : Solves n S b y z) (H : Solves n S b Y Z) :
    let w := fun i => z i-Z i
    scaled n S b w w = sizeSq n w := by
  dsimp only
  rw [scaled_sub,h.2,H.2,← sum_sub_distrib]
  apply sum_congr rfl
  intro i hi
  have h₀ := h.1 i (mem_range.mp hi)
  have h₁ := H.1 i (mem_range.mp hi)
  have hb : b*(y i - Y i) = signAt S i * (z i-Z i) := by linarith only [h₀,h₁]
  calc
    _ = signAt S i * (b*(y i - Y i)) * (z i-Z i) := by ring
    _ = _ := by rw [hb,← mul_assoc,signs,one_mul,pow_two]

/-- Any two solutions agree at every index on the path. -/
theorem unique_solution (hn : 0 < n) (sub : S ⊆ range n) (quarter : 4*S.card = n)
    (hb : b = 8*(n:ℝ)) {y z Y Z : ℕ → ℝ}
    (h : Solves n S b y z) (H : Solves n S b Y Z) :
    ∀ i < n, y i = Y i ∧ z i = Z i := by
  let w := fun i => z i-Z i
  have he : scaled n S b w w = sizeSq n w := difference_equation h H
  have hnz : 0 ≤ sizeSq n w := sum_nonneg (fun _ _ => sq_nonneg _)
  have hw : sizeSq n w = 0 := by linarith only [hnz,he,stability hn sub quarter hb w]
  intro i hi
  have hw' : w i ^ 2 = 0 :=
    (sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg (w j))).mp hw i (mem_range.mpr hi)
  have hz : z i = Z i := sub_eq_zero.mp (sq_eq_zero_iff.mp hw')
  refine ⟨?_,hz⟩
  have h₀ := h.1 i hi
  rw [hz,← H.1 i hi] at h₀
  have hp : 0 < b := by rw [hb]; positivity
  linarith only [mul_left_cancel₀ hp.ne' h₀]

theorem response (hn : 0 < n) (sub : S ⊆ range n) (quarter : 4*S.card = n)
    (hb : b = 8*(n:ℝ)) {y z : ℕ → ℝ} (h : Solves n S b y z) :
    ∀ i < n, y i = (if i ∈ S then 0 else 2) ∧ z i = b :=
  unique_solution hn sub quarter hb h (blind_solution n S b)

def lap (n : ℕ) (z : ℕ → ℝ) (i : ℕ) :=
  (if i+1 < n then z i-z (i+1) else 0) + (if 0 < i then z i-z (i-1) else 0)

/-- Direct check of the original unscaled pointwise equations for the
constant material response. The Laplacian omits missing end neighbors. -/
theorem pointwise (n : ℕ) (S : Finset ℕ) {b : ℝ} (hb : b ≠ 0) (i : ℕ) :
    drops S i - (signAt S i / b) * b = 1 ∧
    lap n (fun _ => b) i + (if i ∈ S then 0 else 2/b^2)*b =
      (signAt S i / b) * drops S i := by
  by_cases hi : i ∈ S
  · simp [lap,signAt,drops,hi,hb]
  · simp [lap,signAt,drops,hi,hb]
    field_simp
    norm_num

/-- The unscaled reduced form G-U² is strictly positive on nonzero
path vectors, with U given by the diagonal signs divided by b. -/
theorem reduced_positive (hn : 0 < n) (sub : S ⊆ range n) (quarter : 4*S.card = n)
    (hb : b = 8*(n:ℝ)) (h : ℕ → ℝ) (nonzero : ∃ i < n, h i ≠ 0) :
    0 < scaled n S b h h / b^2 - sizeSq n (fun i => (signAt S i / b) * h i) := by
  have hs : sizeSq n (fun i => (signAt S i / b) * h i) = sizeSq n h / b^2 := by
    unfold sizeSq
    rw [sum_div]
    apply sum_congr rfl
    intro i _
    rw [mul_pow,div_pow,show signAt S i ^ 2 = 1 by rw [pow_two,signs]]
    ring
  obtain ⟨i,hi,hne⟩ := nonzero
  have hp : 0 < sizeSq n h := sum_pos' (fun _ _ => sq_nonneg _)
    ⟨i,mem_range.mpr hi,sq_pos_of_ne_zero hne⟩
  rw [hs,← sub_div]
  exact div_pos (by linarith only [hp,stability hn sub quarter hb h]) (by rw [hb]; positivity)

#print axioms reduced_positive
#print axioms signs
#print axioms scaled_sub
#print axioms difference_equation
#print axioms unique_solution
#print axioms response
#print axioms pointwise
#print axioms mean_zero
#print axioms center_identity
#print axioms path_difference
#print axioms poincare
#print axioms blind_solution
#print axioms charge_lower
#print axioms stability
#print axioms requested_margin

end
end Blind371

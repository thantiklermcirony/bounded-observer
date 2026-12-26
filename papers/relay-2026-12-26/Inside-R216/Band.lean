import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Band216
noncomputable section

theorem completion (a s w z p u : ℝ) (h : 0 < a) :
    p^2 + 2*w*p*z + (a+w^2)*z^2 + u^2 - 2*s*u*p =
    (p + w*z - s*u)^2 + a*(z + s*w*u/a)^2 + (1 - s^2*(1+w^2/a))*u^2 := by
  field_simp
  ring

def below (m A B : ℝ) : Prop :=
  ∃ p : ℝ, 0 < p ∧ p < 1 ∧
    max A B * (1 - (1-m)*p*(1-p)) < (1-p)*A + p*B

theorem exchange (m A B : ℝ) (h : below m A B) : below m B A := by
  obtain ⟨p,hp,ht,h⟩ := h
  refine ⟨1-p, by linarith, by linarith, ?_⟩
  rw [max_comm]
  linarith only [h]

theorem ordered_test {m A B : ℝ} (ha : 0 < A) (hm : m < 1)
    (ord : B ≤ A) : below m A B ↔ m*A < B := by
  unfold below
  rw [max_eq_left ord]
  have hpos := mul_pos ha (sub_pos.mpr hm)
  constructor
  · rintro ⟨p,hp,_,h⟩
    by_contra! hbad
    linarith only [h,mul_nonneg hp.le (sub_nonneg.mpr hbad),mul_nonneg hpos.le (sq_nonneg p)]
  · intro h
    let p := (B-m*A)/(2*(A*(1-m)))
    have hd : 0 < 2*(A*(1-m)) := by linarith
    have hp : 0 < p := div_pos (sub_pos.mpr h) hd
    have he : p*(2*(A*(1-m))) = B-m*A := div_mul_cancel₀ _ hd.ne'
    refine ⟨p,hp,(div_lt_iff₀ hd).mpr (by linarith),?_⟩
    have he' := congrArg (fun x : ℝ => p*x) he
    linarith only [mul_pos hp (sub_pos.mpr h),he']

theorem band {m A B : ℝ} (ha : 0 < A) (hb : 0 < B) (hm : m < 1) :
    below m A B ↔ m*A < B ∧ m*B < A := by
  rcases le_total B A with ord|ord
  · have h := (mul_lt_mul_of_pos_right hm hb).trans_le (by simpa using ord : 1*B ≤ A)
    rw [ordered_test ha hm ord, and_iff_left h]
  · have h := (mul_lt_mul_of_pos_right hm ha).trans_le (by simpa using ord : 1*A ≤ B)
    have eq : below m A B ↔ below m B A := ⟨exchange _ _ _,exchange _ _ _⟩
    rw [eq,ordered_test hb hm ord,and_iff_right h]

theorem necessary {m A B t : ℝ} (hm : 0 < m) (ht : 0 < t)
    (al : m < t*A) (au : t*A ≤ 1) (bl : m < t*B) (bu : t*B ≤ 1) :
    m*A < B ∧ m*B < A := by
  constructor
  · apply lt_of_mul_lt_mul_left _ ht.le
    linarith only [bl,mul_le_mul_of_nonneg_left au hm.le]
  · apply lt_of_mul_lt_mul_left _ ht.le
    linarith only [al,mul_le_mul_of_nonneg_left bu hm.le]

theorem exact_band {m A B : ℝ} (ha : 0 < A) (hb : 0 < B) (hm : 0 < m) (hl : m < 1)
    (carrier : Prop)
    (analytic : carrier → ∃ t : ℝ, 0 < t ∧ m < t*A ∧ t*A ≤ 1 ∧ m < t*B ∧ t*B ≤ 1)
    (compactness : below m A B → carrier) :
    carrier ↔ m*A < B ∧ m*B < A := by
  constructor
  · intro h
    obtain ⟨t,h1,h2,h3,h4,h5⟩ := analytic h
    exact necessary hm h1 h2 h3 h4 h5
  · exact fun h => compactness ((band ha hb hl).mpr h)

theorem signal_ratio {m U V r : ℝ} (hu : 0 < U) (hv : 0 < V) (hm : 0 < m) :
    m*(1/U) < r/V ∧ m*(r/V) < 1/U ↔ m*(V/U) < r ∧ r < (V/U)/m := by
  field_simp

theorem cutoff {m s : ℝ} (hm : 0 < m) (hl : m < 1) (hs : 0 ≤ s) (hb : s < 1) :
    m*((1-s/4)/(1-s)) < 1 ∧ 1 < (1-s/4)/(1-s)/m ↔
    s < 4*(1-m)/(4-m) := by
  have h₁ : 0 < 1-s := by linarith
  have h₂ : 0 < 4-m := by linarith
  rw [lt_div_iff₀ h₂, ← mul_div_assoc,div_lt_iff₀ h₁,lt_div_iff₀ hm,lt_div_iff₀ h₁]
  constructor
  · exact fun h => by linarith [h.1]
  · intro h
    constructor
    · linarith
    · linarith only [mul_lt_mul_of_pos_right hl h₁,hs]

theorem quarter (s : ℝ) : s < 4*(1-(1:ℝ)/2)/(4-1/2) ↔ 7*s < 4 := by
  constructor <;> intro h <;> linarith

end
end Band216

#print axioms Band216.completion
#print axioms Band216.exchange
#print axioms Band216.ordered_test
#print axioms Band216.band
#print axioms Band216.necessary
#print axioms Band216.exact_band
#print axioms Band216.signal_ratio
#print axioms Band216.cutoff
#print axioms Band216.quarter

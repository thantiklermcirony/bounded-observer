import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum

/-!
Matter, the part checked in Lean.
A deletion rule on finite binary words, constants in the finite-pulse bounds,
charge and family arithmetic. Analytic and physical premises are stated in
Matter.md. No interpretation of the words as physical particles is assumed.
-/

namespace Matter
noncomputable section

def sign : List Bool → ℝ
  | [] => 1
  | false :: xs => sign xs
  | true :: xs => -sign xs

def erased (n : ℕ) (D : List Bool → ℝ) : Prop :=
  ∀ pre post : List Bool, pre.length + post.length + 1 = n →
    D (pre ++ true :: post) + D (pre ++ false :: post) = 0

theorem erased_alternates {n : ℕ} {D : List Bool → ℝ} (h : erased n D)
    (pre xs : List Bool) (hlen : pre.length + xs.length = n) :
    D (pre ++ xs) = sign xs * D (pre ++ xs.map (fun _ => false)) := by
  induction xs generalizing pre with
  | nil => simp [sign]
  | cons b xs ih =>
    have le : pre.length + xs.length + 1 = n := by
      simpa [Nat.add_assoc] using hlen
    have aux := ih (pre ++ [b]) (by
      simpa [Nat.add_assoc, Nat.add_comm, Nat.add_left_comm] using le)
    simp at aux
    cases b with
    | false => simpa [sign] using aux
    | true =>
      have hx := h pre (xs.map (fun _ => false)) (by simpa using le)
      simp only [List.map_cons, sign]
      rw [aux, eq_neg_of_add_eq_zero_left hx]
      ring

theorem erased_root {n : ℕ} {D : List Bool → ℝ} (h : erased n D)
    (xs : List Bool) (hlen : xs.length = n) :
    D xs = sign xs * D (xs.map (fun _ => false)) := by
  simpa using erased_alternates h [] xs (by simpa using hlen)

theorem complement_even {a d : ℝ} (ha : a = d) (hb : a = -d) :
    a = 0 := by linarith only [ha,hb]

theorem half_mass {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hs : a + b = 1) :
    |a-b| ≤ 1 := by
  apply abs_le.mpr
  constructor <;> linarith

theorem parity_loss {a b z : ℝ} (hs : a + b = 1) (hm : 1-z ≤ a-b) :
    b ≤ z/2 := by linarith only [hs, hm]

theorem cubic_obstruction {c x y z : ℝ} (h : -6*c*x*y*z = 0) :
    c*x*y*z = 0 := by linarith only [h]

theorem sum_two_three {s x y : ℝ} (hm : s^2 ≤ 2*x)
    (hn : s^2 ≤ 3*y) (ht : x+y = 1) : s^2 ≤ 6/5 := by
  linarith only [hm,hn,ht]

theorem sum_one_four {s x y : ℝ} (hm : s^2 ≤ x)
    (hn : s^2 ≤ 4*y) (ht : x+y = 1) : s^2 ≤ 4/5 := by
  linarith only [hm,hn,ht]

theorem balanced_products :
    (3/10 : ℝ)^2*(2/15)^3 = 2/9375 ∧
    (4/5 : ℝ)*(1/20)^4 = 1/200000 := by norm_num

theorem small_sine_factor {x : ℝ} (h : x^2 ≤ 3/4) :
    7/8 ≤ 1-x^2/6 := by linarith only [h]

theorem balanced_gap :
    (7/8 : ℝ)^10 * (2/9375) > (1/140 : ℝ)^2 := by norm_num

theorem rival_gap :
    (1/200000 : ℝ) < (1/320 : ℝ)^2 ∧
    (5/2 : ℝ)^2 / 7^7 < (1/320 : ℝ)^2 := by norm_num

theorem dimension_step {t n : ℝ} (ht : t^2 ≤ 5/2) (hn : 7 ≤ n) :
    t^2 < n := by linarith only [ht,hn]

theorem gap_ratio {best rival : ℝ} (hb : 1/140 < best)
    (hr : rival < 1/320) : rival < 7/16 * best := by
  linarith only [hb,hr]

theorem stability_constant {a b : ℝ} (h : a*b = 1/5) :
    25/16*(2*(a+b))*a*b = 5/8*(a+b) := by
  rw [mul_assoc _ a b, h]
  ring

theorem trace_free_ratio {x y : ℝ} (h : 3*x + 2*y = 0) :
    ∃ r : ℝ, x = -2*r ∧ y = 3*r := by
  refine ⟨y/3, ?_, ?_⟩ <;> linarith only [h]

def chargeSum (n : ℕ) : ℝ :=
  (0:ℝ)^n + 6*1^n + 3*(-4)^n + 3*2^n + 2*(-3)^n + 6^n

theorem momentum_checks :
    chargeSum 1 = 0 ∧ chargeSum 2 = 120 ∧ chargeSum 3 = 0 ∧
    chargeSum 5 = 4320 := by
  norm_num [chargeSum]

theorem normalized_fifth :
    (chargeSum 5 / 16)^2 = (384/125)*(chargeSum 2 / 16)^5 := by
  norm_num [chargeSum]

theorem triangle_product (x y z : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (hz : 0 ≤ z) : 27*x*y*z ≤ (x+y+z)^3 := by
  have h₁ := mul_nonneg hz (sq_nonneg (x-y))
  have h₂ := mul_nonneg (sq_nonneg (x+y-2*z)) (show 0 ≤ 4*x+4*y+z by linarith)
  linarith only [h₁,h₂]

theorem triangle_bound {j s a b c : ℝ} (hs : 0 ≤ s) (hp : s ≤ 1/2)
    (ha : 0 ≤ s-a) (hb : 0 ≤ s-b) (hc : 0 ≤ s-c)
    (h : a+b+c = 2*s) (hj : j^2 = 4*s*(s-a)*(s-b)*(s-c)) :
    j^2 ≤ 1/108 := by
  have he : s-a + (s-b) + (s-c) = s := by linarith
  have hr := triangle_product _ _ _ ha hb hc
  rw [he] at hr
  have hr' := mul_le_mul_of_nonneg_left hr hs
  have hs₄ := pow_le_pow_left₀ hs hp 4
  linarith only [hj,hr',hs₄]

theorem heron_identity (a b c : ℝ) :
    a^2*b^2 - ((c^2-a^2-b^2)/2)^2 =
      4*((a+b+c)/2)*((a+b+c)/2-a)*((a+b+c)/2-b)*((a+b+c)/2-c) := by ring

theorem average_cross_upper {g s q r : ℝ}
    (hg : 1 ≤ g) (hs : s^2 ≤ 1) (hq : s^2 ≤ g*q)
    (hr : r ≤ s^2 - q) : g*r ≤ g - 1 := by
  linarith only [mul_le_mul_of_nonneg_left hr (show 0 ≤ g by linarith),
    mul_nonneg (sub_nonneg.mpr hg) (sub_nonneg.mpr hs), hq]

theorem large_family_gap {g score : ℝ}
    (hg : 4 ≤ g) (hs : 0 ≤ score) (hu : g^2*score ≤ 1) :
    score^2 < 1/108 := by
  have hv : (4:ℝ)^2 ≤ g^2 := pow_le_pow_left₀ (by norm_num) hg 2
  have hw : score ≤ 1/16 := by linarith only [mul_le_mul_of_nonneg_right hv hs,hu]
  have hi := pow_le_pow_left₀ hs hw 2
  linarith only [hi]

theorem family_bound {g s : ℕ} (h : 4*g + s < 22) :
    g ≤ 5 := by omega

end
end Matter

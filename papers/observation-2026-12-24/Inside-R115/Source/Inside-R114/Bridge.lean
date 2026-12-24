import Mathlib.Analysis.Calculus.LocalExtr.Rolle
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- R114. Algebraic reconstruction and an arbitrary-length Rolle chain.
   The field equations, coefficient expansion and fixed point are written proofs. -/
open Set
namespace BO114

theorem shift (h t x : ℝ) (eq : t = h + 2 * (1/12) + x) :
    t - h - 1/6 = x := by linarith

theorem load_unique (a b q x y : ℝ) (hb : b ≠ 0)
    (hx : q = a - b*x) (hy : q = a - b*y) : x = y := by
  apply mul_left_cancel₀ hb
  linarith

theorem scalar_unique (a b h x y : ℝ) (hb : b ≠ 0)
    (eq : -2*h*a-b*x = -2*h*a-b*y) : x = y := by
  apply mul_left_cancel₀ hb
  linarith

theorem pivot_formula (P F L R K q H t : ℝ) (hR : R = P^2+F*K) :
    3*(2*P*(-t*P-F*K/2)*L-2*H*P^2*L)+F*q*P*L^2+3*P*(P^2*L)
    = P*L*(6*P*(P-t-H)-3*R+F*q*L) := by rw [hR]; ring

theorem pivot_negative (P L R H t : ℝ) (hp : 0 < P) (hp' : P < 1/6)
    (hL : 0 < L) (hr : 27/1000 < R) (ht : 79/100 < t+H) :
    P*L*(6*P*(P-t-H)-3*R+1/1152) < 0 := by
  apply mul_neg_of_pos_of_neg (mul_pos hp hL)
  have h : 6*P*(P-t-H) < 0 :=
    mul_neg_of_pos_of_neg (by linarith) (by linarith)
  linarith

theorem recover (F E B P x y i j : ℝ) (hf : F ≠ 0) (hx : x ≠ 0)
    (hd : B+3*P*E ≠ 0)
    (u : F*x+E*(i*x) = F*y+E*(j*y))
    (v : -3*P*F*x+B*(i*x) = -3*P*F*y+B*(j*y)) :
    x = y ∧ i = j := by
  have h : i*x = j*y := by
    apply mul_left_cancel₀ hd
    linear_combination v + 3*P*u
  have xy : x = y := by
    apply mul_left_cancel₀ hf
    linear_combination u - E*h
  exact ⟨xy, mul_right_cancel₀ hx (by rw [xy]; exact xy ▸ h)⟩

theorem fourth_only (F E x y i j : ℝ)
    (eq : (F+E*j)*y = (F+E*i)*x) :
    F*x+E*(i*x) = F*y+E*(j*y) := by linear_combination -eq

theorem spectral_pivot (T L : ℝ) (ht : T ≠ 0) (hl : L ≠ 0)
    (m : ℕ) (x y : ℝ) (eq : T*(-4*L)^m*x = T*(-4*L)^m*y) :
    x = y := by
  exact mul_left_cancel₀ (mul_ne_zero ht (pow_ne_zero _ (mul_ne_zero (by norm_num) hl))) eq

theorem no_gradient (F E i j : ℝ) :
    (F+E*i)*0 = (F+E*j)*0 := by ring

/-- At least n strictly ordered zeros in the open interval. -/
def Roots : ℕ → (ℝ → ℝ) → ℝ → ℝ → Prop
  | 0, _, _, _ => True
  | n+1, f, a, b => ∃ x ∈ Ioo a b, f x = 0 ∧ Roots n f x b

theorem widen {n : ℕ} {f : ℝ → ℝ} {a b c : ℝ}
    (h : Roots n f a b) (hc : c ≤ a) : Roots n f c b := by
  cases n with
  | zero => trivial
  | succ n =>
    obtain ⟨x, hx, hz, hr⟩ := h
    exact ⟨x, ⟨lt_of_le_of_lt hc hx.1, hx.2⟩, hz, hr⟩

theorem step_from_root {f v g : ℝ → ℝ} {a b : ℝ}
    (hd : ∀ x ∈ Ioo a b, HasDerivAt (fun t => f t / v t) (g x) x)
    (n : ℕ) {x : ℝ} (hx : x ∈ Ioo a b) (hz : f x = 0)
    (hr : Roots n f x b) : Roots n g x b := by
  induction n generalizing x with
  | zero => trivial
  | succ n ih =>
    obtain ⟨y, hy, hy0, hr'⟩ := hr
    have sub : Icc x y ⊆ Ioo a b := fun t ht =>
      ⟨lt_of_lt_of_le hx.1 ht.1, lt_of_le_of_lt ht.2 hy.2⟩
    have con : ContinuousOn (fun t => f t / v t) (Icc x y) :=
      fun t ht => (hd t (sub ht)).continuousAt.continuousWithinAt
    obtain ⟨c, hc, hc0⟩ := exists_hasDerivAt_eq_zero (f' := g) hy.1 con
      (by simp [hz, hy0]) (fun t ht => hd t (sub (Ioo_subset_Icc_self ht)))
    exact ⟨c, ⟨hc.1, lt_trans hc.2 hy.2⟩, hc0,
      widen (ih ⟨lt_trans hx.1 hy.1, hy.2⟩ hy0 hr') hc.2.le⟩

/-- Each step divides the current function by a chosen factor and differentiates. -/
def Cuts : ℕ → (ℝ → ℝ) → (ℝ → ℝ) → ℝ → ℝ → Prop
  | 0, f, g, _, _ => f = g
  | n+1, f, g, a, b => ∃ v h : ℝ → ℝ,
      (∀ x ∈ Ioo a b, HasDerivAt (fun t => f t / v t) (h x) x) ∧ Cuts n h g a b

theorem last_zero {n : ℕ} {f g : ℝ → ℝ} {a b : ℝ}
    (cut : Cuts n f g a b) (hr : Roots (n+1) f a b) :
    ∃ c ∈ Ioo a b, g c = 0 := by
  induction n generalizing f with
  | zero =>
    change f = g at cut
    obtain ⟨x, hx, h0, _⟩ := hr
    exact ⟨x, hx, cut ▸ h0⟩
  | succ n ih =>
    obtain ⟨v, h, hd, tail⟩ := cut
    obtain ⟨x, hx, h0, hrest⟩ := hr
    exact ih tail (widen (step_from_root hd (n+1) hx h0 hrest) hx.1.le)

theorem exclusion {n : ℕ} {f g : ℝ → ℝ} {a b : ℝ}
    (cut : Cuts n f g a b) (end_nonzero : ∀ c ∈ Ioo a b, g c ≠ 0) :
    ¬ Roots (n+1) f a b := by
  intro hr
  obtain ⟨c,hc,hz⟩ := last_zero cut hr
  exact end_nonzero c hc hz

theorem pair_bound {n k : ℕ} {f A B : ℝ → ℝ} {d x y C : ℝ}
    (cut : Cuts n f (fun t => x*A t + y*B t) 0 d)
    (hr : Roots (n+1) f 0 d)
    (ha : ∀ t ∈ Ioo 0 d, A t ≠ 0)
    (hb : ∀ t ∈ Ioo 0 d, |B t| ≤ |A t| * (C*t^k)) (hc : 0 ≤ C) :
    |x| ≤ |y| * (C*d^k) := by
  obtain ⟨t, ht, hz⟩ := last_zero cut hr
  have he : x*A t = -(y*B t) := eq_neg_of_add_eq_zero_left hz
  apply le_of_mul_le_mul_right _ (abs_pos.mpr (ha t ht))
  calc
    |x| * |A t| = |y| * |B t| := by rw [← abs_mul, he, abs_neg, abs_mul]
    _ ≤ |y| * (|A t| * (C*d^k)) := by
      apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
      exact (hb t ht).trans (mul_le_mul_of_nonneg_left
        (mul_le_mul_of_nonneg_left (pow_le_pow_left₀ ht.1.le ht.2.le k) hc) (abs_nonneg _))
    _ = _ := by ring

theorem internal_phase (q r c l h : ℝ) :
    (l*(q+c)+h*(r+c))-(h*(q+c)+l*(r+c))=(h-l)*(r-q) := by ring

theorem passive_cost (s k b lo hi : ℤ) (ha : k+b ≤ hi) (hb : lo ≤ k-s+b) : s ≤ hi-lo := by linarith

theorem passive_charge (s k : ℤ) : s+(k-s)=k := by ring

end BO114

#print axioms BO114.shift
#print axioms BO114.load_unique
#print axioms BO114.scalar_unique
#print axioms BO114.pivot_formula
#print axioms BO114.pivot_negative
#print axioms BO114.recover
#print axioms BO114.fourth_only
#print axioms BO114.spectral_pivot
#print axioms BO114.no_gradient
#print axioms BO114.widen
#print axioms BO114.step_from_root
#print axioms BO114.last_zero
#print axioms BO114.exclusion
#print axioms BO114.pair_bound
#print axioms BO114.internal_phase
#print axioms BO114.passive_cost
#print axioms BO114.passive_charge

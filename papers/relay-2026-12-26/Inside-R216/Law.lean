import Mathlib.Tactic.FieldSimp
import Mathlib.Algebra.Order.Archimedean.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

import Mathlib.Tactic.NormNum
import Mathlib.Algebra.Order.AbsoluteValue.Basic

namespace Law216
noncomputable section

def score (r m u v : ℝ) := 3*v-m-8*u+6*r

theorem null (A B C h : ℝ) :
    let f := fun t : ℝ => A+B*t+C*t^2
    score (f 0) (f (-2*h)) (f h) (f (2*h))=0 := by
  unfold score
  dsimp
  ring

theorem margin {r m u v : ℝ} (a : r ≤ 87536460/10^8) (b : 69731187/10^8 ≤ m)
    (c : 83183895/10^8 ≤ u) (d : v ≤ 69763737/10^8) :
    score r m u v < -6/1000 := by
  unfold score
  linarith

theorem reject {r m u v A B C D : ℝ} (gap : score r m u v < -6/1000)
    (zero : score A B C D = 0)
    (a : |r-A| ≤ 1/3000) (b : |m-B| ≤ 1/3000)
    (c : |u-C| ≤ 1/3000) (d : |v-D| ≤ 1/3000) : False := by
  unfold score at *
  linarith only [gap,zero,(abs_le.mp a).1,(abs_le.mp b).2,(abs_le.mp c).2,(abs_le.mp d).1]

-- Weights for interpolation at 0 from nodes r, s and -r.
theorem chord {r s a b c : ℝ} (hr : 0 < r) (hs : 0 < s) (ht : s < r) :
    let f := fun t : ℝ => a+b*t+c*t^2
    a = -s/(2*(r-s))*f r + r^2/((r-s)*(r+s))*f s + s/(2*(r+s))*f (-r) := by
  have h := sub_pos.mpr ht
  have j := add_pos hr hs
  dsimp
  field_simp
  ring

-- Impossibility of a nonzero quadratic gap with double contact at both endpoints.
theorem two_ends {a b c : ℝ} (l : a-b+c=0) (r : a+b+c=0) (dr : b+2*c=0) :
    a=0 ∧ b=0 ∧ c=0 := by
  exact ⟨by linarith,by linarith,by linarith⟩

theorem fast_bound {A D e : ℝ} (he : 0 < e) (ha : e ≤ A) (hd : 1/e ≤ D) :
    1 ≤ A*D := by
  have hh := (div_le_iff₀ he).mp hd
  have hp : 0 < D := lt_of_lt_of_le (one_div_pos.mpr he) hd
  linarith only [hh,mul_le_mul_of_nonneg_right ha hp.le]

theorem low_bound {A D : ℝ} (ha : 5/3 ≤ A) (hd : 3/4 ≤ D) : 1 < A*D := by
  have hp : 0 < D := by linarith
  linarith only [hd,mul_le_mul_of_nonneg_right ha hp.le]

theorem cost {M a c q : ℝ} (ha : 0 < a) (hq : 0 < q)
    (lo : c ≤ a^3*q) (up : q ≤ M) : c/M ≤ a^3 := by
  rw [div_le_iff₀ (hq.trans_le up)]
  exact lo.trans (mul_le_mul_of_nonneg_left up (pow_nonneg ha.le _))

-- A uniform finite charge budget is incompatible with exposed-boundary growth.
-- U represents only velocities in the common open interior.
def portable {U : Type} (attains : U → ℝ → Prop) : Prop :=
  ∃ M : ℝ, ∀ b : U, ∃ q : ℝ, 0 < q ∧ q ≤ M ∧ attains b q

theorem unbounded {U : Type} {attains : U → ℝ → Prop} {a : U → ℝ}
    {c : ℝ} (hc : 0 < c)
    (patch : ∀ e : ℝ, 0 < e → ∃ b : U, 0 < a b ∧ (a b)^3 < e ∧
      ∀ q : ℝ, 0 < q → attains b q → c ≤ (a b)^3*q) :
    ¬ portable attains := by
  rintro ⟨M,h⟩
  obtain ⟨b,_,_,_⟩ := patch 1 (by norm_num)
  obtain ⟨q,hq,hl,_⟩ := h b
  have hM := hq.trans_le hl
  obtain ⟨w,hw,he,hc'⟩ := patch (c/M) (div_pos hc hM)
  obtain ⟨z,hz,hu,hz'⟩ := h w
  exact (not_lt_of_ge (cost hw hz (hc' z hz hz') hu)) he

theorem budget_iff {U : Type} {attains : U → ℝ → Prop} (same : Prop)
    (transport : same → ∃ q : ℝ, 0 < q ∧ ∀ b : U, attains b q)
    (edge : ¬ same → ∃ (a : U → ℝ) (c : ℝ), 0 < c ∧
      ∀ e : ℝ, 0 < e → ∃ b : U, 0 < a b ∧ (a b)^3 < e ∧
        ∀ q : ℝ, 0 < q → attains b q → c ≤ (a b)^3*q) :
    same ↔ portable attains := by
  constructor
  · intro h
    obtain ⟨q,hq,hb⟩ := transport h
    exact ⟨q,fun b => ⟨q,hq,le_rfl,hb b⟩⟩
  · intro h
    by_contra hn
    obtain ⟨a,c,hc,hp⟩ := edge hn
    exact unbounded hc hp h

end
end Law216

#print axioms Law216.null
#print axioms Law216.margin
#print axioms Law216.reject
#print axioms Law216.chord
#print axioms Law216.two_ends
#print axioms Law216.fast_bound
#print axioms Law216.low_bound
#print axioms Law216.cost
#print axioms Law216.unbounded
#print axioms Law216.budget_iff

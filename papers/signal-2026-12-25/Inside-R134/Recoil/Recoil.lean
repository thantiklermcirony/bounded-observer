import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp

import Mathlib.Tactic.Positivity

namespace Recoil
noncomputable section

theorem shrink (x L : ℝ) (hx : |x| ≤ L) : |(-x/2)| ≤ L := by
  rw [abs_div,abs_neg,abs_of_pos (by norm_num : (0:ℝ)<2)]
  linarith [abs_nonneg x]

theorem dyad (u : ℝ → ℝ) (L : ℝ)
    (test : ∀ p : ℝ, |p| ≤ L → u p + 2*u (-p/2) = 0)
    (x : ℝ) (hx : |x| ≤ L) (n : ℕ) :
    u (x*(1/4:ℝ)^n) = u x*(1/4:ℝ)^n := by
  induction n with
  | zero => simp
  | succ n ih =>
    have h : |x*(1/4:ℝ)^n| ≤ L := by
      rw [abs_mul,abs_of_pos (show 0 < (1/4:ℝ)^n by positivity)]
      exact le_trans (mul_le_of_le_one_right (abs_nonneg _)
        (pow_le_one₀ (by norm_num) (by norm_num))) hx
    have a := test _ (shrink _ _ h)
    rw [show -(-(x*(1/4:ℝ)^n)/2)/2=x*(1/4:ℝ)^n/4 by ring] at a
    rw [pow_succ,show x*((1/4:ℝ)^n*(1/4)) = x*(1/4:ℝ)^n/4 by ring]
    linarith [test _ h]

theorem ray (u : ℝ → ℝ) (k L : ℝ) (hu : HasDerivAt u k 0)
    (test : ∀ p : ℝ, |p| ≤ L → u p + 2*u (-p/2) = 0)
    (x : ℝ) (hx : |x| ≤ L) : u x = k*x := by
  have h0 := test 0 (by rw [abs_zero]; exact le_trans (abs_nonneg _) hx)
  rw [neg_zero,zero_div] at h0
  have z : u 0 = 0 := by linarith
  by_cases h : x=0
  · simp [h,z]
  by_contra ne
  have e : 0 < |(x⁻¹ * u x)-k| := abs_pos.mpr (sub_ne_zero.mpr (by
    intro eq
    apply ne
    rw [← eq]
    field_simp))
  obtain ⟨d,hd,H⟩ := Metric.tendsto_nhdsWithin_nhds.mp hu.tendsto_slope_zero _ e
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (div_pos hd (abs_pos.mpr h))
    (show (1/4:ℝ)<1 by norm_num)
  have hn' : 0 < (1/4:ℝ)^n := by positivity
  have a : x*(1/4:ℝ)^n ∈ ({0} : Set ℝ)ᶜ := mul_ne_zero h hn'.ne'
  have b : dist (x*(1/4:ℝ)^n) 0 < d := by
    rw [Real.dist_eq,sub_zero,abs_mul,abs_of_pos hn',mul_comm]
    exact (lt_div_iff₀ (abs_pos.mpr h)).mp hn
  have c := H a b
  simp only [zero_add,z,sub_zero,smul_eq_mul,Real.dist_eq,dyad u L test x hx n] at c
  rw [show (x*(1/4:ℝ)^n)⁻¹*(u x*(1/4:ℝ)^n) = x⁻¹ * u x by field_simp] at c
  exact (lt_irrefl _) c

theorem finiteError (u : ℝ → ℝ) (k L C η : ℝ)
    (start : ∀ t : ℝ, |t| ≤ L → |u t-k*t| ≤ C*t^2)
    (test : ∀ t : ℝ, |t| ≤ L → |u t+2*u (-t/2)| ≤ η) (n : ℕ) :
    ∀ t : ℝ, |t| ≤ L →
      |u t-k*t| ≤ C*t^2*(1/2:ℝ)^n + ((2:ℝ)^n-1)*η := by
  induction n with
  | zero => simpa using start
  | succ n ih =>
    intro t ht
    rw [pow_succ (1/2:ℝ) n,pow_succ (2:ℝ) n,abs_le]
    constructor <;> linarith [abs_le.mp (ih _ (shrink t L ht)),abs_le.mp (test _ ht)]


def pairs (w : ℝ → ℝ) (S : Set ℝ) (l h δ : ℝ) : Prop :=
  ∀ x ∈ S, ∃ y ∈ S, ∃ z, (z=l ∨ z=h) ∧ y+z=2*x ∧ |w y+w z-2*w x| ≤ δ

theorem line (w : ℝ → ℝ) (S : Set ℝ) (l h g b δ : ℝ)
    (low : w l = g*l+b) (high : w h = g*h+b)
    (test : pairs w S l h δ)
    (bd : ∃ B : ℝ, ∀ x ∈ S, |w x-(g*x+b)| ≤ B) :
    ∀ x ∈ S, |w x-(g*x+b)| ≤ δ := by
  intro x hx
  let V := (fun t => |w t-(g*t+b)|) '' S
  let M := sSup V
  have ne : V.Nonempty := ⟨_,x,hx,rfl⟩
  have bv : BddAbove V := by
    obtain ⟨B, hb⟩ := bd
    use B
    rintro _ ⟨t,ht,rfl⟩
    exact hb t ht
  have bound (t : ℝ) (ht : t ∈ S) : |w t-(g*t+b)| ≤ M := le_csSup bv ⟨_,ht,rfl⟩
  have small : M ≤ (M+δ)/2 := by
    apply csSup_le ne
    rintro _ ⟨t,ht,rfl⟩
    obtain ⟨y,hy,z,hz,p,q⟩ := test t ht
    have a : w z = g*z+b := by rcases hz with rfl|rfl <;> assumption
    rw [abs_le]
    have c : g*(y+z) = g*(2*t) := by rw [p]
    constructor <;> linarith [abs_le.mp q,abs_le.mp (bound y hy)]
  linarith [bound x hx]

theorem stocks (w : ℝ → ℝ) (S : Set ℝ) (l h g b δ η z : ℝ) (n : ℕ)
    (low : w l = g*l+b) (high : w h = g*h+b)
    (test : pairs w S l h δ)
    (bd : ∃ B : ℝ, ∀ x ∈ S, |w x-(g*x+b)| ≤ B)
    (hz : z ∈ S) (same : (n+2:ℝ)*l=n*h+z)
    (read : |(n+2:ℝ)*w l-(n*w h+w z)| ≤ η) :
    |b| ≤ η+δ ∧ ∀ x ∈ S, |w x-g*x| ≤ η+2*δ := by
  have a := line w S l h g b δ low high test bd
  have e : |b| ≤ η+δ := by
    rw [low,high] at read
    rw [abs_le]
    have r : g*((n+2:ℝ)*l) = g*(n*h+z) := by rw [same]
    constructor <;> linarith [abs_le.mp read,abs_le.mp (a _ hz)]
  refine ⟨e,?_⟩
  intro x hx
  rw [abs_le]
  constructor <;> linarith [abs_le.mp e,abs_le.mp (a x hx)]


/-- One interval of positive momenta, with tests in both directions. -/
theorem recoilShell (w m : ℝ → ℝ) (u : ℝ → ℝ → ℝ) (S : Set ℝ)
    (l h g b z P : ℝ) (n : ℕ) (hg : 0 < g) (hp : 0 ≤ P)
    (low : w l = g*l+b) (high : w h = g*h+b)
    (test : pairs w S l h 0)
    (bd : ∃ B : ℝ, ∀ x ∈ S, |w x-(g*x+b)| ≤ B)
    (hz : z ∈ S) (same : (n+2:ℝ)*l=n*h+z)
    (read : (n+2:ℝ)*w l=n*w h+w z)
    (slope : ∀ x ∈ S, HasDerivAt (u x) (1/w x) 0)
    (triple : ∀ x ∈ S, ∀ t : ℝ, |t| ≤ P → u x t + 2*u x (-t/2) = 0)
    (rest : ∀ t ∈ Set.Icc 0 P, m t ∈ S ∧ 0 < m t)
    (path : ∀ t ∈ Set.Icc 0 P, HasDerivAt m (-(u (m t) t)) t) :
    (m P)^2 + P^2/g = (m 0)^2 := by
  have exactLine := (stocks w S l h g b 0 0 z n low high test bd hz same
    (by rw [read,sub_self,abs_zero])).2
  let f := fun t => (m t)^2+t^2/g
  have d (t : ℝ) (ht : t ∈ Set.Icc 0 P) : HasDerivAt f 0 t := by
    obtain ⟨hs,hm⟩ := rest _ ht
    have k : w (m t) = g*m t := sub_eq_zero.mp (abs_nonpos_iff.mp
      (by linarith [exactLine _ hs]))
    have q := ray (u (m t)) _ P (slope _ hs) (triple _ hs) t
      (by rw [abs_of_nonneg ht.1]; exact ht.2)
    have a := ((path _ ht).pow 2).add (((hasDerivAt_id' t).pow 2).div_const g)
    rw [q,k] at a
    convert a using 1
    norm_num
    field_simp
    ring
  have a : ‖f P-f 0‖ ≤ (0:ℝ)*‖P-0‖ := Convex.norm_image_sub_le_of_norm_deriv_le
    (fun t ht => (d t ht).differentiableAt)
    (fun t ht => by rw [(d t ht).deriv,norm_zero]) (convex_Icc _ _)
      (show (0:ℝ) ∈ Set.Icc 0 P from ⟨le_rfl,hp⟩) ⟨hp,le_rfl⟩
  rw [zero_mul,Real.norm_eq_abs,abs_nonpos_iff,sub_eq_zero] at a
  simpa [f] using a

end
end Recoil

#print axioms Recoil.shrink
#print axioms Recoil.dyad
#print axioms Recoil.ray
#print axioms Recoil.finiteError
#print axioms Recoil.line
#print axioms Recoil.stocks
#print axioms Recoil.recoilShell

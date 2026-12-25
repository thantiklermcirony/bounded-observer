import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open scoped Topology
open Filter Set
noncomputable section
namespace RestTest
set_option maxHeartbeats 1200000

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
abbrev Form (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] := E →L[ℝ] ℝ

theorem factor (d l : Form E) (ne : l ≠ 0)
    (h : ∀ v, l v < 0 → d v ≤ 0) : ∃ c : ℝ, 0 ≤ c ∧ d = c • l := by
  have ex : ∃ v : E, l v ≠ 0 := by
    by_contra! hh
    exact ne (ContinuousLinearMap.ext hh)
  obtain ⟨v,hv⟩ := ex
  let u := (l v)⁻¹ • v
  have one : l u = 1 := by simp [u,hv]
  have pos : 0 ≤ d u := by simpa using h (-u) (by rw [map_neg,one];norm_num)
  have bound (z : E) : d z ≤ d u * l z := by
    by_contra! hn
    let a := (d z - d u * l z) / (d u + 1)
    have hp : 0 < d u + 1 := by linarith
    have ha : 0 < a := div_pos (sub_pos.mpr hn) hp
    have he : a * (d u + 1) = d z - d u * l z := div_mul_cancel₀ _ hp.ne'
    have t := h (z - (l z + a) • u) (by
      rw [map_sub,map_smul,one,smul_eq_mul];linarith)
    rw [map_sub,map_smul,smul_eq_mul] at t
    nlinarith
  refine ⟨d u,pos,ContinuousLinearMap.ext fun z => ?_⟩
  change d z = d u * l z
  have hn := bound (-z)
  rw [map_neg,map_neg] at hn
  linarith [bound z]

theorem descent {f : E → ℝ} {d : Form E} {x v : E}
    (hf : HasFDerivAt f d x) (neg : d v < 0) :
    ∀ᶠ t in 𝓝[>] (0:ℝ), f (x+t • v) < f x := by
  have h : HasDerivAt (fun t : ℝ => x + t • v) v 0 := by
    simpa using (((hasDerivAt_id' (0:ℝ)).smul_const v).const_add x)
  have he : HasFDerivAt f d (x+(0:ℝ) • v) := by simpa using hf
  have hr : HasDerivAt (fun t : ℝ => f (x+t • v)) (d v) 0 := he.comp_hasDerivAt 0 h
  have k : ∀ᶠ t in 𝓝[>] (0:ℝ), t⁻¹*(f (x+t • v)-f x) < 0 := by
    simpa using hr.tendsto_slope_zero_right.eventually (gt_mem_nhds neg)
  filter_upwards [k,self_mem_nhdsWithin] with t ht hp
  exact sub_neg.mp (neg_of_mul_neg_right ht (inv_nonneg.mpr (le_of_lt hp)))

structure Setup (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  e : E → ℝ
  f : E → ℝ
  r : ℝ
  compact : IsCompact {x | e x ≤ r}
  pos : ∀ x, e x ≤ r → 0 ≤ e x
  de : E → Form E
  df : E → Form E
  ed : ∀ x, e x ≤ r → HasFDerivAt e (de x) x
  fd : ∀ x, e x ≤ r → HasFDerivAt f (df x) x
  j : Form E → ℝ
  quad : ∀ t : ℝ, ∀ u, j (t • u) = t^2 * j u
  flux : ∀ x, e x ≤ r → j (df x) = j (de x)

variable (P : Setup E)

theorem extremum (g : E → ℝ) (dg : Form E) (y : E)
    (hy : P.e y ≤ P.r) (dj : P.j (P.de y) ≠ 0) (d : HasFDerivAt g dg y)
    (maxi : ∀ z, P.e z ≤ P.r → g z ≤ g y) :
    ∃ c : ℝ, 0 ≤ c ∧ dg = c • P.de y := by
  have ne : P.de y ≠ 0 := by
    intro h
    exact dj (by rw [h];simpa using P.quad 0 0)
  apply factor _ _ ne
  intro v hv
  by_contra! pos
  obtain ⟨t,h₁,h₂⟩ := ((descent (P.ed y hy) hv).and
    (descent d.neg (v:=v) (by simp [pos]))).exists
  have m := maxi _ (le_trans h₁.le hy)
  simp only [Pi.neg_apply,neg_lt_neg_iff] at h₂
  exact (not_le.mpr h₂) m

theorem bound (s B : ℝ) (sig : s=1 ∨ s= -1)
    (orient : s = -1 → ∀ y, P.e y ≤ P.r → P.j (P.de y) ≠ 0 → P.df y ≠ -P.de y)
    (rest : ∀ y, P.e y ≤ P.r → P.j (P.de y) = 0 → s*(P.f y-P.e y) ≤ B)
    (x : E) (hx : P.e x ≤ P.r) : s*(P.f x-P.e x) ≤ B := by
  by_contra! h
  let a := (s*(P.f x-P.e x)-B)/(P.e x+1)
  have u : 0 < P.e x + 1 := by linarith [P.pos x hx]
  have ha : 0 < a := div_pos (sub_pos.mpr h) u
  have eq : a*(P.e x+1)=s*(P.f x-P.e x)-B := div_mul_cancel₀ _ u.ne'
  let g := fun z => s*(P.f z-P.e z) - a*P.e z
  let dg := fun z => s • (P.df z-P.de z) - a • P.de z
  have dr (z : E) (hz : P.e z ≤ P.r) : HasFDerivAt g (dg z) z :=
    (((P.fd z hz).sub (P.ed z hz)).const_mul s).sub ((P.ed z hz).const_mul a)
  have cg : ContinuousOn g {z | P.e z ≤ P.r} := fun z hz =>
    (dr z hz).continuousAt.continuousWithinAt
  obtain ⟨y,hy,hm⟩ := P.compact.exists_isMaxOn ⟨x,hx⟩ cg
  change P.e y ≤ P.r at hy
  have dj : P.j (P.de y) ≠ 0 := by
    intro zero
    have m : g x ≤ g y := hm hx
    unfold g at m
    nlinarith [rest y hy zero,mul_nonneg ha.le (P.pos y hy)]
  obtain ⟨c,hc,fact⟩ := extremum P g (dg y) y hy dj (dr y hy) (fun z hz => hm hz)
  let k := 1+s*(a+c)
  have same : P.df y = k • P.de y := by
    ext v
    have t := congrArg (fun l : Form E => l v) fact
    change s * (P.df y v - P.de y v) - a * P.de y v = c * P.de y v at t
    change P.df y v = k * P.de y v
    unfold k
    rcases sig with rfl|rfl <;> linarith
  have ff := P.flux y hy
  rw [same,P.quad] at ff
  have sq : k^2 = 1 := mul_right_cancel₀ dj (ff.trans (one_mul _).symm)
  have neq : k ≠ 1 := by
    unfold k
    rcases sig with rfl|rfl <;> linarith
  have minus : k = -1 := by
    have t : (k-1)*(k+1) = 0 := by nlinarith
    linarith [(mul_eq_zero.mp t).resolve_left (sub_ne_zero.mpr neq)]
  have sn : s = -1 := by
    unfold k at minus
    rcases sig with hp|hn
    · rw [hp] at minus; linarith
    · exact hn
  exact orient sn y hy dj (by
    rw [same,minus]
    exact ContinuousLinearMap.ext fun v => (show (-1:ℝ) * P.de y v = -(P.de y v) by ring))

theorem recover (B : ℝ)
    (orient : ∀ y, P.e y ≤ P.r → P.j (P.de y) ≠ 0 → P.df y ≠ -P.de y)
    (rest : ∀ y, P.e y ≤ P.r → P.j (P.de y) = 0 → |P.f y-P.e y| ≤ B)
    (x : E) (hx : P.e x ≤ P.r) : |P.f x-P.e x| ≤ B := by
  have a := bound P 1 B (.inl rfl) (by norm_num)
    (fun y hy hj => by rw [one_mul]; exact (abs_le.mp (rest y hy hj)).2) x hx
  have b := bound P (-1) B (.inr rfl) (fun _ => orient)
    (fun y hy hj => by linarith [(abs_le.mp (rest y hy hj)).1]) x hx
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem exact_rest (orient : ∀ y, P.e y ≤ P.r → P.j (P.de y) ≠ 0 → P.df y ≠ -P.de y)
    (rest : ∀ y, P.e y ≤ P.r → P.j (P.de y) = 0 → P.f y = P.e y)
    (x : E) (hx : P.e x ≤ P.r) : P.f x = P.e x := by
  have a := recover P 0 orient (fun y hy hj => by rw [rest y hy hj];simp) x hx
  simpa [sub_eq_zero] using a

end RestTest
#print axioms RestTest.factor
#print axioms RestTest.descent
#print axioms RestTest.extremum
#print axioms RestTest.bound
#print axioms RestTest.recover
#print axioms RestTest.exact_rest

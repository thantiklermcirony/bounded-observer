import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.InnerProductSpace.Calculus
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Module

namespace Geometry
open Set Real
open scoped RealInnerProductSpace
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

-- An elementary transverse test for injectivity of the two-column map.
def Rank (u v : E) : Prop := ∀ a b : ℝ, a • u + b • v = 0 → a = 0 ∧ b = 0

theorem transverse {u v d : E} (hu : u ≠ 0)
    (hd : ⟪d,u⟫ = 0) (hv : ⟪d,v⟫ ≠ 0) : Rank u v := by
  intro a b h
  have t := congrArg (fun x : E => ⟪d,x⟫) h
  simp only [inner_add_right,real_inner_smul_right,hd,mul_zero,zero_add,inner_zero_right] at t
  have z := (mul_eq_zero.mp t).resolve_right hv
  rw [z,zero_smul,add_zero] at h
  exact ⟨(smul_eq_zero.mp h).resolve_right hu,z⟩

def rim : Set (ℝ × ℝ) :=
  (Icc (-1) 1 ×ˢ Icc (-1) 1) ∩ {x | |x.1| + |x.2| = 1}

theorem rim_compact : IsCompact rim := by
  apply (isCompact_Icc.prod isCompact_Icc).inter_right
  exact isClosed_eq (continuous_fst.abs.add continuous_snd.abs) continuous_const

theorem normalized {a b : ℝ} (h : 0 < |a|+|b|) :
    (a/(|a|+|b|),b/(|a|+|b|)) ∈ rim := by
  have u : |a/(|a|+|b|)| ≤ 1 := by
    rw [abs_div,abs_of_pos h]
    exact (div_le_one h).mpr (by linarith [abs_nonneg b])
  have v : |b/(|a|+|b|)| ≤ 1 := by
    rw [abs_div,abs_of_pos h]
    exact (div_le_one h).mpr (by linarith [abs_nonneg a])
  refine ⟨⟨abs_le.mp u,abs_le.mp v⟩,?_⟩
  change |a/(|a|+|b|)| + |b/(|a|+|b|)| = 1
  rw [abs_div,abs_div,abs_of_pos h,← add_div,div_self h.ne']

-- Compactness upgrades pointwise rank to uniform separation for all times.
theorem uniform {A : Type*} [TopologicalSpace A] {K : Set A} {u v : A → E}
    (hk : IsCompact K) (ne : K.Nonempty) (hu : ContinuousOn u K) (hv : ContinuousOn v K)
    (rank : ∀ k ∈ K, Rank (u k) (v k)) :
    ∃ c : ℝ, 0 < c ∧ ∀ k ∈ K, ∀ a b : ℝ,
      c * (|a|+|b|) ≤ ‖a • u k + b • v k‖ := by
  let f : A × ℝ × ℝ → ℝ := fun p => ‖p.2.1 • u p.1 + p.2.2 • v p.1‖
  have U : ContinuousOn (fun p : A × ℝ × ℝ => u p.1) (K ×ˢ rim) :=
    hu.comp continuous_fst.continuousOn (fun _ hp => hp.1)
  have V : ContinuousOn (fun p : A × ℝ × ℝ => v p.1) (K ×ˢ rim) :=
    hv.comp continuous_fst.continuousOn (fun _ hp => hp.1)
  have hf : ContinuousOn f (K ×ˢ rim) :=
    (((continuous_fst.comp continuous_snd).continuousOn.smul U).add
      ((continuous_snd.comp continuous_snd).continuousOn.smul V)).norm
  have nr : rim.Nonempty := ⟨(1,0),by norm_num [rim]⟩
  obtain ⟨p,hp,lp⟩ := (hk.prod rim_compact).exists_isMinOn (ne.prod nr) hf
  have pos : 0 < f p := by
    apply norm_pos_iff.mpr
    intro h
    obtain ⟨a,b⟩ := rank p.1 hp.1 p.2.1 p.2.2 h
    have bad : |p.2.1|+|p.2.2| = 1 := hp.2.2
    simp [a,b] at bad
  refine ⟨f p,pos,?_⟩
  intro k h a b
  rcases (add_nonneg (abs_nonneg a) (abs_nonneg b)).eq_or_lt with hz|ha
  · rw [← hz,mul_zero]
    exact norm_nonneg _
  have le : f p ≤ ‖(a/(|a|+|b|)) • u k + (b/(|a|+|b|)) • v k‖ :=
    lp (show (k, a/(|a|+|b|), b/(|a|+|b|)) ∈ K ×ˢ rim from ⟨h,normalized ha⟩)
  rw [show (a/(|a|+|b|)) • u k + (b/(|a|+|b|)) • v k =
        (|a|+|b|)⁻¹ • (a • u k + b • v k) by
      rw [smul_add,smul_smul,smul_smul,div_eq_inv_mul,div_eq_inv_mul],
    norm_smul, Real.norm_eq_abs, abs_inv, abs_of_pos ha,inv_mul_eq_div] at le
  exact (le_div_iff₀ ha).mp le

-- On-shell first variations used in Reference, section 3.
def energy (m : ℝ) (p : E) : ℝ := √(m^2+‖p‖^2)
def vel (m : ℝ) (p : E) : E := (energy m p)⁻¹ • p

theorem shell {m : ℝ} (hm : 0 < m) {p : ℝ → E} {d : E} (h : HasDerivAt p d 0) :
    HasDerivAt (fun t => energy m (p t)) ⟪d,vel m (p 0)⟫ 0 := by
  have pos : 0 < m^2 + ‖p 0‖^2 := by positivity
  have u := (h.norm_sq.const_add (m^2)).sqrt pos.ne'
  unfold energy vel
  rw [real_inner_smul_right,real_inner_comm,← div_eq_inv_mul]
  change HasDerivAt (fun t => √(m^2+‖p t‖^2)) (⟪p 0,d⟫ / √(m^2+‖p 0‖^2)) 0
  rw [show ⟪p 0,d⟫ / √(m^2+‖p 0‖^2) =
    2*⟪p 0,d⟫ / (2 * √(m^2+‖p 0‖^2)) by ring]
  exact u

theorem total_rest {m : ℝ} (hm : 0 < m) {p q : ℝ → E} {d : E}
    (hp : HasDerivAt p d 0) (hq : HasDerivAt q (-d) 0)
    (ortho : ⟪d,vel m (p 0)-vel m (q 0)⟫ = 0) (other : ℝ) :
    HasDerivAt (fun t => energy m (p t) + energy m (q t) + other) 0 0 := by
  have h := ((shell hm hp).add (shell hm hq)).add_const other
  rw [inner_neg_left,← sub_eq_add_neg,← inner_sub_right, ortho] at h
  exact h

def pairing (m : ℝ) (P : E) (W : ℝ) (p : E) : ℝ := W*energy m p - ⟪P,p⟫

theorem variation {m : ℝ} (hm : 0 < m) {p : ℝ → E} {d : E}
    (hp : HasDerivAt p d 0) {W : ℝ → ℝ} (hW : HasDerivAt W 0 0) (P : E) :
    HasDerivAt (fun t => pairing m P (W t) (p t))
      ⟪d, W 0 • vel m (p 0) - P⟫ 0 := by
  have h := (hW.mul (shell hm hp)).sub ((hasDerivAt_const (0:ℝ) P).inner ℝ hp)
  unfold pairing
  rw [inner_sub_right,real_inner_smul_right, real_inner_comm P d]
  simpa using! h

theorem energy_sum {x y W c : ℝ → ℝ} {m r P2 : ℝ}
    (hx : HasDerivAt x r 0) (hy : HasDerivAt y (-r) 0)
    (hW : HasDerivAt W 0 0) (hc : HasDerivAt c 0 0)
    (hd : m^2 * (W 0^2-P2) ≠ 0) :
    HasDerivAt (fun t => (x t^2 + y t^2 + c t)/(m^2*(W t^2-P2)))
      (2 * (x 0-y 0) * r / (m^2*(W 0^2-P2))) 0 := by
  have numer : HasDerivAt (fun t => x t^2 + y t^2 + c t) (2*(x 0-y 0)*r) 0 := by
    have t := (((hx.pow 2).add (hy.pow 2)).add hc)
    rw [show 2*(x 0-y 0)*r =
      (2:ℕ)*x 0^(2-1)*r + (2:ℕ)*y 0^(2-1)*(-r)+0 by norm_num; ring]
    exact t
  have denom : HasDerivAt (fun t => m^2*(W t^2-P2)) 0 0 := by
    simpa using (((hW.pow 2).sub_const P2).const_mul (m^2))
  have t := numer.div denom hd
  convert t using 1
  rw [mul_zero, sub_zero, eq_div_iff (pow_ne_zero 2 hd),
    pow_two (m^2 * (W 0 ^ 2 - P2)),← mul_assoc,div_mul_cancel₀ _ hd]

theorem displacement {m : ℝ} (hm : 0 < m) {p q : ℝ → E} {d : E}
    (hp : HasDerivAt p d 0) (hq : HasDerivAt q (-d) 0)
    (ortho : ⟪d,vel m (p 0)-vel m (q 0)⟫ = 0)
    {W rest : ℝ → ℝ} (hW : HasDerivAt W 0 0) (hR : HasDerivAt rest 0 0)
    (P : E) (hd : m^2 * (W 0^2-‖P‖^2) ≠ 0) :
    HasDerivAt (fun t =>
      (pairing m P (W t) (p t)^2 + pairing m P (W t) (q t)^2 + rest t)
        / (m^2*(W t^2-‖P‖^2)))
      (2 * (pairing m P (W 0) (p 0) - pairing m P (W 0) (q 0))
        * ⟪d, W 0 • vel m (p 0)-P⟫ / (m^2*(W 0^2-‖P‖^2))) 0 := by
  have h := variation hm hq hW P
  rw [inner_sub_right,sub_eq_zero] at ortho
  have eq : ⟪-d, W 0 • vel m (q 0)-P⟫ = -⟪d, W 0 • vel m (p 0)-P⟫ := by
    rw [inner_neg_left,inner_sub_right,inner_sub_right,real_inner_smul_right,
      real_inner_smul_right,ortho]
  rw [eq] at h
  exact energy_sum (variation hm hp hW P) h hW hR hd

theorem full_rank {d u g P v : E} {a x y D : ℝ} (hu : u ≠ 0)
    (ortho : ⟪d,u⟫ = 0) (hd : D ≠ 0) (distinct : x ≠ y)
    (proj : ⟪d,a • v-P⟫ ≠ 0)
    (grad : ⟪d,g⟫ = 2*(x-y)*⟪d,a • v-P⟫/D) :
    Rank u (-g) := by
  apply transverse hu ortho
  rw [inner_neg_right,grad]
  exact neg_ne_zero.mpr (div_ne_zero (mul_ne_zero
    (mul_ne_zero (by norm_num) (sub_ne_zero.mpr distinct)) proj) hd)

-- The spectator-column shear preserves rank.
theorem shear_rank {u v : E} {a : ℝ} (ha : a ≠ 0) (h : Rank u v) :
    Rank u (a • (v-u)) := by
  intro t T eq
  rw [show t • u + T • a • (v-u) =
    (t-T*a) • u + (T*a) • v by module] at eq
  obtain ⟨left,right⟩ := h _ _ eq
  rw [right,sub_zero] at left
  exact ⟨left,(mul_eq_zero.mp right).resolve_right ha⟩

def center (V v : E) (a t T : ℝ) : E := (a*T) • V + (t-a*T) • v

theorem separation (V v s : E) (a t T : ℝ) :
    t • s - center V v a t T = t • (s-v) + T • a • ((s-V)-(s-v)) := by
  unfold center
  module

theorem cluster_gap (V u v : E) (a t T : ℝ) :
    ‖center V u a t T - center V v a t T‖ = |t-a*T| * ‖u-v‖ := by
  rw [show center V u a t T - center V v a t T =
    (t-a*T) • (u-v) by unfold center; module,norm_smul,Real.norm_eq_abs]

-- On the exterior half lines the cluster collision time remains distant.
theorem exterior {T t a γ ε : ℝ} (hT : 0 ≤ T)
    (window : |a-γ| ≤ ε/2)
    (region : t ≤ (γ-ε)*T ∨ (γ+ε)*T ≤ t) :
    (ε/2)*T ≤ |t-a*T| := by
  obtain ⟨l,h⟩ := abs_le.mp window
  rcases region with r|r
  · linarith [mul_le_mul_of_nonneg_right l hT, neg_le_abs (t-a*T)]
  · linarith [mul_le_mul_of_nonneg_right h hT, le_abs_self (t-a*T)]

theorem half_line {T t a M δ : ℝ} (hT : 0 ≤ T)
    (hd : 0 < δ) (hm : |a| ≤ M) (gap : δ*T ≤ |t-a*T|) :
    δ/(1+M+δ) * (T+|t|) ≤ |t-a*T| := by
  have hp := (abs_nonneg _).trans hm
  have ha : |t| ≤ |t-a*T| + M*T := by
    calc
      |t| = |t-a*T + a*T| := by rw [sub_add_cancel]
      _ ≤ _ := (abs_add_le _ _).trans (add_le_add le_rfl (by
        rw [abs_mul,abs_of_nonneg hT]
        exact mul_le_mul_of_nonneg_right hm hT))
  rw [div_mul_eq_mul_div, div_le_iff₀ (by positivity : 0 < 1+M+δ)]
  linarith [mul_le_mul_of_nonneg_left gap hp,mul_le_mul_of_nonneg_left ha hd.le]

-- The spectator has greater radius in the two-cluster rest frame.
theorem outer_mass {m w q : ℝ} (hm : 0 < m) (hw : m < w) :
    √(m^2+q^2) < √(w^2+q^2) := by
  apply Real.sqrt_lt_sqrt (by positivity)
  nlinarith

theorem margin {w q E₀ e : ℝ} (hq : 0 < q) (hw : 0 < w)
    (he : 0 < e) (h : e < E₀) :
    0 < (q/w)*(E₀/e-1) ∧ E₀/w*(q/e)-q/w = (q/w)*(E₀/e-1) := by
  exact ⟨mul_pos (div_pos hq hw) (sub_pos.mpr ((one_lt_div he).mpr h)),by ring⟩

-- The radii may come from unrelated spatial orientations. Separate time
-- slices and extra shells of width εT are allowed simultaneously.
theorem spacelike {F : Type*} [NormedAddCommGroup F] {T ε d r t s : ℝ} {x y : F}
    (hT : 0 < T) (he : 0 < ε) (hd : 16*ε < d)
    (time : |t-s| ≤ 2*ε*T)
    (inner : ‖x‖ ≤ (r+3*ε)*T) (outer : (r+d-3*ε)*T ≤ ‖y‖) :
    |t-s| + 8*ε*T < ‖y-x‖ := by
  have pos : 0 < ε*T := mul_pos he hT
  linarith only [time, inner, outer, norm_sub_norm_le y x,
    mul_lt_mul_of_pos_right hd hT, pos]

theorem time_slices {T γ ε s t : ℝ} (ht : |t-γ*T| ≤ ε*T)
    (hs : |s-γ*T| ≤ ε*T) : |t-s| ≤ 2*ε*T := by
  obtain ⟨a,b⟩ := abs_le.mp ht
  obtain ⟨c,d⟩ := abs_le.mp hs
  exact abs_le.mpr ⟨by linarith,by linarith⟩

theorem speed {m : ℝ} (hm : 0 < m) (p : E) : ‖vel m p‖ < 1 := by
  have a : 0 < energy m p := by unfold energy; positivity
  rw [vel,norm_smul,Real.norm_eq_abs,abs_inv,abs_of_pos a,inv_mul_eq_div,
    div_lt_one a]
  exact (Real.lt_sqrt (norm_nonneg _)).mpr (by nlinarith)

theorem inner_radius {V v : E} {r γ ε T a t : ℝ}
    (hT : 0 ≤ T) (ha : 0 ≤ a) (hv : ‖v‖ ≤ 1)
    (window : |a-γ| ≤ ε/2) (axis : a*‖V‖ ≤ r+ε/2)
    (ht : |t-γ*T| ≤ ε*T) :
    ‖center V v a t T‖ ≤ (r+2*ε)*T := by
  have gap : |t-a*T| ≤ ε*T + (ε/2)*T := by
    obtain ⟨l,h⟩ := abs_le.mp window
    obtain ⟨lt,gt⟩ := abs_le.mp ht
    exact abs_le.mpr ⟨by linarith [mul_le_mul_of_nonneg_right h hT],
      by linarith [mul_le_mul_of_nonneg_right l hT]⟩
  unfold center
  apply (norm_add_le _ _).trans
  rw [norm_smul,norm_smul,Real.norm_eq_abs,Real.norm_eq_abs,
    abs_of_nonneg (mul_nonneg ha hT)]
  linarith [mul_le_mul_of_nonneg_right axis hT,
    mul_le_of_le_one_right (abs_nonneg (t-a*T)) hv]

theorem outer_radius {v : E} {r d γ ε T s : ℝ} (hT : 0 ≤ T) (hv : ‖v‖ ≤ 1)
    (axis : r+d-ε ≤ γ*‖v‖) (hs : |s-γ*T| ≤ ε*T) :
    (r+d-2*ε)*T ≤ ‖s • v‖ := by
  rw [norm_smul,Real.norm_eq_abs]
  have h : γ*T-|s| ≤ ε*T := by linarith [neg_le_abs (s-γ*T),le_abs_self s]
  have pos := (abs_nonneg _).trans hs
  have t := mul_le_mul_of_nonneg_right h (norm_nonneg v)
  linarith [mul_le_mul_of_nonneg_right axis hT,mul_le_of_le_one_right pos hv]

theorem shells {v V u x y : E} {r d γ ε T a t s : ℝ}
    (hT : 0 < T) (he : 0 < ε) (hd : 16*ε < d)
    (ha : 0 ≤ a) (hv : ‖v‖ ≤ 1) (hu : ‖u‖ ≤ 1)
    (window : |a-γ| ≤ ε/2) (inside : a*‖V‖ ≤ r+ε/2)
    (outside : r+d-ε ≤ γ*‖u‖)
    (ht : |t-γ*T| ≤ ε*T) (hs : |s-γ*T| ≤ ε*T)
    (hx : ‖x-center V v a t T‖ ≤ ε*T) (hy : ‖s • u-y‖ ≤ ε*T) :
    |t-s| + 8*ε*T < ‖y-x‖ := by
  apply spacelike hT he hd (time_slices ht hs) (r := r)
  · linarith [inner_radius hT.le ha hv window inside ht,
      norm_sub_norm_le x (center V v a t T)]
  · linarith [outer_radius hT.le hu outside hs,norm_sub_norm_le (s • u) y]

-- Gradient of the active cluster mass under one on-shell variation.
theorem mass_phase {m : ℝ} (hm : 0 < m) {p P : ℝ → E} {d : E}
    (hp : HasDerivAt p d 0) (hP : HasDerivAt P d 0) {W : ℝ → ℝ}
    (hW : HasDerivAt W ⟪d,vel m (p 0)⟫ 0)
    (timelike : 0 < W 0^2 - ‖P 0‖^2) :
    HasDerivAt (fun t => √(W t^2 - ‖P t‖^2))
      (⟪d,W 0 • vel m (p 0) - P 0⟫ / √(W 0^2 - ‖P 0‖^2)) 0 ∧
    HasDerivAt (fun t => W t - energy m (p t)) 0 0 := by
  constructor
  · have h := ((hW.pow 2).sub hP.norm_sq).sqrt timelike.ne'
    convert h using 1
    rw [inner_sub_right,real_inner_smul_right,real_inner_comm (P 0) d]
    simp only [Nat.cast_ofNat,Nat.reduceSub,pow_one,Pi.sub_apply,Pi.pow_apply]
    ring
  · simpa using! hW.sub (shell hm hp)

theorem central_time (Q v : E) (W w t T : ℝ) (hW : W ≠ 0) :
    t • v - T • (w⁻¹ • (W • v-Q)) =
      center (W⁻¹ • Q) v (W/w) t T := by
  have h : W/w*T*W⁻¹ = T*w⁻¹ := by
    rw [div_eq_mul_inv]
    calc
      _ = (T*w⁻¹)*(W*W⁻¹) := by ring
      _ = _ := by rw [mul_inv_cancel₀ hW,mul_one]
  unfold center
  rw [smul_smul (W/w*T),h,div_eq_mul_inv]
  module

theorem uniform_spectator {A : Type*} [TopologicalSpace A] {K : Set A}
    {s u V : A → E} {a : A → ℝ}
    (hk : IsCompact K) (ne : K.Nonempty)
    (hs : ContinuousOn s K) (hu : ContinuousOn u K)
    (hv : ContinuousOn V K) (ha : ContinuousOn a K)
    (nonzero : ∀ k ∈ K, a k ≠ 0)
    (rank : ∀ k ∈ K, Rank (s k-u k) (s k-V k)) :
    ∃ c : ℝ, 0 < c ∧ ∀ k ∈ K, ∀ t T : ℝ,
      c * (|t|+|T|) ≤ ‖t • s k - center (V k) (u k) (a k) t T‖ := by
  obtain ⟨c,hc,sep⟩ := uniform hk ne (hs.sub hu)
    (ha.smul ((hs.sub hv).sub (hs.sub hu)))
    (fun k h => shear_rank (nonzero k h) (rank k h))
  refine ⟨c,hc,?_⟩
  intro k h t T
  rw [separation]
  exact sep k h t T

-- A witness d may be chosen separately for each pair and configuration.
-- No continuous choice of transverse directions is assumed.
theorem uniform_reference {A : Type*} [TopologicalSpace A] {K : Set A}
    {u g : A → E} (hk : IsCompact K) (ne : K.Nonempty)
    (hu : ContinuousOn u K) (hg : ContinuousOn g K)
    (nv : ∀ k ∈ K, u k ≠ 0)
    (transv : ∀ k ∈ K, ∃ d : E, ⟪d,u k⟫ = 0 ∧ ⟪d,g k⟫ ≠ 0) :
    ∃ c : ℝ, 0 < c ∧ ∀ k ∈ K, ∀ t L : ℝ,
      c * (|t|+|L|) ≤ ‖t • u k - L • g k‖ := by
  have rank : ∀ k ∈ K, Rank (u k) (g k) := by
    intro k h
    obtain ⟨d,l,r⟩ := transv k h
    exact transverse (nv k h) l r
  obtain ⟨c,hc,bound⟩ := uniform hk ne hu hg rank
  refine ⟨c,hc,?_⟩
  intro k h t L
  simpa only [abs_neg,neg_smul,sub_eq_add_neg] using bound k h t (-L)

theorem uniform_pair {T t a M ε γ r : ℝ} {u v : E}
    (V : E) (hT : 0 ≤ T) (he : 0 < ε) (hr : 0 < r)
    (window : |a-γ| ≤ ε/2) (hm : |a| ≤ M)
    (region : t ≤ (γ-ε)*T ∨ (γ+ε)*T ≤ t)
    (distinct : r ≤ ‖u-v‖) :
    0 < ε/2/(1+M+ε/2)*r ∧
    ε/2/(1+M+ε/2)*r * (T+|t|) ≤ ‖center V u a t T - center V v a t T‖ := by
  have m := (abs_nonneg _).trans hm
  have g := half_line hT (show 0 < ε/2 by positivity) hm (exterior hT window region)
  refine ⟨by positivity,?_⟩
  rw [cluster_gap,mul_right_comm]
  exact mul_le_mul g distinct hr.le (abs_nonneg _)

end
end Geometry

#print axioms Geometry.transverse
#print axioms Geometry.rim_compact
#print axioms Geometry.normalized
#print axioms Geometry.uniform
#print axioms Geometry.shell
#print axioms Geometry.total_rest
#print axioms Geometry.variation
#print axioms Geometry.energy_sum
#print axioms Geometry.displacement
#print axioms Geometry.full_rank
#print axioms Geometry.shear_rank
#print axioms Geometry.separation
#print axioms Geometry.cluster_gap
#print axioms Geometry.exterior
#print axioms Geometry.half_line
#print axioms Geometry.outer_mass
#print axioms Geometry.margin
#print axioms Geometry.spacelike
#print axioms Geometry.time_slices
#print axioms Geometry.speed
#print axioms Geometry.inner_radius
#print axioms Geometry.outer_radius
#print axioms Geometry.shells
#print axioms Geometry.mass_phase
#print axioms Geometry.central_time
#print axioms Geometry.uniform_spectator
#print axioms Geometry.uniform_reference
#print axioms Geometry.uniform_pair

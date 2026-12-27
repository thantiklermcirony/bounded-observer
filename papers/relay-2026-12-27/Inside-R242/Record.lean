import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity

open Filter Topology
namespace Record242
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000


/-- F is static collinear energy. G is the mean of two opposite
 transverse tilts. Its first limit is taken at a regular material plane. -/
theorem compression_forces_flat
    (F : ℝ → ℝ → ℝ) (G : ℝ → ℝ → ℝ → ℝ) (b : ℝ)
    (cont : ∀ q l : ℝ, 0 < l → ContinuousAt (fun z => F z q) l)
    (mix : ∀ l e r y : ℝ, 0 < l → 0 < e → 0 < r → r < 1 →
      F ((1-r)*l + r*e) (r*y) ≤ (1-r)*F l 0 + r*F e y)
    (mid : ∀ l q : ℝ, 0 < l → F l 0 ≤ (F l q + F l (-q))/2)
    (tilt : ∀ e s y : ℝ, 0 < e → 0 < s → F e y ≤ G e s y)
    (regular : ∀ s y : ℝ, 0 < s → ContinuousAt (fun e => G e s y) 0)
    (aligned : ∀ y : ℝ, Tendsto (fun s => G 0 s y) (𝓝[>] 0) (𝓝 b))
    (l q : ℝ) (hl : 0 < l) : F l q = F l 0 := by
  have upper : ∀ x : ℝ, F l x ≤ F l 0 := by
    intro x
    have first : ∀ r y s : ℝ, 0 < r → 0 < s → r < 1 →
        F ((1-r)*l) (r*y) ≤ (1-r)*F l 0 + r*G 0 s y := by
      intro r y s hr hs hb
      have hf : Tendsto (fun e => F ((1-r)*l + r*e) (r*y)) (𝓝[>] 0)
          (𝓝 (F ((1-r)*l) (r*y))) := by
        have h : ContinuousAt (fun e : ℝ => (1-r)*l+r*e) 0 := by fun_prop
        have h' : Tendsto (fun e : ℝ => (1-r)*l+r*e) (𝓝[>] 0) (𝓝 ((1-r)*l)) := by
          simpa using (h.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0)))
        exact (cont (r*y) _ (mul_pos (sub_pos.mpr hb) hl)).tendsto.comp h'
      have hg : Tendsto (fun e => (1-r)*F l 0 + r*G e s y) (𝓝[>] 0)
          (𝓝 ((1-r)*F l 0 + r*G 0 s y)) :=
        tendsto_const_nhds.add (tendsto_const_nhds.mul
          ((regular s y hs).tendsto.mono_left nhdsWithin_le_nhds))
      apply le_of_tendsto_of_tendsto hf hg
      filter_upwards [self_mem_nhdsWithin] with e he
      exact (mix l e r y hl he hr hb).trans
        (add_le_add_right (mul_le_mul_of_nonneg_left (tilt e s y he hs) hr.le) _)
    have second : ∀ r : ℝ, 0 < r → r < 1 →
        F ((1-r)*l) x ≤ (1-r)*F l 0 + r*b := by
      intro r hr hb
      have g := (tendsto_const_nhds (x:=(1-r)*F l 0)).add
        ((tendsto_const_nhds (x:=r)).mul (aligned (x/r)))
      apply ge_of_tendsto g
      filter_upwards [self_mem_nhdsWithin] with s hs
      simpa only [mul_div_cancel₀ x hr.ne'] using first r (x/r) s hr hs hb
    have hf : Tendsto (fun r => F ((1-r)*l) x) (𝓝[>] 0) (𝓝 (F l x)) := by
      have h : ContinuousAt (fun r : ℝ => (1-r)*l) 0 := by fun_prop
      have h' : Tendsto (fun r : ℝ => (1-r)*l) (𝓝[>] 0) (𝓝 l) := by
        simpa using (h.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0)))
      exact (cont x l hl).tendsto.comp h'
    have hg : Tendsto (fun r : ℝ => (1-r)*F l 0 + r*b) (𝓝[>] 0) (𝓝 (F l 0)) := by
      have h : ContinuousAt (fun r : ℝ => (1-r)*F l 0 + r*b) 0 := by fun_prop
      simpa using (h.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0)))
    apply le_of_tendsto_of_tendsto hf hg
    have h1 : Set.Iio (1:ℝ) ∈ 𝓝[>] (0:ℝ) :=
      mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds (by norm_num))
    filter_upwards [self_mem_nhdsWithin,h1] with r hr hr'
    exact second r hr hr'
  exact le_antisymm (upper q) (by linarith [upper (-q),mid l q hl])

/-- Concavity across both signed signal biases at an affine vacuum
selects the same chord for the tangent response. -/
theorem bias_chord (f g h : ℝ → ℝ) (a b c r : ℝ)
    (df : HasDerivAt f a 0) (dg : HasDerivAt g b 0) (dh : HasDerivAt h c 0)
    (base : h 0 = (1-r)*f 0 + r*g 0)
    (test : ∀ᶠ q in 𝓝 (0:ℝ), (1-r)*f q + r*g q ≤ h q) :
    c = (1-r)*a+r*b := by
  have peak : IsLocalMax (fun q => (1-r)*f q+r*g q-h q) 0 := by
    filter_upwards [test] with q hq
    show (1-r)*f q + r*g q-h q ≤ (1-r)*f 0+r*g 0-h 0
    linarith
  have eq := peak.hasDerivAt_eq_zero (((df.const_mul (1-r)).add (dg.const_mul r)).sub dh)
  linarith

theorem response_affine (h : ℝ → ℝ) (norm : h 1 = 1)
    (chord : ∀ x y r : ℝ, 0 < x → 0 < y → 0 < r → r < 1 →
        h ((1-r)*x+r*y)=(1-r)*h x+r*h y)
    (z : ℝ) (hz : 0 < z) : h z = (2-h 2) + (h 2-1)*z := by
  rcases lt_trichotomy z 1 with h1|h1|h1
  · let r := (1-z)/(2-z)
    have p : 0 < 2-z := by linarith
    have hr : 0 < r := div_pos (by linarith) p
    have hr1 : r < 1 := (div_lt_one p).mpr (by linarith)
    have q := chord z 2 r hz (by norm_num) hr hr1
    have e : (1-r)*z+r*2=1 := by unfold r; field_simp; ring
    rw [e,norm] at q
    unfold r at q
    field_simp at q
    linarith
  · rw [h1,norm]
    ring
  · rcases lt_trichotomy z 2 with h2|h2|h2
    · have q := chord 1 2 (z-1) (by norm_num) (by norm_num) (by linarith) (by linarith)
      rw [show (1-(z-1))*1+(z-1)*2=z by ring,norm] at q
      linarith
    · rw [h2]
      ring
    · let r := 1/(z-1)
      have p : 0 < z-1 := by linarith
      have hr : 0 < r := div_pos (by norm_num) p
      have hr1 : r < 1 := (div_lt_one p).mpr (by linarith)
      have q := chord 1 z r (by norm_num) hz hr hr1
      have e : (1-r)*1+r*z=2 := by unfold r; field_simp; ring
      rw [e,norm] at q
      unfold r at q
      field_simp at q
      linarith

/-- The energy is convex along a positive-density half-line on which
the vacuum energy has already been subtracted. -/
theorem density_monotone (D : ℝ → ℝ → ℝ)
    (continuity : ∀ b q, 0 < b → ContinuousAt (D b) q)
    (mix : ∀ a b r x, 0 < a → 0 < b → 0 < r → r < 1 →
      D ((1-r)*a+r*b) ((1-r)*x) ≤ (1-r)*D a x)
    (a c q : ℝ) (ha : 0 < a) (hac : a < c) : D c q ≤ D a q := by
  have near : ∀ r : ℝ, 0 < r → r < 1 → D c q ≤ (1-r)*D a (q/(1-r)) := by
    intro r hr hr1
    let b := a+(c-a)/r
    have hb : 0 < b := add_pos ha (div_pos (sub_pos.mpr hac) hr)
    have h := mix a b r (q/(1-r)) ha hb hr hr1
    have e : (1-r)*a+r*b=c := by unfold b; field_simp; ring
    rw [e,mul_div_cancel₀ _ (by linarith)] at h
    exact h
  have p : ContinuousAt (fun r : ℝ => q/(1-r)) 0 := by fun_prop (disch:=norm_num)
  have c1 : ContinuousAt (fun r : ℝ => D a (q/(1-r))) 0 := by
    have ct : ContinuousAt (D a) (q/(1-(0:ℝ))) := continuity _ _ ha
    exact ct.tendsto.comp p.tendsto
  have g : ContinuousAt (fun r : ℝ => (1-r)*D a (q/(1-r))) 0 :=
    (continuousAt_const.sub continuousAt_id).mul c1
  have lim : Tendsto (fun r => (1-r)*D a (q/(1-r))) (𝓝[>] (0:ℝ)) (𝓝 (D a q)) := by
    simpa using g.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0))
  apply ge_of_tendsto lim
  have sm : Set.Iio (1:ℝ) ∈ 𝓝[>] (0:ℝ) :=
    mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds (by norm_num))
  filter_upwards [self_mem_nhdsWithin,sm] with r hr hr'
  exact near r hr hr'

theorem speed_bound (D : ℝ → ℝ → ℝ) (g : ℝ → ℝ) (α : ℝ)
    (down : ∀ a c q, 0 < a → a < c → D c q ≤ D a q)
    (stiff : ∀ b, 0 < b → Tendsto (fun q => 2*D b q / q^2) (𝓝[>] 0) (𝓝 (g b)))
    (causal : ∀ b, 0 < b → g b ≤ α+(1-α)*b) : g 1 ≤ α := by
  have hl : Tendsto (fun b : ℝ => α+(1-α)*b) (𝓝[>] 0) (𝓝 α) := by
    have h : ContinuousAt (fun b : ℝ => α+(1-α)*b) 0 := by fun_prop
    simpa using h.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0))
  apply ge_of_tendsto hl
  have sm : Set.Iio (1:ℝ) ∈ 𝓝[>] (0:ℝ) :=
    mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds (by norm_num))
  filter_upwards [self_mem_nhdsWithin,sm] with b hb hb'
  apply le_trans _ (causal b hb)
  apply le_of_tendsto_of_tendsto (stiff 1 one_pos) (stiff b hb)
  exact Eventually.of_forall fun q => div_le_div_of_nonneg_right
    (mul_le_mul_of_nonneg_left (down b 1 q hb hb') (by norm_num)) (sq_nonneg _)


theorem phase_cost (H α v f s : ℝ)
    (speed : v ≤ α) (delay : 4*H*f=1-v) (exchange : 8*H*s=α-v) :
    0 ≤ 8*H*s ∧ 4*H*f-8*H*s=1-α ∧ (s=0 → α=v) := by
  refine ⟨by linarith,by linarith,?_⟩
  intro h
  rw [h] at exchange
  linarith

theorem hyperbolic_limit (p u v : ℝ)
    (hp : 0 ≤ p) (hu : 0 ≤ u) (hv : 0 ≤ v)
    (stiff : p * (1+u) * (1+v) < 1)
    (grow : 1 ≤ p) : False := by
  nlinarith [mul_le_mul_of_nonneg_right
    (show 1 ≤ p*(1+u) by nlinarith) (show 0 ≤ 1+v by linarith)]

theorem equal_speeds (η a T : ℝ) (h : 0 < a+T)
    (zero : η*(a+T)-T=0) : 1-η=a/(a+T) := by
  apply (eq_div_iff h.ne').mpr
  linarith

theorem two_cut (d n : ℝ) :
    ((-d/2)^2+(-d/2)^2) - ((-n/2)*(n/2)+(n/2)*(-n/2)) =
    (d^2+n^2)/2 := by ring

theorem weak_conversion (p c k e : ℝ)
    (cal : p = (c^2+k^2)/2) (production : e ≥ 0) :
    c^2 ≤ 2*(p+e) := by nlinarith [sq_nonneg k]

theorem angle_bound (a r s : ℝ)
    (h : a ≤ 1) :
    a * (r^2+s^2) ≤ r^2+s^2 - 2*(1-a)*r*s := by
  nlinarith [mul_nonneg (sub_nonneg.mpr h) (sq_nonneg (r-s))]

def weight (l A : ℝ) := 1-l+l*A
def beta (l A : ℝ) := l*A/weight l A

theorem weight_pos (l A : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A) :
    0 < weight l A := add_pos (sub_pos.mpr q) (mul_pos p r)

theorem beta_range (l A : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A) :
    0 < beta l A ∧ beta l A < 1 := by
  have b := weight_pos l A p q r
  exact ⟨div_pos (mul_pos p r) b,(div_lt_one b).mpr (by unfold weight; linarith)⟩

theorem area_derivative (l A : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A) :
    HasDerivAt (beta l) (beta l A*(1-beta l A)/A) A := by
  have b := (weight_pos l A p q r).ne'
  have d := (hasDerivAt_id' A).const_mul l
  apply (d.div (d.const_add (1-l)) b).congr_deriv
  unfold beta weight
  unfold weight at b
  field_simp
 
theorem clock_value (l A H K Z : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A)
    (h : 0 < H) (k : 0 < K) :
    let B := weight l A
    let v := beta l A
    let Us := -l*K*H/B+l^2*A*Z/B^2
    let Ur := 3*(K*H-Z)/A;
    -(Us+v^2*Ur/3)/(K*H/A) = v*(1-v) := by
  have b := (weight_pos l A p q r).ne'
  dsimp [beta]
  field_simp
  ring

theorem vertex_value (l A H : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A)
    (h : 0 < H) :
    let B := weight l A
    let d := (1-l)/(B*H)
    let e := (1-l)/(B*H^2)
    H^2*(e-d^2) = beta l A*(1-beta l A) := by
  have b := (weight_pos l A p q r).ne'
  dsimp [beta]
  field_simp
  unfold weight
  ring

/-- Reading a collision coefficient requires the stated scattering limit.
  The applications to tree amplitudes and geometry are conditional. -/
theorem three_readings (l A H K Z : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A)
    (h : 0 < H) (k : 0 < K)
    (P : ℝ → ℝ)
    (count : Tendsto (fun x => P x/x^4) (𝓝[>] 0)
      (𝓝 (((H^2*((1-l)/(weight l A*H^2)-((1-l)/(weight l A*H))^2))/(24*Real.pi))^2))) :
    let B := weight l A
    let Us := -l*K*H/B+l^2*A*Z/B^2
    let Ur := 3*(K*H-Z)/A
    let z := -(Us+(beta l A)^2*Ur/3)/(K*H/A)
    A*deriv (beta l) A=z ∧
    Tendsto (fun x => 24*Real.pi * Real.sqrt (P x/x^4)) (𝓝[>] 0) (𝓝 z) ∧
    0 < z ∧ z ≤ 1/4 := by
  have cv := clock_value l A H K Z p q r h k
  have vv := vertex_value l A H p q r h
  dsimp only at cv vv ⊢
  rw [cv,(area_derivative l A p q r).deriv,mul_div_cancel₀ _ r.ne']
  rw [vv] at count
  obtain ⟨v0,v1⟩ := beta_range l A p q r
  have u := mul_pos v0 (sub_pos.mpr v1)
  have w : 0 < 24*Real.pi := by positivity
  refine ⟨rfl,?_,u,by nlinarith [sq_nonneg (beta l A-1/2)]⟩
  have g := (tendsto_const_nhds (x:=24*Real.pi)).mul count.sqrt
  rw [Real.sqrt_sq (div_pos u w).le,mul_div_cancel₀ _ w.ne'] at g
  exact g

def row (p x : ℝ) := x/(1-p+p*x)

/-- Cross-multiplied monotonicity of predicted signal ratios. -/
theorem earlier_later (a b p q : ℝ) (ha : 0 < a) (hb : a < b)
    (hp : 0 < p) (pq : p < q) (hq : q < 1) :
    row q b * row p a < row p b * row q a := by
  have bp := weight_pos p b hp (pq.trans hq) (ha.trans hb)
  have bq := weight_pos q b (hp.trans pq) hq (ha.trans hb)
  have ap := weight_pos p a hp (pq.trans hq) ha
  have aq := weight_pos q a (hp.trans pq) hq ha
  unfold weight at bp bq ap aq
  unfold row
  rw [div_mul_div_comm,div_mul_div_comm]
  exact div_lt_div_of_pos_left (mul_pos (ha.trans hb) ha) (mul_pos bp aq)
    (by nlinarith [mul_pos (sub_pos.mpr hb) (sub_pos.mpr pq)])

theorem interval_order (gi gj wi wj c vi vj : ℝ) (down : gi ≤ gj)
    (p : 0 < wi) (q : 0 < wj) (hc : 0 < c) (hi : 0 < vi)
    (i : vi*c = gi*wi) (j : vj*c = gj*wj) : wj/wi ≤ vj/vi := by
  apply (div_le_div_iff₀ p hi).mpr
  apply (mul_le_mul_iff_right₀ hc).mp
  calc
    c * (wj * vi) = wj*wi*gi := by linear_combination wj*i
    _ ≤ wj*wi*gj := mul_le_mul_of_nonneg_left down (mul_pos q p).le
    _ = c*(vj*wi) := by linear_combination -wi*j

theorem reference_change (l A x : ℝ) (p : 0 < l) (q : l < 1) (r : 0 < A)
    (hx : 0 < x) : beta l (A*x) = beta l A * row (beta l A) x := by
  obtain ⟨h1,h2⟩ := beta_range l A p q r
  have h := weight_pos (beta l A) x h1 h2 hx
  have ha := weight_pos l A p q r
  have hb := weight_pos l (A*x) p q (mul_pos r hx)
  unfold weight at h
  unfold row
  rw [← mul_div_assoc]
  apply (eq_div_iff h.ne').mpr
  unfold beta
  field_simp
  unfold weight
  ring

theorem regulation_cost (lambda area h : ℝ)
    (p : 0 < lambda) (q : lambda < 1) (r : 0 < area)
    (v : h = beta lambda area) : 0 < h*(1-h) ∧ (h*(1-h)=1/4 ↔ h=1/2) := by
  obtain ⟨h1,h2⟩ := beta_range lambda area p q r
  rw [v]
  refine ⟨mul_pos h1 (sub_pos.mpr h2), ?_⟩
  constructor
  · intro eq
    have g : (beta lambda area - 1/2)^2 = 0 := by nlinarith
    exact sub_eq_zero.mp (sq_eq_zero_iff.mp g)
  · intro e
    rw [e]
    norm_num

/-- Equality of arithmetic and harmonic squared speeds selects all
 active speeds at once, for any finite number of positive blocks. -/
theorem common_speeds {ι : Type} (s : Finset ι) (p r : ι → ℝ) (h : ℝ)
    (hp : ∀ i ∈ s, 0 < p i) (hr : ∀ i ∈ s, 0 < r i)
    (mass : ∑ i ∈ s, p i = 1)
    (arithmetic : ∑ i ∈ s, p i * r i = h)
    (harmonic : h * ∑ i ∈ s, p i / r i = 1) :
    ∀ i ∈ s, r i = h := by
  let f := fun i => p i*(r i-h)^2 / r i
  have pos : ∀ i ∈ s, 0 ≤ f i := by
    intro i hi
    exact div_nonneg (mul_nonneg (hp i hi).le (sq_nonneg _)) (hr i hi).le
  have zero : ∑ i ∈ s, f i = 0 := by
    calc
      ∑ i ∈ s, f i = ∑ i ∈ s, (p i*r i-2*h*p i+h^2*(p i/r i)) := by
        apply Finset.sum_congr rfl
        intro i hi
        have ri := hr i hi
        dsimp [f]
        field_simp
        ring
      _ = 0 := by
        rw [Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum,
            ← Finset.mul_sum,arithmetic,mass]
        linear_combination h * harmonic
  intro i hi
  have v := (Finset.sum_eq_zero_iff_of_nonneg pos).mp zero i hi
  have z := (div_eq_zero_iff.mp v).resolve_right (hr i hi).ne'
  exact sub_eq_zero.mp (sq_eq_zero_iff.mp ((mul_eq_zero.mp z).resolve_left (hp i hi).ne'))

theorem selected_tension (E Z D r : ℝ) (h : 0 < D+Z)
    (p : r < 1) (wave : r=(D-E)/(D+Z)) :
    D=(E+r*Z)/(1-r) := by
  apply (eq_div_iff (sub_pos.mpr p).ne').mpr
  have eq := (eq_div_iff h.ne').mp wave
  linear_combination -eq

/-- A repeatable response seen through one reversible change of scale. -/
theorem gain_ceiling (F : ℝ → ℝ) (r k B : ℝ)
    (rp : 0 < r) (p : 0 < F 1) (bd : ∀ x : ℝ, 0 < x → F x ≤ B)
    (step : ∀ x : ℝ, 0 < x → F (r*x)=k*F x) : k ≤ 1 := by
  by_contra! over
  obtain ⟨n,hn⟩ := pow_unbounded_of_one_lt (B/F 1) over
  have it : ∀ m : ℕ, F (r^m) = k^m*F 1 := by
    intro m
    induction m with
    | zero => simp
    | succ j ih =>
      rw [pow_succ',step _ (pow_pos rp j),ih,pow_succ',mul_assoc]
  have bad := (div_lt_iff₀ p).mp hn
  rw [← it] at bad
  exact bad.not_ge (bd _ (pow_pos rp n))

theorem fixed_scale (F : ℝ → ℝ) (r k B : ℝ)
    (rp : 0 < r) (kp : 0 < k) (p : 0 < F 1)
    (bd : ∀ x : ℝ, 0 < x → F x ≤ B)
    (step : ∀ x : ℝ, 0 < x → F (r*x)=k*F x) : k = 1 := by
  have rev : ∀ x : ℝ, 0 < x → F (r⁻¹*x)= k⁻¹*F x := by
    intro x hx
    have h := step _ (mul_pos (inv_pos.mpr rp) hx)
    rw [mul_inv_cancel_left₀ rp.ne'] at h
    rw [h,inv_mul_cancel_left₀ kp.ne']
  have lower := gain_ceiling F r⁻¹ k⁻¹ B (inv_pos.mpr rp) p bd rev
  exact le_antisymm (gain_ceiling F r k B rp p bd step) ((inv_le_one₀ kp).mp lower)

theorem one_scale_rigidity (D G : ℝ → ℝ) (r k B u v : ℝ)
    (rp : 0 < r) (rs : r < 1) (kp : 0 < k) (p : 0 < D 1) (up : 0 < u)
    (bd : ∀ x : ℝ, 0 < x → D x ≤ B)
    (step : ∀ x : ℝ, 0 < x → D (r*x)=k*D x)
    (stiff : ∀ x : ℝ, 0 < x → G x = (u+v*x)*D x/(1+x*D x))
    (order : ∀ a b, 0 < a → a ≤ b → G a ≤ G b) :
    k=1 ∧ ∀ x : ℝ, 0 < x → D x = D 1 := by
  have ke := fixed_scale D r k B rp kp p bd step
  have it : ∀ a : ℝ, 0 < a → ∀ m : ℕ, D (r^m*a) = D a := by
    intro a ha m
    induction m with
    | zero => simp
    | succ n ih =>
      rw [pow_succ',mul_assoc,step _ (mul_pos (pow_pos rp n) ha),ih,ke,one_mul]
  have lim : ∀ a : ℝ, 0 < a → Tendsto (fun n : ℕ => G (r^n*a)) atTop (𝓝 (u*D a)) := by
    intro a ha
    have z : Tendsto (fun n : ℕ => r^n*a) atTop (𝓝 0) := by
      simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one rp.le rs).mul_const a
    have h : ContinuousAt (fun t => (u+v*t)*D a/(1+t*D a)) (0:ℝ) := by
      fun_prop (disch:=simp)
    have eq : (fun n : ℕ => G (r^n*a)) =
        (fun t => (u+v*t)*D a/(1+t*D a)) ∘ (fun n : ℕ => r^n*a) := by
      funext n
      rw [stiff _ (mul_pos (pow_pos rp n) ha),it a ha n]
      rfl
    rw [eq]
    simpa using h.tendsto.comp z
  have all : ∀ a b, 0 < a → 0 < b → D a ≤ D b := by
    intro a b ha hb
    obtain ⟨m,hm⟩ := exists_pow_lt_of_lt_one (div_pos hb ha) rs
    have lt := (lt_div_iff₀ ha).mp hm
    have h := le_of_tendsto_of_tendsto (lim _ (mul_pos (pow_pos rp m) ha)) (lim b hb)
      (Eventually.of_forall fun n => order _ _
        (mul_pos (pow_pos rp n) (mul_pos (pow_pos rp m) ha))
        (mul_le_mul_of_nonneg_left lt.le (pow_pos rp n).le))
    rw [it a ha m] at h
    exact (mul_le_mul_iff_right₀ up).mp h
  exact ⟨ke,fun x hx => le_antisymm (all x 1 hx one_pos) (all 1 x one_pos hx)⟩

/-- A single positive reading rules out any blind density. -/
theorem no_blind_density (g : ℝ → ℝ)
    (mix : ∀ a b r x y : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      g ((1-r)*a+r*b)*((1-r)*x+r*y)^2 ≤ (1-r)*(g a*x^2)+r*(g b*y^2))
    (a t : ℝ) (ha : 0 < a) (ht : 0 < t) (ga : 0 < g a) : 0 < g t := by
  by_contra! bad
  let r := a/(2*(a+t))
  have hr : 0 < r := div_pos ha (by linarith)
  have hs : r < 1 := (div_lt_one (by linarith : 0 < 2*(a+t))).mpr (by linarith)
  have hrt : r*t < a := by
    unfold r
    rw [div_mul_eq_mul_div]
    apply (div_lt_iff₀ (by linarith : 0 < 2*(a+t))).mpr
    nlinarith
  let z := (a-r*t)/(1-r)
  have hz : 0 < z := div_pos (by linarith) (by linarith)
  have e : (1-r)*z+r*t=a := by
    unfold z
    rw [mul_div_cancel₀ _ (by linarith : 1-r ≠ 0)]
    ring
  have m := mix z t r 0 1 hz ht hr hs
  rw [e] at m
  simp only [zero_pow (by decide : 2 ≠ 0),mul_zero,zero_add,mul_one,one_pow] at m
  exact (mul_pos ga (pow_pos hr 2)).not_ge (m.trans (mul_nonpos_of_nonneg_of_nonpos hr.le bad))

/-- A common spatial test at two optimally chosen slopes. -/
theorem reciprocal_chord (g : ℝ → ℝ)
    (mix : ∀ a b r x y : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      g ((1-r)*a+r*b)*((1-r)*x+r*y)^2 ≤ (1-r)*(g a*x^2)+r*(g b*y^2))
    (pos : ∀ b, 0 < b → 0 < g b)
    (a b r : ℝ) (ha : 0 < a) (hb : 0 < b) (hr : 0 < r) (hs : r < 1) :
    (1-r)*(1/g a)+r*(1/g b) ≤ 1/g ((1-r)*a+r*b) := by
  have g1 := pos a ha
  have g2 := pos b hb
  have p := sub_pos.mpr hs
  have g3 := pos _ (add_pos (mul_pos p ha) (mul_pos hr hb))
  let w := (1-r)*(1/g a)+r*(1/g b)
  have wp : 0 < w := by unfold w; positivity
  have m := mix a b r (1/g a) (1/g b) ha hb hr hs
  rw [show g a * (1/g a)^2 = 1/g a by field_simp,
      show g b * (1/g b)^2 = 1/g b by field_simp] at m
  change g _ * w^2 ≤ w at m
  apply (le_div_iff₀ g3).mpr
  apply (mul_le_mul_iff_left₀ wp).mp
  rw [one_mul]
  convert m using 1
  ring

/-- Reverse order after division by density. -/
theorem excess_bound (E : ℝ → ℝ)
    (nn : ∀ a, 0 < a → 0 ≤ E a)
    (chord : ∀ a b r : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      (1-r)*E a+r*E b ≤ E ((1-r)*a+r*b))
    (a b : ℝ) (ha : 0 < a) (hab : a < b) : a*E b ≤ b*E a := by
  have hb : 0 < b := ha.trans hab
  have lim : Tendsto (fun t : ℝ => (a-t)/(b-t)*E b) (𝓝[>] 0) (𝓝 (a/b*E b)) := by
    have cont : ContinuousAt (fun t : ℝ => (a-t)/(b-t)*E b) 0 := by
      fun_prop (disch:=simpa using hb.ne')
    simpa using cont.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0))
  have low : a/b*E b ≤ E a := by
    apply le_of_tendsto lim
    have small : Set.Iio a ∈ 𝓝[>] (0:ℝ) :=
      mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds ha)
    filter_upwards [self_mem_nhdsWithin,small] with t ht ht'
    have p : 0 < t := ht
    have q : t < a := ht'
    let r := (a-t)/(b-t)
    have v : 0 < b-t := by linarith
    have rp : 0 < r := div_pos (by linarith) v
    have rs : r < 1 := (div_lt_one v).mpr (by linarith)
    have test := chord t b r p hb rp rs
    have e : (1-r)*t+r*b=a := by unfold r; field_simp; ring
    rw [e] at test
    exact le_trans (le_add_of_nonneg_left (mul_nonneg (sub_nonneg.mpr rs.le) (nn t p))) test
  rw [div_mul_eq_mul_div] at low
  simpa [mul_comm] using (div_le_iff₀ hb).mp low

theorem one_contact (E : ℝ → ℝ)
    (nn : ∀ a, 0 < a → 0 ≤ E a)
    (inc : ∀ a b, 0 < a → a < b → E a ≤ E b)
    (chord : ∀ a b r : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      (1-r)*E a+r*E b ≤ E ((1-r)*a+r*b))
    (a : ℝ) (ha : 0 < a) (sat : E a = 0) : ∀ b, 0 < b → E b = 0 := by
  intro b hb
  apply le_antisymm _ (nn b hb)
  rcases lt_trichotomy b a with h|h|h
  · exact (inc b a hb h).trans sat.le
  · rw [h,sat]
  · have t := excess_bound E nn chord a b ha h
    rw [sat,mul_zero] at t
    exact nonpos_of_mul_nonpos_right t ha

theorem curvature_residual (u v z : ℝ) :
    u-u^2*z-v^2*(1-z)-v*(1-v) = (u-v)*(1-(u+v)*z) := by ring

theorem paired_blanks (u v z w : ℝ) (p : 0 < u) (q : 0 ≤ v) (distinct : z ≠ w)
    (first : u-u^2*z-v^2*(1-z)=v*(1-v))
    (second : u-u^2*w-v^2*(1-w)=v*(1-v)) : u=v := by
  have zero : (u-v)*(u+v)*(w-z)=0 := by linear_combination first - second
  have j := (mul_eq_zero.mp zero).resolve_right (sub_ne_zero.mpr distinct.symm)
  exact sub_eq_zero.mp ((mul_eq_zero.mp j).resolve_right (by linarith))

/-- Starting with the two tangent tests, the light ceiling and two
matched blank readings, determine the speed at every positive area. -/
theorem from_two_blanks (h g : ℝ → ℝ) (α z w : ℝ)
    (norm : h 1 = 1) (slope : 2-h 2 = α) (p : 0 < α) (s : α < 1)
    (chord : ∀ x y r : ℝ, 0 < x → 0 < y → 0 < r → r < 1 →
        h ((1-r)*x+r*y)=(1-r)*h x+r*h y)
    (mix : ∀ a b r x y : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      g ((1-r)*a+r*b)*((1-r)*x+r*y)^2 ≤ (1-r)*(g a*x^2)+r*(g b*y^2))
    (causal : ∀ b, 0 < b → g b ≤ h b)
    (nonneg : 0 ≤ g 1) (distinct : z ≠ w)
    (first : α-α^2*z-(g 1)^2*(1-z)=g 1*(1-g 1))
    (second : α-α^2*w-(g 1)^2*(1-w)=g 1*(1-g 1)) :
    ∀ A : ℝ, 0 < A → g (1/A)/h (1/A) = beta (g 1) A := by
  have eq := paired_blanks α (g 1) z w p nonneg distinct first second
  have lin : ∀ b, 0 < b → h b = α+(1-α)*b := by
    intro b hb
    rw [response_affine h norm chord b hb,slope,show h 2-1=1-α by linarith]
  have gp : ∀ b, 0 < b → 0 < g b := by
    intro b hb
    exact no_blind_density g mix 1 b one_pos hb (by linarith)
  have down : ∀ a b, 0 < a → a < b → g b ≤ g a := by
    intro a b ha hab
    have m := density_monotone (fun b q => g b*q^2)
      (by intros; fun_prop)
      (by
        intro i j r x hi hj hr hs
        simpa using mix i j r x 0 hi hj hr hs) a b 1 ha hab
    simpa using m
  have cap : ∀ b, 0 < b → g b ≤ α := by
    intro b hb
    have hl : Tendsto (fun t : ℝ => α+(1-α)*t) (𝓝[>] 0) (𝓝 α) := by
      have c : ContinuousAt (fun t : ℝ => α+(1-α)*t) 0 := by fun_prop
      simpa using c.tendsto.mono_left (nhdsWithin_le_nhds (s:=Set.Ioi 0))
    apply ge_of_tendsto hl
    have small : Set.Iio b ∈ 𝓝[>] (0:ℝ) :=
      mem_nhdsWithin_of_mem_nhds (Iio_mem_nhds hb)
    filter_upwards [self_mem_nhdsWithin,small] with t ht lt
    rw [← lin t ht]
    exact (down t b ht lt).trans (causal t ht)
  let E := fun b => 1/g b - 1/α
  have nn : ∀ b, 0 < b → 0 ≤ E b := by
    intro b hb
    exact sub_nonneg.mpr (one_div_le_one_div_of_le (gp b hb) (cap b hb))
  have inc : ∀ a b, 0 < a → a < b → E a ≤ E b := by
    intro a b ha lt
    exact sub_le_sub (one_div_le_one_div_of_le (gp b (ha.trans lt)) (down a b ha lt)) le_rfl
  have conc : ∀ a b r : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      (1-r)*E a+r*E b ≤ E ((1-r)*a+r*b) := by
    intro a b r ha hb hr hs
    unfold E
    linarith only [reciprocal_chord g mix gp a b r ha hb hr hs]
  intro A hA
  have ab := one_div_pos.mpr hA
  have sat := one_contact E nn inc conc 1 one_pos (by unfold E; rw [eq,sub_self]) _ ab
  have fix : g (1/A)=α := by
    simpa using sub_eq_zero.mp sat
  rw [fix,lin _ ab,← eq]
  have hp : 0 < 1-α+α*A := weight_pos α A p s hA
  have hq := add_pos p (mul_pos (sub_pos.mpr s) ab)
  unfold beta weight
  field_simp
  ring

/-- In a tree the edges joining signal vertices form a forest.
With exactly two external signals, a four-signal vertex is impossible. -/
theorem signal_count {ι : Type} (nodes : Finset ι) (degree : ι → ℕ) (edges : ℕ)
    (tree : edges+1 ≤ nodes.card)
    (external : ∑ i ∈ nodes, degree i = 2*edges+2)
    (even_min : ∀ i ∈ nodes, 2 ≤ degree i) :
    edges+1 = nodes.card ∧ ∀ i ∈ nodes, degree i = 2 := by
  have lo : ∑ i ∈ nodes, 2 ≤ ∑ i ∈ nodes, degree i :=
    Finset.sum_le_sum even_min
  rw [external, Finset.sum_const,smul_eq_mul] at lo
  have eq : edges+1 = nodes.card := by omega
  refine ⟨eq,?_⟩
  intro i hi
  by_contra bad
  have lt : ∑ j ∈ nodes, 2 < ∑ j ∈ nodes, degree j :=
    Finset.sum_lt_sum even_min ⟨i,hi,lt_of_le_of_ne (even_min i hi) (Ne.symm bad)⟩
  rw [external, Finset.sum_const,smul_eq_mul] at lt
  omega

/-- The full comparison after the field and scattering reductions.
The last input states the low-energy limit in vertex units. -/
theorem calibrated_prediction (h g : ℝ → ℝ) (α z w : ℝ)
    (norm : h 1 = 1) (slope : 2-h 2 = α) (p : 0 < α) (s : α < 1)
    (chord : ∀ x y r : ℝ, 0 < x → 0 < y → 0 < r → r < 1 →
        h ((1-r)*x+r*y)=(1-r)*h x+r*h y)
    (mix : ∀ a b r x y : ℝ, 0 < a → 0 < b → 0 < r → r < 1 →
      g ((1-r)*a+r*b)*((1-r)*x+r*y)^2 ≤ (1-r)*(g a*x^2)+r*(g b*y^2))
    (causal : ∀ b, 0 < b → g b ≤ h b)
    (nonneg : 0 ≤ g 1) (distinct : z ≠ w)
    (first : α-α^2*z-(g 1)^2*(1-z)=g 1*(1-g 1))
    (second : α-α^2*w-(g 1)^2*(1-w)=g 1*(1-g 1))
    (A H K Z : ℝ) (r : 0 < A) (hp : 0 < H) (kp : 0 < K)
    (P : ℝ → ℝ)
    (count : Tendsto (fun x => P x/x^4) (𝓝[>] 0)
      (𝓝 (((H^2*((1-α)/(weight α A*H^2)-((1-α)/(weight α A*H))^2))/(24*Real.pi))^2))) :
    let v := fun a : ℝ => g (1/a) / h (1/a)
    let B := weight α A
    let Us := -α*K*H/B+α^2*A*Z/B^2
    let Ur := 3*(K*H-Z)/A
    let val := -(Us+(v A)^2*Ur/3)/(K*H/A)
    (∀ a : ℝ, 0 < a → v a = beta (g 1) a) ∧
    A*deriv v A=val ∧
    Tendsto (fun x => 24*Real.pi * Real.sqrt (P x/x^4)) (𝓝[>] 0) (𝓝 val) ∧
    0 < val ∧ val ≤ 1/4 := by
  have fix := from_two_blanks h g α z w norm slope p s chord mix causal nonneg
    distinct first second
  refine ⟨fix,?_⟩
  have eq := paired_blanks α (g 1) z w p nonneg distinct first second
  have same : (fun a : ℝ => g (1/a)/h (1/a)) =ᶠ[𝓝 A] beta α := by
    filter_upwards [Ioi_mem_nhds r] with t ht
    rw [eq]
    exact fix t ht
  dsimp only
  rw [same.deriv_eq,show g (1/A)/h (1/A) = beta α A from same.eq_of_nhds]
  exact three_readings α A H K Z p s r hp kp P count

end

#print axioms compression_forces_flat
#print axioms bias_chord
#print axioms response_affine
#print axioms density_monotone
#print axioms speed_bound
#print axioms phase_cost
#print axioms hyperbolic_limit
#print axioms equal_speeds
#print axioms two_cut
#print axioms weak_conversion
#print axioms angle_bound
#print axioms weight_pos
#print axioms beta_range
#print axioms area_derivative
#print axioms clock_value
#print axioms vertex_value
#print axioms three_readings
#print axioms earlier_later
#print axioms interval_order
#print axioms reference_change
#print axioms regulation_cost
#print axioms common_speeds
#print axioms selected_tension
#print axioms gain_ceiling
#print axioms fixed_scale
#print axioms one_scale_rigidity
#print axioms no_blind_density
#print axioms reciprocal_chord
#print axioms excess_bound
#print axioms one_contact
#print axioms curvature_residual
#print axioms paired_blanks
#print axioms from_two_blanks
#print axioms signal_count
#print axioms calibrated_prediction
end Record242

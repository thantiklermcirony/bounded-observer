import InsideKernel.Tensor
import Mathlib.MeasureTheory.Integral.Bochner.Basic

open MeasureTheory Filter
open scoped Topology

namespace Record506

noncomputable def smoothSign (y : ℝ) := (3*y-y^3)/2

theorem invariant (a y : ℝ) : (-a)*smoothSign (-y) = a*smoothSign y := by
  unfold smoothSign
  ring

theorem residual (y : ℝ) : 1 - smoothSign y = (1-y)^2*(2+y)/2 := by
  unfold smoothSign
  ring

theorem gain {x z y q : ℝ} (mass : q ≤ 1) (bell : x+z-y ≤ q) :
    1-y ≤ 4*(1-q/2-(x+z)/4) := by
  linarith

theorem corner {x z y q : ℝ} (mass : q ≤ 1) (both : x+z+|y| ≤ q) :
    1+|y| ≤ 4*(1-q/2-(x+z)/4) := by
  linarith

theorem rare {f : ℝ} {bad : ℝ} (h : bad=0 ∨ (bad=1 ∧ 1 ≤ 4*f)) :
    bad ≤ 16*f^2 := by
  rcases h with h|⟨h,b⟩
  · nlinarith [sq_nonneg f]
  · nlinarith

theorem signedError {a y f : ℝ} (size : |a| ≤ 1)
    (hy : |y| ≤ 1) (good : 1-y ≤ 4*f) :
    |a - a*smoothSign y| ≤ 24*f^2 := by
  have lo := (abs_le.mp hy).1
  have hi := (abs_le.mp hy).2
  have sq : (1-y)^2 ≤ 16*f^2 := by nlinarith
  have r : 0 ≤ (1-y)^2*(2+y)/2 :=
    div_nonneg (mul_nonneg (sq_nonneg _) (by linarith)) (by norm_num)
  rw [show a - a*smoothSign y = a*(1-smoothSign y) by ring, residual, abs_mul, abs_of_nonneg r]
  nlinarith only [sq, mul_le_mul_of_nonneg_right size r,
    mul_le_mul_of_nonneg_left hi (sq_nonneg (1-y))]

theorem localCost {y f : ℝ} (hy : y ≤ 1) (good : 1-y ≤ 4*f) :
    0 ≤ (1-y) - (1-y^2)/2 ∧ (1-y) - (1-y^2)/2 ≤ 8*f^2 := by
  constructor <;> nlinarith [sq_nonneg (1-y)]

theorem rateWidth {y f : ℝ} (ppt : 1+|y| ≤ 4*f) : 2*|y| ≤ 8*f^2 := by
  nlinarith [sq_nonneg (2*f-1)]

theorem checkSharp : (1-(-1 : ℝ)) - (1-(-1 : ℝ)^2)/2 = 8*(1/2:ℝ)^2 := by
  norm_num

variable {Ω : Type*} [MeasurableSpace Ω] {μ : Measure Ω}

theorem reconstruction {a y f : Ω → ℝ}
    (ha : Integrable a μ) (hv : Integrable (fun w => a w * smoothSign (y w)) μ)
    (hf : Integrable (fun w => (f w)^2) μ)
    (size : ∀ w, |a w| ≤ 1) (hy : ∀ w, |y w| ≤ 1) (good : ∀ w, 1-y w ≤ 4*f w) :
    |(∫ w, a w ∂μ) - (∫ w, a w * smoothSign (y w) ∂μ)| ≤
      24*(∫ w, (f w)^2 ∂μ) := by
  rw [← integral_sub ha hv,← integral_const_mul]
  refine le_trans abs_integral_le_integral_abs ?_
  apply integral_mono (ha.sub hv).abs (hf.const_mul 24)
  intro w
  exact signedError (size w) (hy w) (good w)

theorem two {y f : Ω → ℝ}
    (ha : Integrable (fun w => 1-y w) μ) (hb : Integrable (fun w => (1-(y w)^2)/2) μ)
    (hf : Integrable (fun w => (f w)^2) μ)
    (hy : ∀ w, y w ≤ 1) (good : ∀ w, 1-y w ≤ 4*f w) :
    0 ≤ (∫ w, 1-y w ∂μ) - (∫ w, (1-(y w)^2)/2 ∂μ) ∧
    (∫ w, 1-y w ∂μ) - (∫ w, (1-(y w)^2)/2 ∂μ) ≤ 8*(∫ w, (f w)^2 ∂μ) := by
  rw [← integral_sub ha hb,← integral_const_mul]
  constructor
  · exact integral_nonneg fun w => (localCost (hy w) (good w)).1
  · apply integral_mono (ha.sub hb) (hf.const_mul 8)
    exact fun w => (localCost (hy w) (good w)).2

theorem invisibleTail {bad f : Ω → ℝ}
    (hb : Integrable bad μ) (hf : Integrable (fun w => (f w)^2) μ)
    (h : ∀ w, bad w=0 ∨ (bad w=1 ∧ 1 ≤ 4*f w)) :
    (∫ w, bad w ∂μ) ≤ 16*(∫ w, (f w)^2 ∂μ) := by
  rw [← integral_const_mul]
  exact integral_mono hb (hf.const_mul 16) fun w => rare (h w)

theorem sameDerivative {T : Type*} {l : Filter T} {H V F : T → ℝ} {c r : ℝ}
    (err : ∀ᶠ t in l, |H t-V t| ≤ c*F t)
    (rarely : Tendsto F l (𝓝 0)) (vis : Tendsto V l (𝓝 r)) :
    Tendsto H l (𝓝 r) := by
  have z : Tendsto (fun t => c * F t) l (𝓝 0) := by
    simpa using (tendsto_const_nhds (x := c) (f := l)).mul rarely
  have low : Tendsto (fun t => V t - c * F t) l (𝓝 r) := by
    simpa using vis.sub z
  have high : Tendsto (fun t => V t + c * F t) l (𝓝 r) := by
    simpa using vis.add z
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' low high ?_ ?_
  · filter_upwards [err] with t e
    linarith [(abs_le.mp e).1]
  · filter_upwards [err] with t e
    linarith [(abs_le.mp e).2]

noncomputable def step (x : ℝ) := (10*x^2-2*x+1)/(8*x^2-4*x+5)

theorem success (x : ℝ) : 0 < 8*x^2-4*x+5 := by
  nlinarith [sq_nonneg (4*x-1)]

theorem improve {x a : ℝ} (base : 1/2 < a) (lo : a ≤ x) (hi : x ≤ 1) :
    x ≤ step x ∧ step x ≤ 1 ∧ 1-step x ≤ (1-(2*a-1)/9)*(1-x) := by
  have pos := success x
  have eq : (step x-x)*(8*x^2-4*x+5)=(1-x)*(4*x-1)*(2*x-1) := by
    unfold step
    rw [sub_mul,div_mul_cancel₀ _ pos.ne']
    ring
  have m : 0 ≤ (1-x)*(4*x-1)*(2*x-1) :=
    mul_nonneg (mul_nonneg (by linarith) (by linarith)) (by linarith)
  have up : x ≤ step x := by
    have pe : 0 ≤ step x-x := nonneg_of_mul_nonneg_left (by linarith only [eq,m]) pos
    linarith
  have cap : step x ≤ 1 := by
    unfold step
    rw [div_le_iff₀ pos]
    nlinarith
  have h : (1-x)*(2*a-1) ≤ (1-x)*(4*x-1)*(2*x-1) := by
    rw [mul_assoc]
    apply mul_le_mul_of_nonneg_left _ (by linarith)
    nlinarith [sq_nonneg (2*x-1)]
  have h' : (step x-x)*(8*x^2-4*x+5) ≤ (step x-x)*9 := by
    apply mul_le_mul_of_nonneg_left _ (by linarith)
    nlinarith
  exact ⟨up,cap,by linarith only [h,h',eq]⟩

theorem purification (z : ℕ → ℝ) (h : 1/2 < z 0) (cap : z 0 ≤ 1)
    (steps : ∀ n, z (n+1) = step (z n)) : Tendsto z atTop (𝓝 1) := by
  let r := 1-(2*z 0-1)/9
  have l : 0 ≤ r := by unfold r; linarith
  have u : r < 1 := by unfold r; linarith
  have each (n : ℕ) : z 0 ≤ z n ∧ z n ≤ 1 ∧ 1-z n ≤ r^n := by
    induction n with
    | zero => exact ⟨le_rfl,cap,by rw [pow_zero]; linarith⟩
    | succ n ih =>
      rw [steps n, pow_succ']
      obtain ⟨a,b,c⟩ := improve h ih.1 ih.2.1
      exact ⟨ih.1.trans a,b,c.trans (mul_le_mul_of_nonneg_left ih.2.2 l)⟩
  have lim := tendsto_pow_atTop_nhds_zero_of_lt_one l u
  have lo : Tendsto (fun n : ℕ => 1-r^n) atTop (𝓝 1) := by
    simpa using (tendsto_const_nhds (x := (1:ℝ)) (f := (atTop : Filter ℕ))).sub lim
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le lo tendsto_const_nhds
    (fun n => by linarith only [(each n).2.2]) (fun n => (each n).2.1)

theorem twin {B C D : Type*} (b : B → ℝ) (c : C → ℝ) (d : D → ℝ) :
    ((∀ j, d j = -d j) ∧ (∀ i j, b i * c j = -(b i * c j))) ↔
      ((∀ j, d j=0) ∧ ((∀ i, b i=0) ∨ (∀ j, c j=0))) := by
  constructor
  · rintro ⟨h,k⟩
    refine ⟨fun j => by linarith [h j],?_⟩
    by_cases g : ∀ i, b i=0
    · exact Or.inl g
    push Not at g
    obtain ⟨i,hi⟩ := g
    right
    intro j
    exact (mul_eq_zero.mp (show b i*c j=0 by linarith [k i j])).resolve_left hi
  · rintro ⟨u,v|v⟩ <;> simp [u,v]

theorem limits {T : Type*} {l : Filter T}
    (ν : T → Measure Ω) (a y f : Ω → ℝ) (s : T → ℝ) (init rate : ℝ)
    (ha : ∀ t, Integrable a (ν t))
    (hv : ∀ t, Integrable (fun w => a w * smoothSign (y w)) (ν t))
    (hf : ∀ t, Integrable (fun w => (f w)^2) (ν t))
    (size : ∀ w, |a w| ≤ 1) (hy : ∀ w, |y w| ≤ 1) (good : ∀ w, 1-y w ≤ 4*f w)
    (pos : ∀ᶠ t in l, 0 < s t)
    (rarely : Tendsto (fun t => (∫ w, (f w)^2 ∂(ν t)) / s t) l (𝓝 0))
    (vis : Tendsto (fun t =>
      ((∫ w, a w * smoothSign (y w) ∂(ν t)) - init) / s t) l (𝓝 rate)) :
    Tendsto (fun t => ((∫ w, a w ∂(ν t)) - init) / s t) l (𝓝 rate) := by
  refine sameDerivative (c:=24) ?_ rarely vis
  filter_upwards [pos] with t e
  rw [← sub_div, sub_sub_sub_cancel_right, abs_div, abs_of_pos e, ← mul_div_assoc]
  exact div_le_div_of_nonneg_right (reconstruction (ha t) (hv t) (hf t) size hy good) e.le

def Allowed (u v l p : ℝ) : Prop :=
  0 ≤ l ∧ l ≤ p ∧ p-l ≤ 4*v ∧ p+l ≤ 4*(u-v)

def Realized (u v l p : ℝ) : Prop :=
  ∃ a b c d : ℝ, 0 ≤ a ∧ 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
    u = a/2+b+c/2+d ∧ v = b+c/4 ∧ l=a ∧ p=a+c

theorem sector {u v l p : ℝ} : Allowed u v l p ↔ Realized u v l p := by
  constructor
  · rintro ⟨e,f,g,h⟩
    refine ⟨l, v-(p-l)/4, p-l, u-v-(p+l)/4, e, ?_, ?_, ?_, ?_, ?_, rfl, ?_⟩ <;> linarith
  · rintro ⟨a,b,c,d,ha,hb,hc,hd,r,s,t,w⟩
    unfold Allowed
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩

theorem fixedVisible {u v l : ℝ} (hl : 0 ≤ l) (hv : 0 ≤ v) (ok : 2*l ≤ 4*(u-v)) :
    ∃ b c d : ℝ, 0 ≤ b ∧ 0 ≤ c ∧ 0 ≤ d ∧
      u = l/2+b+c/2+d ∧ v = b+c/4 ∧
      ∀ p : ℝ, Allowed u v l p ↔ ∃ x : ℝ, 0 ≤ x ∧ x ≤ c ∧ p=l+x := by
  let c := min (4*v) (4*(u-v)-2*l)
  have hc : 0 ≤ c := le_min (by linarith) (by linarith)
  have h1 : c ≤ 4*v := min_le_left _ _
  have h2 : c ≤ 4*(u-v)-2*l := min_le_right _ _
  refine ⟨v-c/4, c, u-v-l/2-c/4, by linarith, hc, by linarith, by ring, by ring, ?_⟩
  intro p
  constructor
  · rintro ⟨_,e,f,g⟩
    exact ⟨p-l, by linarith, le_min f (by linarith), by ring⟩
  · rintro ⟨x,e,f,g⟩
    exact ⟨hl,by linarith,by linarith,by linarith⟩

theorem coincide {u v l : ℝ} (hl : 0 ≤ l) (hv : 0 ≤ v) (ok : 2*l ≤ 4*(u-v)) :
    (∃! p, Allowed u v l p) ↔ v=0 ∨ 2*l=4*(u-v) := by
  have start : Allowed u v l l := ⟨hl,le_rfl,by linarith, by linarith⟩
  constructor
  · rintro ⟨p,_,h⟩
    rcases le_total (4*v) (4*(u-v)-2*l) with e|e
    · have stop : Allowed u v l (l+4*v) := ⟨hl,by linarith,by linarith,by linarith⟩
      exact Or.inl (by linarith only [h _ start,h _ stop])
    · have stop : Allowed u v l (4*(u-v)-l) := ⟨hl,by linarith,by linarith,by linarith⟩
      exact Or.inr (by linarith only [h _ start,h _ stop])
  · intro same
    refine ⟨l,start,?_⟩
    rintro p ⟨_,a,b,c⟩
    rcases same with h|h <;> linarith

theorem localPair {c f : ℝ} (low : c ≤ 2*f) (high : c ≤ 2*(1-f))
    (base : 0 ≤ c) : c^2 ≤ 4*f^2 ∧ 2*c-c^2 ≤ 4*(f-f^2) := by
  constructor
  · nlinarith
  · nlinarith only [mul_nonneg (sub_nonneg.mpr low) (sub_nonneg.mpr high)]

theorem glue {X I : Type*} [TopologicalSpace X]
    {K : Set X} (hk : IsCompact K)
    (gap : I → X → ℝ) (cts : ∀ i, Continuous (gap i))
    (nonneg : ∀ i x, 0 ≤ gap i x)
    (approx : ∀ (s : Finset I) (ε : ℝ), 0 < ε →
      ∃ x ∈ K, ∀ i ∈ s, gap i x ≤ ε) :
    ∃ x ∈ K, ∀ i, gap i x = 0 := by
  classical
  let A := I × {r : ℝ // 0 < r}
  let t : A → Set X := fun p => {x | gap p.1 x ≤ p.2.val}
  have closed : ∀ p, IsClosed (t p) := fun p => isClosed_le (cts p.1) continuous_const
  have small (s : Finset A) : ∃ ε : ℝ, 0 < ε ∧ ∀ p ∈ s, ε ≤ p.2.val := by
    induction s using Finset.induction_on with
    | empty => exact ⟨1,by norm_num,by simp⟩
    | @insert a s _ ih =>
      obtain ⟨r,hr,lo⟩ := ih
      refine ⟨min r a.2.val, lt_min hr a.2.property, ?_⟩
      intro p hp
      rcases Finset.mem_insert.mp hp with eq|mem
      · subst p
        exact min_le_right _ _
      · exact (min_le_left _ _).trans (lo p mem)
  have finite (s : Finset A) : (K ∩ ⋂ p ∈ s, t p).Nonempty := by
    obtain ⟨ε,he,e⟩ := small s
    obtain ⟨x,k,g⟩ := approx (s.image Prod.fst) ε he
    refine ⟨x,k,Set.mem_iInter.mpr fun p => Set.mem_iInter.mpr fun hp => ?_⟩
    exact (g p.1 (Finset.mem_image_of_mem _ hp)).trans (e p hp)
  obtain ⟨x,k,h⟩ := hk.inter_iInter_nonempty t closed finite
  refine ⟨x,k,fun i => le_antisymm ?_ (nonneg i x)⟩
  by_contra! hi
  have hh : gap i x ≤ gap i x/2 := Set.mem_iInter.mp h (i,⟨gap i x/2,by linarith⟩)
  linarith

theorem path (n : ℕ) (d f : ℕ → ℝ) (start : d 0=0)
    (next : ∀ i < n, d (i+1) ≤ d i+16*f i) :
    d n ≤ 16*∑ i ∈ Finset.range n, f i := by
  induction n with
  | zero => simp [start]
  | succ n ih =>
    have last := ih fun i hi => next i (Nat.lt_succ_of_lt hi)
    rw [Finset.sum_range_succ]
    linarith only [last,next n (Nat.lt_succ_self n)]

theorem uniqueHistory {δ : ℝ} (h : 0 ≤ δ)
    (cuts : ∀ ε : ℝ, 0 < ε → ∃ (n : ℕ) (d f : ℕ → ℝ),
      d 0=0 ∧ d n=δ ∧ (∀ i < n, d (i+1) ≤ d i+16*f i) ∧
      (∑ i ∈ Finset.range n, f i) ≤ ε) : δ=0 := by
  by_contra hn
  have hp := lt_of_le_of_ne h (Ne.symm hn)
  obtain ⟨n,d,f,first,last,stepwise,price⟩ := cuts (δ/32) (by linarith)
  linarith only [hp,price,last,path n d f first stepwise]

end Record506

#print axioms Record506.invariant
#print axioms Record506.residual
#print axioms Record506.gain
#print axioms Record506.corner
#print axioms Record506.rare
#print axioms Record506.signedError
#print axioms Record506.localCost
#print axioms Record506.rateWidth
#print axioms Record506.checkSharp
#print axioms Record506.reconstruction
#print axioms Record506.two
#print axioms Record506.invisibleTail
#print axioms Record506.sameDerivative
#print axioms Record506.success
#print axioms Record506.improve
#print axioms Record506.purification
#print axioms Record506.twin
#print axioms Record506.limits
#print axioms Record506.sector
#print axioms Record506.fixedVisible
#print axioms Record506.coincide
#print axioms Record506.localPair
#print axioms Record506.glue
#print axioms Record506.path
#print axioms Record506.uniqueHistory

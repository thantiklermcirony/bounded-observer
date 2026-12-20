import Mathlib

/-! A conditional spherical mass test. In this file J is the leading
fixed-volume area debit, not the areal radius gradient. Geometry, the
spatial mass ledger and the identification of edge entropy with area
are physical inputs. All mass comparisons stay at one fixed R. -/
noncomputable section
namespace ShellContrast
open Set Filter

/-- At rest, c is C, u is its partial R derivative and d its partial M derivative. -/
def debit (R c u d ρ : ℝ) := (1-c-R*u)/R^2 - 4*Real.pi*R*d*ρ

theorem section_sum {R c u d ρ : ℝ} (hr : 0 < R) :
    (1-c)/R^2 + 2*(-(u + d*(4*Real.pi*R^2*ρ))/(2*R)) = debit R c u d ρ := by
  unfold debit
  field_simp
  ring

def response (R d : ℝ) := -(4*Real.pi*R)*d

theorem local_contrast {R c u d p q : ℝ} (hp : q ≠ p) :
    (debit R c u d q - debit R c u d p)/(q-p) = response R d := by
  apply (div_eq_iff (sub_ne_zero.mpr hp)).mpr
  unfold debit response
  ring

/-- First index selects local density, second index selects the interior. -/
def mix (x00 x01 x10 x11 : ℝ) := (x11-x01)-(x10-x00)

theorem contrast_pair (R c₀ c₁ u₀ u₁ d₀ d₁ p q : ℝ) :
    mix (debit R c₀ u₀ d₀ p) (debit R c₁ u₁ d₁ p)
        (debit R c₀ u₀ d₀ q) (debit R c₁ u₁ d₁ q)
      = (response R d₁-response R d₀)*(q-p) := by
  unfold mix debit response
  ring

/-- The local and remote marginal terms cancel separately. -/
theorem entropy_mix (a b c d i j k l : ℝ) :
    mix (a+c-i) (a+d-j) (b+c-k) (b+d-l) = -mix i j k l := by
  unfold mix
  ring

/-- If the entropy loss is an area term plus a remainder, its mixed
difference is the mutual-information contrast plus the mixed remainder.
Here z is the positive area calibration times the fourth power of radius. -/
theorem four_records {a b c d i j k l s z x y v w e f g h : ℝ}
    (r₀₀ : a+c-i = s-z*x+e) (r₀₁ : a+d-j = s-z*y+f)
    (r₁₀ : b+c-k = s-z*v+g) (r₁₁ : b+d-l = s-z*w+h) :
    z * mix x y v w = mix i j k l + mix e f g h := by
  unfold mix
  linear_combination r₀₀ - r₀₁ - r₁₀ + r₁₁

theorem information_bound {i j k l E : ℝ}
    (hi : i ∈ Icc 0 E) (hj : j ∈ Icc 0 E)
    (hk : k ∈ Icc 0 E) (hl : l ∈ Icc 0 E) :
    |mix i j k l| ≤ 2*E := by
  unfold mix
  exact abs_le.mpr (by constructor <;>
    linarith [hi.1,hi.2,hj.1,hj.2,hk.1,hk.2,hl.1,hl.2])

theorem mixed_limit {z I e : ℕ → ℝ} {δ r : ℝ} (hr : r ≠ 0)
    (hz : ∀ n, z n ≠ 0) (h : ∀ n, z n*(δ*r) = I n + e n)
    (hi : Tendsto (fun n => I n / z n) atTop (nhds 0))
    (he : Tendsto (fun n => e n / z n) atTop (nhds 0)) : δ = 0 := by
  have t : Tendsto (fun _ : ℕ => δ*r) atTop (nhds (0:ℝ)) := by
    have heq : (fun n => I n / z n + e n / z n) = (fun _ : ℕ => δ*r) := by
      funext n
      rw [← add_div, ← h n, mul_div_cancel_left₀ _ (hz n)]
    simpa only [heq, add_zero] using hi.add he
  have p : δ*r = 0 := tendsto_nhds_unique tendsto_const_nhds t
  exact (mul_eq_zero.mp p).resolve_right hr

theorem finite_scale {z δ r I e P Q : ℝ} (hz : 0 < z) (hr : r ≠ 0)
    (eq : z*(δ*r)=I+e) (hi : |I| ≤ P) (he : |e| ≤ Q) :
    |δ| ≤ (P+Q)/(z*|r|) := by
  apply (le_div_iff₀ (mul_pos hz (abs_pos.mpr hr))).mpr
  calc
    _ = |z*(δ*r)| := by rw [abs_mul,abs_of_pos hz,abs_mul]; ring
    _ ≤ _ := by rw [eq]; exact (abs_add_le _ _).trans (add_le_add hi he)

/-- Use a chord from zero to a strictly positive small mass. Neither
density intervention has to be possible at the point of zero mass. -/
theorem chord {C D : ℝ → ℝ} {R m : ℝ}
    (hm : 0 < m) (base : C 0 = 1)
    (hc : ContinuousOn C (Icc 0 m))
    (hd : ∀ x ∈ Ioo 0 m, HasDerivAt C (D x) x) :
    ∃ x ∈ Ioo 0 m, response R (D x) = 4*Real.pi*R*((1-C m)/m) := by
  obtain ⟨x,hx,e⟩ := exists_hasDerivAt_eq_slope C D hm hc hd
  refine ⟨x,hx,?_⟩
  unfold response
  rw [e,base,sub_zero]
  ring

theorem chord_bound {C D : ℝ → ℝ} {R m M δ : ℝ}
    (hr : 0 < R) (hm : m ∈ Ioc 0 M) (base : C 0 = 1)
    (hc : ContinuousOn C (Icc 0 M))
    (hd : ∀ x ∈ Ioo 0 M, HasDerivAt C (D x) x)
    (bound : ∀ x ∈ Ioo 0 M, ∀ y ∈ Ioo 0 M,
      |response R (D x) - response R (D y)| ≤ δ) :
    |(1-C M)/M - (1-C m)/m| ≤ δ/(4*Real.pi*R) := by
  have sub : Ioo 0 m ⊆ Ioo 0 M := fun _ hx => ⟨hx.1,hx.2.trans_le hm.2⟩
  have sub' : Icc 0 m ⊆ Icc 0 M := fun _ hx => ⟨hx.1,hx.2.trans hm.2⟩
  obtain ⟨x,hx,ex⟩ := chord (R:=R) (hm.1.trans_le hm.2) base hc hd
  obtain ⟨y,hy,ey⟩ := chord (R:=R) hm.1 base (hc.mono sub') (fun t ht => hd t (sub ht))
  have h := bound x hx y (sub hy)
  have pos : 0 < 4*Real.pi*R := by positivity
  rw [ex,ey,← mul_sub,abs_mul,abs_of_pos pos,mul_comm] at h
  exact (le_div_iff₀ pos).mpr h

theorem mass_bound {C D : ℝ → ℝ} {R M G δ : ℝ}
    (hr : 0 < R) (hM : 0 < M) (base : C 0 = 1)
    (hc : ContinuousOn C (Icc 0 M))
    (hd : ∀ x ∈ Ioo 0 M, HasDerivAt C (D x) x)
    (bound : ∀ x ∈ Ioo 0 M, ∀ y ∈ Ioo 0 M,
      |response R (D x) - response R (D y)| ≤ δ)
    (weak : ∀ e : ℝ, 0 < e → ∃ m ∈ Ioc 0 M, |(1-C m)/m - 2*G/R| ≤ e) :
    |C M - (1-2*G*M/R)| ≤ M*(δ/(4*Real.pi*R)) := by
  have h : |(1-C M)/M - 2*G/R| ≤ δ/(4*Real.pi*R) := by
    by_contra! h
    obtain ⟨m,hm,he⟩ := weak ((|(1-C M)/M - 2*G/R| - δ/(4*Real.pi*R))/2) (by linarith)
    have t := chord_bound hr hm base hc hd bound
    have a := abs_sub_le ((1-C M)/M) ((1-C m)/m) (2*G/R)
    linarith
  calc
    _ = |-(M*((1-C M)/M - 2*G/R))| := by
      congr 1
      field_simp
      ring
    _ ≤ _ := by
      rw [abs_neg,abs_mul,abs_of_pos hM]
      exact mul_le_mul_of_nonneg_left h hM.le

theorem selected {C D : ℝ → ℝ} {R M G : ℝ}
    (hr : 0 < R) (hM : 0 < M) (base : C 0 = 1)
    (hc : ContinuousOn C (Icc 0 M))
    (hd : ∀ x ∈ Ioo 0 M, HasDerivAt C (D x) x)
    (same : ∀ x ∈ Ioo 0 M, ∀ y ∈ Ioo 0 M, response R (D x) = response R (D y))
    (weak : ∀ e : ℝ, 0 < e → ∃ m ∈ Ioc 0 M, |(1-C m)/m - 2*G/R| ≤ e) :
    C M = 1-2*G*M/R := by
  have h := mass_bound (δ:=0) hr hM base hc hd
    (fun x hx y hy => by rw [same x hx y hy,sub_self,abs_zero]) weak
  simpa [sub_eq_zero] using h

theorem rival_debit {R M G ε ρ : ℝ} (hr : 0 < R) :
    debit R (1-2*G*M/R+ε*M^2/R^4)
      (2*G*M/R^2-4*ε*M^2/R^5) (-2*G/R+2*ε*M/R^4) ρ =
    3*ε*(M/R^3)^2+(8*Real.pi*G-8*Real.pi*ε*(M/R^3))*ρ := by
  unfold debit
  field_simp
  ring

/-- Algebra of the leading entropy deficit in the two-bit rival,
given the second-order entropy Taylor coefficient. -/
theorem rival_cost {K ε G a b y ρ : ℝ} (ha : a^2 = 6*K*ε)
    (hab : a*b = -8*Real.pi*K*ε) :
    ((a*y+b*ρ)^2+(16*Real.pi*K*G*ρ-b^2*ρ^2))/2 =
      K*(3*ε*y^2+(8*Real.pi*G-8*Real.pi*ε*y)*ρ) := by
  linear_combination y^2/2*ha + y*ρ*hab

#print axioms section_sum
#print axioms local_contrast
#print axioms contrast_pair
#print axioms entropy_mix
#print axioms four_records
#print axioms information_bound
#print axioms mixed_limit
#print axioms finite_scale
#print axioms chord
#print axioms chord_bound
#print axioms mass_bound
#print axioms selected
#print axioms rival_debit
#print axioms rival_cost
end ShellContrast

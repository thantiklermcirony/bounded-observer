import Record
import Wall

/- The two implementations use the three contrast coordinates of Record.Valid.
The physical reduction to these scalar formulas is given in the Wall chapter. -/
namespace TwoReadings
open Real
noncomputable section

def A (u : ℝ) := sinh u / cosh u
def B (u : ℝ) := sin u / cosh u
def T (u : ℝ) := cos u / cosh u

def Coherent (a v b : ℝ) : Prop :=
  ∃ u h k : ℝ, 0 ≤ u ∧ u ≤ π/2 ∧ h^2+k^2 ≤ 1 ∧
    v=T u ∧ a=h*A u-k*B u ∧ b=h*B u+k*A u

def Recorded (a v b : ℝ) : Prop :=
  ∃ (n : ℕ) (w u : Fin n → ℝ), Wall.Moments Finset.univ w u a b v

theorem sphere (u : ℝ) : A u ^ 2 + B u ^ 2 + T u ^ 2 = 1 := by
  have hp := Real.cosh_pos u
  unfold A B T
  field_simp
  nlinarith only [Real.sin_sq_add_cos_sq u, Real.cosh_sq_sub_sinh_sq u]

theorem setting (v : ℝ) (lo : 0 ≤ v) (hi : v ≤ 1) :
    ∃ u : ℝ, 0 ≤ u ∧ u ≤ π/2 ∧ v = T u := by
  have h : Continuous T := continuous_cos.div continuous_cosh
    (fun x => ne_of_gt (Real.cosh_pos x))
  have h0 : T 0 = 1 := by simp [T]
  have h1 : T (π/2) = 0 := by simp [T]
  obtain ⟨u,hu,e⟩ := intermediate_value_Icc' (show (0:ℝ) ≤ π/2 by positivity)
    h.continuousOn (show v ∈ Set.Icc (T (π/2)) (T 0) by rw [h0,h1]; exact ⟨lo,hi⟩)
  exact ⟨u,hu.1,hu.2,e.symm⟩

theorem disk (a v b x y : ℝ) (lt : v^2 < 1)
    (rad : x^2 + y^2 + v^2 = 1) (h : a^2+v^2+b^2 ≤ 1) :
    ∃ r t : ℝ, r^2+t^2 ≤ 1 ∧ a=r*x-t*y ∧ b=r*y+t*x := by
  have pos : 0 < x^2 + y^2 := by linarith
  refine ⟨(a*x+b*y)/(x^2+y^2),(b*x-a*y)/(x^2+y^2),?_,?_,?_⟩
  · have aux : a^2+b^2 ≤ x^2+y^2 := by linarith
    rw [div_pow,div_pow,← add_div, div_le_iff₀ (sq_pos_of_pos pos)]
    nlinarith only [mul_le_mul_of_nonneg_right aux pos.le]
  · field_simp
    ring
  · field_simp
    ring

theorem completeBall (a v b : ℝ) (hv : 0 ≤ v) :
    Coherent a v b ↔ Record.Valid a v b := by
  rw [Record.positivityIff]
  constructor
  · rintro ⟨u,h,k,_,_,h1,rfl,rfl,rfl⟩
    have n : 0 ≤ A u ^2 + B u ^2 := by positivity
    nlinarith only [mul_le_mul_of_nonneg_right h1 n, sphere u]
  · intro h
    have top : v^2 ≤ 1 := by nlinarith [sq_nonneg a, sq_nonneg b]
    obtain ⟨u,hu,pu,e⟩ := setting v hv (by nlinarith)
    rcases top.eq_or_lt with eq|lt
    · have za : a=0 := by nlinarith [sq_nonneg b]
      have zb : b=0 := by nlinarith [sq_nonneg a]
      exact ⟨u,0,0,hu,pu,by norm_num,e,by simp [za],by simp [zb]⟩
    · obtain ⟨r,t,F,G,H⟩ := disk a v b (A u) (B u) lt (by rw [e]; exact sphere u) h
      exact ⟨u,r,t,hu,pu,F,e,G,H⟩

theorem robustSeparation {a v b : ℝ} (upper : a ≤ 0.51) (lower : 0.49 ≤ b) :
    ¬ Recorded a v b := by
  rintro ⟨n,w,u,p⟩
  obtain ⟨d,K,h⟩ := Wall.existsContact
  have m := Wall.projected Finset.univ w u h p
  have s := Real.sinh_pos_iff.mpr (show 0 < π/2 by positivity)
  have L := Wall.gainLower h
  obtain ⟨sh,ch⟩ := Wall.halfBounds
  nlinarith only [m,sh,ch,L,mul_le_mul_of_nonneg_left upper s.le,
      mul_le_mul_of_nonneg_left lower h.pos.le]

theorem halfExample :
    Coherent (1/2) (1/2) (1/2) ∧ ¬Recorded (1/2) (1/2) (1/2) := by
  constructor
  · rw [completeBall _ _ _ (by norm_num), Record.positivityIff]
    norm_num
  · exact robustSeparation (by norm_num) (by norm_num)

theorem twoReadings {Ω : Type*} (Z X Y : Ω → ℝ) (R : Ω → Ω) (a v b g : ℝ)
    (hz : Record.Calibrated Z) (hx : Record.Calibrated X) (hy : Record.Calibrated Y)
    (cycle : Record.Cyclic Z X Y R a v b)
    (valid : Record.Valid a v b) (ha : 0.481 ≤ a) (hv : 0 ≤ v) (hb : 0 ≤ b)
    (gain : b=g*a) :
    g=1 ∧ a=v ∧ a=b ∧ Coherent a v b ∧ ¬Recorded a v b := by
  obtain ⟨ab,bv⟩ := Record.equalContrasts Z X Y R a v b hz hx hy cycle
  rw [abs_of_nonneg (by linarith : 0 ≤ a),abs_of_nonneg hb] at ab
  rw [abs_of_nonneg hb,abs_of_nonneg hv] at bv
  have he : g=1 := mul_right_cancel₀ (by linarith : a ≠ 0)
    (show g*a=1*a by rw [← gain,one_mul,ab])
  refine ⟨he,ab.trans bv,ab,(completeBall a v b hv).mpr valid,?_⟩
  rintro ⟨n,w,u,p⟩
  rw [← ab] at p
  exact (not_lt_of_ge ha) (Wall.cutoff Finset.univ w u a p)

end
end TwoReadings

#print axioms TwoReadings.sphere
#print axioms TwoReadings.setting
#print axioms TwoReadings.disk
#print axioms TwoReadings.completeBall
#print axioms TwoReadings.robustSeparation
#print axioms TwoReadings.halfExample
#print axioms TwoReadings.twoReadings

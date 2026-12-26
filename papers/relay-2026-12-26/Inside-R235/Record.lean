import Mathlib.Analysis.Convex.Deriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FinCases
import Mathlib.Algebra.BigOperators.Fin

namespace Record235
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000



/-- Finitely many scalar queries with a uniform positive noise tolerance
determine the response on a compact prior to any requested accuracy. -/
theorem finite_probes {X Y I : Type*} [TopologicalSpace X] [PseudoMetricSpace Y]
    (K : Set X) (hk : IsCompact K)
    (f : X → Y) (hf : Continuous f)
    (p : I → X → ℝ) (hp : ∀ i, Continuous (p i))
    (hd : ∀ x ∈ K, ∀ y ∈ K, (∀ i, p i x = p i y) → dist (f x) (f y) = 0)
    (ε : ℝ) (he : 0 < ε) :
    ∃ menu : Set I, menu.Finite ∧ ∃ δ : ℝ, 0 < δ ∧
      ∀ x ∈ K, ∀ y ∈ K, (∀ i ∈ menu, |p i x - p i y| ≤ δ) →
        dist (f x) (f y) < ε := by
  classical
  let J := I × {r : ℝ // 0 < r}
  let B : Set (X × X) := (K ×ˢ K) ∩ {z | ε ≤ dist (f z.1) (f z.2)}
  have hb : IsCompact B := (hk.prod hk).inter_right
    (isClosed_le continuous_const ((hf.comp continuous_fst).dist (hf.comp continuous_snd)))
  let U : J → Set (X × X) := fun j =>
    {z | (j.2 : ℝ) < dist (p j.1 z.1) (p j.1 z.2)}
  have ho (j : J) : IsOpen (U j) := isOpen_lt continuous_const
    (((hp j.1).comp continuous_fst).dist ((hp j.1).comp continuous_snd))
  have cover : B ⊆ ⋃ j, U j := by
    intro z hz
    have gap : ε ≤ dist (f z.1) (f z.2) := hz.2
    have diff : ¬ ∀ i, p i z.1 = p i z.2 := by
      intro same
      have h := hd z.1 hz.1.1 z.2 hz.1.2 same
      linarith
    obtain ⟨i,hi⟩ := not_forall.mp diff
    obtain ⟨r,hr,lt⟩ := exists_between (dist_pos.mpr hi)
    exact Set.mem_iUnion.mpr ⟨(i,⟨r,hr⟩),lt⟩
  obtain ⟨s,sub⟩ := hb.elim_finite_subcover U ho cover
  have lower : ∃ δ : ℝ, 0 < δ ∧ ∀ j ∈ s, δ ≤ (j.2 : ℝ) := by
    by_cases h : s.Nonempty
    · obtain ⟨j,_,hj⟩ := s.exists_min_image (fun j => (j.2 : ℝ)) h
      exact ⟨j.2,j.2.property,hj⟩
    · exact ⟨1,one_pos,fun j hj => False.elim (h ⟨j,hj⟩)⟩
  obtain ⟨δ,hpos,hmin⟩ := lower
  refine ⟨Prod.fst '' (s : Set J),s.finite_toSet.image _,δ,hpos,?_⟩
  intro x hx y hy close
  by_contra! hxy
  have inB : (x,y) ∈ B := ⟨⟨hx,hy⟩,hxy⟩
  obtain ⟨j,hj,hsep⟩ := Set.mem_iUnion₂.mp (sub inB)
  have fail : (j.2 : ℝ) < dist (p j.1 x) (p j.1 y) := hsep
  rw [Real.dist_eq] at fail
  exact (not_lt_of_ge ((close j.1 ⟨j,hj,rfl⟩).trans (hmin j hj))) fail

theorem timing_error (a b a' b' η : ℝ) (h : |a-a'| ≤ η) (k : |b-b'| ≤ η) :
    |(a-b) - (a'-b')| ≤ 2*η := by
  rw [abs_le] at *
  constructor <;> linarith

theorem timing_resolution (signal η ℓ : ℝ) (hl : 0 < ℓ) :
    2*η/ℓ^2 ≤ signal ↔ 2*η ≤ signal*ℓ^2 := by
  exact div_le_iff₀ (pow_pos hl 2)

theorem half_gap (x y z : ℝ) : |x-y|/2 ≤ max |x-z| |y-z| := by
  have h := le_max_left |x-z| |y-z|
  have k := le_max_right |x-z| |y-z|
  rw [abs_le] at h k
  rw [div_le_iff₀ (by norm_num : (0:ℝ)<2),abs_le]
  constructor <;> linarith

def clock (a b c v : ℝ) := a + 2*b*v + c*v^2

theorem recover_time_space (a b c v : ℝ) (h : v ≠ 0) :
    (clock a b c v - clock a b c (-v))/(4*v) = b := by
  unfold clock
  field_simp
  ring

theorem recover_space (a b c v : ℝ) (h : v ≠ 0) :
    (clock a b c v + clock a b c (-v) - 2*a)/(2*v^2) = c := by
  unfold clock
  field_simp
  ring

theorem recover_cross (a b c d e f v : ℝ) (h : v ≠ 0) :
    (clock a (b+c) (d+e+2*f) v - clock a b d v - clock a c e v + a)/(2*v^2)
      = f := by
  unfold clock
  field_simp
  ring

theorem recover_spatial_gradient (t x v : ℝ) (h : v ≠ 0) :
    ((t+v*x)-t)/v=x := by field_simp; ring

theorem displaced_reading (a b c ℓ r₁ r₂ : ℝ) (h : ℓ ≠ 0) :
    ((ℓ*(a+ℓ*b) + ℓ^2*c + ℓ^2*r₂) - (ℓ*a + ℓ^2*c + ℓ^2*r₁))/ℓ^2 =
      b+r₂-r₁ := by field_simp; ring

theorem product_estimate (x y u v : ℝ) :
    |x*y-u*v| ≤ |x-u| * |y| + |u| * |y-v| := by
  rw [← abs_mul,← abs_mul]
  calc
    _ = |(x-u)*y+u*(y-v)| := by ring_nf
    _ ≤ _ := abs_add_le _ _

theorem rotation_det (r c x y : ℝ) (h : r^2-c^2=1) (j : x^2+y^2=1) :
    (r+c*x)*(r-c*x) - (c*y)^2 = 1 := by
  nlinarith [congrArg (fun z : ℝ => c^2*z) j]

theorem wave_density (c : ℝ) : (2-2*c^2)/2 = 1-c^2 := by ring

theorem energy_split (c : ℝ) (h : 0 ≤ c) (hh : c ≤ 1) :
    0 ≤ 1-c^2 ∧ 1-c^2 ≤ 1 := by constructor <;> nlinarith

theorem balanced (a b f : ℝ) :
    ((1+f)*a^2+(1-f)*b^2)-(a^2+b^2) = f*(a^2-b^2) := by ring

theorem share (p q w : ℝ) (hw : 0 < w) (h : p+q=1) :
    w*p/(w*p+w*q) = p := by
  rw [← mul_add,h,mul_one]
  field_simp

theorem common_loss (z a b : ℝ) :
    ((z-a)^2 + (z-b)^2)/2 = (z-(a+b)/2)^2 + (a-b)^2/4 := by ring

theorem binary_variance (a b : ℝ) :
    ((a-(a+b)/2)^2 + (b-(a+b)/2)^2)/2 = (a-b)^2/4 := by ring

theorem residual_centering {ι : Type} (s : Finset ι) (v : ι → ℝ) (u : ℝ)
    (h : ∑ i ∈ s, (v i-u) = 0) :
    (∑ i ∈ s, (v i)^2) = (∑ i ∈ s, ((v i-u)^2 + u^2)) := by
  have hx : ∀ i, (v i)^2 = ((v i-u)^2 + u^2) + 2*u*(v i-u) := by
    intro i
    ring
  simp only [hx, Finset.sum_add_distrib, ← Finset.mul_sum, h, mul_zero, add_zero]

theorem cell_resource (Dsq Q B N hbar : ℝ) (hB : 0 < B)
    (hN : 0 < N) (hh : 0 < hbar) (good : 1/4 ≤ Dsq)
    (h : Dsq ≤ B^2*Q/(8*hbar*N^2)) :
    2*hbar*(N/B)^2 ≤ Q := by
  have p := (le_div_iff₀ (show 0 < 8*hbar*N^2 by positivity)).mp (good.trans h)
  field_simp
  nlinarith

theorem lost_signal (a b c d : ℝ) (x : a^2=b^2) (y : c^2=d^2) :
    a^2-b^2-(c^2-d^2) = 0 := by rw [x,y]; ring

end

#print axioms finite_probes
#print axioms timing_error
#print axioms timing_resolution
#print axioms half_gap
#print axioms recover_time_space
#print axioms recover_space
#print axioms recover_cross
#print axioms recover_spatial_gradient
#print axioms displaced_reading
#print axioms product_estimate
#print axioms rotation_det
#print axioms wave_density
#print axioms energy_split
#print axioms balanced
#print axioms share
#print axioms common_loss
#print axioms binary_variance
#print axioms residual_centering
#print axioms cell_resource
#print axioms lost_signal
end Record235

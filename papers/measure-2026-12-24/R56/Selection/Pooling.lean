import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-!
Common-weight pooling. The same two readings F and h are preserved by the
same two endpoint weights. No pooling equation is imposed on the energy E.
Only F is assumed continuous at the endpoints. No derivative of h is assumed.
-/
namespace OperationalPooling
noncomputable section
open Set Filter
open scoped Topology

variable {F h : ℝ → ℝ} {L R E : ℝ}

def Shared (F h : ℝ → ℝ) (L R : ℝ) : Prop :=
  ∀ x ∈ Ioo L R, ∃ p : ℝ, F x = (1-p)*F L+p*F R ∧ h x = (1-p)*h L+p*h R

def c (F h : ℝ → ℝ) (L R : ℝ) : ℝ := (h R-h L)/(F R-F L)

theorem increasing (hc : ContinuousOn F (Icc L R))
    (hp : ∀ x ∈ Ioo L R, 0 < h x)
    (hf : ∀ x ∈ Ioo L R, HasDerivAt F (1/h x) x) : StrictMonoOn F (Icc L R) := by
  apply strictMonoOn_of_deriv_pos (convex_Icc L R) hc
  intro x hx
  rw [interior_Icc] at hx
  rw [(hf x hx).deriv]
  exact one_div_pos.mpr (hp x hx)

/-- Even if the weights are initially unrestricted, the weight on the
right endpoint is unique and strictly between zero and one. -/
theorem weight (hm : StrictMonoOn F (Icc L R)) (he : E ∈ Ioo L R)
    {p : ℝ} (hw : F E = (1-p)*F L+p*F R) :
    p = (F E-F L)/(F R-F L) ∧ 0 < p ∧ p < 1 := by
  have hlr := he.1.trans he.2
  have hl := hm (left_mem_Icc.mpr hlr.le) (Ioo_subset_Icc_self he) he.1
  have hr := hm (Ioo_subset_Icc_self he) (right_mem_Icc.mpr hlr.le) he.2
  have hd := sub_pos.mpr (hl.trans hr)
  have hw' : p = (F E-F L)/(F R-F L) := (eq_div_iff hd.ne').mpr (by linarith)
  refine ⟨hw', ?_⟩
  rw [hw']
  exact ⟨div_pos (sub_pos.mpr hl) hd, (div_lt_one hd).mpr (by linarith)⟩

/-- An experiment indexed by a weight instead of an energy. -/
def Dial (F h : ℝ → ℝ) (L R : ℝ) : Prop :=
  ∀ p ∈ Ioo (0:ℝ) 1, ∃ x ∈ Icc L R,
    F x = (1-p)*F L+p*F R ∧ h x = (1-p)*h L+p*h R

/-- Sweeping all interior weights is equivalent to covering all interior
energies. No continuity of the map from weights to energies is required. -/
theorem coverage (hlr : L < R) (hc : ContinuousOn F (Icc L R))
    (hm : StrictMonoOn F (Icc L R)) : Dial F h L R ↔ Shared F h L R := by
  have hl := left_mem_Icc.mpr hlr.le
  have hr := right_mem_Icc.mpr hlr.le
  have hd := sub_pos.mpr (hm hl hr hlr)
  constructor
  · intro hs x hx
    let p := (F x-F L)/(F R-F L)
    have hfx : F x = (1-p)*F L+p*F R := by
      have hz : p*(F R-F L) = F x-F L := div_mul_cancel₀ _ hd.ne'
      linarith
    obtain ⟨y, hy, hfy, hhy⟩ := hs p (weight hm hx hfx).2
    have he := hm.injOn (Ioo_subset_Icc_self hx) hy (hfx.trans hfy.symm)
    exact ⟨p, hfx, he.symm ▸ hhy⟩
  · intro hs p hp
    let z := (1-p)*F L+p*F R
    have hzl : F L < z := by
      unfold z
      linarith [mul_pos hp.1 hd]
    have hzr : z < F R := by
      unfold z
      linarith [mul_pos (sub_pos.mpr hp.2) hd]
    obtain ⟨x, hx, hfx⟩ := intermediate_value_Icc hlr.le hc ⟨hzl.le, hzr.le⟩
    have hi : x ∈ Ioo L R :=
      ⟨hx.1.lt_of_ne (fun e => hzl.ne (e.symm ▸ hfx)),
       hx.2.lt_of_ne (fun e => hzr.ne' (e ▸ hfx))⟩
    obtain ⟨q, hfq, hhq⟩ := hs x hi
    have he := (weight hm hi hfq).1.trans (weight hm hi (p := p) hfx).1.symm
    exact ⟨x, hx, hfx, he ▸ hhq⟩

/-- Eliminate the weight. The endpoint identities hold by algebra. -/
theorem affine (hlr : L < R) (hm : StrictMonoOn F (Icc L R))
    (hs : Shared F h L R) (he : E ∈ Icc L R) :
    h E = h L + c F h L R * (F E - F L) := by
  have hd := (sub_pos.mpr (hm (left_mem_Icc.mpr hlr.le) (right_mem_Icc.mpr hlr.le) hlr)).ne'
  rcases he.1.eq_or_lt with l | l
  · rw [← l, sub_self, mul_zero, add_zero]
  rcases he.2.eq_or_lt with r | r
  · rw [r, c, div_mul_cancel₀ _ hd]
    ring
  obtain ⟨p, hf, hh⟩ := hs E ⟨l,r⟩
  rw [hh, hf, c]
  field_simp
  ring

/-- Interior derivatives follow by local substitution of the chord. -/
theorem slope (hc : ∀ x ∈ Icc L R, h x = h L + c F h L R * (F x - F L))
    (he : E ∈ Ioo L R) (hp : 0 < h E) (hf : HasDerivAt F (1/h E) E) :
    HasDerivAt (fun x => h x ^ 2) (2*c F h L R) E := by
  have dh : HasDerivAt h (c F h L R * (1/h E)) E := by
    apply (((hf.sub_const (F L)).const_mul (c F h L R)).const_add (h L)).congr_of_eventuallyEq
    filter_upwards [isOpen_Ioo.mem_nhds he] with x hx
    exact hc x (Ioo_subset_Icc_self hx)
  convert dh.fun_pow 2 using 1
  norm_num
  field_simp

/-- Selection on the closed interval, including the constant-rate case. -/
theorem selection (hlr : L < R) (hc : ContinuousOn F (Icc L R))
    (hp : ∀ x ∈ Ioo L R, 0 < h x)
    (hf : ∀ x ∈ Ioo L R, HasDerivAt F (1/h x) x)
    (hs : Shared F h L R) :
    (∀ x ∈ Icc L R, h x = h L + c F h L R * (F x - F L)) ∧
    (∀ x ∈ Ioo L R, HasDerivAt (fun y => h y ^ 2) (2*c F h L R) x) ∧
    (∀ x ∈ Icc L R, h x ^ 2 = h L ^ 2 + 2*c F h L R*(x-L)) := by
  have ha : ∀ x ∈ Icc L R, h x = h L + c F h L R * (F x - F L) :=
    fun _ hx => affine hlr (increasing hc hp hf) hs hx
  have hd := fun x hx => slope ha hx (hp x hx) (hf x hx)
  refine ⟨ha, hd, ?_⟩
  intro x hx
  rcases hx.1.eq_or_lt with eq | lt
  · rw [← eq, sub_self, mul_zero, add_zero]
  have ch : ContinuousOn h (Icc L R) := by
    refine ContinuousOn.congr (f := fun y => h L + c F h L R * (F y - F L)) ?_ ha
    exact continuousOn_const.add (continuousOn_const.mul (hc.sub continuousOn_const))
  have ch' : ContinuousOn (fun y => h y ^ 2) (Icc L x) :=
    (ch.pow 2).mono (Icc_subset_Icc_right hx.2)
  obtain ⟨y, _, hy⟩ := exists_hasDerivAt_eq_slope (fun y => h y ^ 2)
    (fun _ => 2*c F h L R) lt ch' (fun y hy => hd y ⟨hy.1,hy.2.trans_le hx.2⟩)
  have eq := (eq_div_iff (sub_pos.mpr lt).ne').mp hy
  linarith

#print axioms increasing
#print axioms weight
#print axioms coverage
#print axioms affine
#print axioms slope
#print axioms selection
end
end OperationalPooling

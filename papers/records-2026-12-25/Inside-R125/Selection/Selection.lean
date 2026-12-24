import Mathlib.Analysis.InnerProductSpace.Projection.Minimal
import Mathlib.Analysis.Convex.Caratheodory
import Mathlib.Analysis.Convex.Topology
import Mathlib.LinearAlgebra.Dimension.Finite
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

/- R125. Real Hilbert-space and scalar steps. The quantum protocol,
   identification of its score matrices, and the three-to-all convex
   geometry in the paper are written arguments. -/
namespace Selection
open Real Set
open scoped InnerProductSpace
noncomputable section
variable {E : Type} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/- Two orthogonal test vectors acting on the same normalized state. -/
theorem two_vectors (w x y : E) (hw : ‖w‖=1) (hx : ‖x‖=1) (hy : ‖y‖=1)
    (hxy : ⟪x,y⟫_ℝ=0) :
    ⟪x,w⟫_ℝ^2+⟪y,w⟫_ℝ^2 ≤ 1 := by
  let a := ⟪x,w⟫_ℝ
  let b := ⟪y,w⟫_ℝ
  have h := sq_nonneg ‖w - (a • x + b • y)‖
  rw [norm_sub_sq_real,norm_add_sq_real,hw,norm_smul,norm_smul,hx,hy] at h
  simp only [inner_add_right,real_inner_smul_right,real_inner_smul_left,hxy,
    real_inner_comm x w,real_inner_comm y w,Real.norm_eq_abs,mul_one,mul_zero,
    sq_abs] at h
  unfold a b at h
  linarith only [h]

/- The projection formula used by the local quadratic score. -/
theorem projected (x p y : E) (residual : ⟪x-p,y⟫_ℝ = 0) (ny : ‖y‖ ≤ 1) :
    ⟪x,y⟫_ℝ^2 ≤ ‖p‖^2 := by
  rw [inner_sub_left,sub_eq_zero] at residual
  rw [residual]
  apply sq_le_sq.mpr
  rw [abs_of_nonneg (norm_nonneg _)]
  exact (abs_real_inner_le_norm _ _).trans
    ((mul_le_mul_of_nonneg_left ny (norm_nonneg _)).trans_eq (mul_one _))

theorem projected_optimal (x p : E) (residual : ⟪x-p,p⟫_ℝ = 0)
    (hp : p ≠ 0) :
    ‖(‖p‖⁻¹:ℝ) • p‖ = 1 ∧ ⟪x,(‖p‖⁻¹:ℝ) • p⟫_ℝ = ‖p‖ := by
  rw [inner_sub_left,sub_eq_zero,real_inner_self_eq_norm_sq] at residual
  have h := norm_pos_iff.mpr hp
  rw [norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr h),inv_mul_cancel₀ h.ne',
    real_inner_smul_right,residual]
  exact ⟨rfl,by field_simp⟩

theorem cross_budget (a b c d : ℝ) (u : a+d ≤ 1) (v : b+c ≤ 1) :
    (a+b)/2+(c+d)/2 ≤ 1 := by linarith

/- If top two eigenvalues sum to at most one, the score on a unit
   direction with squared axial component x cannot exceed max(x,1/2). -/
theorem cap (q m l x : ℝ) (mx : 0 ≤ x) (ux : x ≤ 1)
    (lo : 0 ≤ l) (order : l ≤ m) (trace : m+l ≤ 1)
    (spec : q ≤ m*x+l*(1-x)) (high : 1/2 < q) :
    1/2 < m ∧ l < m ∧ q ≤ x := by
  have h := mul_nonneg (sub_nonneg.mpr order) (sub_nonneg.mpr ux)
  have big : 1/2 < m := by linarith
  have small : l < m := by linarith
  have half : 1/2 < x := by
    by_contra! z
    linarith [mul_nonneg (sub_nonneg.mpr order) (sub_nonneg.mpr z)]
  refine ⟨big,small,?_⟩
  linarith [mul_le_mul_of_nonneg_right trace mx,
    mul_nonneg lo (show 0 ≤ 2*x-1 by linarith)]

theorem fixed_pair (c a b m l z : ℝ)
    (ca : c^2 ≤ a) (cb : c^2 ≤ b) (high : 1/2 < c^2)
    (hz : z^2 ≤ 1) (lo : 0 ≤ l) (order : l ≤ m) (trace : m+l ≤ 1)
    (spec : (a+b)/2 ≤ m*z^2+l*(1-z^2)) :
    c ≤ |z| ∧ l < m := by
  have h := cap _ _ _ _ (sq_nonneg z) hz lo order trace spec (by linarith)
  exact ⟨(le_abs_self c).trans (sq_le_sq.mp (by linarith [h.2.2] : c^2 ≤ z^2)),h.2.1⟩

theorem frame_budget (x y z : ℝ) (unit : x^2+y^2+z^2 ≤ 1) : x^2+y^2 ≤ 1 :=
  by linarith [sq_nonneg z]

theorem one_trial {ι : Type*} (s : Finset ι) (p a x : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (mass : ∑ i ∈ s, p i = 1)
    (decoder : ∀ i ∈ s, (a i)^2 ≤ 1) :
    (∑ i ∈ s, p i*a i*x i)^2 ≤ ∑ i ∈ s, p i*(x i)^2 := by
  have h := Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul s (f:=p)
    (g:=fun i => p i*(x i)^2) (r:=fun i => p i*a i*x i) hp
    (fun i hi => mul_nonneg (hp i hi) (sq_nonneg _))
    (by
      intro i hi
      linarith only [mul_le_mul_of_nonneg_left (decoder i hi)
        (mul_nonneg (sq_nonneg (p i)) (sq_nonneg (x i)))])
  rw [mass,one_mul] at h
  exact h

theorem joint_budget {ι : Type*} (s : Finset ι) (p x y : ι → ℝ)
    (hp : ∀ i ∈ s, 0 ≤ p i) (mass : ∑ i ∈ s, p i = 1)
    (unit : ∀ i ∈ s, (x i)^2+(y i)^2 ≤ 1) :
    (∑ i ∈ s, p i*(x i)^2)+(∑ i ∈ s, p i*(y i)^2) ≤ 1 := by
  rw [← Finset.sum_add_distrib,← mass]
  exact Finset.sum_le_sum (fun i hi => by
    rw [← mul_add]
    exact (mul_le_mul_of_nonneg_left (unit i hi) (hp i hi)).trans_eq (mul_one _))

theorem orientation (x y u : E) (hx : ‖x‖=1) (hy : ‖y‖=1) (hu : ‖u‖=1)
    (a : 0 ≤ ⟪x,u⟫_ℝ) (b : 0 ≤ ⟪y,u⟫_ℝ)
    (ax : 1/2 < ⟪x,u⟫_ℝ^2) (by' : 1/2 < ⟪y,u⟫_ℝ^2) :
    0 < ⟪x,y⟫_ℝ := by
  have z : 1/2 < ⟪x,u⟫_ℝ*⟪y,u⟫_ℝ := by
    rcases le_total ⟪x,u⟫_ℝ ⟪y,u⟫_ℝ with h|h
    · linarith [mul_le_mul_of_nonneg_left h a]
    · linarith [mul_le_mul_of_nonneg_right h b]
  have h := sq_le_sq.mpr (abs_real_inner_le_norm (x+y) u |>.trans
    (le_abs_self (‖x+y‖*‖u‖)))
  rw [hu,mul_one,inner_add_left,norm_add_sq_real,hx,hy] at h
  linarith

theorem convex_witness {ι : Type*} (s : Finset ι) (x : ι → E) (p : ι → ℝ) (u : E)
    (hu : ‖u‖ ≤ 1) (hp : ∀ i ∈ s, 0 ≤ p i) (mass : ∑ i ∈ s, p i = 1)
    (hx : ∀ i ∈ s, 1 ≤ ⟪x i,u⟫_ℝ) :
    1 ≤ ‖∑ i ∈ s, p i • x i‖ := by
  have h := real_inner_le_norm (∑ i ∈ s, p i • x i) u
  rw [sum_inner] at h
  simp only [real_inner_smul_left] at h
  have t : ∑ i ∈ s, p i ≤ ∑ i ∈ s, p i*⟪x i,u⟫_ℝ :=
    Finset.sum_le_sum (fun i hi => le_mul_of_one_le_right (hp i hi) (hx i hi))
  exact mass.symm.trans_le (t.trans (h.trans
    ((mul_le_mul_of_nonneg_left hu (norm_nonneg _)).trans_eq (mul_one _))))

/- Exact local-to-global theorem in dimension at most three. Rescale
   each oriented target by its own required positive contrast. -/
theorem three_suffice [Module.Finite ℝ E] (dim : Module.finrank ℝ E ≤ 3)
    (s : Set E) (fin : s.Finite) (ne : s.Nonempty) (a : E)
    (sep : ∀ x ∈ s, 0 < ⟪x,a⟫_ℝ)
    (small : ∀ (ι : Type) [Fintype ι] (x : ι → E), range x ⊆ s →
      Fintype.card ι ≤ 3 → ∃ u : E, ‖u‖ ≤ 1 ∧ ∀ i, 1 ≤ ⟪x i,u⟫_ℝ) :
    ∃ u : E, ‖u‖ = 1 ∧ ∀ x ∈ s, 1 ≤ ⟪x,u⟫_ℝ := by
  have cv := convex_convexHull ℝ s
  obtain ⟨v,hv,hmin⟩ := exists_norm_eq_iInf_of_complete_convex
    (ne.mono (subset_convexHull ℝ s)) (fin.isCompact_convexHull ℝ).isComplete cv 0
  have support (x : E) (hx : x ∈ s) : ‖v‖^2 ≤ ⟪x,v⟫_ℝ := by
    have t := (norm_eq_iInf_iff_real_inner_le_zero cv hv).mp hmin x (subset_convexHull ℝ s hx)
    rw [zero_sub,inner_neg_left,inner_sub_right,real_inner_self_eq_norm_sq,
      real_inner_comm x v] at t
    linarith
  obtain ⟨ι, inst, x, w, incl, ai, pos, mass, bary⟩ := eq_pos_convex_span_of_mem_convexHull hv
  have inside (i : ι) := incl (mem_range_self i)
  have vn : v ≠ 0 := by
    intro h
    have t := congrArg (fun z => ⟪z,a⟫_ℝ) bary
    simp only [sum_inner,real_inner_smul_left,h,inner_zero_left] at t
    have p (i : ι) := mul_pos (pos i) (sep _ (inside i))
    have e := (Finset.sum_eq_zero_iff_of_nonneg (fun i _ => (p i).le)).mp t
    have empty : ∑ i, w i = 0 := Finset.sum_eq_zero fun i hi =>
      False.elim ((p i).ne (e i hi).symm)
    linarith
  have face (i : ι) : ⟪x i,v⟫_ℝ = ‖v‖^2 := by
    have z : ∑ i, w i*(⟪x i,v⟫_ℝ-‖v‖^2) = 0 := by
      simp only [mul_sub,Finset.sum_sub_distrib,← Finset.sum_mul,mass]
      have t := congrArg (fun z => ⟪z,v⟫_ℝ) bary
      simp only [sum_inner,real_inner_smul_left,real_inner_self_eq_norm_sq] at t
      linarith
    have p (j : ι) := mul_nonneg (pos j).le (sub_nonneg.mpr (support _ (inside j)))
    have e := (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => p j)).mp z i (Finset.mem_univ _)
    exact sub_eq_zero.mp ((mul_eq_zero.mp e).resolve_left (pos i).ne')
  have li : LinearIndependent ℝ x := by
    rw [Fintype.linearIndependent_iff]
    intro c hc
    have t := congrArg (fun z => ⟪z,v⟫_ℝ) hc
    simp only [sum_inner,real_inner_smul_left,face,← Finset.sum_mul,inner_zero_left] at t
    have z := (mul_eq_zero.mp t).resolve_right (pow_ne_zero 2 (norm_ne_zero_iff.mpr vn))
    apply (affineIndependent_iff_of_fintype ℝ x).mp ai c z
    rw [Finset.weightedVSub_eq_weightedVSubOfPoint_of_sum_eq_zero _ _ _ z (0:E)]
    simpa using hc
  obtain ⟨u,hu,inner⟩ := small ι x incl (li.fintype_card_le_finrank.trans dim)
  have lower := convex_witness Finset.univ x w u hu (fun i _ => (pos i).le) mass
    (fun i _ => inner i)
  rw [bary] at lower
  have hpos := norm_pos_iff.mpr vn
  refine ⟨(‖v‖⁻¹:ℝ) • v,?_,?_⟩
  · rw [norm_smul,Real.norm_eq_abs,abs_of_pos (inv_pos.mpr hpos),inv_mul_cancel₀ hpos.ne']
  · intro y hy
    rw [real_inner_smul_right,le_inv_mul_iff₀ hpos]
    linarith [support y hy,mul_le_mul_of_nonneg_left lower hpos.le]

theorem shared_axis_angle (x y u : E) (hx : ‖x‖=1) (hy : ‖y‖=1) (hu : ‖u‖=1)
    (c : ℝ) (a : c ≤ ⟪x,u⟫_ℝ) (b : c ≤ ⟪y,u⟫_ℝ) (pos : 0 ≤ c) :
    2*c^2-1 ≤ ⟪x,y⟫_ℝ := by
  have h := real_inner_le_norm (x+y) u
  rw [hu,mul_one,inner_add_left] at h
  have t := pow_le_pow_left₀ (by positivity : 0 ≤ 2*c)
    (by linarith : 2*c ≤ ‖x+y‖) 2
  rw [norm_add_sq_real,hx,hy] at t
  linarith only [t]

theorem two_records (a b : E) (t : ℝ)
    (plus : ‖a+b‖ ≤ 1+t) (minus : ‖a-b‖ ≤ 1-t) :
    ‖a+b‖ + ‖a-b‖ ≤ 2 ∧
    ‖a‖^2 + ‖b‖^2 ≤ 1 + ⟪a,b⟫_ℝ^2 := by
  have h := pow_le_pow_left₀ (norm_nonneg _) plus 2
  have k := pow_le_pow_left₀ (norm_nonneg _) minus 2
  rw [norm_add_sq_real] at h
  rw [norm_sub_sq_real] at k
  have p : ‖a‖ ≤ 1 := by
    have z := norm_add_le (a+b) (a-b)
    rw [show a+b+(a-b)= (2:ℝ) • a by rw [two_smul]; abel,
        norm_smul,Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)] at z
    linarith
  have q : |⟪a,b⟫_ℝ| ≤ 1 := by
    have z := norm_sub_le (a+b) (a-b)
    rw [show a+b-(a-b)= (2:ℝ) • b by rw [two_smul]; abel,
        norm_smul,Real.norm_of_nonneg (by norm_num : (0:ℝ) ≤ 2)] at z
    exact (abs_real_inner_le_norm _ _).trans
      ((mul_le_mul p (by linarith : ‖b‖ ≤ 1) (norm_nonneg _) (by norm_num)).trans_eq (one_mul _))
  refine ⟨by linarith,?_⟩
  rcases le_total ⟪a,b⟫_ℝ t with u|u
  · linarith [mul_nonneg (sub_nonneg.mpr u)
      (show 0 ≤ 2-t-⟪a,b⟫_ℝ by linarith [(abs_le.mp q).2,norm_nonneg (a-b)])]
  · linarith [mul_nonneg (sub_nonneg.mpr u)
      (show 0 ≤ 2+t+⟪a,b⟫_ℝ by linarith [(abs_le.mp q).1,norm_nonneg (a+b)])]

theorem propagation (a b n : E) (hn : ‖n‖=1) (t : ℝ)
    (minus : ‖a-b‖ ≤ 1-t) : ⟪a,n⟫_ℝ+t-1 ≤ ⟪b,n⟫_ℝ := by
  have h := real_inner_le_norm (a-b) n
  rw [hn,mul_one,inner_sub_left] at h
  linarith

theorem calibration (v w : E) (hv : v ≠ 0) (δ : ℝ) (err : ‖v-w‖ ≤ δ) :
    1 - ⟪v, w⟫_ℝ / ‖v‖ ≤ 1 - ‖v‖ + δ := by
  have h := real_inner_le_norm v (v-w)
  rw [inner_sub_right,real_inner_self_eq_norm_sq] at h
  have t : ‖v‖-δ ≤ ⟪v,w⟫_ℝ/‖v‖ := by
    rw [le_div_iff₀ (norm_pos_iff.mpr hv)]
    linarith [mul_le_mul_of_nonneg_left err (norm_nonneg v)]
  linarith

theorem split_fidelity (p q : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1) :
    (√(p*q)+√((1-p)*(1-q)))^2 + (p-q)^2 +
      (√(p*(1-p))-√(q*(1-q)))^2 = 1 := by
  have u := sub_nonneg.mpr hp.2
  have v := sub_nonneg.mpr hq.2
  have prod : √(p*q)*√((1-p)*(1-q)) = √(p*(1-p))*√(q*(1-q)) := by
    rw [← Real.sqrt_mul (mul_nonneg hp.1 hq.1), ← Real.sqrt_mul (mul_nonneg hp.1 u)]
    congr 1
    ring
  linear_combination Real.sq_sqrt (mul_nonneg hp.1 hq.1) +
    Real.sq_sqrt (mul_nonneg u v) + Real.sq_sqrt (mul_nonneg hp.1 u) +
    Real.sq_sqrt (mul_nonneg hq.1 v) + 2*prod

theorem transverse (p q c t : ℝ) (hp : p ∈ Icc (0:ℝ) 1) (hq : q ∈ Icc (0:ℝ) 1)
    (hc : 0 ≤ c) (ht : 0 ≤ t) (test : c ≤ |p-q|)
    (trace : t ≤ √(p*q)+√((1-p)*(1-q))) : t ≤ √(1-c^2) := by
  have z := pow_le_pow_left₀ hc test 2
  rw [sq_abs] at z
  rw [← Real.sqrt_sq ht]
  apply Real.sqrt_le_sqrt
  linarith only [pow_le_pow_left₀ ht trace 2,z,split_fidelity p q hp hq,
    sq_nonneg (√(p*(1-p))-√(q*(1-q)))]

theorem contamination (predicted observed fraction : ℝ)
    (p : predicted ≤ 91/100) (o : 92/100 ≤ observed)
    (f : fraction ≤ 1) (bound : observed ≤ (1-fraction)*predicted+fraction) :
    1/9 ≤ fraction := by
  linarith [mul_le_mul_of_nonneg_left p (sub_nonneg.mpr f)]

#print axioms two_vectors
#print axioms projected
#print axioms projected_optimal
#print axioms cross_budget
#print axioms cap
#print axioms fixed_pair
#print axioms frame_budget
#print axioms one_trial
#print axioms joint_budget
#print axioms orientation
#print axioms convex_witness
#print axioms three_suffice
#print axioms shared_axis_angle
#print axioms two_records
#print axioms propagation
#print axioms calibration
#print axioms split_fidelity
#print axioms transverse
#print axioms contamination
end
end Selection

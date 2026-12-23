import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination

open Set Filter Topology
namespace EdgeLaw
noncomputable section

-- The two coordinates obtained by testing the current balance in the S,L,R basis.
theorem currentCross (r a p q u v : ℝ) (hr : 0 < r)
    (hp : r*p = -a*u) (hq : r*q = -a*v) : p*v=q*u := by
  apply mul_left_cancel₀ hr.ne'
  linear_combination v*hp - u*hq

theorem costsReverse (f : ℝ → ℝ) (h : StrictMono f) (r a b c d : ℝ)
    (hr : 0 < r) (ab : a < b) (eq : r*(f a-f b) = f d-f c) : d < c := by
  have t := mul_neg_of_pos_of_neg hr (sub_neg.mpr (h ab))
  rw [eq] at t
  exact h.lt_iff_lt.mp (sub_neg.mp t)

def CloseTests (w : ℝ → ℝ) (x : ℝ) : Prop :=
  ∀ U ∈ 𝓝 x, ∃ a ∈ U, ∃ b ∈ U, ∃ c ∈ U, ∃ d ∈ U,
    a < b ∧ d < c ∧ w a * w d = w b * w c

theorem stationaryWeight (w : ℝ → ℝ) (x : ℝ) (hc : ContinuousAt (deriv w) x)
    (regular : ∀ᶠ t in 𝓝 x, DifferentiableAt ℝ w t ∧ 0 < w t)
    (test : CloseTests w x) : deriv w x = 0 := by
  rcases lt_trichotomy (deriv w x) 0 with neg | eq | pos
  · have ev := regular.and (hc.eventually (gt_mem_nhds neg))
    obtain ⟨l,u,hx,hsub⟩ := mem_nhds_iff_exists_Ioo_subset.mp ev
    obtain ⟨a,ha,b,hb,c,hc',d,hd,ab,dc,e⟩ := test _ (Ioo_mem_nhds hx.1 hx.2)
    have anti : StrictAntiOn w (Ioo l u) :=
      strictAntiOn_of_deriv_neg (convex_Ioo _ _)
        (fun _ ht => (hsub ht).1.1.continuousAt.continuousWithinAt)
        (fun _ ht => (hsub (interior_subset ht)).2)
    have m := mul_lt_mul_of_pos_right (anti ha hb ab) (hsub hd).1.2
    have n := mul_lt_mul_of_pos_left (anti hd hc' dc) (hsub hb).1.2
    exact (ne_of_gt (lt_trans n m) e).elim
  · exact eq
  · have ev := regular.and (hc.eventually (lt_mem_nhds pos))
    obtain ⟨l,u,hx,hsub⟩ := mem_nhds_iff_exists_Ioo_subset.mp ev
    obtain ⟨a,ha,b,hb,c,hc',d,hd,ab,dc,e⟩ := test _ (Ioo_mem_nhds hx.1 hx.2)
    have mono : StrictMonoOn w (Ioo l u) :=
      strictMonoOn_of_deriv_pos (convex_Ioo _ _)
        (fun _ ht => (hsub ht).1.1.continuousAt.continuousWithinAt)
        (fun _ ht => (hsub (interior_subset ht)).2)
    have m := mul_lt_mul_of_pos_right (mono ha hb ab) (hsub hd).1.2
    have n := mul_lt_mul_of_pos_left (mono hd hc' dc) (hsub hb).1.2
    exact (ne_of_lt (lt_trans m n) e).elim

theorem weightFlat (w : ℝ → ℝ) (A : ℝ)
    (reg : ∀ t ∈ Ioo 0 A, DifferentiableAt ℝ w t ∧ 0 < w t)
    (hc : ∀ t ∈ Ioo 0 A, ContinuousAt (deriv w) t)
    (test : ∀ t ∈ Ioo 0 A, CloseTests w t)
    (x y : ℝ) (hx : 0 < x) (hy : y < A) (lt : x < y) : w y = w x := by
  have inside : Icc x y ⊆ Ioo 0 A :=
    fun _ ht => ⟨lt_of_lt_of_le hx ht.1, lt_of_le_of_lt ht.2 hy⟩
  obtain ⟨c,hc',e⟩ := exists_deriv_eq_slope w lt
    (fun t ht => (reg t (inside ht)).1.continuousAt.continuousWithinAt)
    (fun t ht => (reg t (inside (Ioo_subset_Icc_self ht))).1.differentiableWithinAt)
  have ci := inside (Ioo_subset_Icc_self hc')
  have stat := stationaryWeight w c (hc c ci)
    (mem_of_superset (Ioo_mem_nhds ci.1 ci.2) (fun t ht => reg t ht)) (test c ci)
  rw [stat, eq_div_iff (sub_ne_zero.mpr lt.ne')] at e
  linarith

-- The two cost differences on a family of small collinear perturbations.
def PairedSlope (f : ℝ → ℝ) (x y r : ℝ) : Prop :=
  ∃ A B : ℝ → ℝ, A 0 = x ∧ B 0 = y ∧ HasDerivAt A 0 0 ∧ HasDerivAt B 0 0 ∧
   (fun t => r*(f (A t + t)-f (A t - t))) =ᶠ[𝓝 0]
    (fun t => f (B t + r*t)-f (B t - r*t))

theorem slopeEquality (f : ℝ → ℝ) (x y r : ℝ) (hr : 0 < r)
    (hx : DifferentiableAt ℝ f x) (hy : DifferentiableAt ℝ f y)
    (pair : PairedSlope f x y r) : deriv f x = deriv f y := by
  obtain ⟨A,B,A0,B0,hA,hB,h⟩ := pair
  have id0 : HasDerivAt (fun t : ℝ => t) 1 0 := hasDerivAt_id' 0
  have hp := hx.hasDerivAt.comp_of_eq 0 (hA.add id0) (by simp [A0])
  have hm := hx.hasDerivAt.comp_of_eq 0 (hA.sub id0) (by simp [A0])
  have gp := hy.hasDerivAt.comp_of_eq 0 (hB.add (id0.const_mul r)) (by simp [B0])
  have gm := hy.hasDerivAt.comp_of_eq 0 (hB.sub (id0.const_mul r)) (by simp [B0])
  have e := (((hp.sub hm).const_mul r).congr_of_eventuallyEq h.symm).unique (gp.sub gm)
  apply mul_left_cancel₀ hr.ne'
  linarith

theorem contractToPole (D : ℝ → ℝ) (r R : ℝ)
    (h0 : 0 < r) (h1 : r < 1) (hc : ContinuousAt D 0)
    (step : ∀ t ∈ Ioo 0 R, D t = D (r*t)) (x : ℝ) (hx : x ∈ Ioo 0 R) :
    D x = D 0 := by
  have orbit (n : ℕ) : D (r^n*x) = D x := by
    induction n with
    | zero => simp
    | succ n ih =>
      have lt := lt_of_le_of_lt (mul_le_of_le_one_left hx.1.le
        (pow_le_one₀ (n := n) h0.le h1.le)) hx.2
      rw [pow_succ', mul_assoc, ← step _ ⟨mul_pos (pow_pos h0 _) hx.1,lt⟩, ih]
  have e : Tendsto (fun n : ℕ => r^n*x) atTop (𝓝 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one h0.le h1).mul_const x
  have z : Tendsto (fun n : ℕ => D (r^n*x)) atTop (𝓝 (D 0)) := hc.tendsto.comp e
  simp_rw [orbit] at z
  exact tendsto_nhds_unique tendsto_const_nhds z

theorem costShape (f X : ℝ → ℝ) (r R M : ℝ)
    (h0 : 0 < r) (h1 : r < 1) (zero : X 0 = 0) (free : f 0 = 0)
    (pole : ContinuousAt (fun t => deriv f (X t)) 0)
    (reg : ∀ x ∈ Ioo 0 R, DifferentiableAt ℝ f (X x))
    (tests : ∀ x ∈ Ioo 0 R, PairedSlope f (X x) (X (r*x)) r)
    (onto : ∀ t ∈ Ioo 0 M, ∃ x ∈ Ioo 0 R, X x = t)
    (cont : ContinuousOn f (Icc 0 M))
    (b : ℝ) (hb : b ∈ Ioc 0 M) : f b = deriv f 0 * b := by
  have flat := contractToPole (fun t => deriv f (X t)) r R h0 h1 pole (by
    intro t ht
    exact slopeEquality f _ _ r h0 (reg t ht)
      (reg _ ⟨mul_pos h0 ht.1, lt_trans (mul_lt_of_lt_one_left ht.1 h1) ht.2⟩)
      (tests t ht))
  have d (t : ℝ) (ht : t ∈ Ioo 0 b) : HasDerivAt f (deriv f 0) t := by
    obtain ⟨x,hx,h⟩ := onto t ⟨ht.1,lt_of_lt_of_le ht.2 hb.2⟩
    have p := flat x hx
    rw [zero] at p
    rw [← h, ← p]
    exact (reg x hx).hasDerivAt
  obtain ⟨c,_,eq⟩ := exists_hasDerivAt_eq_slope f (fun _ => deriv f 0) hb.1
    (cont.mono (Icc_subset_Icc le_rfl hb.2)) d
  rw [free,sub_zero,sub_zero,eq_div_iff hb.1.ne'] at eq
  exact eq.symm
end
end EdgeLaw

#print axioms EdgeLaw.currentCross
#print axioms EdgeLaw.costsReverse
#print axioms EdgeLaw.stationaryWeight
#print axioms EdgeLaw.weightFlat
#print axioms EdgeLaw.slopeEquality
#print axioms EdgeLaw.contractToPole
#print axioms EdgeLaw.costShape

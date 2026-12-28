import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Topology.Algebra.InfiniteSum.Basic

/-! R351. A finite column certificate for an invariant graph subspace.
Indices run from 0 to 16 for the example. Columns need not be normalized
or even independent for the algebraic intertwining and readout identities. -/

namespace Embed351
noncomputable section

variable {I E F : Type*} [Fintype I] [AddCommGroup E] [Module ℝ E]
    [AddCommGroup F] [Module ℝ F]

def inclusion (u : I → E) : (I → ℝ) →ₗ[ℝ] E where
  toFun x := ∑ i, x i • u i
  map_add' x y := by simp only [Pi.add_apply,add_smul,Finset.sum_add_distrib]
  map_smul' a x := by
    simp only [Pi.smul_apply,smul_eq_mul,RingHom.id_apply,Finset.smul_sum,mul_smul]

def action (K : I → I → ℝ) : Module.End ℝ (I → ℝ) where
  toFun x i := ∑ j, K i j * x j
  map_add' x y := by
    ext i
    simp only [Pi.add_apply,mul_add,Finset.sum_add_distrib]
  map_smul' a x := by
    ext i
    simp only [Pi.smul_apply,smul_eq_mul,RingHom.id_apply,Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => mul_left_comm _ _ _

variable (L : Module.End ℝ E) (K : I → I → ℝ) (u : I → E)

/-- Check one column per clock position. K i j is row i of column j. -/
def columns : Prop := ∀ j, L (u j) = ∑ i, K i j • u i

theorem intertwine (h : columns L K u) (x : I → ℝ) :
    L (inclusion u x) = inclusion u (action K x) := by
  unfold columns at h
  change L (∑ j, x j • u j) = ∑ i, (∑ j, K i j * x j) • u i
  simp only [map_sum,map_smul,h,Finset.smul_sum,Finset.sum_smul,mul_smul]
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun i _ =>
    Finset.sum_congr rfl fun j _ => smul_comm _ _ _

theorem powers (h : columns L K u) (x : I → ℝ) (n : ℕ) :
    (L^n) (inclusion u x) = inclusion u ((action K ^ n) x) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [pow_succ',pow_succ',mul_apply_eq_comp,mul_apply_eq_comp,ih,intertwine L K u h]

/-- Arbitrary finite real linear combinations of powers, including constants. -/
def poly (A : Module.End ℝ E) (s : Finset ℕ) (a : ℕ → ℝ) (x : E) :=
  ∑ n ∈ s, a n • (A ^ n) x

theorem polynomial (h : columns L K u) (x : I → ℝ) (s : Finset ℕ) (a : ℕ → ℝ) :
    poly L s a (inclusion u x) = inclusion u (poly (action K) s a x) := by
  simp only [poly,map_sum,map_smul,powers L K u h]

theorem endpoint (D : E →ₗ[ℝ] F) (k : I) (r : F)
    (off : ∀ j, j ≠ k → D (u j) = 0) (hit : D (u k) = r) (x : I → ℝ) :
    D (inclusion u x) = x k • r := by
  change D (∑ i, x i • u i) = _
  rw [map_sum,Finset.sum_eq_single k]
  · rw [map_smul,hit]
  · intro j _ ne
    rw [map_smul,off j ne,smul_zero]
  · simp


section Coordinates
variable [DecidableEq I]

def unitAt (j : I) : I → ℝ := fun i => if i = j then 1 else 0

theorem column (j : I) : inclusion u (unitAt j) = u j := by
  change ∑ i, (if i = j then (1:ℝ) else 0) • u i = _
  simp [ite_smul]

theorem reassemble (S : (I → ℝ) →ₗ[ℝ] E) (x : I → ℝ) :
    inclusion (fun i => S (unitAt i)) x = S x := by
  have decomp : ∑ i, x i • unitAt i = x := by
    ext j
    simp [Finset.sum_apply,unitAt]
  change ∑ i, x i • S (unitAt i) = _
  conv => rhs; rw [← decomp]
  simp only [map_sum,map_smul]

theorem arbitrary_map (S : (I → ℝ) →ₗ[ℝ] E)
    (h : ∀ j, L (S (unitAt j)) = ∑ i, K i j • S (unitAt i)) (x : I → ℝ) :
    L (S x) = S (action K x) := by
  simpa only [reassemble] using intertwine L K (fun i => S (unitAt i)) h x

end Coordinates

section Path17
variable (v : Fin 17 → E)

/-- Neither guarded term wraps around. Column 0 omits the left neighbour
    and column 16 omits the right neighbour. -/
def stencil (i j : Fin 17) : ℝ :=
  (if i = j then 20 else 0)
  - (if j = 0 then 0 else if i = j-1 then 4 else 0)
  - (if j = 16 then 0 else if i = j+1 then 4 else 0)

def recurrence : Prop := ∀ j : Fin 17,
  L (v j) = (20 : ℝ) • v j
    - (if j = 0 then 0 else (4 : ℝ) • v (j-1))
    - (if j = 16 then 0 else (4 : ℝ) • v (j+1))

theorem certify (h : recurrence L v) : columns L stencil v := by
  intro j
  rw [h j]
  by_cases a : j = 0 <;> by_cases b : j = 16 <;>
    simp [stencil,a,b,sub_smul,Finset.sum_sub_distrib,ite_smul]

theorem path17 (h : recurrence L v) (x : Fin 17 → ℝ) :
    L (inclusion v x) = inclusion v (action stencil x) :=
  intertwine L stencil v (certify L v h) x

theorem terminal (h : recurrence L v) (D : E →ₗ[ℝ] F) (r : F)
    (off : ∀ j, j ≠ 16 → D (v j) = 0) (hit : D (v 16) = r)
    (s : Finset ℕ) (a : ℕ → ℝ) :
    D (poly L s a (v 0)) = (poly (action stencil) s a (unitAt 0) 16) • r := by
  rw [← column v 0,polynomial L stencil v (certify L v h),endpoint v D 16 r off hit]



/-- A local stencil cannot move a nonzero coefficient by more than one site. -/
theorem above (i j : Fin 17) (h : j.val < i.val) :
    stencil i j = if j.val+1 = i.val then -4 else 0 := by
  have bounds : ∀ i j : Fin 17, j.val < i.val →
      i ≠ j ∧ (j = 0 ∨ i ≠ j-1) ∧ j ≠ 16 ∧ (i = j+1 ↔ j.val+1 = i.val) := by
    decide
  obtain ⟨a,b,c,d⟩ := bounds i j h
  unfold stencil
  rw [ite_eq_right a,ite_eq_right c]
  rcases b with b|b
  · rw [ite_eq_left b]
    simp only [d]
    split <;> norm_num
  · rw [ite_eq_right b]
    simp only [ite_self,sub_zero,d]
    split <;> norm_num

theorem wavefront (n : ℕ) (i : Fin 17) (hi : n ≤ i.val) :
    ((action stencil)^n) (unitAt 0) i = if n = i.val then (-4 : ℝ)^n else 0 := by
  induction n generalizing i with
  | zero =>
    have cond : i = 0 ↔ 0 = i.val := by omega
    simp [unitAt,cond]
  | succ n ih =>
    let j : Fin 17 := ⟨n,by omega⟩
    have jval : j.val = n := rfl
    rw [pow_succ',mul_apply_eq_comp]
    change ∑ k, stencil i k * ((action stencil)^n) (unitAt 0) k = _
    rw [Finset.sum_eq_single j]
    · rw [above i j (by omega),ih j (by omega),jval,ite_eq_left rfl,pow_succ']
      split <;> simp
    · intro k _ kne
      have diff : k.val ≠ n := fun t => kne (Fin.ext t)
      by_cases high : n < k.val
      · rw [ih k (by omega),ite_eq_right (by omega),mul_zero]
      · rw [above i k (by omega),ite_eq_right (by omega),zero_mul]
    · simp

/-- This is a statement about matrix powers, not a delay in continuous time. -/
theorem first_power (h : recurrence L v) (D : E →ₗ[ℝ] F) (r : F)
    (off : ∀ j, j ≠ 16 → D (v j) = 0) (hit : D (v 16) = r)
    (n : ℕ) (hn : n ≤ 16) :
    D ((L^n) (v 0)) = if n = 16 then ((-4 : ℝ)^16) • r else 0 := by
  rw [← column v 0,powers L stencil v (certify L v h),endpoint v D 16 r off hit,
    wavefront n 16 hn]
  change (if n = 16 then (-4 : ℝ)^n else 0) • r = _
  by_cases eq : n = 16 <;> simp [eq]

end Path17


section Series

variable {G : Type*} [NormedAddCommGroup G] [NormedSpace ℝ G]

/-- Convergence is required only on the small path. Applying the inclusion
    term by term transports the series to the corresponding graph state. -/
theorem series (M : Module.End ℝ G) (w : I → G) (h : columns M K w)
    (a : ℕ → ℝ) (x y : I → ℝ)
    (hy : HasSum (fun n : ℕ => a n • (action K ^ n) x) y) :
    HasSum (fun n : ℕ => a n • (M ^ n) (inclusion w x)) (inclusion w y) := by
  have cont : Continuous (inclusion w) := by
    change Continuous (fun x : I → ℝ => ∑ i, x i • w i)
    exact continuous_finsetSum _ fun i _ => (continuous_apply i).smul continuous_const
  simpa only [Function.comp_def,map_smul,powers M K w h] using hy.map (inclusion w) cont

theorem terminal_series (M : Module.End ℝ G) (w : Fin 17 → G) (h : recurrence M w)
    (D : G →ₗ[ℝ] F) (r : F) (off : ∀ j, j ≠ 16 → D (w j) = 0) (hit : D (w 16) = r)
    (a : ℕ → ℝ) (y : Fin 17 → ℝ)
    (hy : HasSum (fun n : ℕ => a n • (action stencil ^ n) (unitAt 0)) y) :
    D (∑' n : ℕ, a n • (M ^ n) (w 0)) = y 16 • r := by
  have lifted := series stencil M w (certify M w h) a (unitAt 0) y hy
  rw [column] at lifted
  rw [lifted.tsum_eq,endpoint w D 16 r off hit]
end Series

end
end Embed351
#print axioms Embed351.intertwine
#print axioms Embed351.powers
#print axioms Embed351.polynomial
#print axioms Embed351.endpoint
#print axioms Embed351.column
#print axioms Embed351.reassemble
#print axioms Embed351.arbitrary_map
#print axioms Embed351.certify
#print axioms Embed351.path17
#print axioms Embed351.terminal
#print axioms Embed351.above
#print axioms Embed351.wavefront
#print axioms Embed351.first_power
#print axioms Embed351.series
#print axioms Embed351.terminal_series

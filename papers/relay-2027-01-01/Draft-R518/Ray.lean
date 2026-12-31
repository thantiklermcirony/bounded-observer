import Inside
import Mathlib.Tactic.Module

namespace Inside518.Ray

variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V] (D : Inside514.Device V)

/-- If the base acts as a common scalar below one, any positive step
toward the normalized idempotent already forces the endpoint to be physical.
The base itself need not be supplied as a physical record. -/
theorem endpoint (w B : V) (r s : ℝ) (hr : 0 ≤ r) (lt : r < 1) (hs : 0 < s)
    (tw : D.t w = 1) (tb : D.t B = 1) (ww : D.j w w = r • w)
    (wb : D.j w B = r • B) (bb : D.j B B = B)
    (start : w + s • (B-w) ∈ D.C) : B ∈ D.C := by
  let A := {a : ℝ | w + a • (B-w) ∈ D.C}
  have wt (a : ℝ) : D.t (w + a • (B-w)) = 1 := by simp [tw, tb]
  have sq (a : ℝ) : D.j (w + a • (B-w)) (w + a • (B-w)) =
      (r + (1-r)*a^2) • w + (2*r*a + (1-2*r)*a^2) • (B-w) := by
    simp only [map_add, map_sub, map_smul, LinearMap.add_apply, LinearMap.sub_apply,
      LinearMap.smul_apply, D.symm B w, wb, ww, bb]
    module
  have cap (a : ℝ) (ha : a ∈ A) : a ≤ 1 := by
    have h := D.candidate.weight (D.branches _ ha _ ha).2
    change 0 ≤ D.t (D.n (w + a • (B-w)) (w + a • (B-w)) -
      D.j (w + a • (B-w)) (w + a • (B-w))) at h
    rw [map_sub, D.total, wt, sq] at h
    simp only [map_add, map_smul, map_sub, tw, tb, smul_eq_mul] at h
    have le : a^2 ≤ 1 := by
      apply le_of_mul_le_mul_left _ (sub_pos.mpr lt)
      linarith only [h]
    linarith only [le, sq_nonneg (a-1)]
  have bounded : BddAbove A := ⟨1, fun a ha => cap a ha⟩
  have closed : IsClosed A := D.closed.preimage
    (continuous_const.add (continuous_id.smul continuous_const))
  let a := sSup A
  have ha : a ∈ A := closed.csSup_mem ⟨s, start⟩ bounded
  have pos : 0 < a := lt_of_lt_of_le hs (le_csSup bounded start)
  let m := 1+r+(1-r)*a^2
  let n := a+2*r*a+(1-2*r)*a^2
  have hm : 0 < m := add_pos_of_pos_of_nonneg (by linarith only [hr])
    (mul_nonneg (sub_pos.mpr lt).le (sq_nonneg _))
  have plus := (D.branches _ ha _ ha).1
  rw [D.identical, wt, one_smul, sq] at plus
  have move : m • w + n • (B-w) ∈ D.C := by
    rw [show m • w + n • (B-w) = w + a • (B-w) +
      ((r + (1-r)*a^2) • w + (2*r*a + (1-2*r)*a^2) • (B-w)) by
        unfold m n
        module]
    exact plus
  have next : n/m ∈ A := by
    have h := D.scale (inv_pos.mpr hm).le move
    rw [smul_add, inv_smul_smul₀ hm.ne', smul_smul, ← div_eq_inv_mul] at h
    exact h
  have maximal : n ≤ a*m := (div_le_iff₀ hm).mp (le_csSup bounded next)
  have eq : a = 1 := by
    apply le_antisymm (cap a ha)
    by_contra! small
    have grow : 0 < n - a*m := by
      rw [show n - a*m = a*(1-a)*(r+(1-r)*a) by unfold n m; ring]
      exact mul_pos (mul_pos pos (sub_pos.mpr small))
        (add_pos_of_nonneg_of_pos hr (mul_pos (sub_pos.mpr lt) pos))
    exact (not_lt_of_ge maximal) (sub_pos.mp grow)
  change w + a • (B-w) ∈ D.C at ha
  simpa [eq] using ha

/-- The quarter-scale reference and the one-third physical step. -/
theorem quarter (w B : V) (tw : D.t w = 1) (tb : D.t B = 1)
    (ww : D.j w w = (1/4 : ℝ) • w) (wb : D.j w B = (1/4 : ℝ) • B)
    (bb : D.j B B = B) (start : w + (1/3 : ℝ) • (B-w) ∈ D.C) : B ∈ D.C := by
  exact endpoint D w B (1/4) (1/3) (by norm_num) (by norm_num) (by norm_num)
    tw tb ww wb bb start

end Inside518.Ray

#print axioms Inside518.Ray.endpoint
#print axioms Inside518.Ray.quarter

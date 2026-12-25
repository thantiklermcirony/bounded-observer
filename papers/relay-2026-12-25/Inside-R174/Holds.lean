import Reassembly
open Reassembly Set Filter Topology
noncomputable section
namespace Holds

abbrev Mom (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] := V →L[ℝ] ℝ

variable {S V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

structure Sample (S V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  L : Lab S V
  xs : List V
  ys : List V
  before : xs.length = L.n
  after : ys.length = L.n
  compare : L.path (L.rack xs) (L.rack ys)
  unit : ℝ
  pos : 0 < unit

def change (r : Sample S V) : V := r.unit • (r.ys.sum - r.xs.sum)

theorem zero (r : Sample S V) : change r = 0 := by
  unfold change
  rw [paired r.L r.before r.after r.compare,sub_self,smul_zero]

def Hold (S : Type*) (d : V) : Prop :=
  ∃ seq : ℕ → Sample S V, Tendsto (fun n => change (seq n)) atTop (𝓝 d)

theorem rest {x : V} (h : Hold S x) : x = 0 := by
  obtain ⟨seq, eq⟩ := h
  simp only [zero] at eq
  exact tendsto_nhds_unique eq tendsto_const_nhds

structure Bank (V : Type*) [NormedAddCommGroup V] [NormedSpace ℝ V] where
  a : Mom V
  F : Mom V → V
  K : Mom V →L[ℝ] V
  slope : HasFDerivAt F K a

variable (B : Bank V)

structure Trial (B : Bank V) (S : Type*) (p : Mom V) (d : V) where
  U : Set ℝ
  op : IsOpen U
  con : IsPreconnected U
  start : 0 ∈ U
  finish : 1 ∈ U
  G : ℝ → V
  H : ℝ → V
  base : Hold S (G 0)
  along : ∀ s ∈ U, Hold S (G s + B.F B.a + H s)
  move : ∀ s ∈ U, ∀ᶠ t in 𝓝 s,
    Hold S (G s + B.F (B.a + (t - s) • p) + H t)
  replace : Hold S (d + B.F B.a + H 1)

variable {p : Mom V} {d : V}

theorem increment (T : Trial B S p d) (s : ℝ) (hs : s ∈ T.U) :
    ∀ᶠ t in 𝓝 s, T.G t = T.G s + B.F (B.a + (t-s) • p) - B.F B.a := by
  filter_upwards [T.op.mem_nhds hs,T.move s hs] with t ht h
  have e := (rest (T.along t ht)).trans (rest h).symm
  exact eq_sub_iff_add_eq.mpr (add_right_cancel e)

theorem differential (T : Trial B S p d) (s : ℝ) (hs : s ∈ T.U) :
    HasDerivAt T.G (B.K p) s := by
  have w : HasDerivAt (fun t => B.a + (t-s) • p) p s := by
    simpa using ((((hasDerivAt_id' s).sub_const s).smul_const p).const_add B.a)
  have b : HasFDerivAt B.F B.K (B.a + (s-s) • p) := by simpa using B.slope
  have m := ((b.comp_hasDerivAt s w).const_add (T.G s)).sub_const (B.F B.a)
  exact m.congr_of_eventuallyEq (increment B T s hs)

theorem transfer (T : Trial B S p d) : d = B.K p := by
  have m : ∀ t ∈ T.U, HasDerivAt (fun u => T.G u - u • B.K p) 0 t := by
    intro t ht
    have h := (differential B T t ht).sub ((hasDerivAt_id' t).smul_const (B.K p))
    rw [one_smul,sub_self] at h
    exact h
  have h := T.op.is_const_of_deriv_eq_zero T.con
    (fun t ht => (m t ht).differentiableAt.differentiableWithinAt)
    (fun t ht => (m t ht).deriv) T.finish T.start
  have r := (rest T.replace).trans (rest (T.along 1 T.finish)).symm
  have g : d = T.G 1 := add_right_cancel (add_right_cancel r)
  rw [rest T.base,zero_smul,sub_zero,one_smul] at h
  exact g.trans (sub_eq_zero.mp h)

end Holds
#print axioms Holds.zero
#print axioms Holds.rest
#print axioms Holds.increment
#print axioms Holds.differential
#print axioms Holds.transfer

import TwoRadii
import Floor
import Mathlib.Analysis.Subadditive

namespace Sparse
open Filter Topology
noncomputable section
variable {Q P : Type*} [AddCommGroup Q] [AddCommGroup P]
variable {F : Q → P → ℝ}

theorem allSectors (pool : Floor.Pool F) (positive : ∀ p, 0 ≤ F 0 p)
    (v : P) : ∃ r : ℝ, ∀ a : Q,
    Tendsto (fun n : ℕ => F a (n • v) / n) atTop (𝓝 r) := by
  have sub : Subadditive (fun n : ℕ => F 0 (n • v)) := by
    intro i j
    simp only [add_nsmul]
    simpa only [zero_add] using pool 0 0 (i • v) (j • v)
  have base := sub.tendsto_lim (by
    refine ⟨0,?_⟩
    rintro _ ⟨n,rfl⟩
    exact div_nonneg (positive _) (Nat.cast_nonneg n))
  have drop (c : ℝ) : Tendsto (fun n : ℕ => c / n) atTop (𝓝 0) :=
    tendsto_const_nhds.div_atTop tendsto_natCast_atTop_atTop
  refine ⟨sub.lim, fun a => ?_⟩
  have left := base.sub (drop (F (0-a) 0))
  have right := base.add (drop (F (a-0) 0))
  rw [sub_zero] at left
  rw [add_zero] at right
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le left right
  · intro n
    simp only [← sub_div]
    exact div_le_div_of_nonneg_right
      (sub_le_iff_le_add.mpr (Floor.shift pool 0 a (n • v))) (Nat.cast_nonneg n)
  · intro n
    simp only [← add_div]
    exact div_le_div_of_nonneg_right (Floor.shift pool a 0 (n • v)) (Nat.cast_nonneg n)

def Visits (F : Q → P → ℝ) (a : Q) (v : P) (d q : ℝ) : Prop :=
  ∃ (n : ℕ → ℕ) (y : ℕ → ℝ), Tendsto n atTop atTop ∧ (∀ i, 0 ≤ y i) ∧
    Tendsto (fun i => (y i)^2) atTop (𝓝 q) ∧
    Tendsto (fun i => F a (n i • v) / (n i : ℝ) - d - y i) atTop (𝓝 0)

omit [AddCommGroup Q] in
theorem identify {d q r : ℝ} {a : Q} {v : P}
    (t : Tendsto (fun n : ℕ => F a (n • v) / n) atTop (𝓝 r))
    (seen : Visits F a v d q) : 0 ≤ r - d ∧ (r-d)^2 = q := by
  obtain ⟨n,y,up,sgn,sq,err⟩ := seen
  have lim : Tendsto y atTop (𝓝 (r-d)) := by
    have z := ((t.comp up).sub (tendsto_const_nhds (x:=d))).sub err
    rw [sub_zero] at z
    refine z.congr' (Eventually.of_forall (fun i => ?_))
    change F a (n i • v) / (n i : ℝ) - d - (F a (n i • v) / (n i : ℝ) - d - y i) = y i
    ring
  exact ⟨ge_of_tendsto lim (Eventually.of_forall sgn),tendsto_nhds_unique (lim.pow 2) sq⟩

theorem common (pool : Floor.Pool F) (positive : ∀ p, 0 ≤ F 0 p)
    {a b : Q} {v : P} {d e q w : ℝ}
    (ap : Visits F a v d q) (am : Visits F a (-v) (-d) q)
    (bp : Visits F b v e w) (bm : Visits F b (-v) (-e) w) : d=e ∧ q=w := by
  obtain ⟨r,t⟩ := allSectors pool positive v
  obtain ⟨s,u⟩ := allSectors pool positive (-v)
  obtain ⟨h,k⟩ := identify (t a) ap
  obtain ⟨i,j⟩ := identify (u a) am
  obtain ⟨p,g⟩ := identify (t b) bp
  obtain ⟨m,f⟩ := identify (u b) bm
  have da : r-d = s- -d := by nlinarith only [h,i,k,j]
  have db : r-e = s- -e := by nlinarith only [p,m,g,f]
  have eq : d=e := by linarith only [da,db]
  exact ⟨eq,by rw [← k,← g,eq]⟩

theorem sharedSquares {I J : Type*} [Fintype I] [Fintype J]
    (pool : Floor.Pool F) (positive : ∀ p, 0 ≤ F 0 p)
    {a b : Q} {v : P} {d e q w t u x y : ℝ} {A : I → ℝ} {B : J → ℝ}
    (h : 0 < t^2) (k : t^2 < u^2) (m : 0 < x^2) (n : x^2 < y^2)
    (al : TwoRadii.factored A q t) (ah : TwoRadii.factored A q u)
    (bl : TwoRadii.factored B w x) (bh : TwoRadii.factored B w y)
    (ap : Visits F a v d q) (am : Visits F a (-v) (-d) q)
    (bp : Visits F b v e w) (bm : Visits F b (-v) (-e) w) :
    d=e ∧ ∀ i j, (A i)^2 = (B j)^2 := by
  have z := common pool positive ap am bp bm
  have sa := TwoRadii.recover h k (TwoRadii.combine al) (TwoRadii.combine ah)
  have sb := TwoRadii.recover m n (TwoRadii.combine bl) (TwoRadii.combine bh)
  exact ⟨z.1,fun i j => (sa i).trans (z.2.trans (sb j).symm)⟩

end
end Sparse

#print axioms Sparse.allSectors
#print axioms Sparse.identify
#print axioms Sparse.common
#print axioms Sparse.sharedSquares

import FullPrice
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost BandEdge Rack NodeAverage RefTable OrbitRack
open scoped InnerProductSpace
namespace ReadingPorts

variable {ι Y : Type*} [Fintype ι] [Fintype Y] [DecidableEq ι] [DecidableEq Y]
  {K h R n : ℕ}

theorem separate {X : ι → Space n} {p : Fin n → ℝ} {q : ι → ℝ} {t : ℝ}
    (a : Device p X q h R t) (i j : ι) (u v : Fin (h*R)) :
    ⟪roll (cost p) t X u.val i,roll (cost p) t X v.val j⟫_ℂ =
      if i = j ∧ u = v then 1 else 0 := by
  by_cases d : u = v
  · subst v
    have s := invariant (cost p) t X 0 0 u.val i j
    rw [zero_add,orthonormal_iff_ite.mp a.read.start] at s
    simpa only [and_true] using s
  have aux (f g : ι) (l r : Fin (h*R)) (lt : l < r) :
      ⟪roll (cost p) t X l.val f,roll (cost p) t X r.val g⟫_ℂ = 0 := by
    have dif : l.val < r.val := lt
    have m := r.isLt
    have st := invariant (cost p) t X 0 (r.val-l.val) l.val f g
    rw [zero_add,Nat.sub_add_cancel dif.le] at st
    exact st.trans (PhaseRead.vanishes a.read f g _ (by omega) (by omega))
  simp only [d,and_false,ite_false]
  rcases lt_or_gt_of_ne d with l|r
  · exact aux i j u v l
  · rw [← inner_conj_symm,aux j i v u r,map_zero]

variable (e : (ι × Y × Fin K) ≃ Fin n) (y : Y) (t W : ℝ)

/-- The occupied states are full trajectories. Every other coordinate
    is a single basis vector in the unused part of the spectrum. -/
def slot (a : ι × Y × Fin K) : Space n :=
  if a.2.1 = y then roll (cost (bath e y t W)) t (frame e y) a.2.2.val a.1
  else EuclideanSpace.single (e a) 1

theorem unused (i : ι) (m : ℕ) (a : ι × Y × Fin K) (z : a.2.1 ≠ y) :
    ⟪EuclideanSpace.single (e a) 1,roll (cost (bath e y t W)) t (frame e y) m i⟫_ℂ = 0 := by
  rw [EuclideanSpace.inner_single_left]
  rcases a with ⟨j,u,l⟩
  simp only at z
  simp [roll,frame,atCell,z]

variable (d : (ι × Y × Fin (h*R)) ≃ Fin n) [Nonempty ι]

theorem ortho (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) :
    Orthonormal ℂ (slot d y t W) := by
  apply orthonormal_iff_ite.mpr
  rintro ⟨i,a,u⟩ ⟨j,b,v⟩
  by_cases z : a=y
  · subst a
    by_cases r : b=y
    · subst b
      simpa [slot] using separate (clock y t W d hh hr ht) i j u v
    · rw [← inner_conj_symm]
      have w := unused d y t W i u.val (j,b,v) r
      simp [slot,r,Ne.symm r,w]
  · by_cases r : b=y
    · subst b
      have w := unused d y t W j v.val (i,a,u) z
      simp [slot,z,w]
    · have s := orthonormal_iff_ite.mp ((EuclideanSpace.basisFun (Fin n) ℂ).orthonormal.comp d
        d.injective) (i,a,u) (j,b,v)
      simpa [slot,z,r,Function.comp_def,EuclideanSpace.basisFun_apply] using s

omit [Fintype ι] [Fintype Y] [DecidableEq ι] [Nonempty ι] in
def assign (a : ι → Fin K → Y) (w : ι × Y × Fin K) : ι × Y × Fin K :=
  (w.1, Equiv.swap y (a w.1 w.2.2) w.2.1, w.2.2)

omit [Fintype ι] [Fintype Y] [DecidableEq ι] [Nonempty ι] in
theorem unique (a : ι → Fin K → Y) : Function.Injective (assign y a) := by
  have h : Function.Involutive (assign y a) := by
    rintro ⟨i,b,z⟩
    simp [assign]
  exact h.injective

theorem install (hh : 0 < h) (hr : 0 < R) (ht : 0 < t) (a : ι → Fin (h*R) → Y) :
    ∃ B : OrthonormalBasis (ι × Y × Fin (h*R)) ℂ (Space n), ∀ i (l : Fin (h*R)),
      roll (cost (bath d y t W)) t (frame d y) l.val i = B (i,a i l,l) := by
  have : Nonempty Y := ⟨y⟩
  have : Nonempty (Fin (h*R)) := ⟨⟨0,Nat.mul_pos hh hr⟩⟩
  have g := (ortho y t W d hh hr ht).comp (assign y a) (unique y a)
  have big := g.linearIndependent.span_eq_top_of_card_eq_finrank
    (by simpa only [Space,finrank_euclideanSpace] using Fintype.card_congr d)
  refine ⟨OrthonormalBasis.mk g big.ge,fun i l => ?_⟩
  rw [OrthonormalBasis.coe_mk]
  simp [assign,slot]

end ReadingPorts

#print axioms ReadingPorts.separate
#print axioms ReadingPorts.unused
#print axioms ReadingPorts.ortho
#print axioms ReadingPorts.unique
#print axioms ReadingPorts.install

import InsideKernel.Skeleton
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace Inside536.Orbit
open InsideKernel.Reconstruction Matrix
open scoped Matrix.Norms.L2Operator

variable {M : Type*} [Monoid M] [StarMul M] {n : ℕ}

theorem unitStep (Q : QuantumWeb M n) (g : M) (hg : star g * g = 1) :
    Q.act g ∈ Matrix.unitaryGroup (Fin n) ℂ := by
  apply Matrix.mem_unitaryGroup_iff'.mpr
  rw [Matrix.star_eq_conjTranspose, ← Q.echo, ← map_mul, hg, map_one]

theorem late (Q : QuantumWeb M n) (g : M) (hg : star g * g = 1)
    (test : Matrix (Fin n) (Fin n) ℂ → ℝ) (h : Continuous test)
    (a : ℝ) (ha : a < test 1) (T : ℕ) :
    ∃ k > T, a < test (Q.act (g^k)) := by
  obtain ⟨d,hd,near⟩ := Metric.continuousAt_iff.mp (h.continuousAt (x := 1))
    (test 1 - a) (by linarith)
  obtain ⟨t,ht,back⟩ := whole_comes_back (Q.act g) (unitStep Q g hg) hd T
  refine ⟨t, ht, ?_⟩
  rw [map_pow]
  have c := near (x := (Q.act g)^t) (by rw [dist_eq_norm]; exact back)
  rw [Real.dist_eq] at c
  linarith [(abs_lt.mp c).1]

theorem selected (Q : QuantumWeb M n) (g : M) (hg : star g * g = 1)
    (available mark : Matrix (Fin n) (Fin n) ℂ → ℝ)
    (hav : Continuous available) (hm : Continuous mark)
    (v a : ℝ) (hv : v < available 1) (ha : mark 1 < a * available 1)
    (T : ℕ) :
    ∃ k > T, v < available (Q.act (g^k)) ∧
      mark (Q.act (g^k)) < a * available (Q.act (g^k)) := by
  let test := fun X => min (available X - v) (a * available X - mark X)
  have hc : Continuous test := (hav.sub continuous_const).min
    ((continuous_const.mul hav).sub hm)
  have h0 : 0 < test 1 := lt_min (sub_pos.mpr hv) (sub_pos.mpr ha)
  obtain ⟨k,hk,good⟩ := late Q g hg test hc 0 h0 T
  exact ⟨k,hk,sub_pos.mp (lt_min_iff.mp good).1,sub_pos.mp (lt_min_iff.mp good).2⟩

theorem noRise (Q : QuantumWeb M n) (g : M) (hg : star g * g = 1)
    (available mark : Matrix (Fin n) (Fin n) ℂ → ℝ)
    (hav : Continuous available) (hm : Continuous mark)
    (initial : 0 < available 1) (k : ℕ) (live : 0 < available (Q.act (g^k)))
    (order : ∀ i j : ℕ, i ≤ j → 0 < available (Q.act (g^i)) →
      0 < available (Q.act (g^j)) →
      mark (Q.act (g^i)) / available (Q.act (g^i)) ≤
      mark (Q.act (g^j)) / available (Q.act (g^j))) :
    mark (Q.act (g^k)) / available (Q.act (g^k)) = mark 1 / available 1 := by
  have lo := order 0 k (Nat.zero_le _) (by simpa using initial) live
  simp only [pow_zero,map_one] at lo
  refine le_antisymm ?_ lo
  by_contra! high
  obtain ⟨j,hj,openj,small⟩ := selected Q g hg available mark hav hm 0 _
    initial ((div_lt_iff₀ initial).mp high) k
  exact not_lt_of_ge (order k j hj.le live openj) ((div_lt_iff₀ openj).mpr small)

theorem finiteLaw (W : M → ℂ) (law : Law W) :
    ∃ (d : ℕ) (Q : QuantumWeb M d), (∀ j, (Q.act j).trace = W j) ∧
    ∀ (g : M), star g * g = 1 →
    ∀ (a p : Matrix (Fin d) (Fin d) ℂ → ℝ), Continuous a → Continuous p →
    ∀ v r : ℝ, v < a 1 → p 1 < r * a 1 →
    ∀ T : ℕ, ∃ k > T, v < a (Q.act (g^k)) ∧ p (Q.act (g^k)) < r * a (Q.act (g^k)) := by
  obtain ⟨d,Q,t⟩ := (one_law_iff_quantum W).mp law
  exact ⟨d,Q,t, selected Q⟩

end Inside536.Orbit

namespace Inside536.Web
open InsideKernel.Reconstruction Matrix

def line : Links ℤ where
  Hom _ _ := Unit
  id _ := ()
  comp _ _ := ()
  echo _ := ()
  id_comp _ := rfl
  comp_id _ := rfl
  assoc _ _ _ := rfl
  echo_echo _ := rfl
  echo_comp _ _ := rfl

noncomputable def records : RecordWeb line (fun _ => 1) where
  act _ := 1
  act_id _ := rfl
  act_comp _ _ := by simp
  act_echo _ := by simp

theorem everyFinitePart :
    ∀ F : Finset ℤ, Law (anyStep (L := line.sub F) (fun _ _ => 1)) := by
  let W : ∀ x, line.Hom x x → ℂ := fun _ _ => 1
  have h : ∀ x (g : line.Hom x x), (records.act g).trace = W x g := by
    intro x g
    simp [records, W]
  exact (one_law_everywhere line W).mpr ⟨_,records,h⟩

def move (k : ℤ) := k + 1
def undo (k : ℤ) := k - 1
def read (k : ℤ) : ℕ := if 0 ≤ k then 1 else 0

theorem inverse (k : ℤ) : undo (move k) = k ∧ move (undo k) = k := by
  simp [undo,move]

theorem growth (k : ℤ) : read k ≤ read (move k) := by
  unfold read move
  split_ifs <;> omega

theorem strict : read (-1) < read (move (-1)) := by decide

end Inside536.Web

#print axioms Inside536.Orbit.unitStep
#print axioms Inside536.Orbit.late
#print axioms Inside536.Orbit.selected
#print axioms Inside536.Orbit.noRise
#print axioms Inside536.Orbit.finiteLaw
#print axioms Inside536.Web.everyFinitePart
#print axioms Inside536.Web.inverse
#print axioms Inside536.Web.growth
#print axioms Inside536.Web.strict

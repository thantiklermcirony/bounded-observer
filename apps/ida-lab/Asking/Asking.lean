import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith

namespace Asking

/- Population fractions on one roster. Y is the binary report if asked.
   y = P(Y), s = P(R1), a = P(Y,R1), r = P(R0), x = P(Y,R0).
   R1 and R0 are returns with and without prompting. k bounds the total
   mass where these two potential returns differ. No sampling model. -/

/-- Within a report stratum of mass m, p and q are the masses returning
    with and without the prompt. j is the mass returning under both.
    The four cells are j, p-j, q-j, m-p-q+j. -/
def Slice (m p q j : ℝ) : Prop :=
  0 ≤ j ∧ j ≤ p ∧ j ≤ q ∧ p+q-j ≤ m

/-- A joint law on the eight cells, with a common budget across strata. -/
def Compatible (y a s r k x : ℝ) : Prop :=
  ∃ u z : ℝ, Slice y a x u ∧ Slice (1-y) (s-a) (r-x) z ∧
    (a-u)+(x-u)+((s-a)-z)+((r-x)-z) ≤ k

/-- No joint law can spend less than the absolute change within a stratum. -/
theorem floorCost (m p q j : ℝ) (cells : Slice m p q j) :
    |q-p| ≤ (p-j)+(q-j) := by
  obtain ⟨_,hp,hq,_⟩ := cells
  apply abs_le.mpr
  constructor <;> linarith

/-- Nesting the smaller return set inside the larger one attains that cost.
    No conditioning by division is needed, even for an empty stratum. -/
theorem nest (m p q : ℝ) (hp : 0 ≤ p) (pm : p ≤ m) (hq : 0 ≤ q) (qm : q ≤ m) :
    Slice m p q (min p q) ∧ (p-min p q)+(q-min p q) = |q-p| := by
  rcases le_total p q with he|he
  · rw [min_eq_left he, abs_of_nonneg (sub_nonneg.mpr he)]
    exact ⟨⟨hp, le_rfl, he, by linarith⟩, by linarith⟩
  · rw [min_eq_right he, abs_of_nonpos (sub_nonpos.mpr he)]
    exact ⟨⟨hq, he, le_rfl, by linarith⟩, by linarith⟩

/-- The two signed changes add to h. The absolute changes share one budget. -/
theorem budget (d h k : ℝ) :
    |d|+|h-d| ≤ k ↔ |h| ≤ k ∧ (h-k)/2 ≤ d ∧ d ≤ (h+k)/2 := by
  constructor
  · intro cost
    have pos := le_abs_self d
    have neg := neg_le_abs d
    have restPos := le_abs_self (h-d)
    have restNeg := neg_le_abs (h-d)
    exact ⟨abs_le.mpr ⟨by linarith, by linarith⟩, by linarith, by linarith⟩
  · rintro ⟨net,lo,hi⟩
    obtain ⟨left,right⟩ := abs_le.mp net
    rcases le_total 0 d with hd|hd
    · rw [abs_of_nonneg hd]
      rcases le_total 0 (h-d) with ht|ht
      · rw [abs_of_nonneg ht]
        linarith
      · rw [abs_of_nonpos ht]
        linarith
    · rw [abs_of_nonpos hd]
      rcases le_total 0 (h-d) with ht|ht
      · rw [abs_of_nonneg ht]
        linarith
      · rw [abs_of_nonpos ht]
        linarith

/-- Any feasible table respects both the net change and the clipped interval. -/
theorem bounds (y a s r k x : ℝ) (law : Compatible y a s r k x) :
    |r-s| ≤ k ∧
    max 0 (max (y+r-1) (a+(r-s-k)/2)) ≤ x ∧
    x ≤ min y (min r (a+(r-s+k)/2)) := by
  obtain ⟨u,z,yes,no,cap⟩ := law
  have cy := floorCost y a x u yes
  have cn := floorCost (1-y) (s-a) (r-x) z no
  have eq : r-s-(x-a) = (r-x)-(s-a) := by linarith
  have cost : |x-a|+|r-s-(x-a)| ≤ k := by
    rw [eq]
    linarith
  obtain ⟨net,lo,hi⟩ := (budget (x-a) (r-s) k).mp cost
  obtain ⟨u0,ua,ux,uy⟩ := yes
  obtain ⟨z0,za,zx,zy⟩ := no
  exact ⟨net, max_le (by linarith) (max_le (by linarith) (by linarith)),
    le_min (by linarith) (le_min (by linarith) (by linarith))⟩

/-- For each proposed x in the interval, the two nested tables witness an
    admissible law. The four prompt-cell inequalities are the data checks. -/
theorem sharp (y a s r k x : ℝ)
    (ha : 0 ≤ a) (ay : a ≤ y) (as' : a ≤ s) (sa : s-a ≤ 1-y)
    (net : |r-s| ≤ k)
    (lo : max 0 (max (y+r-1) (a+(r-s-k)/2)) ≤ x)
    (hi : x ≤ min y (min r (a+(r-s+k)/2))) :
    Compatible y a s r k x := by
  obtain ⟨hx,low⟩ := max_le_iff.mp lo
  obtain ⟨frechetLo,dl⟩ := max_le_iff.mp low
  obtain ⟨xy,high⟩ := le_min_iff.mp hi
  obtain ⟨xr,du⟩ := le_min_iff.mp high
  obtain ⟨yes,cy⟩ := nest y a x ha ay hx xy
  obtain ⟨no,cn⟩ := nest (1-y) (s-a) (r-x) (by linarith) sa
    (by linarith) (by linarith)
  have cost := (budget (x-a) (r-s) k).mpr ⟨net,by linarith,by linarith⟩
  rw [show r-s-(x-a) = (r-x)-(s-a) by linarith] at cost
  exact ⟨min a x, min (s-a) (r-x), yes, no, by linarith⟩

/-- Exact characterization without any implicit assumption on the margins. -/
theorem identified (y a s r k x : ℝ) :
    Compatible y a s r k x ↔
      0 ≤ a ∧ a ≤ y ∧ a ≤ s ∧ s-a ≤ 1-y ∧ |r-s| ≤ k ∧
      max 0 (max (y+r-1) (a+(r-s-k)/2)) ≤ x ∧
      x ≤ min y (min r (a+(r-s+k)/2)) := by
  constructor
  · intro law
    have interval := bounds y a s r k x law
    obtain ⟨u,z,⟨u0,ua,ux,uy⟩,⟨z0,za,zx,zy⟩,_⟩ := law
    exact ⟨by linarith, by linarith, by linarith, by linarith, interval⟩
  · rintro ⟨ha,ay,as',sa,net,lo,hi⟩
    exact sharp y a s r k x ha ay as' sa net lo hi

/-- Given valid observed margins, the net change is the only obstacle to
    a nonempty interval. In particular its lower endpoint is feasible. -/
theorem feasible (y a s r k : ℝ)
    (ha : 0 ≤ a) (ay : a ≤ y) (as' : a ≤ s) (sa : s-a ≤ 1-y)
    (hr : 0 ≤ r) (r1 : r ≤ 1) :
    (∃ x : ℝ, Compatible y a s r k x) ↔ |r-s| ≤ k := by
  constructor
  · rintro ⟨x,law⟩
    exact (bounds y a s r k x law).1
  · intro net
    obtain ⟨left,right⟩ := abs_le.mp net
    refine ⟨max 0 (max (y+r-1) (a+(r-s-k)/2)),
      sharp y a s r k _ ha ay as' sa net le_rfl ?_⟩
    apply max_le
    · exact le_min (by linarith) (le_min hr (by linarith))
    apply max_le
    · exact le_min (by linarith) (le_min (by linarith) (by linarith))
    · exact le_min (by linarith) (le_min (by linarith) (by linarith))

end Asking
#print axioms Asking.floorCost
#print axioms Asking.nest
#print axioms Asking.budget
#print axioms Asking.bounds
#print axioms Asking.sharp
#print axioms Asking.identified
#print axioms Asking.feasible

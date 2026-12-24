import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/- Scalar core of the summary theorem. Bounds on symmetric secants
   are inputs. No assumption of a spatial coordinate system. -/
namespace Chords
open Set
noncomputable section

def err (e : ℝ) (h : ℝ → ℝ) : Prop :=
  ∀ a ∈ Icc (0:ℝ) 1, ∀ b ∈ Icc (0:ℝ) 1,
    |h b-h a - 2*(h ((a+3*b)/4) - h ((3*a+b)/4))| ≤ 3*e

def quad (p q r t : ℝ) : ℝ :=
  (1-t)*(1-2*t)*p + 4*t*(1-t)*q + t*(2*t-1)*r

theorem balanced_slope (l r u v slope k e : ℝ)
    (a : |r-l-2*k*slope| ≤ e)
    (b : |v-u-k*slope| ≤ e) :
    |r-l-2*(v-u)| ≤ 3*e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem midpoint_pair (x y z : ℝ) : quad 0 (z/4) 0 x + y = x*(1-x)*z + y := by
  unfold quad
  ring

theorem subtract (p q r e : ℝ) (h : ℝ → ℝ) (hh : err e h) :
    err e (fun x => h x - quad p q r x) := by
  intro a ha b hb
  have u := hh a ha b hb
  convert u using 2
  unfold quad
  ring

theorem grid (x0 x1 x2 x3 x4 x5 x6 x7 x8 e : ℝ)
    (h0 : |x4-x0-2*(x3-x1)| ≤ 3*e)
    (h1 : |x5-x1-2*(x4-x2)| ≤ 3*e)
    (h2 : |x6-x2-2*(x5-x3)| ≤ 3*e)
    (h3 : |x7-x3-2*(x6-x4)| ≤ 3*e)
    (h4 : |x8-x4-2*(x7-x5)| ≤ 3*e) :
    |8*x2 - 3*x0 - 6*x4 + x8| ≤ 48*e := by
  rw [abs_le] at *
  constructor <;> linarith

theorem quarter (e : ℝ) (h : ℝ → ℝ) (hh : err e h)
    (a b : ℝ) (ha : a ∈ Icc (0:ℝ) 1) (hb : b ∈ Icc (0:ℝ) 1) :
    |8*h ((3*a+b)/4) - 3*h a - 6*h ((a+b)/2) + h b| ≤ 48*e := by
  have ha0 := ha.1
  have ha1 := ha.2
  have hb0 := hb.1
  have hb1 := hb.2
  apply grid (h a) (h ((7*a+b)/8)) (h ((3*a+b)/4)) (h ((5*a+3*b)/8)) (h ((a+b)/2))
    (h ((3*a+5*b)/8)) (h ((a+3*b)/4)) (h ((a+7*b)/8)) (h b) e
  · convert hh a (by constructor <;> linarith) ((a+b)/2) (by constructor <;> linarith) using 1
    ring_nf
  · convert hh ((7*a+b)/8) (by constructor <;> linarith) ((3*a+5*b)/8) (by constructor <;> linarith) using 1
    ring_nf
  · convert hh ((3*a+b)/4) (by constructor <;> linarith) ((a+3*b)/4) (by constructor <;> linarith) using 1
    ring_nf
  · convert hh ((5*a+3*b)/8) (by constructor <;> linarith) ((a+7*b)/8) (by constructor <;> linarith) using 1
    ring_nf
  · convert hh ((a+b)/2) (by constructor <;> linarith) b (by constructor <;> linarith) using 1
    ring_nf

theorem contraction (e : ℝ) (h : ℝ → ℝ) (hh : err e h)
    (h0 : h 0 = 0) (hm : h (1/2) = 0) (h1 : h 1 = 0)
    (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) (peak : ∀ y ∈ Icc (0:ℝ) 1, |h y| ≤ |h x|) :
    |h x| ≤ 48*e := by
  have aux (a b : ℝ) (ha : a ∈ Icc (0:ℝ) 1) (hb : b ∈ Icc (0:ℝ) 1)
      (E : (3*a+b)/4=x) (z : h a = 0 ∨ h ((a+b)/2) = 0) : |h x| ≤ 48*e := by
    have m : (a+b)/2 ∈ Icc (0:ℝ) 1 := by
      constructor <;> linarith [ha.1,ha.2,hb.1,hb.2]
    have q := quarter e h hh a b ha hb
    rw [E, abs_le] at q
    have u := abs_le.mp (peak a ha)
    have v := abs_le.mp (peak b hb)
    have w := abs_le.mp (peak _ m)
    rcases z with f|f <;> rcases le_total 0 (h x) with g|g
    · rw [abs_of_nonneg g] at *; linarith
    · rw [abs_of_nonpos g] at *; linarith
    · rw [abs_of_nonneg g] at *; linarith
    · rw [abs_of_nonpos g] at *; linarith
  rcases le_total x (1/4) with l|l
  · exact aux 0 (4*x) (by constructor <;> norm_num) (by constructor <;> linarith [hx.1])
      (by ring) (.inl h0)
  rcases le_total x (3/4) with r|r
  · apply aux (2*x-1/2) (3/2-2*x) (by constructor <;> linarith)
      (by constructor <;> linarith) (by ring)
    right
    convert hm using 2
    ring
  exact aux 1 (4*x-3) (by constructor <;> norm_num) (by constructor <;> linarith [hx.2])
    (by ring) (.inl h1)

theorem stability (e : ℝ) (h : ℝ → ℝ) (hh : err e h)
    (cont : ContinuousOn h (Icc 0 1)) (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) :
    |h x - quad (h 0) (h (1/2)) (h 1) x| ≤ 48*e := by
  let f := fun y => h y - quad (h 0) (h (1/2)) (h 1) y
  have hc : ContinuousOn (fun y => |f y|) (Icc 0 1) := by
    apply ContinuousOn.abs
    apply cont.sub
    unfold quad
    fun_prop
  obtain ⟨z,hz,peak⟩ := isCompact_Icc.exists_isMaxOn ⟨x,hx⟩ hc
  have h0 : f 0=0 := by simp [f,quad]
  have hm : f (1/2)=0 := by norm_num [f,quad]
  have h1 : f 1=0 := by norm_num [f,quad]
  have z0 := contraction e f (subtract _ _ _ _ h hh) h0 hm h1 z hz
    (fun _ hy => peak hy)
  exact le_trans (peak hx) z0

theorem rigidity (h : ℝ → ℝ) (hh : err 0 h)
    (cont : ContinuousOn h (Icc 0 1)) (x : ℝ) (hx : x ∈ Icc (0:ℝ) 1) :
    h x = quad (h 0) (h (1/2)) (h 1) x := by
  apply sub_eq_zero.mp
  apply abs_nonpos_iff.mp
  simpa using stability 0 h hh cont x hx

theorem defect_at_summary (x y m cX cY cM z : ℝ)
    (a : (cX+cY)/2 = cM+z)
    (b : (x+y)/2 = m+z) :
    ((cX-x)+(cY-y))/2=cM-m := by linarith

theorem boundary_extension (x y : ℝ) (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h : (x+y)/2 = 0) : x=0 ∧ y=0 := by constructor <;> linarith

#print axioms balanced_slope
#print axioms midpoint_pair
#print axioms subtract
#print axioms grid
#print axioms quarter
#print axioms contraction
#print axioms stability
#print axioms rigidity
#print axioms defect_at_summary
#print axioms boundary_extension
end
end Chords

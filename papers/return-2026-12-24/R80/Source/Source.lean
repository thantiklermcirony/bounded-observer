import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Ring

/- Scalar steps of the source certification. The Hilbert-space and stationary
   instrument reductions are in the companion paper. -/
namespace Source
open Finset Real
noncomputable section

theorem sector (m k n : ℕ) (balance : n + k = m) : n = m-k := by
  rw [← balance,Nat.add_sub_cancel]

theorem bothEdges (lo hi m : ℝ) (ground : lo ≤ 0) (top : m ≤ hi) :
    m ≤ hi - lo := by linarith

theorem tail (p mass : ℝ) (fits : mass ≤ 1-p) :
    p ≤ 1-mass := by linarith

-- A source whose every pair has unbiased independent occupation numbers
-- forces variance n/4 in the emitted excitation count.
theorem moments (n μ F Q : ℝ) (mean : μ=n/2)
    (pair : F=n*(n-1)/4) (moment : Q=F+μ) :
    Q-μ^2=n/4 := by rw [moment,mean,pair]; ring

theorem span {ι : Type*} (J : Finset ι) (p x : ι → ℝ) (a b n : ℝ)
    (mass : ∑ i ∈ J, p i = 1)
    (positive : ∀ i ∈ J, 0 ≤ p i)
    (low : ∀ i ∈ J, a ≤ x i)
    (high : ∀ i ∈ J, x i ≤ b)
    (first : ∑ i ∈ J, p i * x i = n/2)
    (second : ∑ i ∈ J, p i * (x i)^2 = (n^2+n)/4) :
    n ≤ (b-a)^2 := by
  have h : 0 ≤ ∑ i ∈ J, p i*((x i-a)*(b-x i)) := by
    apply sum_nonneg
    intro i hi
    exact mul_nonneg (positive i hi)
      (mul_nonneg (sub_nonneg.mpr (low i hi)) (sub_nonneg.mpr (high i hi)))
  have eq : ∑ i ∈ J, p i*((x i-a)*(b-x i)) =
      (a+b)*(n/2)-(n^2+n)/4-a*b := by
    calc
      _ = ∑ i ∈ J, ((a+b)*(p i*x i)-p i*(x i)^2-a*b*p i) := by
        apply sum_congr rfl
        intro i _
        ring
      _ = _ := by
        simp only [sum_sub_distrib,← mul_sum,first,second,mass,mul_one]
  rw [eq] at h
  linarith only [h,sq_nonneg (a+b-n)]

theorem ends (a b μ : ℝ) :
    (μ-a)*(b-μ)=((b-a)^2-(a+b-2*μ)^2)/4 := by ring

theorem interpolate (v0 v1 v t : ℝ)
    (lo : v0≤v) (hi : v≤v1) (order : v0<v1)
    (choice : t=(v-v0)/(v1-v0)) :
    0≤t ∧ t≤1 ∧ (1-t)*v0+t*v1=v := by
  have pos := sub_pos.mpr order
  have eq := (eq_div_iff pos.ne').mp choice
  exact ⟨by rw [choice]; exact div_nonneg (sub_nonneg.mpr lo) pos.le,
         by rw [choice]; exact (div_le_iff₀ pos).mpr (by linarith),
         by linarith only [eq]⟩

-- Delete a uniformly random qubit from four and observe the population count.
structure Triple (p0 p1 p2 p3 p4 t0 t1 t2 t3 : ℝ) : Prop where
  left : t0=p0+p1/4
  midL : t1=3*p1/4+p2/2
  midR : t2=3*p3/4+p2/2
  right : t3=p4+p3/4

variable {p0 p1 p2 p3 p4 t0 t1 t2 t3 C : ℝ}

theorem reconstruct (h : Triple p0 p1 p2 p3 p4 t0 t1 t2 t3) :
    p0=t0-t1/3+p2/6 ∧ p1=4*t1/3-2*p2/3 ∧
    p3=4*t2/3-2*p2/3 ∧ p4=t3-t2/3+p2/6 := by
  obtain ⟨a,b,c,d⟩ := h
  exact ⟨by linarith,by linarith,by linarith,by linarith⟩

theorem endsVisible (h : Triple p0 p1 p2 p3 p4 t0 t1 t2 t3)
    (support : |C| ≤ 3*p2/8) :
    4*|C|/9+t0-t1/3≤p0 ∧ 4*|C|/9+t3-t2/3≤p4 := by
  obtain ⟨a,b,c,d⟩ := h
  exact ⟨by linarith,by linarith⟩

theorem finiteMargin (h : Triple p0 p1 p2 p3 p4 t0 t1 t2 t3)
    (support : |C| ≤ 3*p2/8)
    (left : 0.115≤t0) (right : 0.115≤t3)
    (ml : t1≤0.385) (mr : t2≤0.385)
    (w : 0.08≤|C|) :
    1/45≤p0 ∧ 1/45≤p4 := by
  obtain ⟨a,b⟩ := endsVisible h support
  exact ⟨by linarith,by linarith⟩

theorem exactCalibration (h : Triple p0 p1 p2 p3 p4 (1/8) (3/8) (3/8) (1/8))
    (shape : C=p2/4) (record : C=3/32) :
    p0=1/16 ∧ p1=1/4 ∧ p2=3/8 ∧ p3=1/4 ∧ p4=1/16 := by
  obtain ⟨a,b,c,d⟩ := h
  exact ⟨by linarith,by linarith,by linarith,by linarith,by linarith⟩

theorem odd : Triple 0 (1/2) 0 (1/2) 0 (1/8) (3/8) (3/8) (1/8) := by
  constructor <;> norm_num

theorem oddInvisible (support : |C| ≤ 3*(0:ℝ)/8) : C=0 := by
  exact abs_nonpos_iff.mp (by linarith)

theorem totalVariation (a b c d e x y z w : ℝ)
    (h : Triple a b c d e x y z w) :
    (|a|+|b|+|c|+|d|+|e|)/2 ≤
      (|x|+|w|)/2+5*(|y|+|z|)/6+4*|c|/3 := by
  obtain ⟨A,B,D,E⟩ := reconstruct h
  have aa : |a|≤|x|+|y|/3+|c|/6 := by
    rw [A]
    exact abs_le.mpr ⟨by linarith [neg_abs_le x,le_abs_self y,neg_abs_le c],
      by linarith [le_abs_self x,neg_abs_le y,le_abs_self c]⟩
  have bb : |b|≤4*|y|/3+2*|c|/3 := by
    rw [B]
    exact abs_le.mpr ⟨by linarith [neg_abs_le y,le_abs_self c],
      by linarith [le_abs_self y,neg_abs_le c]⟩
  have dd : |d|≤4*|z|/3+2*|c|/3 := by
    rw [D]
    exact abs_le.mpr ⟨by linarith [neg_abs_le z,le_abs_self c],
      by linarith [le_abs_self z,neg_abs_le c]⟩
  have ee : |e|≤|w|+|z|/3+|c|/6 := by
    rw [E]
    exact abs_le.mpr ⟨by linarith [neg_abs_le w,le_abs_self z,neg_abs_le c],
      by linarith [le_abs_self w,neg_abs_le z,le_abs_self c]⟩
  linarith only [aa,bb,dd,ee]

theorem robustness (d p r e t : ℝ)
    (close : d ≤ r + 8*e/3 + 4*|p|/3)
    (reflection : |p/4| ≤ t + 3*r/4) :
    d ≤ 5*r+8*e/3+16*t/3 := by
  rw [abs_div,abs_of_pos (show (0:ℝ)<4 by norm_num)] at reflection
  linarith

theorem counterfeit (q k c : ℝ)
    (price : q^2=3/32) (atten : c^2=3/4) (choice : 2*c*k=3*q) :
    q^2+2*k^2 = 21/32 ∧ -(q+q/3)*(q+q)/3 = -1/12 := by
  have eq := congrArg (fun t : ℝ => t^2) choice
  simp only [mul_pow] at eq
  rw [atten,price] at eq
  exact ⟨by linarith only [price,eq],by linarith only [price]⟩

end
end Source

#print axioms Source.sector
#print axioms Source.bothEdges
#print axioms Source.tail
#print axioms Source.moments
#print axioms Source.span
#print axioms Source.ends
#print axioms Source.interpolate
#print axioms Source.reconstruct
#print axioms Source.endsVisible
#print axioms Source.finiteMargin
#print axioms Source.exactCalibration
#print axioms Source.odd
#print axioms Source.oddInvisible
#print axioms Source.totalVariation
#print axioms Source.robustness
#print axioms Source.counterfeit

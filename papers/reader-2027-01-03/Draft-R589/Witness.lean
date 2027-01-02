import Mathlib

/- End of the travelling-reader bound. Distances and contractions are
   hypotheses, so this also applies to nonquantum models with the same rules. -/
namespace Witness

theorem triangle_budget {A B C D : Type*}
    [PseudoMetricSpace A] [PseudoMetricSpace B] [PseudoMetricSpace C] [PseudoMetricSpace D]
    (read : A → B) (erase : A → C) (out : B → D)
    (x y u v : A) (δ η : ℝ)
    (nearX : dist x u ≤ δ) (nearY : dist y v ≤ δ)
    (ce : ∀ a b, dist (erase a) (erase b) ≤ dist a b)
    (co : ∀ a b, dist (out (read a)) (out (read b)) ≤ dist a b)
    (product : dist (erase u) (erase v) = dist (out (read u)) (out (read v)))
    (condition : dist (out (read x)) (out (read y)) ≤ η) :
    dist (erase x) (erase y) ≤ η + 4*δ := by
  have q := dist_triangle (erase x) (erase u) (erase y)
  have p := dist_triangle (erase u) (erase v) (erase y)
  have r := dist_triangle (out (read u)) (out (read x)) (out (read v))
  have t := dist_triangle (out (read x)) (out (read y)) (out (read v))
  linarith [ce x u,ce v y,co u x,co y v,dist_comm u x,dist_comm v y]

theorem overlap (q : ℝ) (lo : 99098158/100000000 ≤ q) :
    1-q^2 ≤ (135/1000:ℝ)^2 := by
  nlinarith [mul_nonneg (sub_nonneg.mpr lo) (show 0 ≤ q+99098158/100000000 by linarith)]

theorem window (d a b : ℝ) (hd : d ≤ 135/1000)
    (ha : a ≤ 4/1000) (hb : b ≤ 1/1000) : d+a+b ≤ 14/100 := by
  linarith

theorem survival (d e : ℝ) (hn : 0 ≤ d) (hd : d ≤ 14/100)
    (he : e ≤ d^2) : 9804/10000 ≤ 1-e := by
  nlinarith

theorem must_keep (d q η : ℝ) (hd : d ≤ 14/100)
    (hel : q ≤ (1+η+4*d)/2) (want : 9/10 ≤ q) :
    24/100 ≤ η := by
  linarith

theorem erased (d q : ℝ) (hd : d ≤ 14/100)
    (hel : q ≤ (1+4*d)/2) : q ≤ 78/100 := by
  linarith
end Witness
#print axioms Witness.triangle_budget
#print axioms Witness.overlap
#print axioms Witness.window
#print axioms Witness.survival
#print axioms Witness.must_keep
#print axioms Witness.erased

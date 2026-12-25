import Tilt

namespace Future

theorem below (x : ℝ) (h : 0 ≤ x) : 3*x^2-2*x ≤ x^4 := by
  have g := mul_nonneg (mul_nonneg h (sq_nonneg (x-1))) (show 0 ≤ x+2 by linarith)
  linarith

theorem above (x : ℝ) (h : 0 ≤ x) (f : x ≤ 1) :
    x^4 ≤ (27/16)*x^2-(25/32)*x+3/32 := by
  have g := mul_nonneg (mul_nonneg (sq_nonneg (x-1/4)) (sub_nonneg.mpr f))
    (show 0 ≤ x+3/2 by linarith)
  linarith

structure Spectrum where
  count : ℕ
  w : ℕ → ℝ
  x : ℕ → ℝ
  pos : ∀ i, 0 ≤ w i
  norm : ∑ i ∈ Finset.range count, w i = 1
  lo : ∀ i, 0 ≤ x i
  hi : ∀ i, x i ≤ 1

def m (s : Spectrum) (n : ℕ) : ℝ :=
  ∑ i ∈ Finset.range s.count, s.w i * s.x i ^ n

theorem bounds (s : Spectrum) :
    3*m s 2-2*m s 1 ≤ m s 4 ∧
    m s 4 ≤ 27/16*m s 2-25/32*m s 1+3/32 ∧
    m s 4 ≤ m s 2 ∧ 0 ≤ m s 4 := by
  have a := Finset.sum_le_sum (s:=Finset.range s.count) (fun i _ =>
    mul_le_mul_of_nonneg_left (below (s.x i) (s.lo i)) (s.pos i))
  have b := Finset.sum_le_sum (s:=Finset.range s.count) (fun i _ =>
    mul_le_mul_of_nonneg_left (above (s.x i) (s.lo i) (s.hi i)) (s.pos i))
  simp only [mul_sub, mul_add, mul_left_comm (s.w _), Finset.sum_add_distrib,
    Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.sum_mul, s.norm] at a b
  unfold m
  simp only [pow_one]
  exact ⟨by linarith, by linarith, Finset.sum_le_sum (fun i _ =>
    mul_le_mul_of_nonneg_left (by
      have f := mul_nonneg (sq_nonneg (s.x i)) (show 0 ≤ 1 - s.x i ^ 2 by
        nlinarith [s.hi i,s.lo i])
      linarith) (s.pos i)),
    Finset.sum_nonneg (fun i _ => mul_nonneg (s.pos i) (pow_nonneg (s.lo i) _))⟩

noncomputable def score (a b c d e f : ℝ) : ℝ :=
  (42*c+150*d-39*a-89*b-3)/64-(e+f)/2

theorem gap (p q u v : Spectrum) (a b c d e f : ℝ)
    (pa : m p 1 = a+b) (qa : m q 1 = a-b)
    (pc : m p 2 = c+d) (qc : m q 2 = c-d)
    (ue : m u 2 = e+f) :
    score a b c d e f ≤ ((m p 4-m q 4) - (m u 4-m v 4))/2 := by
  unfold score
  linarith [(bounds p).1,(bounds q).2.1,(bounds u).2.2.1,(bounds v).2.2.2]

theorem robust (a b c d e f A B C D E F δ : ℝ)
    (ha : |a-A| ≤ δ) (hb : |b-B| ≤ δ) (hc : |c-C| ≤ δ)
    (hd : |d-D| ≤ δ) (he : |e-E| ≤ δ) (hf : |f-F| ≤ δ) :
    score A B C D E F - 6*δ ≤ score a b c d e f := by
  unfold score
  linarith [(abs_le.mp ha).2,(abs_le.mp hb).2,(abs_le.mp hc).1,
    (abs_le.mp hd).1,(abs_le.mp he).2,(abs_le.mp hf).2]

end Future
#print axioms Future.below
#print axioms Future.above
#print axioms Future.bounds
#print axioms Future.gap
#print axioms Future.robust

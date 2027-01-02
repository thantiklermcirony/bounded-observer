import Mathlib
open Finset
namespace OpticalMix

theorem sqCarrier (c d e t : ℝ) (he : e^2=1) (ht : t^2=1/4) :
    e * (e*c+d*t)^2 = e*(c^2+d^2/4) + 2*c*d*t := by
  linear_combination (e*c^2+2*c*d*t)*he + e*d^2*ht

theorem source (s : ℝ) :
    (1229^2-1220^2) + s*(6622^2-6626^2) = 22041 - 52992*s := by ring

theorem detCarrier (s : ℝ) :
    (9-4*s)*(22041+52992*s)-(9+4*s)*(22041-52992*s)=777528*s := by ring

theorem sample (M R n a b c d : ℝ) :
    ((M/2-(n+R))/2*a + (n+R+M/2)/2*b -
     ((M/2-(n-R))/2*d + (n-R+M/2)/2*c)) =
    M*(a+b-c-d)/4 + R*(b-a-d+c)/2 + n*(b-a+d-c)/2 := by ring

theorem populations (M n r : ℤ) (h : 4 ∣ M) (h' : 2 ∣ n-r)
    (hm : 250000 ≤ M) (hn : |n| ≤ 10000) (hr : |r| ≤ 17) :
    ∃ i j : ℤ, 0 ≤ i ∧ i ≤ M/2 ∧ 0 ≤ j ∧ j ≤ M/2 ∧ i+j-M/2=n ∧ i-j=r := by
  refine ⟨M/4 + (n+r)/2, M/4 + (n-r)/2, ?_⟩
  rw [abs_le] at hn hr
  omega

theorem sectorParity (A B C D E F G H : ℤ) :
    (A-E+B-F+C-G+D-H) + 2*(E+F+G+H) = A+B+C+D+E+F+G+H := by ring

theorem residues (x y : ℤ) (h : 64 ∣ x-y) (g : 25 ∣ x-y) : 1600 ∣ x-y := by
  omega

theorem cancel (a b c d R n : ℝ) :
    a*(b*R+d*n)-b*(a*R+c*n)=(a*d-b*c)*n := by ring

theorem bestSlope (a b c d s : ℝ) :
    (a^2+b^2)*((c+s*a)^2+(d+s*b)^2) =
      (a*d-b*c)^2 + (a*c+b*d+s*(a^2+b^2))^2 := by ring

theorem minimizer (a b c d : ℝ) (h : 0 < a^2+b^2) :
    (a^2+b^2)*((c+(-(a*c+b*d)/(a^2+b^2))*a)^2+
      (d+(-(a*c+b*d)/(a^2+b^2))*b)^2) = (a*d-b*c)^2 := by
  rw [bestSlope,div_mul_cancel₀ _ h.ne',add_neg_cancel,zero_pow (by decide : (2:ℕ) ≠ 0), add_zero]

theorem variance {ι : Type*} [Fintype ι] (p x : ι → ℝ) (u : ∑ i, p i=1) :
    ∑ i, ∑ j, p i*p j*(x i-x j)^2 =
    2*((∑ i, p i*x i^2)-(∑ i, p i*x i)^2) := by
  have split : ∀ i j, p i*p j*(x i-x j)^2 =
      p i*x i^2*p j+p i*(p j*x j^2)-2*(p i*x i)*(p j*x j) := by
    intro i j
    ring
  simp_rw [split, sum_sub_distrib, sum_add_distrib, ← mul_sum, u, mul_one]
  rw [← sum_mul, ← sum_mul, ← mul_sum, u]
  ring

theorem cutoff : (1/512:ℝ) < (3/8) * 6.28/1000 ∧
    (250000:ℝ)*(2/10^9)^2/(2*(1/10^7)^2)=50 := by norm_num


theorem pointerForm {ι : Type*} [Fintype ι] (c : ℝ) (e x : ι → ℝ) :
    ∑ i, ∑ j, x i * (c * e i * e j) * x j = c * (∑ i, e i * x i)^2 := by
  have factor : ∀ i j, x i * (c * e i * e j) * x j =
      c * ((e i * x i) * (e j * x j)) := by
    intro i j
    ring
  simp_rw [factor, ← mul_sum]
  rw [← sum_mul, sq]

theorem momentGram {ι : Type*} [Fintype ι]
    (p x : ι → ℝ) (a : ∀ i, 0 ≤ p i) (g : ℕ → ℝ)
    (h : ∀ k ≤ 16, ∑ i, p i * x i ^ k = g k)
    (j k : ℕ) (hj : j ≤ 8) (hk : k ≤ 8) :
    ∑ i, (Real.sqrt (p i) * x i ^ j) * (Real.sqrt (p i) * x i ^ k) = g (j+k) := by
  rw [← h (j+k) (by omega)]
  apply sum_congr rfl
  intro i _
  rw [pow_add, mul_mul_mul_comm, ← sq, Real.sq_sqrt (a i)]

theorem parityRead (a b c d t : ℝ) (h : t^2=1/2) :
    ((a+t*b-t*d) + (1+2*t)*(t*b+c+t*d) +
      (a-t*b+t*d) + (2*t-1)*(t*b-c+t*d))/2 = a+b+c+d ∧
    (1^2+(1+2*t)^2+1^2+(2*t-1)^2)/4 = 2 := by
  constructor
  · linear_combination (2*b+2*d)*h
  · linear_combination 2*h

end OpticalMix

#print axioms OpticalMix.sqCarrier
#print axioms OpticalMix.source
#print axioms OpticalMix.detCarrier
#print axioms OpticalMix.sample
#print axioms OpticalMix.populations
#print axioms OpticalMix.sectorParity
#print axioms OpticalMix.residues
#print axioms OpticalMix.cancel
#print axioms OpticalMix.bestSlope
#print axioms OpticalMix.minimizer
#print axioms OpticalMix.variance
#print axioms OpticalMix.cutoff
#print axioms OpticalMix.pointerForm
#print axioms OpticalMix.momentGram
#print axioms OpticalMix.parityRead

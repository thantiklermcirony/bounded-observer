import Mathlib

/-! Algebraic core of the access test. For complex square matrices,
coverage is the sector right-inverse condition. Conversion of measured
probabilities to the compressed forms is a separate written argument. -/
namespace Access362
variable {R : Type} [Ring R] [StarRing R]

def branch (u : R) : List R → R
  | [] => 1
  | m :: tail => branch u tail * m * u

theorem telescope (d u : R) (h : star d * d = 1) (g : d * star d = 1)
    (xs : List R) (allowed : ∀ m ∈ xs, m * d = d * m) :
    branch (d * u * star d) xs = d * branch u xs * star d := by
  induction xs with
  | nil => simp [branch, g]
  | cons m tail ih =>
    have ht : ∀ a ∈ tail, a * d = d * a :=
      fun a ha => allowed a (List.mem_cons_of_mem _ ha)
    have hm := allowed m (List.mem_cons_self ..)
    rw [branch, branch, ih ht]
    calc
      _ = d * branch u tail * star d * (m*d) * u * star d := by simp only [mul_assoc]
      _ = _ := by rw [hm, ← mul_assoc, mul_assoc (d * branch u tail) (star d) d,
                       h, mul_one]; simp only [mul_assoc]

theorem post_cut (d t z p : R)
    (pre : star d * z = z) (post : p*d=p) :
    p * (d*t*star d) * z = p*t*z := by
  rw [← mul_assoc, ← mul_assoc, post, mul_assoc, pre]

variable {ι : Type} [Fintype ι]

theorem recover_form (s r : ι → R) (cover : ∑ i, s i * r i = 1)
    {x y : R} (data : ∀ i j, star (s i) * x * s j = star (s i) * y * s j) :
    x = y := by
  have left : ∑ i, star (r i) * star (s i) = 1 := by
    simpa only [star_sum,star_mul,star_one] using congrArg star cover
  have inner (i : ι) : star (s i)*x = star (s i)*y := by
    calc
      _ = star (s i)*x * (∑ j, s j*r j) := by rw [cover,mul_one]
      _ = star (s i)*y * (∑ j, s j*r j) := by
        rw [Finset.mul_sum,Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by rw [← mul_assoc, ← mul_assoc, data]
      _ = _ := by rw [cover,mul_one]
  calc
    _ = (∑ i, star (r i)*star (s i)) * x := by rw [left,one_mul]
    _ = (∑ i, star (r i)*star (s i)) * y := by
      rw [Finset.sum_mul,Finset.sum_mul]
      exact Finset.sum_congr rfl fun i _ => by rw [mul_assoc,mul_assoc,inner]
    _ = _ := by rw [left,one_mul]

theorem two_intervals (p r : ι → R) (u v q : R)
    (ui : star u * u = 1) (vv : v * star v = 1)
    (one : v*q = u*q)
    (cover : ∑ i, (p i*(u*q))*r i = 1)
    (two : ∀ a i j,
       star (p i*(u*q)) * (star v*p a*v) * (p j*(u*q)) =
       star (p i*(u*q)) * (star u*p a*u) * (p j*(u*q))) :
    v = u := by
  have same (a : ι) : star v*p a*v = star u*p a*u :=
    recover_form (fun i => p i*(u*q)) r cover (two a)
  have step (a : ι) : v * (star u * (p a * (u*q))) = p a * (u*q) := by
    calc
      _ = v * (star u*p a*u) * q := by simp only [mul_assoc]
      _ = v * (star v*p a*v) * q := by rw [same]
      _ = _ := by rw [← mul_assoc, ← mul_assoc, vv, one_mul, mul_assoc, one]
  have inv : v*star u = 1 := by
    calc
      _ = v*star u * (∑ i, (p i*(u*q))*r i) := by rw [cover,mul_one]
      _ = ∑ i, (p i*(u*q))*r i := by
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun i _ => by rw [← mul_assoc,mul_assoc v,step]
      _ = 1 := cover
  calc
    v = v*(star u*u) := by rw [ui,mul_one]
    _ = u := by rw [← mul_assoc,inv,one_mul]

end Access362

#print axioms Access362.telescope
#print axioms Access362.post_cut
#print axioms Access362.recover_form
#print axioms Access362.two_intervals

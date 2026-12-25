import InsideKernel.Law
import Parts
import Turns
import Cuts

open InsideKernel.Reconstruction Matrix

namespace FromReturns
variable {M G : Type*} [Monoid M] [StarMul M] [Group G] [Fintype G]

/-- The One Law and a finite table of squared returns imply divisibility of
the absolute count at the identity. No matrix representation is supplied. -/
theorem capacity {W : M → ℂ} (law : Law W)
    (f : G → M) (unit : f 1 = 1)
    (dark : ∀ g, g ≠ 1 → Parts.power W (f g)=0)
    (close : ∀ g h, Parts.defect W (f g * f h) (f (g*h)) = 0) :
    ∃ D : ℕ, W 1 = (D:ℂ) ∧ Fintype.card G ∣ D^2 := by
  obtain ⟨D,Q,h⟩ := (one_law_iff_quantum W).mp law
  refine ⟨D, ?_, Parts.table W Q.act Q.echo h f unit dark close⟩
  rw [← h, map_one, trace_one, Fintype.card_fin]

/-- In particular 4^n labels require the count of the whole to be a
multiple of 2^n. The label group need not be commutative. -/
theorem binary {W : M → ℂ} (law : Law W) (n : ℕ)
    (size : Fintype.card G = 4^n)
    (f : G → M) (unit : f 1 = 1)
    (dark : ∀ g, g ≠ 1 → Parts.power W (f g)=0)
    (close : ∀ g h, Parts.defect W (f g * f h) (f (g*h)) = 0) :
    ∃ D : ℕ, W 1 = (D:ℂ) ∧ 2^n ∣ D := by
  obtain ⟨D,count,p⟩ := capacity law f unit dark close
  refine ⟨D,count,Parts.square ?_⟩
  have four : (2^n)^2 = (4:ℕ)^n := by
    rw [← pow_mul,Nat.mul_comm, pow_mul]
    rfl
  rw [four, ← size]
  exact p

/-- Reconstruct the axes and their signs using only word equalities, scalar
readings, and the Law. No sites, coordinates, dimension or phases supplied. -/
theorem pattern {W : M → ℂ} (law : Law W) (live : W 1 ≠ 0)
    {ι : Type*} (f : ι → M)
    (left : ∀ i, star (f i) * f i = 1) (right : ∀ i, f i * star (f i) = 1)
    (half : ∀ i, 2 * Parts.power W (f i) = (W 1)^2)
    (dark : ∀ i, W (f i * f i) = 0) :
    ∃ (D : ℕ) (Q : QuantumWeb M D) (s : ι → ℂ),
      W 1 = (D:ℂ) ∧ (∀ g, (Q.act g).trace = W g) ∧ (∀ i, s i ≠ 0) ∧
      let H := fun i => s i • Q.act (f i) - 1
      (∀ i, Turns.Axis (H i)) ∧ ∀ i j,
        (W (f i * (f j*f j) * f i * (f j*f j)) = 0 → H i * H j = H j * H i) ∧
        (W (f i * (f j*f j) * star (f i) * (f j*f j)) = 0 → H i * H j = -(H j * H i)) := by
  obtain ⟨D,Q,h⟩ := (one_law_iff_quantum W).mp law
  have count : W 1 = (D:ℂ) := by rw [← h,map_one,trace_one,Fintype.card_fin]
  have pos : D ≠ 0 := by
    intro z
    apply live
    rw [count,z,Nat.cast_zero]
  have build (i : ι) : ∃ s : ℂ, s ≠ 0 ∧ Turns.Axis (s • Q.act (f i) - 1) := by
    apply Turns.midpoint pos
    · rw [← Q.echo, ← map_mul,left,map_one]
    · rw [← Q.echo, ← map_mul,right,map_one]
    · rw [h,← count]
      exact half i
    · rw [← map_mul,h,dark]
  choose s hs axes using build
  refine ⟨D,Q,s,count,h,hs,axes,?_⟩
  intro i j
  obtain ⟨same,opposite⟩ := Turns.pairTest _ _ _ _ (axes i) (axes j)
  constructor
  · intro z
    apply same
    rw [← h] at z
    simp only [map_mul] at z
    exact z
  · intro z
    apply opposite
    rw [← h] at z
    simp only [map_mul,Q.echo] at z
    exact z

/-- Triangular record. Only previously split questions must be preserved.
The flip controls need no pairing, fourth powers or mutual commutation. -/
theorem triangular {W : M → ℂ} (law : Law W) (live : W 1 ≠ 0)
    (n : ℕ) (f v : Fin n → M)
    (rev : ∀ i, star (f i)*f i = 1 ∧ f i*star (f i) = 1 ∧
        star (v i)*v i = 1 ∧ v i*star (v i) = 1)
    (half : ∀ i, 2*Parts.power W (f i) = (W 1)^2)
    (dark : ∀ i, W (f i*f i)=0)
    (flip : ∀ i, W (f i*v i*star (f i)*star (v i))=0)
    (joint : ∀ i j, i<j → W (f j*(f i*f i)*f j*(f i*f i))=0)
    (keep : ∀ i j, i<j → W (f j*v i*f j*star (v i))=0) :
    ∃ D : ℕ, W 1 = (D:ℂ) ∧ 2^n ∣ D := by
  obtain ⟨D,Q,s,count,rd,_,axis,pair⟩ := pattern law live f
    (fun i => (rev i).1) (fun i => (rev i).2.1) half dark
  let H (i : ℕ) := if h : i<n then s ⟨i,h⟩ • Q.act (f ⟨i,h⟩) - 1 else 0
  let V (i : ℕ) := if h : i<n then Q.act (v ⟨i,h⟩) else 0
  have u (i : Fin n) : (Q.act (v i))ᴴ * Q.act (v i)=1 := by
    rw [← Q.echo,← map_mul,(rev i).2.2.1,map_one]
  have w (i : Fin n) : Q.act (v i) * (Q.act (v i))ᴴ=1 := by
    rw [← Q.echo,← map_mul,(rev i).2.2.2,map_one]
  obtain ⟨k,t⟩ := Cuts.divide n H V 1 (one_mul _) (by
    intro i hi
    simp only [H,V,dite_eq_left hi]
    let a : Fin n := ⟨i,hi⟩
    refine ⟨axis a,u a,w a,(Cuts.transfer _ _ _ (axis a) (u a) (w a)).1 ?_⟩
    have z := flip a
    rw [← rd] at z
    simp only [map_mul,Q.echo] at z
    exact z) (by
    intro i j ij hj
    have hi := lt_trans ij hj
    simp only [H,V,dite_eq_left hi,dite_eq_left hj]
    let a : Fin n := ⟨i,hi⟩
    let b : Fin n := ⟨j,hj⟩
    refine ⟨(pair b a).1 (joint a b ij),(Cuts.transfer _ _ _ (axis b) (u a) (w a)).2 ?_⟩
    have z := keep a b ij
    rw [← rd] at z
    simp only [map_mul,Q.echo] at z
    exact z) (by simp)
  rw [trace_one,Fintype.card_fin] at t
  exact ⟨D,count,k,by exact_mod_cast t⟩

end FromReturns
#print axioms FromReturns.capacity
#print axioms FromReturns.binary
#print axioms FromReturns.pattern
#print axioms FromReturns.triangular

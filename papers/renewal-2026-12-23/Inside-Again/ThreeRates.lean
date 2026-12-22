import Mathlib
namespace ThreeRates

def Allowed (x y z : ℤ) : Prop :=
  0<x ∧ 0<y ∧ 0<z ∧ x%2=1 ∧ y%4=2 ∧ z%8=4 ∧
  (∀ b : ℤ, -2≤b → b≤2 → y≠b*x) ∧
  (∀ b c : ℤ, -2≤b → b≤2 → -2≤c → c≤2 → z≠b*x+c*y)

theorem feasible : Allowed 7 6 4 := by
  unfold Allowed
  refine ⟨by decide,by decide,by decide,by decide,by decide,by decide,?_,?_⟩
  · intro b lo hi; omega
  · intro b c lo hi l h; omega

theorem minimal (x y z : ℤ) (ok : Allowed x y z) (speed : x^2+y^2+z^2 ≤ 101) :
    x=7 ∧ y=6 ∧ z=4 := by
  obtain ⟨px,py,pz,a,b,c,d,e⟩ := ok
  have hz : z≤10 := by
    by_contra! hh
    nlinarith [sq_nonneg x,sq_nonneg y]
  have ez : z=4 := by omega
  subst z
  have hy : y≤9 := by
    by_contra! hh
    nlinarith [sq_nonneg x]
  have ey : y=6 := by
    have ht := e 0 2 (by decide) (by decide) (by decide) (by decide)
    omega
  subst y
  have hx : x≤7 := by
    by_contra! hh
    nlinarith
  have q := d 2 (by decide) (by decide)
  have r := e (-2) 1 (by decide) (by decide) (by decide) (by decide)
  have u := e 2 (-1) (by decide) (by decide) (by decide) (by decide)
  omega

theorem unique (x y z : ℤ) (h : Allowed x y z) :
    101 ≤ x^2+y^2+z^2 ∧ (x^2+y^2+z^2=101 ↔ x=7 ∧ y=6 ∧ z=4) := by
  have a := minimal x y z h
  constructor
  · by_contra! k
    obtain ⟨rfl,rfl,rfl⟩ := a k.le
    norm_num at k
  · constructor
    · exact fun e => a e.le
    · rintro ⟨rfl,rfl,rfl⟩; norm_num

theorem grid (x y z : ℤ) (h : Allowed x y z) :
    y ≠ 2*x ∧ z ≠ 2*y := by
  obtain ⟨_,_,_,_,_,_,u,v⟩ := h
  exact ⟨u 2 (by decide) (by decide),by simpa using v 0 2 (by decide) (by decide) (by decide) (by decide)⟩

theorem levels : [(7:ℤ)+6+4,7+6-4,7-6+4,-7+6+4]=[17,9,5,3] := by decide

end ThreeRates

#print axioms ThreeRates.feasible
#print axioms ThreeRates.minimal
#print axioms ThreeRates.unique
#print axioms ThreeRates.grid
#print axioms ThreeRates.levels

import TimeLaw
namespace Orbit
open Real

variable {I : Type} [Fintype I]

noncomputable def diff (p : I → ℝ) (o : I) (v : I → ℤ) :=
  ∑ i, (v i : ℝ)*(p i-p o)

def trials (p f : I → ℝ) (o : I) (x y : ℝ) : Prop :=
  ∃ (v : I → ℤ) (k : ℤ), x = diff p o v ∧ y = diff f o v + k

theorem testSet (p f : I → ℝ) (o : I) : Turns.Tests (trials p f o) := by
  constructor
  · exact ⟨0,0,by simp [diff],by simp [diff]⟩
  · rintro _ _ _ _ ⟨v,i,rfl,rfl⟩ ⟨w,j,rfl,rfl⟩
    refine ⟨v+w,i+j,?_,?_⟩ <;> simp [diff,add_mul,Finset.sum_add_distrib]
    ring
  · rintro _ _ _ _ ⟨v,i,rfl,rfl⟩ ⟨w,j,rfl,rfl⟩
    refine ⟨v-w,i-j,?_,?_⟩ <;> simp [diff,sub_mul,Finset.sum_sub_distrib]
    ring
  · rintro _ _ ⟨v,i,rfl,rfl⟩ m
    refine ⟨fun a => m*v a,m*i,?_,?_⟩ <;> simp [diff,Finset.mul_sum,mul_add,mul_assoc]
  · rintro _ _ ⟨v,i,rfl,rfl⟩ m
    exact ⟨v,i-m,rfl,by push_cast; ring⟩

theorem read (p f : I → ℝ) (o i : I) : trials p f o (p i-p o) (f i-f o) := by
  classical
  refine ⟨fun j => if j=i then 1 else 0,0,?_,?_⟩ <;> simp [diff]

theorem lift (p f : I → ℝ) (o : I) (t : ℝ)
    (eq : ∀ i, ∃ k : ℤ, f i-f o = t*(p i-p o)+k) :
    ∀ x y, trials p f o x y → ∃ j : ℤ, y = t*x+j := by
  choose k hk using eq
  rintro _ _ ⟨v,j,rfl,rfl⟩
  refine ⟨(∑ i, v i*k i)+j,?_⟩
  unfold diff
  push_cast
  simp_rw [hk,mul_add,Finset.sum_add_distrib,Finset.mul_sum]
  have e : (∑ i, (v i : ℝ)*(t*(p i-p o))) = ∑ i, t*((v i : ℝ)*(p i-p o)) :=
    Finset.sum_congr rfl (fun i _ => by ring)
  rw [e]
  ring

/-- f is expressed in turns, so the modular parameter in radians is 2πt. -/
theorem one (p f : I → ℝ) (o : I) :
    (∃ k : ℝ, 1 ≤ k ∧ TimeLaw.Phases (trials (fun i => log (p i)) f o) k) ↔
    ∃ t : ℝ, ∀ i, ∃ m : ℤ, f i-f o = t*(log (p i)-log (p o))+m := by
  rw [TimeLaw.one _ (testSet _ _ _)]
  constructor
  · rintro ⟨t,eq⟩
    exact ⟨t,fun i => eq _ _ (read _ _ o i)⟩
  · rintro ⟨t,eq⟩
    exact ⟨t,lift _ _ o t eq⟩

end Orbit

#print axioms Orbit.testSet
#print axioms Orbit.read
#print axioms Orbit.lift
#print axioms Orbit.one

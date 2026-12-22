import PaceLaw
noncomputable section
open Real Pace
namespace CommonPace

variable {ι κ : Type*} {p E : ι → ℝ} {q F : κ → ℝ}

theorem flat (hp : ∀ i, 0 < p i) (slow : guarded p E)
    {i j : ι} (tie : p i = p j) : E i = E j := by
  obtain ⟨ε,B,hε,h⟩ := forceBand hp slow
  by_contra ne
  have pos := abs_pos.mpr (sub_ne_zero.mpr ne)
  obtain ⟨m,hm⟩ := exists_nat_gt (B/|E i-E j|)
  have u := h i j i j m 0 (by simp [tie,hε.le])
  rw [Int.cast_natCast,Int.cast_zero,zero_mul,sub_zero,abs_mul,abs_of_nonneg (Nat.cast_nonneg m)] at u
  exact (not_lt.mpr u) ((div_lt_iff₀ pos).mp hm)

theorem slope {c d k r : ℝ} {a b : ι} (hp : ∀ i, 0 < p i) (v : p b < p a)
    (f : ∀ i, E i = d - c*log (p i)) (g : ∀ i, E i = r - k*log (p i)) :
    c = k ∧ d = r := by
  have nz := sub_ne_zero.mpr ((log_lt_log_iff (hp b) (hp a)).mpr v).ne'
  have u : c=k := mul_right_cancel₀ nz (by linarith [f a,g a,f b,g b])
  exact ⟨u,by rw [u] at f; linarith [f a,g a]⟩

theorem common (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) {a b : ι} (v : p b < p a) (k : κ) :
    guarded (fun x : ι × κ => p x.1 * q x.2) (fun x => E x.1 + F x.2) ↔
    ∃ c d e : ℝ, (∀ i, E i = d - c * log (p i)) ∧ (∀ j, F j = e - c * log (q j)) := by
  have m : ∀ x : ι × κ, 0 < p x.1 * q x.2 := fun x => mul_pos (hp _) (hq _)
  rw [Pace.select (a:=(a,k)) (b:=(b,k)) m (mul_lt_mul_of_pos_right v (hq k))]
  constructor
  · rintro ⟨c,d,f⟩
    refine ⟨c,d-F k-c*log (q k),d-E a-c*log (p a),?_,?_⟩
    · intro i
      have u : E i+F k=d-c*log (p i*q k) := f (i,k)
      rw [log_mul (hp i).ne' (hq k).ne'] at u
      linarith
    · intro j
      have u : E a+F j=d-c*log (p a*q j) := f (a,j)
      rw [log_mul (hp a).ne' (hq j).ne'] at u
      linarith
  · rintro ⟨c,d,e,f,g⟩
    refine ⟨c,d+e,?_⟩
    rintro ⟨i,j⟩
    dsimp
    rw [f i,g j,log_mul (hp i).ne' (hq j).ne']
    ring

theorem agree {a b : ι} {x y : κ} {c d k r : ℝ}
    (hp : ∀ i, 0 < p i) (hq : ∀ j, 0 < q j) (v : p b < p a) (w : q y < q x)
    (f : ∀ i, E i = d - c*log (p i)) (g : ∀ i, F i = r - k*log (q i)) :
    guarded (fun z : ι × κ => p z.1 * q z.2) (fun z => E z.1 + F z.2) ↔ c=k := by
  rw [common hp hq v x]
  constructor
  · rintro ⟨s,_,_,m,n⟩
    exact (slope hp v f m).1.trans (slope hq w n g).1
  · rintro rfl
    exact ⟨c,d,r,f,g⟩

end CommonPace

#print axioms CommonPace.flat
#print axioms CommonPace.slope
#print axioms CommonPace.common
#print axioms CommonPace.agree

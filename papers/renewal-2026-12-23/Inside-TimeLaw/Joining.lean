import Mathlib
namespace Joining

variable {I : Type} [Fintype I]

/-- A frequency shift common to every occupied label cannot fit
inside the same finite spectrum unless it is zero. -/
theorem no_shift [Nonempty I] (e : I → ℝ) (z : ℝ)
    (fits : ∀ i, ∃ j, e i + z = e j) : z=0 := by
  obtain ⟨a,_,lo⟩ := Finset.exists_min_image Finset.univ e Finset.univ_nonempty
  obtain ⟨b,_,hi⟩ := Finset.exists_max_image Finset.univ e Finset.univ_nonempty
  obtain ⟨i,ui⟩ := fits a
  obtain ⟨j,uj⟩ := fits b
  linarith [lo i (Finset.mem_univ i), hi j (Finset.mem_univ j)]

theorem upper {q w : ℝ} (p : 0<w) (m : ℕ)
    (bound : q*w ≤ w^(m+1)) : q ≤ w^m := by
  rw [pow_succ] at bound
  exact (mul_le_mul_iff_left₀ p).mp bound

theorem filter {q w : ℝ} (p : 0<w) (z : 0≤q) (m : ℕ) (h : q≤w^m) :
    Real.sqrt (q/w^m) ≤ 1 ∧ Real.sqrt (q/w^m)*Real.sqrt (w^(m+1)) = Real.sqrt (q*w) := by
  constructor
  · rw [Real.sqrt_le_iff]
    exact ⟨zero_le_one, by simpa using (div_le_one (pow_pos p m)).mpr h⟩
  · rw [← Real.sqrt_mul (by positivity),pow_succ]
    congr 1
    field_simp

def Agree (x a : I → ℝ) (t : ℝ) : Prop := ∀ i, ∃ k : ℤ, a i = t*x i + k

omit [Fintype I] in
theorem shared {J : Type} (x a : I → ℝ) (y b : J → ℝ)
    (z : I) (w : J) (xz : x z=0) (az : a z=0) (yw : y w=0) (bw : b w=0)
    (t : ℝ) :
    Agree (fun i : I × J => x i.1 + y i.2) (fun i => a i.1 + b i.2) t ↔
      Agree x a t ∧ Agree y b t := by
  constructor
  · intro h
    exact ⟨fun i => by simpa [yw,bw] using h (i,w),
           fun j => by simpa [xz,az] using h (z,j)⟩
  · rintro ⟨l,r⟩ ⟨i,j⟩
    obtain ⟨k,hk⟩ := l i
    obtain ⟨m,hm⟩ := r j
    exact ⟨k+m,by dsimp; push_cast; linarith⟩

end Joining

#print axioms Joining.no_shift
#print axioms Joining.upper
#print axioms Joining.filter
#print axioms Joining.shared

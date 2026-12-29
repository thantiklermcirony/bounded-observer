import Mathlib

/-!
R372. Exact and approximate agreement on two count ranges 0 through m.
The uniform error constant below is attained at an endpoint of the
allowed h interval. No linear structure on the value space is needed.
-/

namespace Slice372

variable {m t h a b k : ℕ}

/-- Two positions at most t apart on one side share a position on
the other side. -/
theorem common (lo : m ≤ h) (hi : h ≤ m+t)
    (ab : a ≤ b) (bm : b ≤ m) (close : b ≤ a+t) :
    ∃ j ≤ m, (a+j ≤ h ∧ h ≤ a+j+t) ∧ (b+j ≤ h ∧ h ≤ b+j+t) := by
  refine ⟨min m (h-b),?_⟩
  omega

theorem constant {X : Type*} {u v : ℕ → X}
    (ht : 0 < t) (lo : m ≤ h) (hi : h ≤ m+t)
    (agree : ∀ i ≤ m, ∀ j ≤ m, i+j ≤ h → h ≤ i+j+t → u i = v j) :
    ∃ c : X, (∀ i ≤ m, u i = c) ∧ (∀ j ≤ m, v j = c) := by
  have left : ∀ i ≤ m, u i = u 0 := by
    intro i
    induction i with
    | zero => intro _; rfl
    | succ i ih =>
      intro hm
      obtain ⟨j,hj,h₁,h₂⟩ := common lo hi (Nat.le_succ i) hm (by omega)
      exact (agree (i+1) hm j hj h₂.1 h₂.2).trans
        ((agree i (by omega) j hj h₁.1 h₁.2).symm.trans (ih (by omega)))
  refine ⟨u 0,left,?_⟩
  intro j hj
  obtain ⟨i,he,ha,_⟩ := common lo hi (le_refl j) hj (by omega)
  exact (agree i he j hj (by omega) (by omega)).symm.trans (left i he)

/-- The hypotheses with t = 0 imply h = m. If the ranges have at
least two entries, the allowed pairs can carry different values. -/
theorem zero_failure (hm : 0 < m) :
    ∃ u v : ℕ → ℕ, (∀ i ≤ m, ∀ j ≤ m, i+j ≤ m → m ≤ i+j+0 → u i = v j) ∧
      ¬ ∃ c : ℕ, (∀ i ≤ m, u i = c) ∧ (∀ j ≤ m, v j = c) := by
  refine ⟨fun i => i,fun j => m-j,?_,?_⟩
  · intro i _ j _ h₁ h₂
    change i = m-j
    omega
  · rintro ⟨c,hu,_⟩
    have h₀ : 0 = c := hu 0 (Nat.zero_le _)
    have h₁ : m = c := hu m le_rfl
    omega

section Metric
variable {X : Type*} [PseudoMetricSpace X] {u v : ℕ → X} {ε : ℝ}

def Within (m t h : ℕ) (u v : ℕ → X) (ε : ℝ) : Prop :=
  ∀ i ≤ m, ∀ j ≤ m, i+j ≤ h → h ≤ i+j+t → dist (u i) (v j) ≤ ε

theorem swap (ok : Within m t h u v ε) : Within m t h v u ε := by
  intro i hi j hj h₁ h₂
  rw [dist_comm]
  exact ok j hj i hi (by omega) (by omega)

theorem short_step (lo : m ≤ h) (hi : h ≤ m+t) (ok : Within m t h u v ε)
    (ab : a ≤ b) (bm : b ≤ m) (close : b ≤ a+t) :
    dist (u a) (u b) ≤ 2*ε := by
  obtain ⟨j,hj,h₁,h₂⟩ := common lo hi ab bm close
  have ha := ok a (ab.trans bm) j hj h₁.1 h₁.2
  have hb := ok b bm j hj h₂.1 h₂.2
  rw [dist_comm] at hb
  exact (dist_triangle (u a) (v j) (u b)).trans (by linarith only [ha,hb])

theorem chain (lo : m ≤ h) (hi : h ≤ m+t) (ok : Within m t h u v ε)
    (ab : a ≤ b) (bm : b ≤ m) (reach : b ≤ a+t*k) :
    dist (u a) (u b) ≤ 2*(k:ℝ)*ε := by
  induction k generalizing b with
  | zero =>
    have he : a = b := by omega
    simp [he]
  | succ k ih =>
    rw [Nat.mul_succ] at reach
    let c := min b (a+t*k)
    have hac : a ≤ c := by unfold c; omega
    have hcb : c ≤ b := min_le_left _ _
    have h₁ := ih hac (hcb.trans bm) (min_le_right _ _)
    have h₂ := short_step lo hi ok hcb bm (by unfold c; omega)
    apply (dist_triangle (u a) (u c) (u b)).trans
    push_cast
    linarith only [h₁,h₂]

theorem same_side (ht : 0 < t) (lo : m ≤ h) (hi : h ≤ m+t)
    (ok : Within m t h u v ε) (am : a ≤ m) (bm : b ≤ m) :
    dist (u a) (u b) ≤ 2*((m ⌈/⌉ t : ℕ):ℝ)*ε := by
  have hcov : m ≤ t * (m ⌈/⌉ t) := (ceilDiv_le_iff_le_mul ht).mp le_rfl
  rcases le_total a b with hab | hba
  · exact chain lo hi ok hab bm (by omega)
  · rw [dist_comm]
    exact chain lo hi ok hba am (by omega)

theorem cross_bound (ht : 0 < t) (lo : m ≤ h) (hi : h ≤ m+t)
    (ok : Within m t h u v ε) (am : a ≤ m) (bm : b ≤ m) :
    dist (u a) (v b) ≤ (2*((m ⌈/⌉ t : ℕ):ℝ)+1)*ε := by
  obtain ⟨i,him,ha,_⟩ := common lo hi (le_refl b) bm (by omega)
  have h₁ := same_side ht lo hi ok am him
  have h₂ := ok i him b bm (by omega) (by omega)
  exact (dist_triangle (u a) (u i) (v b)).trans (by linarith only [h₁,h₂])

end Metric

/-- For every m and every positive t the upper end h = m+t attains
the uniform cross bound with unit error and real-valued data. -/
theorem sharp (m : ℕ) (ht : 0 < t) :
    ∃ u v : ℕ → ℝ, Within m t (m+t) u v 1 ∧
      dist (u 0) (v 0) = 2*((m ⌈/⌉ t : ℕ):ℝ)+1 := by
  refine ⟨fun i => 2*((i ⌈/⌉ t : ℕ):ℝ),
    fun j => 2*(((m-j) ⌈/⌉ t : ℕ):ℝ)+1,?_,?_⟩
  · intro i _ j hj h₁ h₂
    have h₃ : (m-j) ⌈/⌉ t ≤ i ⌈/⌉ t := (gc_mul_ceilDiv ht).monotone_l (by omega)
    have h₄ : i ⌈/⌉ t ≤ (m-j) ⌈/⌉ t + 1 := by
      have hc : m-j ≤ t * ((m-j) ⌈/⌉ t) := (ceilDiv_le_iff_le_mul ht).mp le_rfl
      rw [ceilDiv_le_iff_le_mul ht,Nat.mul_succ]
      omega
    have h₅ : (((m-j) ⌈/⌉ t : ℕ):ℝ) ≤ ((i ⌈/⌉ t : ℕ):ℝ) := by exact_mod_cast h₃
    have h₆ : ((i ⌈/⌉ t : ℕ):ℝ) ≤ (((m-j) ⌈/⌉ t : ℕ):ℝ)+1 := by exact_mod_cast h₄
    rw [Real.dist_eq,abs_le]
    constructor <;> linarith only [h₅,h₆]
  · simp only [Real.dist_eq,zero_ceilDiv,Nat.cast_zero,mul_zero,Nat.sub_zero,zero_sub,abs_neg]
    exact abs_of_nonneg (by positivity)

#print axioms common
#print axioms constant
#print axioms zero_failure
#print axioms swap
#print axioms short_step
#print axioms chain
#print axioms same_side
#print axioms cross_bound
#print axioms sharp

end Slice372

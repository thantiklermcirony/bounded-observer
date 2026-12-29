import Mathlib

/-!
R372. Recovering a local operator from its commutator with a known
generator, given suitable exterior data. Exact determination uses
algebraic span. The stability bound uses a finite reconstruction formula.
-/

namespace Order372
open Finset

noncomputable section

variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]

def ad (H B : E →L[ℂ] E) := H*B - B*H

def Generates (H : E →L[ℂ] E) (v : ι → E) : Prop :=
  Submodule.span ℂ (Set.range (fun t : ι × ℕ => (H^t.2) (v t.1))) = ⊤

variable {H B D P : E →L[ℂ] E} {v : ι → E}

/-- An operator that kills the seeds and commutes with H kills the
whole generated space. No self-adjointness is required here. -/
theorem seed_zero (gen : Generates H v) (kills : ∀ i, B (v i) = 0)
    (comm : Commute H B) : B = 0 := by
  have h : Submodule.span ℂ (Set.range (fun t : ι × ℕ => (H^t.2) (v t.1))) ≤
      LinearMap.ker B.toLinearMap := by
    apply Submodule.span_le.mpr
    rintro _ ⟨⟨i,k⟩,rfl⟩
    change B ((H^k) (v i)) = 0
    have he := congrArg (fun A : E →L[ℂ] E => A (v i)) (comm.symm.pow_right k).eq
    change B ((H^k) (v i)) = (H^k) (B (v i)) at he
    rw [he,kills,map_zero]
  unfold Generates at gen
  rw [gen] at h
  ext x
  exact h (show x ∈ (⊤ : Submodule ℂ E) from Submodule.mem_top)

theorem order_step (H B : E →L[ℂ] E) (x : E) (k : ℕ) :
    B ((H^(k+1)) x) = H (B ((H^k) x)) - ad H B ((H^k) x) := by
  rw [pow_succ']
  change B (H ((H^k) x)) =
    H (B ((H^k) x)) - (H (B ((H^k) x)) - B (H ((H^k) x)))
  abel

theorem expansion (H : E →L[ℂ] E) {x : E} (kill : B x = 0) (k : ℕ) :
    B ((H^k) x) = -(∑ j ∈ range k, (H^(k-(j+1))) (ad H B ((H^j) x))) := by
  induction k with
  | zero => simpa using kill
  | succ k ih =>
    rw [order_step,ih,map_neg,map_sum,sum_range_succ]
    have he : (∑ j ∈ range k, H ((H^(k-(j+1))) (ad H B ((H^j) x)))) =
        ∑ j ∈ range k, (H^(k+1-(j+1))) (ad H B ((H^j) x)) := by
      apply sum_congr rfl
      intro j hj
      rw [mem_range] at hj
      rw [show k+1-(j+1) = (k-(j+1))+1 by omega,pow_succ']
      rfl
    rw [he,Nat.sub_self,pow_zero]
    change -_ - ad H B ((H^k) x) = -(_ + ad H B ((H^k) x))
    abel

def gain (H : E →L[ℂ] E) (k : ℕ) := (k:ℝ) * ‖H‖^(k-1)

theorem gain_succ (H : E →L[ℂ] E) (k : ℕ) :
    gain H (k+1) = ‖H‖ * gain H k + ‖H‖^k := by
  cases k with
  | zero => simp [gain]
  | succ k => simp [gain,pow_succ]; ring

theorem power_bound (H : E →L[ℂ] E) (x : E) (k : ℕ) :
    ‖(H^k) x‖ ≤ ‖H‖^k * ‖x‖ := by
  induction k with
  | zero => simp
  | succ k ih =>
    rw [pow_succ',pow_succ' (‖H‖),mul_assoc]
    exact (H.le_opNorm ((H^k) x)).trans (mul_le_mul_of_nonneg_left ih (norm_nonneg _))

theorem seed_bound (H : E →L[ℂ] E) {x : E} (kill : B x = 0) (k : ℕ) :
    ‖B ((H^k) x)‖ ≤ gain H k * ‖ad H B‖ * ‖x‖ := by
  induction k with
  | zero => simp [gain,kill]
  | succ k ih =>
    rw [order_step,gain_succ]
    apply (norm_sub_le _ _).trans
    calc
      _ ≤ ‖H‖ * (gain H k * ‖ad H B‖ * ‖x‖) + ‖ad H B‖ * (‖H‖^k * ‖x‖) :=
        add_le_add ((H.le_opNorm _).trans (mul_le_mul_of_nonneg_left ih (norm_nonneg _)))
          (((ad H B).le_opNorm _).trans
            (mul_le_mul_of_nonneg_left (power_bound H x k) (norm_nonneg _)))
      _ = _ := by ring

section Frame
variable [Fintype ι] {k : ι → ℕ} {T : ι → E →L[ℂ] ℂ}

def Rebuilds (H : E →L[ℂ] E) (v : ι → E) (k : ι → ℕ) (T : ι → E →L[ℂ] ℂ) : Prop :=
  ∀ x : E, ∑ i, T i x • (H^(k i)) (v i) = x

def cost (H : E →L[ℂ] E) (v : ι → E) (k : ι → ℕ) (T : ι → E →L[ℂ] ℂ) :=
  ∑ i, ‖T i‖ * gain H (k i) * ‖v i‖

theorem frame_bound (build : Rebuilds H v k T) (kills : ∀ i, B (v i) = 0) :
    ‖B‖ ≤ cost H v k T * ‖ad H B‖ := by
  have hc : 0 ≤ cost H v k T := by
    apply sum_nonneg
    intro i _
    unfold gain
    positivity
  apply B.opNorm_le_bound (mul_nonneg hc (norm_nonneg _))
  intro x
  conv_lhs => rw [← build x]
  rw [map_sum]
  apply (norm_sum_le _ _).trans
  rw [cost,sum_mul,sum_mul]
  apply sum_le_sum
  intro i _
  rw [map_smul,norm_smul]
  calc
    _ ≤ (‖T i‖ * ‖x‖) * (gain H (k i) * ‖ad H B‖ * ‖v i‖) :=
      mul_le_mul ((T i).le_opNorm x) (seed_bound H (kills i) (k i))
        (norm_nonneg _) (mul_nonneg (norm_nonneg _) (norm_nonneg _))
    _ = _ := by ring

end Frame

section Outside
variable [CompleteSpace E]

/-- The weaker range hypothesis P B = B suffices. It implies the
adjoint annihilates every exterior seed. -/
theorem outside_kill (hP : IsSelfAdjoint P) (image : P*B = B)
    (outside : ∀ i, P (v i) = 0) (i : ι) : star B (v i) = 0 := by
  have h : star B * P = star B := by simpa only [star_mul,(show star P = P from hP)] using congrArg star image
  have he := congrArg (fun A : E →L[ℂ] E => A (v i)) h
  change star B (P (v i)) = star B (v i) at he
  rw [outside,map_zero] at he
  exact he.symm

theorem outside_zero (gen : Generates H v) (hH : IsSelfAdjoint H)
    (hP : IsSelfAdjoint P) (image : P*B = B) (outside : ∀ i, P (v i) = 0)
    (comm : Commute H B) : B = 0 := by
  have hc : Commute H (star B) := by
    simpa only [Commute,SemiconjBy,star_mul,(show star H = H from hH)] using congrArg star comm.eq.symm
  have hz := seed_zero gen (outside_kill hP image outside) hc
  simpa using congrArg star hz

/-- Two local operators with equal order data must coincide. -/
theorem order_unique (gen : Generates H v) (hH : IsSelfAdjoint H)
    (hP : IsSelfAdjoint P) (outside : ∀ i, P (v i) = 0)
    (left : P*B = B) (right : P*D = D) (same : ad H B = ad H D) :
    B = D := by
  apply sub_eq_zero.mp
  apply outside_zero gen hH hP _ outside
  · change H*(B-D) = (B-D)*H
    unfold ad at same
    rw [mul_sub,sub_mul]
    apply sub_eq_zero.mp
    rw [sub_sub_sub_comm,same,sub_self]
  · rw [mul_sub,left,right]

theorem outside_bound [Fintype ι] {k : ι → ℕ} {T : ι → E →L[ℂ] ℂ}
    (build : Rebuilds H v k T) (hH : IsSelfAdjoint H)
    (hP : IsSelfAdjoint P) (image : P*B = B) (outside : ∀ i, P (v i) = 0) :
    ‖B‖ ≤ cost H v k T * ‖ad H B‖ := by
  have h := frame_bound build (outside_kill hP image outside)
  have he : ad H (star B) = -star (ad H B) := by
    simp only [ad,star_sub,star_mul,(show star H = H from hH),neg_sub]
  simpa only [he,norm_star,norm_neg] using h

theorem order_stability [Fintype ι] {k : ι → ℕ} {T : ι → E →L[ℂ] ℂ}
    (build : Rebuilds H v k T) (hH : IsSelfAdjoint H)
    (hP : IsSelfAdjoint P) (outside : ∀ i, P (v i) = 0)
    (left : P*B = B) (right : P*D = D) :
    ‖B-D‖ ≤ cost H v k T * ‖ad H B - ad H D‖ := by
  have im : P * (B-D) = B-D := by rw [mul_sub,left,right]
  have h := outside_bound build hH hP im outside
  have he : ad H (B-D) = ad H B - ad H D := by
    unfold ad
    rw [mul_sub,sub_mul,sub_sub_sub_comm]
  rwa [he] at h

end Outside

theorem projection_image (hp : P*P = P) (support : P*B*P = B) : P*B = B := by
  calc
    _ = P*(P*B*P) := by rw [support]
    _ = _ := by rw [← mul_assoc,← mul_assoc,hp,support]

#print axioms seed_zero
#print axioms order_step
#print axioms expansion
#print axioms gain_succ
#print axioms power_bound
#print axioms seed_bound
#print axioms frame_bound
#print axioms outside_kill
#print axioms outside_zero
#print axioms order_unique
#print axioms outside_bound
#print axioms order_stability
#print axioms projection_image

end
end Order372

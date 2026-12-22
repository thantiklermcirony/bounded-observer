import AtlasLaw
noncomputable section
namespace QuietOdds
open Real

/-- Equal-length product histories, with strict preference only. -/
def quiet {ι : Type*} (p E : ι → ℝ) : Prop :=
  ∀ i j a b : ι, ∀ k l : ℕ, p j ^ k * p a ^ l < p i ^ k * p b ^ l →
    (k:ℝ) * E i + l * E b ≤ k * E j + l * E a

theorem ruler {x y : ℝ} (hx : 0 ≤ x)
    (up : ∀ k l : ℕ, k*x < l → k*y ≤ l) : y ≤ x := by
  by_contra! h
  obtain ⟨k,hk⟩ := exists_nat_gt (1/(y-x))
  have a := (div_lt_iff₀ (by linarith : 0 < y-x)).mp hk
  have b := Nat.floor_le (a := (k:ℝ)*x) (by positivity)
  have c := up k (⌊(k:ℝ)*x⌋₊+1) (by push_cast; exact Nat.lt_floor_add_one _)
  push_cast at c
  nlinarith

variable {ι : Type*} {p E : ι → ℝ}

theorem cut (hp : ∀ i, 0 < p i) (q : quiet p E) (u v a b : ι) (k l : ℕ)
    (h : (k:ℝ) * (log (p u) - log (p v)) < l * (log (p a) - log (p b))) :
    (k:ℝ) * (E v - E u) ≤ l * (E b - E a) := by
  have w : p u ^ k * p b ^ l < p v ^ k * p a ^ l := by
    have pu := pow_pos (hp u) k
    have pv := pow_pos (hp v) k
    have pa := pow_pos (hp a) l
    have pb := pow_pos (hp b) l
    rw [← log_lt_log_iff (mul_pos pu pb) (mul_pos pv pa),
      log_mul pu.ne' pb.ne', log_mul pv.ne' pa.ne', log_pow, log_pow, log_pow, log_pow]
    linarith
  linarith [q v u b a k l w]

theorem ratios (hp : ∀ i, 0 < p i) (q : quiet p E)
    {a b : ι} (hab : p b < p a) (he : E a < E b) (i j : ι) :
    (E j - E i)/(E b - E a) = (log (p i) - log (p j))/(log (p a) - log (p b)) := by
  have H : 0 < log (p a) - log (p b) := sub_pos.mpr ((log_lt_log_iff (hp b) (hp a)).mpr hab)
  have G : 0 < E b - E a := sub_pos.mpr he
  have tests : ∀ u v, p v ≤ p u →
      (E v - E u)/(E b - E a) ≤ (log (p u) - log (p v))/(log (p a) - log (p b)) := by
    intro u v huv
    apply ruler (div_nonneg (sub_nonneg.mpr (log_le_log (hp v) huv)) H.le)
    intro k l h
    rw [← mul_div_assoc, div_lt_iff₀ H] at h
    rw [← mul_div_assoc, div_le_iff₀ G]
    exact cut hp q u v a b k l h
  have aux : ∀ u v, p v < p u →
      (E v - E u)/(E b - E a) = (log (p u) - log (p v))/(log (p a) - log (p b)) := by
    intro u v huv
    have e : E u ≤ E v := by simpa using q u v a b 1 0 (by simpa using huv)
    refine le_antisymm (tests u v huv.le) (ruler (div_nonneg (sub_nonneg.mpr e) G.le) ?_)
    intro k l h
    rw [← mul_div_assoc, div_lt_iff₀ G] at h
    rw [← mul_div_assoc, div_le_iff₀ H]
    by_contra! z
    exact not_le.mpr h (cut hp q a b u v l k z)
  rcases lt_trichotomy (p j) (p i) with h|h|h
  · exact aux i j h
  · have w := tests i j h.le
    have z := tests j i h.ge
    rw [h, sub_self, zero_div] at w z ⊢
    rw [← neg_sub (E j), neg_div] at z
    linarith
  · rw [← neg_sub (E i), neg_div, aux j i h, ← neg_div, neg_sub]

theorem select (hp : ∀ i, 0 < p i) {a b : ι} (hab : p b < p a) (he : E a < E b) :
    quiet p E ↔ ∃ c d : ℝ, 0 < c ∧ ∀ i, E i = d - c * log (p i) := by
  constructor
  · intro q
    let c := (E b - E a)/(log (p a)-log (p b))
    have h := sub_pos.mpr ((log_lt_log_iff (hp b) (hp a)).mpr hab)
    refine ⟨c,E a+c*log (p a),div_pos (sub_pos.mpr he) h,fun i => ?_⟩
    have r := (div_eq_div_iff (sub_pos.mpr he).ne' h.ne').mp (ratios hp q hab he a i)
    dsimp [c]
    field_simp
    linarith
  · rintro ⟨c,d,hc,w⟩ i j a b k l t
    have pi' := pow_pos (hp i) k
    have pj := pow_pos (hp j) k
    have pa := pow_pos (hp a) l
    have pb := pow_pos (hp b) l
    rw [← log_lt_log_iff (mul_pos pj pa) (mul_pos pi' pb),
      log_mul pj.ne' pa.ne', log_mul pi'.ne' pb.ne', log_pow, log_pow, log_pow, log_pow] at t
    rw [w i,w j,w a,w b]
    linarith [mul_lt_mul_of_pos_left t hc]

end QuietOdds

#print axioms QuietOdds.ruler
#print axioms QuietOdds.cut
#print axioms QuietOdds.ratios
#print axioms QuietOdds.select

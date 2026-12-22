import TwoSlopes
noncomputable section
open Real Matrix TwoSlopes WordClock ClockFrame
namespace VisibleGap

variable {n : ℕ} {p : Fin n → ℝ} {Y : Mat n}

abbrev Idx (n : ℕ) := Fin n × Fin n

def amp (Y : Mat n) (k : Idx n) := ‖Y k.1 k.2‖^2
def A (p : Fin n → ℝ) (Y : Mat n) := ∑ k : Idx n, p k.2 * amp Y k
def B (p : Fin n → ℝ) (Y : Mat n) := ∑ k : Idx n, p k.1 * amp Y k
def F (p : Fin n → ℝ) (Y : Mat n) (k : Idx n) := p k.2 * amp Y k / A p Y
def R (p : Fin n → ℝ) (Y : Mat n) (k : Idx n) := p k.1 * amp Y k / B p Y
def Z (p : Fin n → ℝ) (k : Idx n) := log (p k.2) - log (p k.1)
def ratio (p : Fin n → ℝ) (Y : Mat n) := log (A p Y) - log (B p Y)
def pureGap (p : Fin n → ℝ) (Y : Mat n) :=
  ∀ i j, Y i j ≠ 0 → log (p j) - log (p i) = ratio p Y

theorem weights (hp : ∀ i, 0 < p i) (y : Y ≠ 0) :
    0 < A p Y ∧ 0 < B p Y := by
  obtain ⟨i,j,v⟩ : ∃ i j, Y i j ≠ 0 := by
    by_contra! h
    exact y (Matrix.ext h)
  have a : 0 < amp Y (i,j) := pow_pos (norm_pos_iff.mpr v) 2
  exact ⟨Finset.sum_pos' (fun k _ => mul_nonneg (hp k.2).le (sq_nonneg _))
    ⟨(i,j),Finset.mem_univ _,mul_pos (hp j) a⟩,
    Finset.sum_pos' (fun k _ => mul_nonneg (hp k.1).le (sq_nonneg _))
    ⟨(i,j),Finset.mem_univ _,mul_pos (hp i) a⟩⟩

theorem detailed (hp : ∀ i, 0 < p i) (y : Y ≠ 0) (k : Idx n) :
    F p Y k * exp (ratio p Y - Z p k) = R p Y k := by
  obtain ⟨a,b⟩ := weights hp y
  rw [ratio,Z,exp_sub,exp_sub,exp_sub,exp_log a,exp_log b,exp_log (hp _),exp_log (hp _)]
  unfold F R
  field_simp [a.ne',b.ne',(hp _).ne']

theorem both (hp : ∀ i, 0 < p i) (y : Y ≠ 0) :
    Balance (F p Y) (Z p) (ratio p Y) ∧
    Balance (R p Y) (-Z p) (-ratio p Y) := by
  obtain ⟨a,b⟩ := weights hp y
  have s : ∑ k, F p Y k = 1 := by
    unfold F
    rw [← Finset.sum_div]
    exact div_self a.ne'
  have t : ∑ k, R p Y k = 1 := by
    unfold R
    rw [← Finset.sum_div]
    exact div_self b.ne'
  refine ⟨⟨fun k => div_nonneg (mul_nonneg (hp _).le (sq_nonneg _)) a.le,
    s,by simpa only [detailed hp y] using t⟩,
    ⟨fun k => div_nonneg (mul_nonneg (hp _).le (sq_nonneg _)) b.le,t,?_⟩⟩
  rw [← s]
  apply Finset.sum_congr rfl
  intro k _
  rw [← detailed hp y,Pi.neg_apply,mul_assoc,← exp_add]
  ring_nf
  simp

def sumRate (p : Fin n → ℝ) (Y : Mat n) (c : ℝ) :=
  c*drift (F p Y) (Z p) + c*drift (R p Y) (-Z p)

theorem test (hp : ∀ i, 0 < p i) (y : Y ≠ 0) {c : ℝ} (hc : 0 < c) :
    0 ≤ sumRate p Y c ∧ (sumRate p Y c = 0 ↔ pureGap p Y) ∧
    ∀ t, error (F p Y) (Z p) (ratio p Y) (c*t) +
      error (R p Y) (-Z p) (-ratio p Y) (c*t) ≤
      PhaseBudget.factor (c*t) * (sumRate p Y c/c) := by
  have forward (k : Idx n) : 0 < F p Y k ↔ Y k.1 k.2 ≠ 0 := by
    rw [F,div_pos_iff_of_pos_right (weights hp y).1,mul_pos_iff_of_pos_left (hp _),
      amp,sq_pos_iff,norm_ne_zero_iff]
  have support (k : Idx n) (a : 0 < R p Y k) : 0 < F p Y k := by
    rw [← detailed hp y,mul_pos_iff_of_pos_right (exp_pos _)] at a
    exact a
  obtain ⟨a,b⟩ := both hp y
  obtain ⟨r,z,v⟩ := paired hc a b support
  exact ⟨r,z.trans ⟨fun e i j l => e (i,j) ((forward _).mpr l),
    fun e k l => e _ _ ((forward k).mp l)⟩,v⟩

end VisibleGap

#print axioms VisibleGap.weights
#print axioms VisibleGap.detailed
#print axioms VisibleGap.both
#print axioms VisibleGap.test

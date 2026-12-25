import RestTest

open RestTest
noncomputable section
namespace Gate
variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

structure Bench (E : Type*) [NormedAddCommGroup E] [NormedSpace ℝ E] where
  P : Setup E
  T : E → E
  out : ∀ x, P.f x = P.e (T x)
  twice : ∀ x, P.e x ≤ P.r → T (T x) = x

variable (D : Bench E)

theorem oneWay (d : ℝ)
    (rest : ∀ x, D.P.e x ≤ D.P.r → D.P.j (D.P.de x) = 0 → D.P.f x - D.P.e x ≤ d)
    (x : E) (hx : D.P.e x ≤ D.P.r) : D.P.f x - D.P.e x ≤ d := by
  simpa using bound D.P 1 d (.inl rfl) (by norm_num)
    (fun y hy h => by simpa using rest y hy h) x hx

theorem budget (d : ℝ) (pos : 0 ≤ d)
    (rest : ∀ x, D.P.e x ≤ D.P.r → D.P.j (D.P.de x) = 0 → D.P.f x - D.P.e x ≤ d)
    (x : E) (hx : D.P.e x + d ≤ D.P.r) : |D.P.f x - D.P.e x| ≤ d := by
  have hr : D.P.e x ≤ D.P.r := by linarith
  have b := oneWay D d rest x hr
  have h : D.P.e (D.T x) ≤ D.P.r := by rw [← D.out];linarith
  have q := oneWay D d rest (D.T x) h
  rw [D.out, D.twice x hr, ← D.out x] at q
  exact abs_le.mpr ⟨by linarith,b⟩

def repeatable : Prop :=
  ∀ x, D.P.e x ≤ D.P.r → D.P.j (D.P.de x) = 0 →
    ∃ B : ℝ, ∀ n : ℕ, (n:ℝ) * (D.P.f x - D.P.e x) ≤ B

theorem noGain (h : repeatable D) (x : E)
    (hx : D.P.e x ≤ D.P.r) (hj : D.P.j (D.P.de x) = 0) :
    D.P.f x - D.P.e x ≤ 0 := by
  obtain ⟨B,hB⟩ := h x hx hj
  by_contra! pos
  obtain ⟨n,hn⟩ := exists_nat_gt (B / (D.P.f x - D.P.e x))
  exact (not_lt_of_ge (hB n)) ((div_lt_iff₀ pos).mp hn)

theorem equal (h : repeatable D) (x : E) (hx : D.P.e x ≤ D.P.r) :
    D.P.e x = D.P.f x := by
  have k := budget D 0 le_rfl (noGain D h) x (by simpa using hx)
  exact (sub_eq_zero.mp (abs_nonpos_iff.mp k)).symm

end Gate
#print axioms Gate.oneWay
#print axioms Gate.budget
#print axioms Gate.noGain
#print axioms Gate.equal

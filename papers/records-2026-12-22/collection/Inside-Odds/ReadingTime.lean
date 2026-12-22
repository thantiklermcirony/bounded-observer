import ClockFrame
import FastPrice
import PhaseRead
import LapPrice
noncomputable section
open Real ClockFrame CyclicReads FiniteBill LapPrice
open scoped InnerProductSpace
namespace ReadingTime

variable {ι : Type*} {n h R : ℕ} {p : Fin n → ℝ} {X : ι → Space n} {t : ℝ}

/-- A finite list of distinguishable supports is enough.
    No promise of a return, or of a message to a particular port. -/
theorem finiteList {K : ℕ} (hk : 0 < K) (o : Orthonormal ℂ X)
    (sep : ∀ a b : Fin K, a ≠ b → ∀ i j,
      ⟪roll (cost p) t X a.val i,roll (cost p) t X b.val j⟫_ℂ = 0) :
    Dial (roll (cost p) t X) 1 K := by
  refine ⟨Nat.one_pos,hk,by rw [ClockFrame.start]; exact o,invariant _ _ _,?_,?_⟩
  · intro a b d
    exact False.elim (d (by rw [Nat.mod_one,Nat.mod_one]))
  · simpa only [one_mul] using sep

variable [Fintype ι] {q : ι → ℝ}

def exactTest (p : Fin n → ℝ) (X : ι → Space n) (K : ℕ) (t : ℝ) :=
  ∀ i, cert K t (exp (price K t) / K) (energy p X i)

structure Device (p : Fin n → ℝ) (X : ι → Space n) (q : ι → ℝ) (h R : ℕ) (t : ℝ) : Prop where
  pos : ∀ j, 0 < p j
  unit : ∑ j, p j = 1
  state : ∀ i, 0 < q i
  total : ∑ i, q i = 1
  time : 0 < t
  read : Dial (roll (cost p) t X) h R

theorem payoff (a : Device p X q h R t) {A : ℝ} (pos : 0 < A)
    (l : ∀ i, A ≤ ∑ j, weight X i j * exp (-energy p X i j)) :
    log (((h*R : ℕ) : ℝ)*A) ≤ bill q (average p X) := by
  have hk : 0 < h * R := Nat.mul_pos a.read.period_pos a.read.turns_pos
  refine logSum q _ _ (by positivity) a.state a.total ?_
  simp only [mul_assoc,← Finset.mul_sum]
  refine le_trans ?_ (packed _ _ _ a.read p a.pos a.unit)
  apply mul_le_mul_of_nonneg_left _ (by positivity)
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum fun i _ => scale p (weight X i) a.pos (average p X i) A (l i)

theorem exponentialBound (a : Device p X q h R t) (k : 1 < h*R) :
    log (((h*R : ℕ) : ℝ)*(exp (1/(2*t)) - 1/(2*t))) ≤ bill q (average p X) := by
  apply payoff a (by linarith [Real.add_one_le_exp (1/(2*t))])
  intro i
  have hw := probability X (by have u := a.read.start; rwa [ClockFrame.start] at u) i
  have f := (PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _)
    i (average p X i) 1 Nat.one_pos k).1
  rw [Nat.cast_one,one_mul] at f
  exact FastPrice.exponential _ _ t a.time (fun j => sq_nonneg _) hw
    (centered _ _ hw) f

theorem sharp (a : Device p X q h R t) (l : exactTest p X (h*R) t) :
    price (h*R) t ≤ bill q (average p X) := by
  have hk : 0 < h*R := Nat.mul_pos a.read.period_pos a.read.turns_pos
  have r := payoff a (A:=exp (price (h*R) t) / (↑(h*R : ℕ) : ℝ)) (by positivity)
    (fun i => by
      have hw := probability X (by have u := a.read.start; rwa [ClockFrame.start] at u) i
      exact applyCert _ _ _ _ (weight X i) (l i) (fun j => sq_nonneg _) hw
        (centered _ _ hw) (PhaseRead.moment a.read (weight X) _ t (spectrum _ _ _) i (average p X i)))
  rwa [mul_div_cancel₀ _ (show (↑(h*R : ℕ) : ℝ) ≠ 0 by positivity),log_exp] at r

def limits (p : Fin n → ℝ) (X : ι → Space n) (q : ι → ℝ) (h R : ℕ) (t : ℝ) : Prop :=
  h*R*Fintype.card ι ≤ n ∧
  (1 < h*R → log (((h*R : ℕ) : ℝ)*(exp (1/(2*t)) - 1/(2*t))) ≤ bill q (average p X)) ∧
  (exactTest p X (h*R) t → price h t + price R (h*t) ≤ bill q (average p X) ∧
    (1 < R → price h t + log (R:ℝ) < bill q (average p X)))

theorem together (a : Device p X q h R t) : limits p X q h R t := by
  refine ⟨?_,exponentialBound a,fun l => ⟨?_,fun hr => lapBudget a.read.period_pos hr a.time (sharp a l)⟩⟩
  · simpa only [Space,finrank_euclideanSpace,Fintype.card_fin] using capacity a.read
  · rw [← telescope a.read.period_pos a.read.turns_pos a.time]
    exact sharp a l

end ReadingTime

#print axioms ReadingTime.finiteList
#print axioms ReadingTime.payoff
#print axioms ReadingTime.exponentialBound
#print axioms ReadingTime.sharp
#print axioms ReadingTime.together

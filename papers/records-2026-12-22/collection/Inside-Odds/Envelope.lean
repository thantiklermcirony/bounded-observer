import Residual
import Coefficients
import ReadingTime
noncomputable section
open Real TrigFit NodeAverage PeriodCut Residual FitNodes
namespace Envelope

/-- Move toward the cheapest representative of the phase until the
    central interval is reached. Strict improvement holds outside it. -/
theorem extend {g : ℝ → ℝ} {a : ℝ} (d : StrictMono (fun x => g (x+2*π) - g x))
    (cut : g (a+2*π) - g a = 0) (bound : ∀ x ∈ Set.Icc a (a+2*π), 0 ≤ g x) (x : ℝ) :
    0 ≤ g x ∧ (g x = 0 → x ∈ Set.Icc a (a+2*π)) := by
  have u := Real.pi_pos
  have circle (n : ℕ) : ∀ y : ℝ, a - n * (2*π) ≤ y → y ≤ a + 2*π + n * (2*π) →
      0 ≤ g y ∧ (g y = 0 → y ∈ Set.Icc a (a+2*π)) := by
    induction n with
    | zero =>
      intro y l r
      have p : y ∈ Set.Icc a (a+2*π) := ⟨by simpa using l,by simpa using r⟩
      exact ⟨bound y p,fun _ => p⟩
    | succ n ih =>
      intro y l r
      push_cast at l r
      have pos : 0 ≤ (n:ℝ)*(2*π) := by positivity
      by_cases left : y < a
      · have z := (ih (y+2*π) (by linarith) (by linarith)).1
        have e : g (y+2*π) - g y < g (a+2*π) - g a := d left
        exact ⟨by linarith, fun h => by exfalso; linarith⟩
      by_cases right : a+2*π < y
      · have z := (ih (y-2*π) (by linarith) (by linarith)).1
        have e : g (a+2*π) - g a < g (y-2*π+2*π) - g (y-2*π) :=
          d (show a < y-2*π by linarith)
        rw [sub_add_cancel] at e
        exact ⟨by linarith,fun h => by exfalso; linarith⟩
      have p : y ∈ Set.Icc a (a+2*π) := ⟨le_of_not_gt left,le_of_not_gt right⟩
      exact ⟨bound y p,fun _ => p⟩
  obtain ⟨n,hn⟩ := exists_nat_gt (|x-a| / (2*π))
  have z := (div_lt_iff₀ (by positivity : 0 < 2*π)).mp hn
  obtain ⟨l,r⟩ := abs_lt.mp z
  exact circle n x (by linarith) (by linarith)

variable {k : ℕ} {t : ℝ}

theorem minorant (hk : 0 < k) (ht : 0 < t) :
    ∃ p : Table k, re p 0 = A k t ∧ ∀ x,
      value p x ≤ exp (-(1/t)*x) ∧ (value p x = exp (-(1/t)*x) ↔ x ∈ nodes k) := by
  obtain ⟨p,hp⟩ := fit hk (1/t)
  obtain ⟨a,inside,eqc⟩ := PeriodCut.cut hk ht
  obtain ⟨u,v⟩ := Coefficients.coefficients hk ht hp
  have hs : 0 < 1/t := by positivity
  have iv : im p 0 ≠ 0 := by rw [v]; unfold A; exact mul_ne_zero (neg_ne_zero.mpr hs.ne') (by positivity)
  have cap' := Residual.cap (1/t) p hs iv a
  have central := RolleBound.nonnegative (nodes k)
    (Finset.card_pos.mp (by rwa [number])) (dg (1/t) p) (dd (1/t) p)
    (a:=a) (b:=a+2*π) (by rw [number]; exact cap')
    (by
      intro x hx
      obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hx
      exact ⟨inside j,sub_eq_zero.mpr (hp j).1.symm,sub_eq_zero.mpr (hp j).2.symm⟩)
    (rise (1/t) p hs a)
  have eqs : gap (1/t) p (a+2*π) - gap (1/t) p a = 0 := by
    unfold gap value
    rw [periodic,v]
    linarith only [eqc]
  refine ⟨p,u,fun x => ?_⟩
  have z := extend (delta (1/t) p hs) eqs (fun y hy => (central y hy).1) x
  refine ⟨sub_nonneg.mp z.1,fun h => ?_,fun hx => ?_⟩
  · have l : gap (1/t) p x = 0 := sub_eq_zero.mpr h.symm
    exact (central x (z.2 l)).2.mp l
  · obtain ⟨j,_,rfl⟩ := Finset.mem_image.mp hx
    exact (hp j).1

theorem allSpectra {κ : Type*} (hk : 0 < k) (ht : 0 < t) (x : κ → ℝ) :
    FiniteBill.cert k t (A k t) x := by
  obtain ⟨p,u,v⟩ := minorant hk ht
  refine ⟨im p 0 * t,re p,im p,fun j => ?_⟩
  have e := (v (t*x j)).1
  unfold value wave at e
  rw [u,show -(1/t)*(t*x j) = -x j by field_simp] at e
  simpa only [mul_assoc] using e

theorem priceOfRecords {n h R : ℕ} {ι : Type*} [Fintype ι] {X : ι → ClockFrame.Space n}
    {q : ι → ℝ} {p : Fin n → ℝ} (a : ReadingTime.Device p X q h R t) :
    LapPrice.price (h*R) t ≤ FiniteBill.bill q (ClockFrame.average p X) :=
  ReadingTime.sharp a (fun _ => allSpectra (Nat.mul_pos a.read.period_pos a.read.turns_pos) a.time _)

end Envelope

#print axioms Envelope.extend
#print axioms Envelope.minorant
#print axioms Envelope.allSpectra
#print axioms Envelope.priceOfRecords

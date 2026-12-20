import Return

/- Exact feasibility of threshold tests on a differentially moving family.
   L i is a chosen attainable ceiling B for sender i.
   Each tau i is tested on the same states for all senders. -/
namespace Threshold
open Return
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V] [Module.Finite K V]

/-- Under a speed cap a complete set of intermediate possible ceilings
    gives one state per distinct feasibility pattern. -/
theorem finite_grid {d : ℕ} (limit : Module.finrank K V = d)
    (B : Fin (d+1) → ℝ) (tau : Fin (d+1) → ℝ)
    (own : ∀ i, tau i < B i)
    (separate : ∀ i j, i < j → B j ≤ tau i)
    (S : Fin (d+1) → Set V) (E : Fin (d+1) → V →ₗ[K] V)
    (rule : ∀ i j, passes (E i) (S j) ↔ tau i < B j) : False := by
  have b := support_bound S E (fun i => (rule i i).mpr (own i))
    (fun i j hij h => not_lt.mpr (separate i j hij) ((rule i j).mp h))
  omega

/-- A hypothetical cap allows choosing one sender between each pair
    of thresholds, with 1 as the test that succeeds for every chosen sender.
    The cut may have a different state for each available ceiling. -/
theorem all_bands {d : ℕ} (limit : Module.finrank K V = d)
    (top : ℝ) (tau : Fin (d+1) → ℝ)
    (high : ∀ i, tau i < top) (low : ∀ i, 1 ≤ tau i)
    (decr : StrictAnti tau)
    (S : ℝ → Set V) (E : Fin (d+1) → V →ₗ[K] V)
    (rule : ∀ i B, 1 < B → B < top → (passes (E i) (S B) ↔ tau i < B)) : False := by
  have bands : ∀ j : Fin (d+1), ∃ b, tau j < b ∧ b < top ∧
      ∀ i, i < j → b ≤ tau i := by
    intro j
    by_cases h : j.val = 0
    · exact ⟨(tau j+top)/2,by linarith [high j],by linarith [high j],by intros; omega⟩
    · let p : Fin (d+1) := ⟨j.val-1,by omega⟩
      have pred : p < j := by change j.val-1 < j.val; omega
      have lt := decr pred
      refine ⟨(tau j+tau p)/2, by linarith, by linarith [high p], ?_⟩
      intro i ij
      have ip : i ≤ p := by change i.val ≤ j.val-1; omega
      exact (show (tau j+tau p)/2 ≤ tau p by linarith).trans (decr.antitone ip)
  choose B h₁ h₂ h₃ using bands
  exact finite_grid limit B tau h₁ (fun i j hij => h₃ j i hij)
    (fun j => S (B j)) E (fun i j => rule i (B j) ((low j).trans_lt (h₁ j)) (h₂ j))

theorem cost {z : ℝ} (hz : 0 < z) :
    1/(1-((z-1)/(z+1))^2) = (z+1)^2/(4*z) := by
  have h : 1-((z-1)/(z+1))^2 ≠ 0 := by
    rw [div_pow, sub_ne_zero]
    intro he
    have h1 := (eq_div_iff (by positivity : (z+1)^2 ≠ 0)).mp he
    nlinarith
  rw [div_eq_div_iff h (by positivity : 4*z ≠ 0), div_pow]
  field_simp
  ring

#print axioms finite_grid
#print axioms all_bands
#print axioms cost
end Threshold


import FromInside.FromTheLaw

/-! What the clock tables can leave free. The preparation normalisation follows
the published Pressure.clocks_for_any_table, retaining the exact fill. -/
namespace Viability
open InsideKernel
open Reconstruction Balls Matrix Finset FromTheLaw

abbrev Table := Matrix (Fin 4) (Fin 4) ℝ
abbrev Web := Directions (rooms cap) (left cap)
abbrev History := ℤ → Fin 4 → ℝ

def stress (p : History) (x : Place) : Table :=
  diagonal (fun i => if i = 0 then 6 else p (x 0) i)

theorem conserved (p : History) (x : Place) (d : Fin 4) :
    spill (stress p) x d = 0 := by
  apply sub_eq_zero.mpr
  refine Finset.sum_congr rfl fun a _ => ?_
  by_cases ha : a = 0
  · subst a
    simp [stress, Matrix.diagonal_apply]
  · have h : (FromTheLaw.next x a) 0 = x 0 := by
      simp [FromTheLaw.next, Ne.symm ha]
    simp [stress, h]

noncomputable def rate (D : Web) (p : History) (x : Place) (m : Mover D x) :=
  -(9 / 4 * (2 * Real.pi * (1 ^ 4 * (4 * Real.pi / 15 *
    seen (stress p x) fun a => m.motion a 0))) / Real.log 2)

theorem realizes (D : Web) (p : History) :
    ClocksRead (fill (rate D p)) (stress p) := by
  constructor
  · intro x i j
    by_cases h : i = j
    · rw [h]
    · simp [stress, h, Ne.symm h]
  · intro x m
    rw [reads_turns (rooms_are_lawful cap) (fill (rate D p)) x m]
    refine ((fill_doubt _ x m).const_sub _).congr_deriv ?_
    have nz : Real.log 2 ≠ 0 := (Real.log_pos one_lt_two).ne'
    change _ = 2 * Real.pi * ((1 : ℝ)^4 * _)
    unfold rate
    field_simp

def varied (p : History) : Prop :=
  ∃ (t u : ℤ) (i j : Fin 4), i ≠ 0 ∧ j ≠ 0 ∧ p t i ≠ p u j

theorem cannot_refit {p : History} (h : varied p) (κ Λ : ℝ) (k : κ ≠ 0) :
    ¬ ∀ x, diagonal ![12, 0, 0, 0] + Λ • Matrix.of g = κ • stress p x := by
  intro fit
  obtain ⟨t,u,i,j,hi,hj,ne⟩ := h
  have one : ∀ (t : ℤ) (i : Fin 4), i ≠ 0 → Λ = κ * p t i := by
    intro a b hb
    have hcell := congrArg (fun M : Table => M b b) (fit (fun _ => a))
    fin_cases b <;> simp [stress, g, sg] at hb hcell ⊢ <;> exact hcell
  exact ne (mul_left_cancel₀ k ((one t i hi).symm.trans (one u j hj)))

theorem freedom :
    ∃ D : Web,
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧
    Enough D ∧
    (∀ x, Matrix.of (ein (D.leaves x)) = diagonal ![12,0,0,0]) ∧
    TwoRulersAgree (fill (rate D 0)) Real.pi ∧
    ∀ p : History, ClocksRead (fill (rate D p)) (stress p) ∧
    (∀ x d, spill (stress p) x d = 0) ∧
    (varied p → (∀ η : ℝ, 0 < η → ¬ TwoRulersAgree (fill (rate D p)) η) ∧
    ∀ κ Λ : ℝ, κ ≠ 0 → ¬ ∀ x, Matrix.of (ein (D.leaves x)) + Λ • Matrix.of g =
      κ • stress p x) := by
  obtain ⟨D,_,law,enough,_,_,geo⟩ := a_lawful_world_with_gravity Real.pi_pos
  have u : 8 * Real.pi * (1 / (4 * Real.pi)) = 2 := by
    have hn := Real.pi_ne_zero
    field_simp
    norm_num
  rw [mul_div_cancel_right₀ _ Real.pi_ne_zero] at geo
  have dust : ∀ x, stress 0 x = diagonal ![6,0,0,0] := by
    intro x
    unfold stress
    congr 1
    ext i
    fin_cases i <;> simp
  have tab : ∀ x, Matrix.of (ein (D.leaves x)) = diagonal ![12,0,0,0] := by
    intro x
    rw [geo x, u, ← diagonal_smul]
    congr 1
    ext i
    fin_cases i <;> norm_num
  refine ⟨D,law,enough,tab,?_,fun p => ⟨realizes D p, conserved p, fun hv => ⟨?_,?_⟩⟩⟩
  · have fit : ∀ x, Matrix.of (ein (D.leaves x)) =
        (8 * Real.pi * (1 / (4 * Real.pi))) • stress 0 x := by
      intro x
      rw [dust,geo]
    exact (gravity_in_a_lawful_web law _ Real.pi_pos).mpr ⟨_, realizes D 0, fit,
      content_is_kept_by_the_law law D Real.pi_pos fit⟩
  · intro η pos agree
    apply cannot_refit hv (8 * Real.pi * (1 / (4 * η))) 0 (by positivity)
    intro x
    rw [zero_smul, add_zero, ← tab x]
    exact gravity_for_a_known_table law _ pos enough agree (realizes D p) x
  · intro κ Λ hk f
    exact cannot_refit hv κ Λ hk fun x => (tab x) ▸ f x

theorem even_isotropic (p : ℤ → ℝ) (h : ∃ a b, p a ≠ p b) :
    varied (fun t _ => p t) := by
  obtain ⟨a,b,ne⟩ := h
  exact ⟨a,b,1,1,by decide,by decide,ne⟩

theorem old_refit :
    diagonal ![12,0,0,0] + (3 : ℝ) • Matrix.of g =
      (3 / 2 : ℝ) • diagonal ![6,2,2,2] := by
  ext i j
  fin_cases i <;> fin_cases j <;> norm_num [g, sg]

#print axioms freedom
#print axioms even_isotropic
#print axioms old_refit
end Viability

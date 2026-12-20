import FromInside.FromTheLaw
import Locality

namespace Pressure
open InsideKernel
open Reconstruction Balls Matrix Finset FromTheLaw
open scoped ComplexOrder

/-- Before imposing ruler agreement, any symmetric field of tables can
    be encoded in the allowed preparations on the given geometry. -/
theorem clocks_for_any_table (D : Directions (rooms cap) (left cap))
    (T : Place → Matrix (Fin 4) (Fin 4) ℝ) (sym : ∀ x i j, T x i j = T x j i) :
    ∃ B : Edges D, ClocksRead B T := by
  let target : ∀ x, Mover D x → ℝ := fun x m =>
    2 * Real.pi * (1 ^ 4 * (4 * Real.pi / 15 * seen (T x) fun a => m.motion a 0))
  let s : ∀ x, Mover D x → ℝ := fun x m => -(9 / 4 * target x m / Real.log 2)
  refine ⟨fill s, sym, fun x m => ?_⟩
  rw [reads_turns (rooms_are_lawful cap) (fill s) x m]
  refine ((fill_doubt s x m).const_sub _).congr_deriv ?_
  change -(4 / 9 * s x m * Real.log 2) = target x m
  dsimp only [s]
  have h : Real.log 2 ≠ 0 := (Real.log_pos one_lt_two).ne'
  field_simp

/-- The same web and geometry allow two settings with enough movers,
    symmetric constant conserved clocks and identical rest energy. The
    zero-pressure one agrees. The isotropic pressure one disagrees at EVERY
    positive calibration, even after allowing the calibration to change. -/
theorem pressure_obstruction :
    ∃ (D : Directions (rooms cap) (left cap)) (A B : Edges D),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧
    Enough D ∧
    ClocksRead A (fun _ => diagonal ![6, 0, 0, 0]) ∧
    ClocksRead B (fun _ => diagonal ![6, 2, 2, 2]) ∧
    (∀ x d, spill (fun _ => diagonal ![6, 0, 0, 0]) x d = 0) ∧
    (∀ x d, spill (fun _ => diagonal ![6, 2, 2, 2]) x d = 0) ∧
    TwoRulersAgree A Real.pi ∧
    ∀ η : ℝ, 0 < η → ¬ TwoRulersAgree B η := by
  obtain ⟨D,A,law,enough,ok,reads,geo⟩ := a_lawful_world_with_gravity Real.pi_pos
  have scale : 6 * Real.pi / Real.pi = 6 := mul_div_cancel_right₀ _ Real.pi_ne_zero
  rw [scale] at reads geo
  obtain ⟨B,rb⟩ := clocks_for_any_table D (fun _ => diagonal ![6, 2, 2, 2]) (by
    intro x i j
    by_cases h : i = j
    · rw [h]
    · simp [h, Ne.symm h])
  refine ⟨D,A,B,law,enough,reads,rb,fun x d => sub_self _,fun x d => sub_self _,ok,?_⟩
  intro η pos agree
  have equality := (geo 0).symm.trans (gravity_for_a_known_table law B pos enough agree rb 0)
  have cell := congrArg (fun M : Matrix (Fin 4) (Fin 4) ℝ => M 1 1) equality
  norm_num [Matrix.smul_apply] at cell
  exact pos.ne' cell

/-- If one pointwise response preserves every balanced stencil, a single
    positive calibration upgrades a common clock to ruler agreement. -/
theorem from_local_response
    {D : Directions (rooms cap) (left cap)} (B : Edges D)
    (T : Place → Matrix (Fin 4) (Fin 4) ℝ) (clocks : ClocksRead B T)
    (F : Locality.Table → Locality.Table) (h0 : F 0 = 0)
    (hs : ∀ S, Locality.Sym S → Locality.Sym (F S))
    (h : Locality.Preserves F)
    (hc : Continuous (fun t : ℝ => F (Locality.liftRow 0 (Locality.axis 0 t)) 0 0))
    (hp : 0 < F (Locality.liftRow 0 (Locality.axis 0 1)) 0 0)
    (pointwise : ∀ x i j, ein (D.leaves x) i j = F (fun a b => T x a b) i j) :
    ∃ κ : ℝ, 0 < κ ∧ (∀ x, Matrix.of (ein (D.leaves x)) = κ • T x) ∧
      TwoRulersAgree B (2 * Real.pi / κ) := by
  obtain ⟨κ,rule⟩ := Locality.one_coefficient F h0 hs h hc
  rw [rule _ (Locality.lift_ok 0 (Locality.axis 0 1)).1 0 0] at hp
  have hk : 0 < κ := by simpa [Locality.liftRow, Locality.axis] using hp
  have fit : ∀ x, Matrix.of (ein (D.leaves x)) = κ • T x := by
    intro x
    ext i j
    rw [Matrix.of_apply, pointwise]
    exact rule (fun a b => T x a b) (clocks.1 x) i j
  have pos : 0 < 2 * Real.pi / κ := by positivity
  have units : 8 * Real.pi * (1 / (4 * (2 * Real.pi / κ))) = κ := by
    have hpi := Real.pi_pos
    field_simp
    norm_num
  refine ⟨κ,hk,fit,(gravity_in_a_lawful_web (rooms_are_lawful cap) B pos).mpr ?_⟩
  have f : ∀ x, Matrix.of (ein (D.leaves x)) =
      (8 * Real.pi * (1 / (4 * (2 * Real.pi / κ)))) • T x := by
    rw [units]
    exact fit
  exact ⟨T,clocks,f,content_is_kept_by_the_law (rooms_are_lawful cap) D pos f⟩

end Pressure

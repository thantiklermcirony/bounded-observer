import Threshold
noncomputable section
open Real ClockFrame ReadingTime BlankCost BandEdge NodeAverage PhaseWindow
open Immediate MustMeet Writer ThreePorts
open scoped InnerProductSpace
namespace Slice

variable {n K : ℕ}

def level (K : ℕ) (t μ : ℝ) (l : Fin K) := μ + node K l / t

theorem avg (hk : 0 < K) (t μ : ℝ) (ht : 0 < t) (m : Fin K) :
    ∑ j : Fin K, ((1/(K:ℝ):ℝ):ℂ) * phase m.val t (level K t μ j) =
      if m.val = 0 then 1 else 0 := by
  by_cases eq : m.val=0
  · have v : (K:ℂ) ≠ 0 := by exact_mod_cast hk.ne'
    simp [eq,phase,v]
  have pos : 0 < m.val := Nat.pos_of_ne_zero eq
  have sub : ¬ K ∣ m.val := Nat.not_dvd_of_pos_of_lt pos m.isLt
  have s := Attainment.separation hk ht sub ()
  rw [ClockFrame.spectrum] at s
  simp only [weight,Attainment.X,WithLp.ofLp_toLp,Complex.norm_real,
    Real.norm_of_nonneg (sqrt_nonneg _),Real.sq_sqrt (by positivity : 0 ≤ 1/(K:ℝ))] at s
  simp only [eq,ite_false]
  apply Eq.trans _ (show phase m.val t (μ-LapPrice.price K t) * _ = 0 from
    (congrArg (phase m.val t (μ-LapPrice.price K t) * ·) s).trans (mul_zero _))
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [mul_left_comm]
  unfold phase level cost Attainment.p
  rw [log_exp,← Complex.exp_add]
  congr 2
  push_cast
  ring

theorem matchAll (c : Fin n → ℂ) (E : Fin n → ℝ) (V : Fin K → ℝ) (t : ℝ) (r : Fin K → ℂ)
    (cover : ∀ j, ∃ l, c j ≠ 0 → E j = V l)
    (inj : Function.Injective (fun l => phase 1 t (V l)))
    (h : ∀ l : Fin K, ∑ j, c j * phase l.val t (E j) =
      ∑ l', r l' * phase l.val t (V l')) (f : ℝ → ℂ) :
    ∑ j, c j * f (E j) = ∑ j, r j * f (V j) := by
  classical
  choose idx label using cover
  let z (l : Fin K) := ∑ j : Fin n with idx j = l, c j
  have combine (f : ℝ → ℂ) :
      ∑ l, z l * f (V l) = ∑ j, c j * f (E j) := by
    rw [← Finset.sum_fiberwise Finset.univ idx (fun j => c j * f (E j))]
    refine Finset.sum_congr rfl fun l _ => ?_
    unfold z
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun j hj => ?_
    by_cases v : c j = 0
    · simp [v]
    rw [label j v,(Finset.mem_filter.mp hj).2]
  have zero : z - r = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero inj
    intro m
    have a (x : ℝ) : phase 1 t x ^ m.val = phase m.val t x := by
      unfold phase
      rw [← Complex.exp_natCast_mul]
      congr 1
      push_cast
      ring
    simp only [a]
    simp only [Pi.sub_apply,sub_mul,Finset.sum_sub_distrib]
    exact sub_eq_zero.mpr ((combine (phase m.val t)).trans (h m))
  rw [← combine f,sub_eq_zero.mp zero]

variable {ι : Type*} [Fintype ι] {h R : ℕ} {X : ι → Space n} {q : ι → ℝ}
  {p : Fin n → ℝ} {t : ℝ}

theorem readings (a : Device p X q h R t) (grid : Grid p X (h*R) t)
    (i : ι) (s : ℝ) :
    ⟪X i, roll (cost p) s X 1 i⟫_ℂ = ∑ j : Fin (h*R),
      ((1/((h*R:ℕ):ℝ):ℝ):ℂ) * phase 1 s (level (h*R) t (average p X i) j) := by
  have hk := Nat.mul_pos a.read.period_pos a.read.turns_pos
  have r := ClockFrame.spectrum (cost p) s X i 1
  rw [ClockFrame.start] at r
  refine r.trans (matchAll (fun j => (weight X i j:ℂ)) (cost p)
    (level (h*R) t (average p X i)) t _ ?_ (ClosedOrbit.distinct _ a.time) ?_ (phase 1 s))
  · intro j
    by_cases w : weight X i j = 0
    · exact ⟨⟨0,hk⟩,fun u => (u (by simp [w])).elim⟩
    obtain ⟨l,_,e⟩ := Finset.mem_image.mp (grid i j (lt_of_le_of_ne (sq_nonneg _) (Ne.symm w)))
    refine ⟨l,fun _ => ?_⟩
    rw [level,e,energy,mul_div_cancel_left₀ _ a.time.ne']
    ring
  · intro m
    rw [avg hk t _ a.time]
    by_cases u : m.val = 0
    · simp only [u,phase,Nat.cast_zero,mul_zero,zero_mul,Complex.exp_zero,mul_one,ite_true]
      exact_mod_cast Occupied.norm a i
    · simp only [u,ite_false]
      exact (ClockFrame.spectrum _ _ X i m.val).symm.trans
        (PhaseRead.vanishes a.read i i m.val (Nat.pos_of_ne_zero u) m.isLt)

end Slice

#print axioms Slice.avg
#print axioms Slice.matchAll
#print axioms Slice.readings

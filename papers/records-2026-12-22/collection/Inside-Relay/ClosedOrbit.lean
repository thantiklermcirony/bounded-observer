import Writer
noncomputable section
open Real FiniteBill ClockFrame ReadingTime BlankCost Immediate MustMeet NodeAverage
open scoped InnerProductSpace
namespace ClosedOrbit

variable {n K : ℕ}

theorem vanish (c : Fin n → ℂ) (E : Fin n → ℝ) (V : Fin K → ℝ) (t : ℝ)
    (cover : ∀ j, ∃ l, c j ≠ 0 → E j = V l)
    (inj : Function.Injective (fun l => phase 1 t (V l)))
    (h : ∀ l : Fin K, ∑ j, c j * phase l.val t (E j) = 0) :
    ∑ j, c j * (E j:ℂ) = 0 := by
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
  have zero : z = 0 := by
    apply Matrix.eq_zero_of_forall_pow_sum_mul_pow_eq_zero inj
    intro m
    have a (x : ℝ) : phase 1 t x ^ m.val = phase m.val t x := by
      unfold phase
      rw [← Complex.exp_natCast_mul]
      congr 1
      push_cast
      ring
    simp only [a]
    exact (combine (phase m.val t)).trans (h m)
  rw [← combine (fun x => (x:ℂ)),zero]
  simp

theorem distinct (μ : ℝ) {t : ℝ} (ht : 0 < t) :
    Function.Injective (fun l : Fin K => phase 1 t (μ + node K l / t)) := by
  have split (l : Fin K) :
      phase 1 t (μ + node K l / t) = phase 1 t μ * TrigCount.phase (-node K l) := by
    unfold phase TrigCount.phase
    rw [← Complex.exp_add]
    congr 1
    push_cast
    have ne : (t:ℂ) ≠ 0 := by exact_mod_cast ht.ne'
    field_simp
    ring
  intro u v d
  simp only [split] at d
  have mem (l : Fin K) : -node K l ∈ Set.Ioo (-π) π := by
    have l' := interior K l
    constructor <;> linarith
  have z := TrigCount.injective (show π - -π ≤ 2*π by linarith) (mem u) (mem v)
    (mul_left_cancel₀ (Complex.exp_ne_zero _) d)
  exact (NodeAverage.strictMono K).injective (neg_inj.mp z)

variable {ι : Type*} [Fintype ι] {h R F : ℕ} {X : ι → Space n}
  {q : ι → ℝ} {p : Fin n → ℝ} {t b W : ℝ}

theorem outside (a : Room p X q h R F t b W)
    (sat : Grid p X (h*R) t) (i : ι) (v : Space n)
    (perp : ∀ l : Fin (h*R), ⟪v,roll (cost p) t X l.val i⟫_ℂ = 0) :
    ⟪X i,generator p v⟫_ℂ = 0 := by
  let c (j : Fin n) := X i j * star (v j)
  have nodes : ∀ j, ∃ l : Fin (h*R), c j ≠ 0 → cost p j =
      average p X i + node (h*R) l / t := by
    intro j
    by_cases w : X i j = 0
    · exact ⟨⟨0,Nat.mul_pos a.device.read.period_pos a.device.read.turns_pos⟩,
        fun u => (u (by simp [c,w])).elim⟩
    obtain ⟨l,_,e⟩ := Finset.mem_image.mp (sat i j (pow_pos (norm_pos_iff.mpr w) 2))
    refine ⟨l,fun _ => ?_⟩
    rw [e,energy,mul_div_cancel_left₀ _ a.device.time.ne']
    ring
  have y := vanish c (cost p) _ t nodes (distinct _ a.device.time)
    (by
      intro l
      have g := perp l
      rw [EuclideanSpace.inner_eq_star_dotProduct] at g
      refine Eq.trans ?_ g
      unfold dotProduct
      refine Finset.sum_congr rfl fun j _ => ?_
      change X i j * star (v j) * phase l.val t (cost p j) =
        X i j * phase l.val t (cost p j) * star (v j)
      ring)
  rw [← inner_conj_symm,EuclideanSpace.inner_eq_star_dotProduct]
  suffices z : (X i).ofLp ⬝ᵥ star (generator p v).ofLp = 0 by rw [z,map_zero]
  refine Eq.trans ?_ y
  unfold dotProduct
  refine Finset.sum_congr rfl fun j _ => ?_
  change X i j * star ((cost p j : ℂ) * v j) = X i j * star (v j) * (cost p j : ℂ)
  rw [star_mul,Complex.star_def,Complex.conj_ofReal,mul_assoc]

end ClosedOrbit

#print axioms ClosedOrbit.vanish
#print axioms ClosedOrbit.distinct
#print axioms ClosedOrbit.outside

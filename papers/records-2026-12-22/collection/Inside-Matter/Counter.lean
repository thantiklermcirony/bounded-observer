import Motion
noncomputable section
open ComplexInnerProductSpace
namespace Counter

variable {N k : ℕ} {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℂ E]
abbrev Tape := List Bool
abbrev zeros (r : ℕ) := List.replicate r false
abbrev ones (r : ℕ) := List.replicate r true

/-- A common reversible update at a given time preserves inner products.
An exact final readout of the threshold separates opposite answers. -/
structure Reader (N k : ℕ) (v : Tape → E) : Prop where
  unit : ∀ a, a.length = N → ‖v a‖ = 1
  update : ∀ a b : Tape, a.length = b.length → a.length < N → ∀ x : Bool,
    ⟪v (a ++ [x]),v (b ++ [x])⟫ = ⟪v a,v b⟫
  exactRead : ∀ a b : Tape, a.length = N → b.length = N →
    a.count true < k → k ≤ b.count true → ⟪v a,v b⟫ = 0

variable {v : Tape → E}

theorem same (R : Reader N k v) (a b s : Tape) (eq : a.length = b.length)
    (le : a.length + s.length ≤ N) :
    ⟪v (a ++ s),v (b ++ s)⟫ = ⟪v a,v b⟫ := by
  induction s using List.reverseRecOn with
  | nil => simp
  | append_singleton s x ih =>
    simp only [List.length_append,List.length_singleton] at le
    rw [← List.append_assoc,← List.append_assoc,
        R.update _ _ (by simp [eq]) (by rw [List.length_append];omega),ih (by omega)]

theorem switch (R : Reader N k v) (a b s t : Tape)
    (ha : (a ++ s).length = N) (hb : (b ++ s).length = N)
    (len : s.length = t.length)
    (lo : (a ++ t).count true < k) (hi : k ≤ (b ++ t).count true) :
    ⟪v (a ++ s),v (b ++ s)⟫ = 0 := by
  rw [List.length_append] at ha hb
  rw [same R a b s (by omega) (by omega),← same R a b t (by omega) (by omega)]
  exact R.exactRead _ _ (by rw [List.length_append];omega)
    (by rw [List.length_append];omega) lo hi

def sample (N k i : ℕ) : Tape :=
  if i < k then ones i ++ zeros (N-i) else zeros (N-i) ++ ones i

theorem apart (R : Reader N k v) (hk : 0 < k) (hN : k ≤ N)
    {i j : ℕ} (ij : i < j) (hj : j ≤ N) :
    ⟪v (sample N k i),v (sample N k j)⟫ = 0 := by
  by_cases l : j < k
  · rw [sample,ite_eq_left (show i < k by omega),sample,ite_eq_left l]
    let t := k-j
    have f (a : ℕ) (e : a ≤ j) :
        ones a ++ zeros (N-a) = (ones a ++ zeros (N-a-t)) ++ zeros t := by
      rw [List.append_assoc,zeros,zeros,zeros,← List.replicate_add]
      congr 2
      unfold t
      omega
    rw [f i (by omega),f j (by omega)]
    apply switch R _ _ _ (ones t) <;>
      simp [ones,zeros,List.count_replicate,t] <;> omega
  by_cases r : i < k
  · rw [sample,ite_eq_left r,sample,ite_eq_right l]
    apply R.exactRead <;> simp [ones,zeros,List.count_replicate] <;> omega
  · rw [sample,ite_eq_right r,sample,ite_eq_right l]
    let t := i-(k-1)
    have f (a : ℕ) (e : i ≤ a) :
        zeros (N-a) ++ ones a = (zeros (N-a) ++ ones (a-t)) ++ ones t := by
      rw [List.append_assoc,ones,ones,ones,← List.replicate_add]
      congr 2
      unfold t
      omega
    rw [f i (by omega),f j (by omega)]
    apply switch R _ _ _ (zeros t) <;>
      simp [ones,zeros,List.count_replicate,t] <;> omega

theorem threshold [FiniteDimensional ℂ E] (R : Reader N k v) (hk : 0 < k) (hN : k ≤ N) :
    N+1 ≤ Module.finrank ℂ E := by
  let w : Fin (N+1) → E := fun i => v (sample N k i)
  have h : Orthonormal ℂ w := by
    rw [orthonormal_iff_ite]
    intro i j
    split
    · next e =>
      subst j
      have m : (sample N k i).length = N := by
        unfold sample
        split <;> simp [ones,zeros] <;> omega
      rw [inner_self_eq_norm_sq_to_K,show ‖w i‖ = 1 from R.unit _ m]
      simp
    · next e =>
      rcases lt_or_gt_of_ne e with a|a
      · exact apart R hk hN a (by omega)
      · exact inner_eq_zero_symm.mp (apart R hk hN a (by omega))
  simpa using h.linearIndependent.fintype_card_le_finrank


/-- The empty-success history in an independent run has weight (1-p)^N.
This bounds how small that weight can be at fixed reversible capacity. -/
def limit (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℂ E]
    [FiniteDimensional ℂ E] (p : ℝ) : Prop :=
  ∀ {N k : ℕ} {v : Tape → E}, Reader N k v → 0 < k → k ≤ N →
    N+1 ≤ Module.finrank ℂ E ∧
    (1-p)^(Module.finrank ℂ E-1) ≤ (1-p)^N

theorem risk [FiniteDimensional ℂ E] {n : ℕ} (hn : 0 < n)
    {p : ℝ} (hp : p = 1/(n : ℝ)^2) : limit E p := by
  intro N k v R hk hN
  have bound := threshold R hk hN
  refine ⟨bound,?_⟩
  have big : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast hn
  have a : 0 ≤ p := by rw [hp]; positivity
  have b : p ≤ 1 := by
    rw [hp,div_le_iff₀ (by positivity)]
    nlinarith
  exact pow_le_pow_of_le_one (by linarith) (by linarith) (by omega)

end Counter

#print axioms Counter.same
#print axioms Counter.switch
#print axioms Counter.apart
#print axioms Counter.threshold
#print axioms Counter.risk

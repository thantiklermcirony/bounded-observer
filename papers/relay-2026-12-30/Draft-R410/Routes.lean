import InsideKernel.Law

open Matrix InsideKernel.Reconstruction
open scoped Matrix BigOperators

namespace Routes410

variable {ι κ : Type*} [Fintype ι] [Fintype κ]

theorem squareTrace (A : Matrix ι ι ℂ) :
    (trace A).re ^ 2 ≤ (Fintype.card ι : ℝ) * (trace (Aᴴ * A)).re := by
  classical
  have h := Finset.sum_mul_sq_le_sq_mul_sq (Finset.univ : Finset ι)
    (fun _ => (1:ℝ)) (fun i => (A i i).re)
  simp only [one_mul, one_pow, Finset.sum_const, Finset.card_univ, nsmul_eq_mul, mul_one] at h
  simp only [Matrix.trace, Matrix.diag_apply, Complex.re_sum]
  refine h.trans (mul_le_mul_of_nonneg_left ?_ (Nat.cast_nonneg _))
  apply Finset.sum_le_sum
  intro i _
  simp only [Matrix.mul_apply, Matrix.conjTranspose_apply, Complex.re_sum]
  have aux (z : ℂ) : (star z * z).re = Complex.normSq z := by
    change ((starRingEnd ℂ) z * z).re = _
    rw [← Complex.normSq_eq_conj_mul_self, Complex.ofReal_re]
  simp only [aux]
  have v : (A i i).re ^ 2 ≤ Complex.normSq (A i i) := by
    rw [Complex.normSq_apply]
    nlinarith [sq_nonneg (A i i).im]
  exact v.trans (Finset.single_le_sum (f := fun j => Complex.normSq (A j i))
    (fun _ _ => Complex.normSq_nonneg _) (Finset.mem_univ i))

theorem cycleTwo (A : Matrix ι κ ℂ) (B : Matrix κ ι ℂ) :
    trace (A * B * (A * B)) = trace (B * A * (B * A)) := by
  simp only [Matrix.mul_assoc]
  rw [Matrix.trace_mul_comm A]
  simp only [Matrix.mul_assoc]

theorem cycleFour (A : Matrix ι κ ℂ) (B : Matrix κ ι ℂ) :
    trace (A * B * (A * B) * (A * B * (A * B))) =
    trace (B * A * (B * A) * (B * A * (B * A))) := by
  simp only [Matrix.mul_assoc]
  rw [Matrix.trace_mul_comm A]
  simp only [Matrix.mul_assoc]

theorem fourthFromTwo (x y z m : ℝ)
    (h : x^2 ≤ m*y) (k : y^2 ≤ m*z) : x^4 ≤ m^3*z := by
  have g := mul_self_le_mul_self (sq_nonneg x) h
  have g' := mul_le_mul_of_nonneg_left k (sq_nonneg m)
  linarith

theorem gramFourth (A : Matrix ι κ ℂ) :
    (trace (Aᴴ*A)).re ^ 4 ≤ (Fintype.card ι : ℝ)^3 *
      (trace (Aᴴ*A*(Aᴴ*A)*(Aᴴ*A*(Aᴴ*A)))).re := by
  have h := squareTrace (A*Aᴴ)
  have k := squareTrace (A*Aᴴ*(A*Aᴴ))
  have eq : (A*Aᴴ)ᴴ = A*Aᴴ := by
    rw [Matrix.conjTranspose_mul, Matrix.conjTranspose_conjTranspose]
  rw [eq] at h
  rw [Matrix.conjTranspose_mul, eq] at k
  have v := fourthFromTwo _ _ _ _ h k
  rw [Matrix.trace_mul_comm A, cycleFour A Aᴴ] at v
  exact v

variable {M : Type*} [Monoid M] [StarMul M]

noncomputable def returns (W : M → ℂ) (a : ι → M) : Matrix ι ι ℂ :=
  Matrix.of fun i j => W (star (a i) * a j)

omit [Fintype ι] in
theorem lawGram {n : ℕ} (W : M → ℂ) (Q : QuantumWeb M n)
    (hw : ∀ g, (Q.act g).trace = W g) (a : ι → M) :
    ∃ A : Matrix (Fin n × Fin n) ι ℂ, returns W a = Aᴴ * A := by
  let A : Matrix (Fin n × Fin n) ι ℂ :=
    Matrix.of fun p i => Q.act (a i) p.2 p.1
  refine ⟨A, ?_⟩
  ext i j
  change W (star (a i) * a j) = _
  rw [← hw, map_mul, Q.echo]
  simp only [A, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Fintype.sum_prod_type,
    Matrix.of_apply, Matrix.conjTranspose_apply]

theorem oneLawReturnTest (W : M → ℂ) (law : Law W) (a : ι → M) :
    let G := returns W a
    (trace G).re ^ 4 ≤ (W 1).re ^ 6 * (trace (G*G*(G*G))).re := by
  classical
  obtain ⟨n,Q,hw⟩ := (one_law_iff_quantum W).mp law
  obtain ⟨A,hA⟩ := lawGram W Q hw a
  have v := gramFourth A
  have hn : (W 1).re = (n:ℝ) := by
    rw [← hw, map_one]
    simp
  dsimp only
  rw [hA, hn]
  rw [Fintype.card_prod, Fintype.card_fin, Nat.cast_mul] at v
  convert v using 1
  ring

end Routes410

#print axioms Routes410.squareTrace
#print axioms Routes410.cycleTwo
#print axioms Routes410.cycleFour
#print axioms Routes410.fourthFromTwo
#print axioms Routes410.gramFourth
#print axioms Routes410.lawGram
#print axioms Routes410.oneLawReturnTest

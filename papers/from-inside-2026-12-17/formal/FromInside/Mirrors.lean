import FromInside.Pairs
/-!
# Every road is two mirrors

Wrapped on a sphere with the law at its pole, the library showed *every road* and *why two pi* near to each other in one picture. Measured, they were not near at all: fourteen steps apart, and farther than most pairs. So the shape does not vouch for this question. It was only a good question. This is the answer.

* `every_step_is_two_mirrors`: a step that mixes two things and loses nothing is one look in a mirror after another. `mirrors_meet_iff_they_turn`: how the two mirrors stand decides what kind of road it is.
* `two_mirrors_iff_nothing_is_lost`: in a finite whole of any size, a step is two mirrors exactly if it loses nothing.
* `what_one_edge_can_do`: what the clock and the steps of one edge do together, small sheets of two by two do as well, with the same numbers. So with one edge one settles or walks on, and nothing else. `one_edge_never_comes_home`. `two_edges_can_turn`: for turning it takes a second edge.
* `mirrors_in_a_finite_whole_come_back`: two mirrors in a finite whole always bring it back, as closely as you like.

Mirrors that make every motion are old: plane geometry has known them since the nineteenth century, and quantum theory since Wigner.
-/
namespace InsideKernel.Mirrors
open Matrix Complex
open scoped InnerProductSpace ComplexConjugate

/-- A mirror for two things that mix: looked at twice everything is as before, and it turns the sheet over. -/
def IsMirror (P : Matrix (Fin 2) (Fin 2) ℝ) : Prop := P * P = 1 ∧ P.det = -1

theorem mirror_iff_no_trace (P : Matrix (Fin 2) (Fin 2) ℝ) : IsMirror P ↔ P.trace = 0 ∧ P.det = -1 := by
  have e : P * P = P.trace • P - P.det • 1 := Reconstruction.twice_a_step P
  refine ⟨fun h => ⟨?_, h.2⟩, fun h => ⟨by rw [e, h.1, h.2]; simp, h.2⟩⟩
  have a := h.1
  rw [e, h.2] at a
  have a01 : P.trace * P 0 1 = 0 := by simpa using congrFun (congrFun a 0) 1
  have a10 : P.trace * P 1 0 = 0 := by simpa using congrFun (congrFun a 1) 0
  have a00 : P.trace * P 0 0 = 0 := by simpa using congrFun (congrFun a 0) 0
  by_contra t
  have z0 := (mul_eq_zero.mp a00).resolve_left t
  have z1 := (mul_eq_zero.mp a01).resolve_left t
  have d := h.2
  rw [det_fin_two, z0, z1] at d
  norm_num at d

/-- **Every road is two mirrors.** Take any step that mixes two things, loses nothing and does not turn the sheet over. It is one look in a mirror after another. -/
theorem every_step_is_two_mirrors {M : Matrix (Fin 2) (Fin 2) ℝ} (h : M.det = 1) : ∃ P Q, IsMirror P ∧ IsMirror Q ∧ M = P * Q := by
  have key : ∃ P : Matrix (Fin 2) (Fin 2) ℝ, P.trace = 0 ∧ P.det = -1 ∧ (P * M).trace = 0 := by
    by_cases b : M 1 0 = 0
    · by_cases c : M 0 1 = 0
      · exact ⟨!![0, 1; 1, 0], by simp [trace_fin_two], by simp [det_fin_two], by rw [trace_fin_two, Matrix.mul_apply, Matrix.mul_apply, Fin.sum_univ_two, Fin.sum_univ_two]; simp [b, c]⟩
      · exact ⟨!![1, 0; -(M 0 0 - M 1 1) / M 0 1, -1], by simp [trace_fin_two], by simp [det_fin_two], by
          rw [trace_fin_two, Matrix.mul_apply, Matrix.mul_apply, Fin.sum_univ_two, Fin.sum_univ_two]; simp; field_simp; ring⟩
    · exact ⟨!![1, -(M 0 0 - M 1 1) / M 1 0; 0, -1], by simp [trace_fin_two], by simp [det_fin_two], by
        rw [trace_fin_two, Matrix.mul_apply, Matrix.mul_apply, Fin.sum_univ_two, Fin.sum_univ_two]; simp; field_simp; ring⟩
  obtain ⟨P, t, d, q⟩ := key
  have m := (mirror_iff_no_trace P).mpr ⟨t, d⟩
  refine ⟨P, P * M, m, (mirror_iff_no_trace _).mpr ⟨q, by rw [det_mul, d, h]; norm_num⟩, ?_⟩
  rw [← Matrix.mul_assoc, m.1, Matrix.one_mul]

/-- And two mirrors always make a step that loses nothing. The other way round they make the step back. -/
theorem two_mirrors_are_a_step {P Q : Matrix (Fin 2) (Fin 2) ℝ} (hP : IsMirror P) (hQ : IsMirror Q) : (P * Q).det = 1 ∧ P * Q * (Q * P) = 1 := by
  refine ⟨by rw [det_mul, hP.2, hQ.2]; norm_num, ?_⟩
  rw [Matrix.mul_assoc, ← Matrix.mul_assoc Q, hQ.1, Matrix.one_mul, hP.1]

/-- A place, told from inside: a ruler for both things that mix, up to its unit. -/
def IsPlace (S : Matrix (Fin 2) (Fin 2) ℝ) : Prop := Sᵀ = S ∧ 0 < S 0 0 ∧ 0 < S.det

/-- A mirror (or a step) leaves a place where it is. -/
def Leaves (P S : Matrix (Fin 2) (Fin 2) ℝ) : Prop := Pᵀ * S * P = S

/-- If a step leaves a place where it is, then its number is no more than four, and it is four only if the step does nothing, up to sign. -/
theorem who_leaves_a_place_turns {M S : Matrix (Fin 2) (Fin 2) ℝ} (h : M.det = 1) (hS : IsPlace S) (l : Leaves M S) : M.trace ^ 2 < 4 ∨ M = 1 ∨ M = -1 := by
  obtain ⟨sym, p, d⟩ := hS
  have s : S 1 0 = S 0 1 := congrFun (congrFun sym 0) 1
  rw [det_fin_two, s] at d
  rw [det_fin_two] at h
  have e00 := congrFun (congrFun l 0) 0
  have e01 := congrFun (congrFun l 0) 1
  have e11 := congrFun (congrFun l 1) 1
  simp only [Matrix.mul_apply, Fin.sum_univ_two, transpose_apply, s] at e00 e01 e11
  set a := M 0 0 with ha
  set b := M 0 1 with hb
  set c := M 1 0 with hc
  set e := M 1 1 with he
  set x := S 0 0
  set y := S 0 1
  set z := S 1 1
  -- what the step keeps is tied to the step itself
  have k1 : x * b = -(z * c) := by linear_combination -b * e00 + a * e01 - (a * y + c * z) * h
  have k2 : x * (e - a) = 2 * y * c := by
    have t1 : x * e - y * c = x * a + y * c := by linear_combination -e * e00 + c * e01 + (a * x + c * y) * h
    linarith
  have disc : x ^ 2 * (M.trace ^ 2 - 4) = -(4 * c ^ 2 * (x * z - y * y)) := by
    rw [trace_fin_two, ← ha, ← he]
    have : x ^ 2 * ((a + e) ^ 2 - 4) = (x * (e - a)) ^ 2 + 4 * x * c * (x * b) := by linear_combination (4 * x ^ 2) * h
    rw [this, k2, k1]
    ring
  by_cases hc0 : c = 0
  · right
    have b0 : b = 0 := by
      have : x * b = 0 := by rw [k1, hc0]; ring
      exact (mul_eq_zero.mp this).resolve_left p.ne'
    have ae : e = a := by
      have : x * (e - a) = 0 := by rw [k2, hc0]; ring
      exact sub_eq_zero.mp ((mul_eq_zero.mp this).resolve_left p.ne')
    have sq : a * a = 1 := by rw [ae, b0] at h; linarith
    rcases mul_self_eq_one_iff.mp sq with o | o
    · left
      ext i j
      fin_cases i <;> fin_cases j <;> simp [← ha, ← hb, ← hc, ← he, o, b0, hc0, ae]
    · right
      ext i j
      fin_cases i <;> fin_cases j <;> simp [← ha, ← hb, ← hc, ← he, o, b0, hc0, ae]
  · left
    have neg : x ^ 2 * (M.trace ^ 2 - 4) < 0 := by
      rw [disc]
      have := mul_pos (mul_pos four_pos (sq_pos_of_ne_zero hc0)) d
      linarith
    by_contra g
    rw [not_lt] at g
    exact absurd neg (not_lt.mpr (mul_nonneg (sq_nonneg x) (by linarith)))

/-- **How the mirrors stand decides the road.** Two mirrors meet at a place inside exactly if together they turn (the number of the step is below four), or are one and the same, up to sign. Otherwise it is four or more. (At four they meet at the edge, and one walks on. Above four they meet nowhere, and one settles. That is known from plane geometry, and it is not checked here.)
So turning, walking and settling are the three ways in which two mirrors can stand. -/
theorem mirrors_meet_iff_they_turn {P Q : Matrix (Fin 2) (Fin 2) ℝ} (hP : IsMirror P) (hQ : IsMirror Q) : (∃ S, IsPlace S ∧ Leaves P S ∧ Leaves Q S) ↔ (P * Q).trace ^ 2 < 4 ∨ P * Q = 1 ∨ P * Q = -1 := by
  constructor
  · rintro ⟨S, hS, lP, lQ⟩
    refine who_leaves_a_place_turns (two_mirrors_are_a_step hP hQ).1 hS ?_
    unfold Leaves at *
    rw [transpose_mul]
    calc Qᵀ * Pᵀ * S * (P * Q) = Qᵀ * (Pᵀ * S * P) * Q := by simp only [Matrix.mul_assoc]
      _ = S := by rw [lP, lQ]
  · intro h
    have one := (two_mirrors_are_a_step hP hQ).2
    have dt := (two_mirrors_are_a_step hP hQ).1
    have same : Q * P * (P * Q) = 1 := (two_mirrors_are_a_step hQ hP).2
    rcases h with t | h
    · -- the place where they cross is told by the step itself
      let J : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; -1, 0]
      have turnJ : ∀ {P : Matrix (Fin 2) (Fin 2) ℝ}, IsMirror P → Pᵀ * J = -(J * P) := fun {P} h => by
        have tr := ((mirror_iff_no_trace P).mp h).1
        rw [trace_fin_two] at tr
        have j00 : J 0 0 = 0 := rfl
        have j01 : J 0 1 = 1 := rfl
        have j10 : J 1 0 = -1 := rfl
        have j11 : J 1 1 = 0 := rfl
        ext i j
        fin_cases i <;> fin_cases j <;> simp only [Fin.zero_eta, Fin.mk_one, Matrix.mul_apply, Fin.sum_univ_two, transpose_apply, Matrix.neg_apply, j00, j01, j10, j11] <;> linarith
      have back : Q * P = (P * Q).trace • 1 - P * Q := by
        have sq := Reconstruction.twice_a_step (P * Q)
        rw [dt, one_smul] at sq
        have := congrArg (· * (Q * P)) sq
        simp only [Matrix.sub_mul, Matrix.smul_mul, Matrix.one_mul, one] at this
        rw [Matrix.mul_assoc, one, Matrix.mul_one] at this
        exact eq_sub_iff_add_eq.mpr (by rw [add_comm]; exact eq_sub_iff_add_eq.mp this)
      set M := P * Q with hM
      have kept : ∀ σ : ℝ, Leaves P (σ • (J * (M - Q * P))) ∧ Leaves Q (σ • (J * (M - Q * P))) := fun σ => by
        have p1 : P * (M - Q * P) * P = Q * P - M := by
          rw [hM, Matrix.mul_sub, Matrix.sub_mul]
          rw [show P * (P * Q) * P = (P * P) * (Q * P) by simp only [Matrix.mul_assoc], show P * (Q * P) * P = P * Q * (P * P) by simp only [Matrix.mul_assoc], hP.1, Matrix.one_mul, Matrix.mul_one]
        have q1 : Q * (M - Q * P) * Q = Q * P - M := by
          rw [hM, Matrix.mul_sub, Matrix.sub_mul]
          rw [show Q * (P * Q) * Q = Q * P * (Q * Q) by simp only [Matrix.mul_assoc], show Q * (Q * P) * Q = (Q * Q) * (P * Q) by simp only [Matrix.mul_assoc], hQ.1, Matrix.one_mul, Matrix.mul_one]
        constructor
        · unfold Leaves
          rw [Matrix.mul_smul, Matrix.smul_mul, ← Matrix.mul_assoc, turnJ hP, Matrix.neg_mul, Matrix.neg_mul, Matrix.mul_assoc J, Matrix.mul_assoc J, p1, ← Matrix.mul_neg, neg_sub]
        · unfold Leaves
          rw [Matrix.mul_smul, Matrix.smul_mul, ← Matrix.mul_assoc, turnJ hQ, Matrix.neg_mul, Matrix.neg_mul, Matrix.mul_assoc J, Matrix.mul_assoc J, q1, ← Matrix.mul_neg, neg_sub]
      have dM := dt
      rw [det_fin_two] at dM
      rw [trace_fin_two] at t
      have e00 : (J * (M - Q * P)) 0 0 = 2 * M 1 0 := by rw [back]; simp [J, Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two] <;> ring
      have e01 : (J * (M - Q * P)) 0 1 = M 1 1 - M 0 0 := by rw [back]; simp [J, Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two]
      have e10 : (J * (M - Q * P)) 1 0 = M 1 1 - M 0 0 := by rw [back]; simp [J, Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two]
      have e11 : (J * (M - Q * P)) 1 1 = -(2 * M 0 1) := by rw [back]; simp [J, Matrix.mul_apply, Fin.sum_univ_two, trace_fin_two] <;> ring
      have c0 : M 1 0 ≠ 0 := fun z => by
        rw [z, mul_zero, sub_zero] at dM
        nlinarith [sq_nonneg (M 0 0 - M 1 1)]
      have place : ∀ σ : ℝ, σ * σ = 1 → 0 < σ * M 1 0 → IsPlace (σ • (J * (M - Q * P))) := fun σ s1 s2 => by
        refine ⟨?_, ?_, ?_⟩
        · ext i j
          fin_cases i <;> fin_cases j <;> simp only [Fin.zero_eta, Fin.mk_one, transpose_apply, Matrix.smul_apply, e01, e10]
        · rw [Matrix.smul_apply, e00, smul_eq_mul]; linarith
        · rw [det_fin_two]
          simp only [Matrix.smul_apply, e00, e01, e10, e11, smul_eq_mul]
          have : σ * (2 * M 1 0) * (σ * -(2 * M 0 1)) - σ * (M 1 1 - M 0 0) * (σ * (M 1 1 - M 0 0)) = 4 - (M 0 0 + M 1 1) ^ 2 := by
            linear_combination (-(4 * M 1 0 * M 0 1) - (M 1 1 - M 0 0) ^ 2) * s1 + 4 * dM
          rw [this]; linarith
      rcases lt_or_gt_of_ne c0 with n | p
      · exact ⟨_, place (-1) (by norm_num) (by linarith), kept (-1)⟩
      · exact ⟨_, place 1 (by norm_num) (by linarith), kept 1⟩
    · -- one and the same mirror: any place on it will do
      have qp : Q = P ∨ Q = -P := by
        rcases h with h | h
        · left
          calc Q = P * (P * Q) := by rw [← Matrix.mul_assoc, hP.1, Matrix.one_mul]
            _ = P := by rw [h, Matrix.mul_one]
        · right
          calc Q = P * (P * Q) := by rw [← Matrix.mul_assoc, hP.1, Matrix.one_mul]
            _ = -P := by rw [h, Matrix.mul_neg, Matrix.mul_one]
      have l : Leaves P (1 + Pᵀ * P) := by
        unfold Leaves
        rw [Matrix.mul_add, Matrix.add_mul, Matrix.mul_one]
        have : Pᵀ * (Pᵀ * P) * P = (P * P)ᵀ * (P * P) := by rw [transpose_mul]; simp only [Matrix.mul_assoc]
        rw [this, hP.1, transpose_one, Matrix.one_mul, add_comm]
      refine ⟨1 + Pᵀ * P, ⟨by simp, ?_, ?_⟩, l, ?_⟩
      · simp only [Matrix.add_apply, Matrix.one_apply_eq, Matrix.mul_apply, Fin.sum_univ_two, transpose_apply]
        nlinarith [sq_nonneg (P 0 0), sq_nonneg (P 1 0)]
      · rw [det_fin_two]
        simp only [Matrix.add_apply, Matrix.one_apply, Matrix.mul_apply, Fin.sum_univ_two, transpose_apply, ite_true, zero_ne_one, one_ne_zero, ite_false, zero_add]
        have d := hP.2
        rw [det_fin_two] at d
        nlinarith [sq_nonneg (P 0 0), sq_nonneg (P 1 0), sq_nonneg (P 0 1), sq_nonneg (P 1 1), sq_nonneg (P 0 0 * P 1 1 - P 0 1 * P 1 0)]
      · rcases qp with r | r
        · rw [r]; exact l
        · rw [r]; unfold Leaves at l ⊢; rw [transpose_neg, Matrix.neg_mul, Matrix.neg_mul, Matrix.mul_neg, neg_neg]; exact l

/-! ## In every finite whole -/

/-- A mirror for a whole of any size: it reads every mark backwards (`star x`), looks at it twice and finds it as before, and loses nothing. -/
def ReadsBackwards {n : ℕ} (A : Matrix (Fin n) (Fin n) ℂ) : Prop := A * A.map star = 1 ∧ Aᴴ * A = 1

/-- **In a finite whole, too, every lossless step is two mirrors.** Such a step turns each of its own directions by some phase. Read backwards, and then read backwards in another way: that is the step. So whatever runs without loss is one look in a mirror after another, and it could as well run the other way. -/
theorem every_lossless_step_is_two_mirrors {n : ℕ} {V : Matrix (Fin n) (Fin n) ℂ} (hV : Vᴴ * V = 1) {d : Fin n → ℂ} (hd : ∀ i, d i * star (d i) = 1) :
    ∃ A B : Matrix (Fin n) (Fin n) ℂ, ReadsBackwards A ∧ ReadsBackwards B ∧ ∀ x : Fin n → ℂ, (V * diagonal d * Vᴴ) *ᵥ x = A *ᵥ star (B *ᵥ star x) := by
  have hV' : V * Vᴴ = 1 := mul_eq_one_comm.mp hV
  have t1 : Vᵀ * V.map star = 1 := by
    have := congrArg transpose hV
    rw [transpose_mul, transpose_one] at this
    exact this
  have t2 : V.map star * Vᵀ = 1 := mul_eq_one_comm.mp t1
  have mp : ∀ X Y : Matrix (Fin n) (Fin n) ℂ, (X * Y).map star = X.map star * Y.map star := fun X Y => by
    ext i j
    simp [Matrix.mul_apply]
  have vt : (Vᵀ).map star = Vᴴ := rfl
  have dd : (diagonal d).map star = diagonal fun i => star (d i) := by
    ext i j
    by_cases h : i = j
    · subst h; simp
    · simp [h]
  have d1 : diagonal d * (diagonal fun i => star (d i)) = (1 : Matrix (Fin n) (Fin n) ℂ) := by
    rw [diagonal_mul_diagonal, ← diagonal_one]; exact congrArg _ (funext hd)
  have d2 : (diagonal d)ᴴ * diagonal d = (1 : Matrix (Fin n) (Fin n) ℂ) := by
    rw [diagonal_conjTranspose, diagonal_mul_diagonal, ← diagonal_one]; exact congrArg _ (funext fun i => by rw [← hd i, mul_comm]; rfl)
  have back : ∀ e : Matrix (Fin n) (Fin n) ℂ, e * e.map star = 1 → eᴴ * e = 1 → ReadsBackwards (V * e * Vᵀ) := fun e e1 e2 => by
    constructor
    · rw [mp, mp, vt]
      calc V * e * Vᵀ * (V.map star * e.map star * Vᴴ) = V * e * (Vᵀ * V.map star) * e.map star * Vᴴ := by simp only [Matrix.mul_assoc]
        _ = V * (e * e.map star) * Vᴴ := by rw [t1, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = 1 := by rw [e1, Matrix.mul_one, hV']
    · rw [conjTranspose_mul, conjTranspose_mul, show (Vᵀ)ᴴ = V.map star from rfl]
      calc V.map star * (eᴴ * Vᴴ) * (V * e * Vᵀ) = V.map star * eᴴ * (Vᴴ * V) * e * Vᵀ := by simp only [Matrix.mul_assoc]
        _ = V.map star * (eᴴ * e) * Vᵀ := by rw [hV, Matrix.mul_one]; simp only [Matrix.mul_assoc]
        _ = 1 := by rw [e2, Matrix.mul_one, t2]
  refine ⟨V * diagonal d * Vᵀ, V * 1 * Vᵀ, back _ (by rw [dd, d1]) d2, back _ (by ext i j; by_cases h : i = j <;> simp [Matrix.one_apply, h]) (by simp), fun x => ?_⟩
  have s : star ((V * 1 * Vᵀ) *ᵥ star x) = (V * 1 * Vᵀ).map star *ᵥ x := by
    ext i
    simp [mulVec, dotProduct]
  rw [s, mulVec_mulVec, Matrix.mul_one, mp, vt]
  congr 1
  calc V * diagonal d * Vᴴ = V * diagonal d * 1 * Vᴴ := by rw [Matrix.mul_one]
    _ = V * diagonal d * Vᵀ * (V.map star * Vᴴ) := by rw [← t1]; simp only [Matrix.mul_assoc]

/-- Every lossless step has directions of its own, at right angles, and enough of them. In each it only turns a phase. (Ordinary and long known. It is here because the library lacked it.) -/
theorem own_directions {n : ℕ} {M : Matrix (Fin n) (Fin n) ℂ} (h : Mᴴ * M = 1) : ∃ (V : Matrix (Fin n) (Fin n) ℂ) (d : Fin n → ℂ), Vᴴ * V = 1 ∧ (∀ i, d i * star (d i) = 1) ∧ M = V * diagonal d * Vᴴ := by
  have h' : M * Mᴴ = 1 := mul_eq_one_comm.mp h
  let X : Matrix (Fin n) (Fin n) ℂ := M + Mᴴ
  let Y : Matrix (Fin n) (Fin n) ℂ := Complex.I • (M - Mᴴ)
  have hX : X.IsHermitian := by simp [X, Matrix.IsHermitian, add_comm]
  have hY : Y.IsHermitian := by
    simp only [Y, Matrix.IsHermitian, conjTranspose_smul, conjTranspose_sub, conjTranspose_conjTranspose]
    rw [show star Complex.I = -Complex.I from Complex.conj_I, neg_smul, ← smul_neg, neg_sub]
  have xy : X * Y = Y * X := by
    simp only [X, Y, Matrix.mul_smul, Matrix.smul_mul, Matrix.add_mul, Matrix.mul_add, Matrix.sub_mul, Matrix.mul_sub, h, h']
    module
  have sX := Matrix.isSymmetric_toEuclideanLin_iff.mpr hX
  have sY := Matrix.isSymmetric_toEuclideanLin_iff.mpr hY
  have act : ∀ (Z : Matrix (Fin n) (Fin n) ℂ) (v : EuclideanSpace ℂ (Fin n)), (Z.toEuclideanLin v).ofLp = Z *ᵥ v.ofLp := fun Z v => rfl
  have com : Commute X.toEuclideanLin Y.toEuclideanLin := by
    refine LinearMap.ext fun v => ?_
    refine WithLp.ofLp_injective _ ?_
    change X *ᵥ (Y *ᵥ v.ofLp) = Y *ᵥ (X *ᵥ v.ofLp)
    rw [mulVec_mulVec, mulVec_mulVec, xy]
  have whole := LinearMap.IsSymmetric.directSum_isInternal_of_commute sX sY com
  have right := LinearMap.IsSymmetric.orthogonalFamily_eigenspace_inf_eigenspace sX sY
  have few : Finite {i : ℂ × ℂ // Module.End.eigenspace X.toEuclideanLin i.2 ⊓ Module.End.eigenspace Y.toEuclideanLin i.1 ≠ ⊥} := WellFoundedGT.finite_ne_bot_of_iSupIndep whole.submodule_iSupIndep
  have _ := Fintype.ofFinite {i : ℂ × ℂ // Module.End.eigenspace X.toEuclideanLin i.2 ⊓ Module.End.eigenspace Y.toEuclideanLin i.1 ≠ ⊥}
  have whole' := DirectSum.isInternal_ne_bot_iff.mpr whole
  have right' := right.comp (Subtype.val_injective (p := fun i : ℂ × ℂ => Module.End.eigenspace X.toEuclideanLin i.2 ⊓ Module.End.eigenspace Y.toEuclideanLin i.1 ≠ ⊥))
  have size : Module.finrank ℂ (EuclideanSpace ℂ (Fin n)) = n := by simp
  let b := whole'.subordinateOrthonormalBasis size right'
  let ix := fun k => (whole'.subordinateOrthonormalBasisIndex size k right').1
  have own : ∀ k, X *ᵥ (b k).ofLp = (ix k).2 • (b k).ofLp ∧ Y *ᵥ (b k).ofLp = (ix k).1 • (b k).ofLp := fun k => by
    have m := whole'.subordinateOrthonormalBasis_subordinate size k right'
    obtain ⟨m1, m2⟩ := Submodule.mem_inf.mp m
    exact ⟨congrArg WithLp.ofLp (Module.End.mem_eigenspace_iff.mp m1), congrArg WithLp.ofLp (Module.End.mem_eigenspace_iff.mp m2)⟩
  let V : Matrix (Fin n) (Fin n) ℂ := fun i k => (b k).ofLp i
  let d : Fin n → ℂ := fun k => ((ix k).2 - Complex.I * (ix k).1) / 2
  have hV : Vᴴ * V = 1 := by
    ext i j
    have o := orthonormal_iff_ite.mp b.orthonormal i j
    rw [Matrix.one_apply, ← o, Matrix.mul_apply, PiLp.inner_apply]
    exact Finset.sum_congr rfl fun k _ => by rw [Matrix.conjTranspose_apply, RCLike.inner_apply, mul_comm]; rfl
  have two : (2 : ℂ) • M = X - Complex.I • Y := by
    simp only [X, Y, smul_smul, Complex.I_mul_I]
    module
  have MV : M * V = V * diagonal d := by
    ext i k
    rw [mul_diagonal]
    have e1 := congrFun (own k).1 i
    have e2 := congrFun (own k).2 i
    have e3 : ((2 : ℂ) • M) *ᵥ (b k).ofLp = X *ᵥ (b k).ofLp - Complex.I • (Y *ᵥ (b k).ofLp) := by rw [two, sub_mulVec, smul_mulVec]
    rw [smul_mulVec] at e3
    have e4 := congrFun e3 i
    simp only [Pi.smul_apply, Pi.sub_apply, smul_eq_mul, e1, e2] at e4
    change (M *ᵥ (b k).ofLp) i = (b k).ofLp i * (((ix k).2 - Complex.I * (ix k).1) / 2)
    linear_combination e4 / 2
  have hV' : V * Vᴴ = 1 := mul_eq_one_comm.mp hV
  have form : M = V * diagonal d * Vᴴ := by rw [← MV, Matrix.mul_assoc, hV', Matrix.mul_one]
  have D : diagonal d * (diagonal d)ᴴ = (1 : Matrix (Fin n) (Fin n) ℂ) := by
    have e : diagonal d = Vᴴ * M * V := by rw [Matrix.mul_assoc, MV, ← Matrix.mul_assoc, hV, Matrix.one_mul]
    rw [e, conjTranspose_mul, conjTranspose_mul, conjTranspose_conjTranspose]
    calc Vᴴ * M * V * (Vᴴ * (Mᴴ * V)) = Vᴴ * M * (V * Vᴴ) * Mᴴ * V := by simp only [Matrix.mul_assoc]
      _ = Vᴴ * (M * Mᴴ) * V := by rw [hV', Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = 1 := by rw [h', Matrix.mul_one, hV]
  refine ⟨V, d, hV, fun i => ?_, form⟩
  have := congrFun (congrFun D i) i
  rw [diagonal_conjTranspose, diagonal_mul_diagonal, diagonal_apply_eq, one_apply_eq] at this
  exact this

/-- **A step is two mirrors exactly if it loses nothing.** Take any step of a finite whole. If nothing is lost, it is one look in a mirror after another, so it has no direction of its own: the same two mirrors, looked into the other way round, undo it. If anything is lost, no two mirrors make it. So a direction of time is where something is lost, and nowhere else. -/
theorem two_mirrors_iff_nothing_is_lost {n : ℕ} (M : Matrix (Fin n) (Fin n) ℂ) :
    (∃ A B : Matrix (Fin n) (Fin n) ℂ, ReadsBackwards A ∧ ReadsBackwards B ∧ ∀ x : Fin n → ℂ, M *ᵥ x = A *ᵥ star (B *ᵥ star x)) ↔ Mᴴ * M = 1 := by
  constructor
  · rintro ⟨A, B, hA, hB, e⟩
    have m : M = A * B.map star := by
      refine Matrix.mulVec_injective (funext fun x => ?_)
      rw [e x, ← mulVec_mulVec]
      congr 1
      ext i
      simp [mulVec, dotProduct]
    have c : (B.map star)ᴴ * B.map star = 1 := by
      have := congrArg (fun Z : Matrix (Fin n) (Fin n) ℂ => Z.map star) hB.2
      ext i j
      have t := congrFun (congrFun this i) j
      simp only [Matrix.map_apply, Matrix.mul_apply, conjTranspose_apply, star_sum, star_mul', star_star, one_apply] at t ⊢
      rw [t]
      by_cases ij : i = j
      · subst ij; simp
      · simp [Matrix.one_apply, ij]
    rw [m, conjTranspose_mul]
    calc (B.map star)ᴴ * Aᴴ * (A * B.map star) = (B.map star)ᴴ * (Aᴴ * A) * B.map star := by simp only [Matrix.mul_assoc]
      _ = 1 := by rw [hA.2, Matrix.mul_one, c]
  · intro h
    obtain ⟨V, d, hV, hd, rfl⟩ := own_directions h
    exact every_lossless_step_is_two_mirrors hV hd

/-- And the same two mirrors the other way round undo the step. -/
theorem the_other_way_round_undoes_it {n : ℕ} {A B : Matrix (Fin n) (Fin n) ℂ} (hA : ReadsBackwards A) (hB : ReadsBackwards B) (x : Fin n → ℂ) :
    B *ᵥ star (A *ᵥ star (A *ᵥ star (B *ᵥ star x))) = x := by
  have twice : ∀ {C : Matrix (Fin n) (Fin n) ℂ}, ReadsBackwards C → ∀ y : Fin n → ℂ, C *ᵥ star (C *ᵥ star y) = y := fun {C} h y => by
    have s : star (C *ᵥ star y) = C.map star *ᵥ y := by
      ext i
      simp [mulVec, dotProduct]
    rw [s, mulVec_mulVec, h.1, one_mulVec]
  rw [twice hA, twice hB]

/-- A step that turns the sheet over (a road that hops) is three mirrors. So two or three mirrors make every road. -/
theorem who_turns_the_sheet_over_is_three_mirrors {M : Matrix (Fin 2) (Fin 2) ℝ} (h : M.det = -1) : ∃ P Q R, IsMirror P ∧ IsMirror Q ∧ IsMirror R ∧ M = P * (Q * R) := by
  let P : Matrix (Fin 2) (Fin 2) ℝ := !![1, 0; 0, -1]
  have hP : IsMirror P := (mirror_iff_no_trace P).mpr ⟨by simp [P, trace_fin_two], by simp [P, det_fin_two]⟩
  obtain ⟨Q, R, hQ, hR, e⟩ := every_step_is_two_mirrors (M := P * M) (by rw [det_mul, hP.2, h]; norm_num)
  exact ⟨P, Q, R, hP, hQ, hR, by rw [← e, ← Matrix.mul_assoc, hP.1, Matrix.one_mul]⟩

/-! ## One edge, and two -/

section edge

/-- First the clock for the time `t`, then the step `a`: the two by two sheet for it. -/
noncomputable def sheet (t a : ℝ) : Matrix (Fin 2) (Fin 2) ℝ := !![Real.exp (-(Real.pi * t)), a * Real.exp (Real.pi * t); 0, Real.exp (Real.pi * t)]

/-- How sheets go together. -/
theorem sheets_go_together (t s a b : ℝ) : sheet t a * sheet s b = sheet (t + s) (a + Real.exp (-(2 * Real.pi * t)) * b) := by
  have e1 : Real.exp (-(Real.pi * (t + s))) = Real.exp (-(Real.pi * t)) * Real.exp (-(Real.pi * s)) := by rw [← Real.exp_add]; congr 1; ring
  have e2 : Real.exp (Real.pi * (t + s)) = Real.exp (Real.pi * t) * Real.exp (Real.pi * s) := by rw [← Real.exp_add]; congr 1; ring
  have e3 : Real.exp (-(2 * Real.pi * t)) * Real.exp (Real.pi * t) = Real.exp (-(Real.pi * t)) := by rw [← Real.exp_add]; congr 1; ring
  have e4 : (a + Real.exp (-(2 * Real.pi * t)) * b) * (Real.exp (Real.pi * t) * Real.exp (Real.pi * s)) = Real.exp (-(Real.pi * t)) * (b * Real.exp (Real.pi * s)) + a * Real.exp (Real.pi * t) * Real.exp (Real.pi * s) := by
    rw [← e3]; ring
  unfold sheet
  rw [e1, e2, e4]
  simp [Matrix.mul_fin_two]

variable {H : Type*} [NormedAddCommGroup H] [InnerProductSpace ℂ H] (M : Bets.Mirror H) (R : Bets.Ray H)

/-- First the clock for the time `t`, then the step `a`: the thing itself. -/
noncomputable def move (t a : ℝ) (x : H) : H := R.step a (M.clock t x)

/-- **An edge moves as a small sheet.** Let a clock, a mirror and steps of light stand at one edge, and let the steps lead inward. Then what clock and steps do together, the sheets of two by two do as well, with the same numbers, and the mirror turns both round in the same way. -/
theorem the_edge_moves_as_a_small_sheet (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) (t s a b : ℝ) (x : H) :
    (move M R t a (move M R s b x) = move M R (t + s) (a + Real.exp (-(2 * Real.pi * t)) * b) x ∧ sheet t a * sheet s b = sheet (t + s) (a + Real.exp (-(2 * Real.pi * t)) * b)) ∧
      M.flip (move M R t a x) = move M R t (-a) (M.flip x) ∧ !![1, 0; 0, -1] * sheet t a * !![1, 0; 0, -1] = sheet t (-a) := by
  obtain ⟨pace, opposite⟩ := (Pairs.inward_iff_pace_and_mirror M R all).mp inward
  have pace' : ∀ (b : ℝ) y, M.clock t (R.step b y) = R.step ((Real.exp (-(2 * Real.pi * t)) * b : ℝ) : ℂ) (M.clock t y) := fun b y => by
    rcases le_total 0 b with h | h
    · exact pace t b h y
    · have e : R.step b y = M.flip (R.step ((-b : ℝ) : ℂ) (M.flip y)) := by rw [opposite, M.twice, neg_neg]
      rw [e, ← M.in_step, pace t (-b) (by linarith), opposite, M.in_step, M.twice]
      congr 3
      push_cast
      ring
  refine ⟨⟨?_, sheets_go_together t s a b⟩, ?_, ?_⟩
  · simp only [move]
    rw [pace', ← M.adds, steps_add]
  · simp only [move]
    rw [opposite, M.in_step]
  · unfold sheet
    simp [Matrix.mul_fin_two]

/-- **With one edge, nothing comes home.** The number of every such motion is four or more, and it is four only if no time has passed. So with one edge one walks on, or settles. One never turns (`every_road`). -/
theorem one_edge_never_turns (t a : ℝ) : (sheet t a).det = 1 ∧ 4 ≤ (sheet t a).trace ^ 2 ∧ ((sheet t a).trace ^ 2 = 4 ↔ t = 0) := by
  have tr : (sheet t a).trace = 2 * Real.cosh (Real.pi * t) := by rw [Real.cosh_eq, trace_fin_two]; simp [sheet]; ring
  have one := Real.one_le_cosh (Real.pi * t)
  refine ⟨by rw [det_fin_two]; simp [sheet, ← Real.exp_add], by rw [tr]; nlinarith, ?_⟩
  rw [tr]
  constructor
  · intro h
    by_contra z
    have : 1 < Real.cosh (Real.pi * t) := Real.one_lt_cosh.mpr (mul_ne_zero Real.pi_ne_zero z)
    nlinarith
  · rintro rfl
    simp; norm_num

/-- Nor does it help to go on and on at the same edge: what comes of it is again one motion of the clock and one step. -/
theorem one_edge_is_closed (L : List (ℝ × ℝ)) : ∃ t a, (L.map fun p => sheet p.1 p.2).prod = sheet t a := by
  induction L with
  | nil => exact ⟨0, 0, by ext i j; fin_cases i <;> fin_cases j <;> simp [sheet]⟩
  | cons p L ih =>
    obtain ⟨t, a, e⟩ := ih
    exact ⟨_, _, by rw [List.map_cons, List.prod_cons, e, sheets_go_together]⟩

/-- **For turning it takes a second edge.** A step at one edge, and one at the edge across (the same sheet, mirrored at its diagonal). Together they turn exactly if they go against each other, and not too far. -/
theorem two_edges_can_turn (a b : ℝ) : (sheet 0 a * (sheet 0 b)ᵀ).det = 1 ∧ ((sheet 0 a * (sheet 0 b)ᵀ).trace ^ 2 < 4 ↔ -4 < a * b ∧ a * b < 0) := by
  have e : sheet 0 a * (sheet 0 b)ᵀ = !![1 + a * b, a; b, 1] := by
    ext i j
    fin_cases i <;> fin_cases j <;> simp [sheet, Matrix.mul_apply, Fin.sum_univ_two]
  rw [e]
  refine ⟨by simp [det_fin_two], ?_⟩
  rw [trace_fin_two]
  simp only [of_apply, cons_val', cons_val_zero, cons_val_one, cons_val_fin_one]
  constructor
  · intro h
    constructor <;> nlinarith [sq_nonneg (a * b), sq_nonneg (a * b + 4)]
  · rintro ⟨h1, h2⟩
    nlinarith

theorem no_move_is_one : sheet 0 0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;> simp [sheet]

/-- **What one edge can do.** Let a clock, a mirror and steps of light stand at one edge, and let the steps lead inward (so the clock runs at the rate `2 π`). Take any motion made of them, and repeat it as often as you like.

* The repeated motion goes as the repeated sheet, with the same numbers.
* If time has passed, the road settles: it multiplies by two different numbers of one sign, and the larger one wins (`every_road`).
* If no time has passed, one walks on at a steady pace. -/
theorem what_one_edge_can_do (inward : ∀ a : ℝ, 0 ≤ a → ∀ x ∈ M.side, R.step a x ∈ M.side) (all : Dense (Submodule.span ℂ M.side : Set H))
    (steps_add : ∀ (a b : ℝ) x, R.step ((a + b : ℝ) : ℂ) x = R.step a (R.step b x)) (t a : ℝ) :
    (∀ k : ℕ, ∃ A, sheet t a ^ k = sheet (k * t) A ∧ ∀ x, (move M R t a)^[k] x = move M R (k * t) A x) ∧
      (t ≠ 0 → ∃ c d : ℝ, c ≠ d ∧ 0 < c * d ∧ ∀ k : ℕ, (c - d) • sheet t a ^ k = c ^ k • (sheet t a - d • 1) - d ^ k • (sheet t a - c • 1)) ∧
      (t = 0 → ∀ k : ℕ, sheet t a ^ k = sheet 0 (k * a)) := by
  refine ⟨fun k => ?_, fun ht => ?_, fun ht k => ?_⟩
  · induction k with
    | zero => exact ⟨0, by simp [no_move_is_one], fun x => by simp [move, M.start, R.stay]⟩
    | succ k ih =>
      obtain ⟨A, e, f⟩ := ih
      have g := fun x => (the_edge_moves_as_a_small_sheet M R inward all steps_add t (k * t) a A x).1
      have c : t + k * t = ((k + 1 : ℕ) : ℝ) * t := by push_cast; ring
      refine ⟨a + Real.exp (-(2 * Real.pi * t)) * A, by rw [pow_succ', e, (g 0).2, c], fun x => ?_⟩
      rw [Function.iterate_succ_apply', f, (g x).1, c]
  · obtain ⟨d, four, only⟩ := one_edge_never_turns t a
    exact (Reconstruction.every_road (sheet t a) (by rw [d]; norm_num)).1 (by rw [d, div_one]; exact lt_of_le_of_ne four fun h => ht (only.mp h.symm))
  · subst ht
    induction k with
    | zero => simp [no_move_is_one]
    | succ k ih =>
      rw [pow_succ', ih, sheets_go_together]
      congr 1
      · ring
      · simp; ring

/-- **With one edge one never comes home.** If a motion, repeated, is ever back where it was, up to size and sign, then it was no motion at all. (A road that turns does come home: `closes_after_iff`.) -/
theorem one_edge_never_comes_home {t a : ℝ} {k : ℕ} (hk : 0 < k) {c : ℝ} (h : sheet t a ^ k = c • 1) : t = 0 ∧ a = 0 := by
  have again : ∀ k : ℕ, ∃ A, sheet t a ^ k = sheet (k * t) A := fun k => by
    induction k with
    | zero => exact ⟨0, by simp [no_move_is_one]⟩
    | succ k ih =>
      obtain ⟨A, e⟩ := ih
      exact ⟨_, by rw [pow_succ', e, sheets_go_together, show t + k * t = ((k + 1 : ℕ) : ℝ) * t by push_cast; ring]⟩
  have k0 : (k : ℝ) ≠ 0 := by exact_mod_cast hk.ne'
  have t0 : t = 0 := by
    obtain ⟨A, e⟩ := again k
    rw [h] at e
    have e0 := congrFun (congrFun e 0) 0
    have e1 := congrFun (congrFun e 1) 1
    simp [sheet] at e0 e1
    have := Real.exp_injective (e0.symm.trans e1)
    have z : Real.pi * (k * t) = 0 := by linarith
    exact (mul_eq_zero.mp ((mul_eq_zero.mp z).resolve_left Real.pi_ne_zero)).resolve_left k0
  subst t0
  refine ⟨rfl, ?_⟩
  have walk : ∀ k : ℕ, sheet 0 a ^ k = sheet 0 (k * a) := fun k => by
    induction k with
    | zero => simp [no_move_is_one]
    | succ k ih =>
      rw [pow_succ', ih, sheets_go_together]
      congr 1
      · ring
      · simp; ring
  have e := congrFun (congrFun ((walk k).symm.trans h) 0) 1
  simp [sheet] at e
  exact e.resolve_left hk.ne'

end edge

open scoped Matrix.Norms.L2Operator in
/-- **Two mirrors in a finite whole always bring it back,** as closely as you like and as late as you like (`whole_comes_back`). The sheet of one edge never comes back (`one_edge_never_comes_home`). The two fit together by `no_exact_boost`: in a finite whole, the steps of an exact edge would do nothing at all. -/
theorem mirrors_in_a_finite_whole_come_back {n : ℕ} {M A B : Matrix (Fin n) (Fin n) ℂ} (hA : ReadsBackwards A) (hB : ReadsBackwards B) (made : ∀ x : Fin n → ℂ, M *ᵥ x = A *ᵥ star (B *ᵥ star x)) {ε : ℝ} (hε : 0 < ε) (T : ℕ) :
    ∃ t > T, ‖M ^ t - 1‖ < ε :=
  Reconstruction.whole_comes_back M (Matrix.mem_unitaryGroup_iff'.mpr ((two_mirrors_iff_nothing_is_lost M).mp ⟨A, B, hA, hB, made⟩)) hε T

end InsideKernel.Mirrors
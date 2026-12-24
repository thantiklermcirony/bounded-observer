import InsideKernel.Shadow

/-!
# What is a sample worth?

Something is handed on: a sample of cells into fresh food, a message, a payment. We count what is in it with our own
ruler. Does what follows go by that count? Does it go by one number at all? Both can be asked without any ruler, by
looking only at which handovers end alike.

`F a b` is what comes of `a` when it is handed on through `b`. For the yeast: density `a`, thinned by `b`, gives
tomorrow's density.

**When does one number cross?** `one_number_iff_loops_close`: exactly when a small loop closes. Two pairs of handovers that
end alike must force a third pair to end alike (`Closes`).
* `one_number_closes`: if one number crosses, in whatever currency, every such loop closes.
* `loops_make_a_number`: if every loop closes, there is such a number, and it can be added. Nobody had to bring it along.
* `currency_unique`: it is fixed, up to its unit and its zero.
* `uhl_closes`, `uhl_has_one_currency`: the Universal Hyperbolic Law closes, and `artanh` is its only currency.

**What does not depend on the currency?** `worth_keeps_four`: four readings give the same number whether one counts cells, or
what cells are worth when crowding makes them worth less.

**What does?** `forecast_from_the_safe_side`: an edge foretold from the safe side by counting. If crowded cells are worth less
than the count says, it always comes out too late. If they are worth more, too early. Only if the count is the currency is it right.

That loops of this kind make a number is known: G. Thomsen and W. Blaschke in geometry, Debreu 1960 and Luce and Tukey
1964 in the theory of measurement.
-/

namespace InsideKernel.Reconstruction

open Function

section Currency

variable {A B C : Type*}

/-- **The small loop.** `a₁` through `b₂` ends like `a₂` through `b₁`. `a₂` through `b₃` ends like `a₃` through `b₂`. Then `a₁`
through `b₃` must end like `a₃` through `b₁`. No ruler is used, only "ends alike". -/
def Closes (F : A → B → C) : Prop :=
  ∀ a₁ a₂ a₃ b₁ b₂ b₃, F a₁ b₂ = F a₂ b₁ → F a₂ b₃ = F a₃ b₂ → F a₁ b₃ = F a₃ b₁

/-- If what follows goes by one number, in whatever currency, every small loop closes. -/
theorem one_number_closes {G : Type*} [AddCommGroup G] (w : A → G) (v : B → G) {f : G → C} (hf : Injective f) :
    Closes fun a b => f (w a + v b) := by
  intro a₁ a₂ a₃ b₁ b₂ b₃ h h'
  have h1 : w a₁ + v b₂ = w a₂ + v b₁ := hf h
  have h2 : w a₂ + v b₃ = w a₃ + v b₂ := hf h'
  refine congrArg f (add_right_cancel (b := w a₂ + v b₂) ?_)
  calc w a₁ + v b₃ + (w a₂ + v b₂) = w a₁ + v b₂ + (w a₂ + v b₃) := by abel
    _ = w a₂ + v b₁ + (w a₃ + v b₂) := by rw [h1, h2]
    _ = w a₃ + v b₁ + (w a₂ + v b₂) := by abel

/-- **Where loops close, a number is born.** Suppose every result can be reached from each side in exactly one way, and every
small loop closes. Then the results can be added like numbers, each side has a worth, and what follows goes by the sum of the
two and by nothing else. Only "ends alike" went in. -/
theorem loops_make_a_number {F : A → B → C} (a₀ : A) (b₀ : B) (hA : ∀ b, Bijective fun a => F a b)
    (hB : ∀ a, Bijective (F a)) (h : Closes F) :
    ∃ (_ : AddCommGroup C) (w : A ≃ C) (v : B ≃ C), ∀ a b, F a b = w a + v b := by
  let α : A ≃ C := Equiv.ofBijective _ (hA b₀)
  let β : B ≃ C := Equiv.ofBijective _ (hB a₀)
  have hα : ∀ x, F (α.symm x) b₀ = x := α.apply_symm_apply
  have hβ : ∀ y, F a₀ (β.symm y) = y := β.apply_symm_apply
  let p : C → C → C := fun x y => F (α.symm x) (β.symm y)
  let o : C := F a₀ b₀
  have αo : α.symm o = a₀ := α.symm_apply_apply a₀
  have βo : β.symm o = b₀ := β.symm_apply_apply b₀
  have o_p : ∀ y, p o y = y := fun y => by
    change F (α.symm o) (β.symm y) = y
    rw [αo, hβ]
  have comm : ∀ x y, p x y = p y x := fun x y =>
    h (α.symm x) a₀ (α.symm y) (β.symm x) b₀ (β.symm y) ((hα x).trans (hβ x).symm) ((hβ y).trans (hα y).symm)
  have swap : ∀ x y z, p (p x y) z = p (p z y) x := fun x y z =>
    h (α.symm (p x y)) (α.symm y) (α.symm (p z y)) (β.symm x) b₀ (β.symm z)
      ((hα _).trans (comm x y)) ((comm y z).trans (hα _).symm)
  have assoc : ∀ x y z, p (p x y) z = p x (p y z) := fun x y z => by
    rw [swap, comm (p z y) x, comm z y]
  choose back hback using fun x => (hA (β.symm x)).2 o
  have cancel : ∀ x, p (α (back x)) x = o := fun x => by
    change F (α.symm (α (back x))) (β.symm x) = o
    rw [α.symm_apply_apply]
    exact hback x
  let _ : Add C := ⟨p⟩
  let _ : Zero C := ⟨o⟩
  let _ : Neg C := ⟨fun x => α (back x)⟩
  let G : AddGroup C := AddGroup.ofLeftAxioms assoc o_p cancel
  refine ⟨{ G with add_comm := comm }, α, β, fun a b => ?_⟩
  change F a b = F (α.symm (α a)) (β.symm (β b))
  rw [α.symm_apply_apply, β.symm_apply_apply]

/-- **One number crosses if and only if every small loop closes.** The left side speaks of a hidden worth. The right side
speaks only of which handovers end alike. -/
theorem one_number_iff_loops_close {F : A → B → C} (a₀ : A) (b₀ : B) (hA : ∀ b, Bijective fun a => F a b)
    (hB : ∀ a, Bijective (F a)) :
    (∃ (_ : AddCommGroup C) (w : A ≃ C) (v : B ≃ C), ∀ a b, F a b = w a + v b) ↔ Closes F := by
  refine ⟨?_, loops_make_a_number a₀ b₀ hA hB⟩
  rintro ⟨_, w, v, h⟩
  have := one_number_closes (w : A → C) (v : B → C) (f := id) injective_id
  intro a₁ a₂ a₃ b₁ b₂ b₃ h1 h2
  rw [h, h] at h1 h2 ⊢
  exact this a₁ a₂ a₃ b₁ b₂ b₃ h1 h2

/-- **The currency is not a matter of taste.** If two currencies describe the same handovers, one is the other in another unit
and with another zero. -/
theorem currency_unique {G H : Type*} [AddCommGroup G] [AddCommGroup H] (w : A ≃ G) (v : B ≃ G) (w' : A → H)
    (v' : B → H) (ψ : G → H) (same : ∀ a b, ψ (w a + v b) = w' a + v' b) :
    ∃ (φ : G →+ H) (c d : H), (∀ a, w' a = φ (w a) + c) ∧ ∀ b, v' b = φ (v b) + d := by
  have key : ∀ x y, ψ (x + y) = w' (w.symm x) + v' (v.symm y) := fun x y => by
    rw [← same, w.apply_symm_apply, v.apply_symm_apply]
  have left : ∀ x, ψ x = w' (w.symm x) + v' (v.symm 0) := fun x => by rw [← key, add_zero]
  have right : ∀ y, ψ y = w' (w.symm 0) + v' (v.symm y) := fun y => by rw [← key, zero_add]
  have add : ∀ x y, ψ (x + y) - ψ 0 = ψ x - ψ 0 + (ψ y - ψ 0) := fun x y => by
    rw [key, left x, right y, left 0]
    abel
  refine ⟨AddMonoidHom.mk' (fun x => ψ x - ψ 0) add, w' (w.symm 0), v' (v.symm 0), fun a => ?_, fun b => ?_⟩
  · change w' a = ψ (w a) - ψ 0 + w' (w.symm 0)
    rw [left (w a), left 0, w.symm_apply_apply]
    abel
  · change v' b = ψ (v b) - ψ 0 + v' (v.symm 0)
    rw [right (v b), right 0, v.symm_apply_apply]
    abel

/-- **The Universal Hyperbolic Law closes.** So it is plain adding in some currency, and the currency is `artanh`
(`uhl_adds`). -/
theorem uhl_closes : Closes fun a b : {x : ℝ // |x| < 1} => put 1 (a : ℝ) b := by
  have back : ∀ {x y : ℝ}, |x| < 1 → |y| < 1 → Real.artanh x = Real.artanh y → x = y := fun {x y} hx hy h => by
    rw [← Real.tanh_artanh (abs_lt.mp hx), ← Real.tanh_artanh (abs_lt.mp hy), h]
  intro a₁ a₂ a₃ b₁ b₂ b₃ h h'
  have h1 := congrArg Real.artanh h
  have h2 := congrArg Real.artanh h'
  simp only [uhl_adds a₁.2 b₂.2, uhl_adds a₂.2 b₁.2, uhl_adds a₂.2 b₃.2, uhl_adds a₃.2 b₂.2] at h1 h2
  refine back (uhl_inside a₁.2 b₃.2) (uhl_inside a₃.2 b₁.2) ?_
  rw [uhl_adds a₁.2 b₃.2, uhl_adds a₃.2 b₁.2]
  linarith

/-- The currency of the Universal Hyperbolic Law, as a full list of numbers: every real number is the worth of one step. -/
noncomputable def uhlWorth : {x : ℝ // |x| < 1} ≃ ℝ where
  toFun a := Real.artanh a
  invFun t := ⟨Real.tanh t, Real.abs_tanh_lt_one t⟩
  left_inv a := Subtype.ext (Real.tanh_artanh (abs_lt.mp a.2))
  right_inv t := Real.artanh_tanh t

/-- **The Universal Hyperbolic Law has one currency.** Any smooth enough measure of steps that simply adds when steps are put
together by the law is `artanh`, in some unit. So nobody chooses the measure of evidence. The law does. -/
theorem uhl_has_one_currency (m : ℝ → ℝ) (smooth : ContinuousOn m (Set.Ioo (-1) 1))
    (adds : ∀ a b, |a| < 1 → |b| < 1 → m (put 1 a b) = m a + m b) :
    ∃ unit, ∀ a, |a| < 1 → m a = unit * Real.artanh a := by
  have join : ∀ a b : {x : ℝ // |x| < 1}, Real.tanh (uhlWorth a + uhlWorth b) = put 1 (a : ℝ) b := fun a b => by
    change Real.tanh (Real.artanh a + Real.artanh b) = _
    rw [← uhl_adds a.2 b.2, Real.tanh_artanh (abs_lt.mp (uhl_inside a.2 b.2))]
  obtain ⟨φ, c, -, h, -⟩ := currency_unique uhlWorth uhlWorth (fun a => m a) (fun a => m a) (fun t => m (Real.tanh t))
    fun a b => by rw [join a b, adds _ _ a.2 b.2]
  have at0 : m 0 = 0 := by
    have := adds 0 0 (by simp) (by simp)
    simp only [put, add_zero, mul_zero, div_one] at this
    linarith
  have w0 : uhlWorth ⟨0, by simp⟩ = 0 := Real.artanh_zero
  have c0 : c = 0 := by
    have := h ⟨0, by simp⟩
    rw [w0, map_zero, zero_add] at this
    exact this.symm.trans at0
  have back : ∀ t, φ t = m (Real.tanh t) := fun t => by
    have := h (uhlWorth.symm t)
    rw [c0, add_zero, uhlWorth.apply_symm_apply] at this
    exact this.symm
  have cont : Continuous φ := by
    have e : (φ : ℝ → ℝ) = fun t => m (Real.tanh t) := funext back
    rw [e]
    exact smooth.comp_continuous (continuous_iff_continuousAt.mpr fun t => (uhl_law t).continuousAt) fun t =>
      abs_lt.mp (Real.abs_tanh_lt_one t)
  refine ⟨φ 1, fun a ha => ?_⟩
  have line := map_real_smul φ cont (Real.artanh a) 1
  rw [smul_eq_mul, mul_one, smul_eq_mul] at line
  have := h ⟨a, ha⟩
  rw [c0, add_zero] at this
  calc m a = φ (Real.artanh a) := this
    _ = φ 1 * Real.artanh a := by rw [line, mul_comm]

end Currency

/-! ## What depends on the currency, and what does not -/

section Edge

/-- **Four readings do not ask for the currency.** Let a thing at density `n` be worth `n / (1 + n / c)`: alone it counts in full,
crowded it counts for less. Four readings give the same number in either way of counting. -/
theorem worth_keeps_four {c : ℝ} (x : ℕ → ℝ) (h : ∀ i < 4, 1 + x i / c ≠ 0) :
    let worth : ℝ → ℝ := fun n => n / (1 + n / c)
    four (worth (x 0)) (worth (x 1)) (worth (x 2)) (worth (x 3)) = four (x 0) (x 1) (x 2) (x 3) := by
  intro worth
  have h0 := h 0 (by norm_num)
  have h1 := h 1 (by norm_num)
  have h2 := h 2 (by norm_num)
  have h3 := h 3 (by norm_num)
  have key : ∀ {s t : ℝ}, 1 + s / c ≠ 0 → 1 + t / c ≠ 0 →
      worth s - worth t = (s - t) / ((1 + s / c) * (1 + t / c)) := fun {s t} hs ht => by
    change s / (1 + s / c) - t / (1 + t / c) = _
    rw [div_sub_div _ _ hs ht]
    congr 1
    ring
  rw [four, key h2 h0, key h3 h1, key h1 h0, key h3 h2, div_mul_div_comm, div_mul_div_comm,
    show (1 + x 1 / c) * (1 + x 0 / c) * ((1 + x 3 / c) * (1 + x 2 / c))
      = (1 + x 2 / c) * (1 + x 0 / c) * ((1 + x 3 / c) * (1 + x 1 / c)) by ring,
    div_div_div_cancel_right₀ (mul_ne_zero (mul_ne_zero h2 h0) (mul_ne_zero h3 h1)), four]

/-- **The safe side flatters.** A population of density `n` is thinned `s` times each day, and tomorrow's density is
`f (w n / s)`, where `w n` is what the population is worth. At the edge `E` a population `n` just gets back what it had. Someone who
counts sees, at a safer `s`, a population `m` whose sample is worth as much, and reads off how many times it multiplied. They
foretell the edge there.
* If crowding makes each one worth less, the forecast is too late.
* If crowding makes each one worth more, it is too early.
* If each one is always worth the same, it is right. -/
theorem forecast_from_the_safe_side {f w : ℝ → ℝ} {s E n m : ℝ} (hs : 0 < s) (hsE : s < E) (hn : 0 < n) (hm : 0 < m)
    (pos : ∀ x, 0 < x → 0 < w x) (grows : ∀ x y, 0 < x → x ≤ y → w x ≤ w y) (edge : f (w n / E) = n)
    (same : w m / s = w n / E) :
    ((∀ x y, 0 < x → x < y → w y / y < w x / x) → E < f (w m / s) / (m / s)) ∧
      ((∀ x y, 0 < x → x < y → w x / x < w y / y) → f (w m / s) / (m / s) < E) ∧
        ((∀ x y, 0 < x → x < y → w x / x = w y / y) → f (w m / s) / (m / s) = E) := by
  have hE : 0 < E := hs.trans hsE
  have hwn := pos n hn
  have hwm := pos m hm
  have e : w m * E = w n * s := (div_eq_div_iff hs.ne' hE.ne').mp same
  have lt : m < n := by
    by_contra hge
    have := grows n m hn (not_lt.mp hge)
    nlinarith
  have hms : 0 < m / s := div_pos hm hs
  rw [same, edge]
  refine ⟨fun h => ?_, fun h => ?_, fun h => ?_⟩
  · have h1 := (div_lt_div_iff₀ hn hm).mp (h m n hm lt)
    rw [lt_div_iff₀ hms, mul_div_assoc', div_lt_iff₀ hs]
    have : w n * (E * m) < w n * (n * s) := by nlinarith
    exact lt_of_mul_lt_mul_left this hwn.le
  · have h1 := (div_lt_div_iff₀ hm hn).mp (h m n hm lt)
    rw [div_lt_iff₀ hms, mul_div_assoc', lt_div_iff₀ hs]
    have : w n * (n * s) < w n * (E * m) := by nlinarith
    exact lt_of_mul_lt_mul_left this hwn.le
  · have h1 := (div_eq_div_iff hm.ne' hn.ne').mp (h m n hm lt)
    rw [div_eq_iff hms.ne', mul_div_assoc', eq_div_iff hs.ne']
    have : w n * (n * s) = w n * (E * m) := by linear_combination E * h1 - n * e
    exact mul_left_cancel₀ hwn.ne' this

end Edge

end InsideKernel.Reconstruction

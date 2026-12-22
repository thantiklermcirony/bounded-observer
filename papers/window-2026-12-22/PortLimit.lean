import NoDirect
noncomputable section
open Real Matrix Subtick NoDirect ExchangeCut
namespace PortLimit

variable {I : Type*} [Fintype I] [DecidableEq I] {V : Sq I} {u : I → ℝ} {x y : I}

def modes (V : Sq I) (x y : I) (j : I) := star (V x j) * V y j
def diagonalized (V : Sq I) (f : I → ℂ) := V * diagonal f * Vᴴ
def H (V : Sq I) (u : I → ℝ) := diagonalized V (fun i => (u i : ℂ))
def run (V : Sq I) (u : I → ℝ) (a : ℝ) := diagonalized V (fun i => wave (2*(u i*a)))

theorem read (V : Sq I) (x y : I) (f : I → ℂ) :
    diagonalized V f y x = ∑ i, modes V x y i * f i := by
  rw [diagonalized,Matrix.mul_apply]
  apply Finset.sum_congr rfl
  intro i _
  rw [Matrix.mul_diagonal,conjTranspose_apply,modes]
  ring

theorem row (v : V ∈ unitaryGroup I ℂ) (x : I) : ∑ i, ‖V x i‖^2 = 1 := by
  have a := congrArg (fun M : Sq I => M x x) (mem_unitaryGroup_iff.mp v)
  simp only [star_eq_conjTranspose,Matrix.mul_apply,conjTranspose_apply,one_apply_eq,
    Complex.star_def,Complex.mul_conj,Complex.normSq_eq_norm_sq] at a
  apply Complex.ofReal_injective
  rw [Complex.ofReal_sum,Complex.ofReal_one]
  exact a

theorem vanish (v : V ∈ unitaryGroup I ℂ) (ne : x ≠ y) :
    ∑ i, modes V x y i = 0 := by
  have a := congrArg (fun M : Sq I => M y x) (mem_unitaryGroup_iff.mp v)
  simp only [star_eq_conjTranspose,Matrix.mul_apply,conjTranspose_apply,
    Matrix.one_apply,ite_eq_right ne.symm] at a
  simpa only [modes,mul_comm] using a

theorem bound (v : V ∈ unitaryGroup I ℂ) (cap : ∀ i, |u i| ≤ 1)
    (ne : x ≠ y) (no : H V u y x = 0) {a : ℝ} (lo : 0 ≤ a) (hi : a ≤ π/2) :
    ‖run V u a y x‖^2 ≤ sin a^4 := by
  rw [H,read] at no
  rw [run,read]
  exact NoDirect.speed lo hi cap (NoDirect.overlap (V y) (V x) (row v y) (row v x))
    (vanish v ne) no

abbrev Three := Fin 2 × Fin 2 × Fin 2
def input : Three := (0,0,0)
def target : Three := (1,1,1)

/-- A term may preserve any one port label. This includes every two-port term. -/
def misses (D : Sq Three) :=
  (∀ i j, i.1 ≠ j.1 → D i j = 0) ∨
  (∀ i j, i.2.1 ≠ j.2.1 → D i j = 0) ∨ (∀ i j, i.2.2 ≠ j.2.2 → D i j = 0)

theorem pair {V : Sq Three} {u : Three → ℝ} (v : V ∈ unitaryGroup Three ℂ)
    (cap : ∀ i, |u i| ≤ 1) {J : Type*} [Fintype J] (L : J → Sq Three)
    (sum : H V u = ∑ j, L j) (small : ∀ j, misses (L j)) {a : ℝ}
    (lo : 0 ≤ a) (hi : a ≤ π/2) :
    ‖run V u a target input‖^2 ≤ sin a^4 := by
  apply bound v cap (by decide) _ lo hi
  rw [sum,Matrix.sum_apply]
  apply Finset.sum_eq_zero
  intro j _
  rcases small j with h|h|h <;> exact h target input (by decide)

theorem third {V : Sq Three} {u : Three → ℝ} (v : V ∈ unitaryGroup Three ℂ)
    (cap : ∀ i, |u i| ≤ 1) {J : Type*} [Fintype J] (L : J → Sq Three)
    (sum : H V u = ∑ j, L j) (small : ∀ j, misses (L j)) :
    ‖run V u (π/6) target input‖^2 ≤ 1/16 := by
  have e := pair (a:=π/6) v cap L sum small (by positivity) (by linarith [pi_pos])
  rw [sin_pi_div_six] at e
  norm_num at e
  exact e

end PortLimit

#print axioms PortLimit.read
#print axioms PortLimit.row
#print axioms PortLimit.vanish
#print axioms PortLimit.bound
#print axioms PortLimit.pair
#print axioms PortLimit.third

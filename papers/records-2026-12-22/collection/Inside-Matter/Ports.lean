import Motion

noncomputable section
open Matrix Fresh InsideKernel.Reconstruction ObserverClosure Motion
namespace Ports

/-- Terminal site and record equations at one complex frequency,
after resolving the projector into its two orthogonal outcomes. -/
structure Arm {I X : Type*} (u v c : ℂ) (feed : Matrix I X ℂ) where
  gate : Matrix I X ℂ
  out : Matrix I X ℂ
  first : u • gate = feed + c • out
  last : v • out = c • gate

variable {I X : Type*} {u v w c : ℂ} {a : Matrix I X ℂ}

theorem solve (b : Arm u v c a) (h : u*v-c^2 ≠ 0) :
    b.out = (c/(u*v-c^2)) • a := by
  have e : (u*v-c^2) • b.out = c • a := by
    rw [sub_smul,← smul_smul,b.last,smul_comm u c,b.first,smul_add,
      ← mul_smul,pow_two,add_sub_cancel_right]
  calc
    _ = (u*v-c^2)⁻¹ • ((u*v-c^2) • b.out) := (inv_smul_smul₀ h _).symm
    _ = _ := by rw [e, smul_smul, div_eq_inv_mul]

variable [Fintype I] [Fintype X]

theorem gain (b : Arm u v c a) (h : u*v-c^2 ≠ 0) :
    mass b.out = ‖c/(u*v-c^2)‖^2 * mass a := by
  rw [solve b h]
  generalize c/(u*v-c^2) = d
  rw [mass,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,
    trace_smul,smul_eq_mul, mul_comm (star d), Complex.star_def, Complex.mul_conj,
    Complex.re_ofReal_mul,Complex.sq_norm,mass]

variable {n : ℕ} {Z : Type*} [Fintype Z]

def hit (A : Matrix (Pair n × Z) X ℂ) := singlet (amplitude n) A

/-- The second port is an arbitrary realization with the complementary
mass. A local binary projection is one such splitting. -/
structure Split (A : Matrix (Pair n × Z) X ℂ) (u v w c : ℂ) where
  other : Matrix (Pair n × Z) X ℂ
  whole : mass (hit A) + mass other = mass A
  y : Arm u v c (hit A)
  f : Arm u w c other

theorem cancel {T : Hop n Z} (hn : 0 < n) (iT : faithful T)
    (orth : Tᴴ * T = (n : ℂ)⁻¹ • (1 : Matrix (Pair n) (Pair n) ℂ))
    (hv : u*v-c^2 ≠ 0) (hw : u*w-c^2 ≠ 0) (A B : Matrix (Pair n) X ℂ)
    (left : Split (carry T A) u v w c) (right : Split (carry T B) u w v c) :
    mass left.f.out * mass right.f.out =
      ((n : ℝ)^2-1)^2 * (mass left.y.out * mass right.y.out) := by
  have comp (D : Matrix (Pair n) X ℂ) :
      mass (carry T D) = (n : ℝ)^2 * mass (hit (carry T D)) := by
    have nz : (n : ℝ) ≠ 0 := by exact_mod_cast hn.ne'
    rw [hit,mass,mass,carried_gram T iT,singlet_gram (scale n) orth,
      trace_smul,smul_eq_mul,← Complex.ofReal_natCast,← Complex.ofReal_inv,
      ← Complex.ofReal_pow,Complex.re_ofReal_mul]
    field_simp
  have l := left.whole
  have r := right.whole
  rw [comp] at l r
  rw [gain left.f hw,gain right.f hv,gain left.y hv,gain right.y hw,
      show mass left.other = _ from (eq_sub_of_add_eq' l),
      show mass right.other = _ from (eq_sub_of_add_eq' r)]
  ring

end Ports

#print axioms Ports.solve
#print axioms Ports.gain
#print axioms Ports.cancel

import Motion

noncomputable section
open Matrix Fresh Motion
namespace SwapRead

variable {n : ℕ} {Z X : Type*}

/-- B is the entire arriving state. Only the reference pair is new. -/
def join (B : Matrix (Fin n × Z) X ℂ) :
    Matrix (Pair n × (Fin n × Z)) X ℂ :=
  Matrix.of fun row x =>
    if row.1.2 = row.2.1 then amplitude n * B (row.1.1,row.2.2) x else 0

theorem relay (B : Matrix (Fin n × Z) X ℂ) :
    singlet (amplitude n) (join B) = (n : ℂ)⁻¹ • B := by
  ext ⟨i,z⟩ x
  simp [join,singlet,← mul_assoc]
  exact Or.inl (scale n)

variable [Fintype Z]

theorem norm (hn : 0 < n) (B : Matrix (Fin n × Z) X ℂ) :
    (join B)ᴴ * join B = Bᴴ * B := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  ext x y
  have p (i : Fin n) (z : Z) :
      star (amplitude n * B (i,z) x) * (amplitude n * B (i,z) y) =
        (n : ℂ)⁻¹ * (star (B (i,z) x) * B (i,z) y) := by
    rw [← scale, star_mul]
    ring
  simp only [Matrix.mul_apply,conjTranspose_apply,Fintype.sum_prod_type,join,Matrix.of_apply]
  simp only [apply_ite star,star_zero,ite_mul,zero_mul,mul_ite,mul_zero,
    p]
  simp [← Finset.mul_sum,nz]

variable [Fintype X]

def check (n : ℕ) (Z X : Type*) [Fintype Z] [Fintype X] : Prop :=
  ∀ B : Matrix (Fin n × Z) X ℂ,
    (join B)ᴴ * join B = Bᴴ * B ∧
    singlet (amplitude n) (join B) = (n : ℂ)⁻¹ • B ∧
    (0 < mass B →
      mass (singlet (amplitude n) (join B)) / mass (join B) = 1/(n : ℝ)^2)

theorem independent (hn : 0 < n) : check n Z X := by
  intro B
  refine ⟨norm hn B,relay B,?_⟩
  intro pos
  have l : mass (join B) = mass B := by rw [mass,norm hn B,mass]
  rw [l,relay]
  have e : mass ((n : ℂ)⁻¹ • B) = mass B / (n : ℝ)^2 := by
    rw [mass,conjTranspose_smul,Matrix.smul_mul,Matrix.mul_smul,smul_smul,star_inv₀,
      star_natCast,← pow_two,trace_smul,smul_eq_mul,mass,← Complex.ofReal_natCast,
      ← Complex.ofReal_inv,← Complex.ofReal_pow,Complex.re_ofReal_mul,inv_pow,div_eq_mul_inv,
      mul_comm]
  rw [e,div_right_comm,div_self pos.ne']

end SwapRead

#print axioms SwapRead.relay
#print axioms SwapRead.norm
#print axioms SwapRead.independent

import AtlasLaw
noncomputable section
open Real
namespace TrigFit

def wave (k : ℕ) (C S : ℕ → ℝ) (x : ℝ) :=
  ∑ m ∈ Finset.Ico 1 k, (C m * cos (m*x) + S m * sin (m*x))
def co (S : ℕ → ℝ) (m : ℕ) := m * S m
def si (C : ℕ → ℝ) (m : ℕ) := -(m:ℝ) * C m
variable {k : ℕ}

theorem diff (k : ℕ) (C S : ℕ → ℝ) (x : ℝ) :
    HasDerivAt (wave k C S) (wave k (co S) (si C) x) x := by
  unfold wave
  apply HasDerivAt.fun_sum
  intro m _
  have y : HasDerivAt (fun z : ℝ => (m:ℝ) * z) (m:ℝ) x := by
    simpa using (hasDerivAt_id' x).const_mul (m:ℝ)
  convert (y.cos.const_mul (C m)).fun_add (y.sin.const_mul (S m)) using 1
  unfold co si
  ring

theorem periodic (k : ℕ) (C S : ℕ → ℝ) (x : ℝ) :
    wave k C S (x+2*π) = wave k C S x := by
  simp only [wave,mul_add (↑_ : ℝ),cos_add_nat_mul_two_pi,sin_add_nat_mul_two_pi]

abbrev Table (k : ℕ) := Fin k → ℝ × ℝ
def takeAt (p : Table k) (m : ℕ) := if h : m < k then p ⟨m,h⟩ else (0,0)
def re (p : Table k) (m : ℕ) := (takeAt p m).1
def im (p : Table k) (m : ℕ) := (takeAt p m).2
def value (p : Table k) (x : ℝ) := re p 0 + im p 0 * x + wave k (re p) (im p) x
def slope (p : Table k) (x : ℝ) := im p 0 + wave k (co (im p)) (si (re p)) x

theorem first (p : Table k) (x : ℝ) : HasDerivAt (value p) (slope p x) x := by
  have b : HasDerivAt (fun y : ℝ => im p 0 * y) (im p 0) x := by
    simpa using (hasDerivAt_id' x).const_mul (im p 0)
  exact (b.const_add (re p 0)).fun_add (diff k _ _ x)

theorem second (p : Table k) (x : ℝ) : HasDerivAt (slope p)
    (wave k (co (si (re p))) (si (co (im p))) x) x :=
  (diff k _ _ x).const_add _

theorem takeAdd (p q : Table k) (m : ℕ) : takeAt (p+q) m = takeAt p m + takeAt q m := by
  unfold takeAt
  split <;> simp

theorem takeScale (p : Table k) (a : ℝ) (m : ℕ) : takeAt (a • p) m = a • takeAt p m := by
  unfold takeAt
  split <;> simp

def evaluate (X : Fin k → ℝ) : Table k →ₗ[ℝ] Table k where
  toFun p j := (value p (X j), slope p (X j))
  map_add' p q := by
    funext j
    apply Prod.ext <;>
      simp only [value,slope,Pi.add_apply, Prod.fst_add,Prod.snd_add,wave,co,si,re,im,
        takeAdd,add_mul,mul_add,Finset.sum_add_distrib] <;> ring
  map_smul' a p := by
    funext j
    apply Prod.ext
    · simp only [value,Pi.smul_apply,Prod.smul_fst,RingHom.id_apply,smul_eq_mul,
        wave,re,im,takeScale,Prod.smul_snd,mul_add,Finset.mul_sum,mul_assoc]
    · simp only [slope,Pi.smul_apply,Prod.smul_snd,RingHom.id_apply,smul_eq_mul,
        wave,co,si,re,im,takeScale,Prod.smul_fst,mul_add,Finset.mul_sum]
      congr 1
      apply Finset.sum_congr rfl
      intro i _
      ring

end TrigFit

#print axioms TrigFit.diff
#print axioms TrigFit.periodic
#print axioms TrigFit.first
#print axioms TrigFit.second
#print axioms TrigFit.takeAdd
#print axioms TrigFit.takeScale

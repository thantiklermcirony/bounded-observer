import EndToEnd
noncomputable section
open Matrix QuietLift LocalMeter TwoLabs PairMotion ReturnTest
open scoped ComplexOrder
namespace PhaseTest

variable {F X : Type*} [Fintype F] [Fintype X] [DecidableEq F] [DecidableEq X]
  {M : Matrix F Space ℂ} {W P : Sq F} {a b : ℝ}
  {J : Matrix F X ℂ} {D : Matrix X Space ℂ}

def ket (i j : Bool) : Vec Space := fun k _ => if k = (i,j) then 1 else 0
def col (M : Matrix F Space ℂ) (i j : Bool) := M * ket i j
def val (a : ℝ) (i : Bool) := if i then a else 1

theorem sides (i : Bool) : prep i true = ket i false + ket i true ∧
    prep i false = ket i false - ket i true := by
  constructor <;> ext ⟨j,k⟩ t <;> cases i <;> cases j <;> cases k <;> simp [prep,ket]

theorem basis (i j : Bool) : dot (ket i j) (ket i j) = 1 := by
  cases i <;> cases j <;> norm_num [dot,ket,Matrix.mul_apply,Fintype.sum_prod_type]

theorem band (s : Returns J W) (e : Band (block J W) D a b) :
    (J*D)ᴴ*(J*D) = 1 ∧ (J*D)ᴴ*(W*(J*D)) = chart a b ∧
    (W+Wᴴ)*(J*D) = J*D*(chart a b + chart a b) := by
  refine ⟨?_,?_,?_⟩
  · rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Jᴴ,s.iso,Matrix.one_mul,e.iso]
  · rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc W,← Matrix.mul_assoc Jᴴ,
      show Jᴴ * (W*J) = block J W from rfl,e.action,← Matrix.mul_assoc,e.iso,Matrix.one_mul]
  · have t := (ReturnTest.zero s.iso s.l s.r).mp s.fits
    unfold two at t
    rw [s.herm] at t
    rw [← Matrix.mul_assoc,t,Matrix.mul_assoc,Matrix.add_mul,e.action,Matrix.mul_add,
      Matrix.mul_assoc,Matrix.mul_add,Matrix.mul_add]

theorem mode (i j : Bool) :
    chart a b * ket i j = ((val a i*val b j:ℝ):ℂ) • ket i j := by
  rw [TwoLabs.diag]
  ext ⟨k,l⟩ t
  rw [Matrix.diagonal_mul]
  by_cases h : (k,l)=(i,j)
  · obtain ⟨rfl,rfl⟩ := Prod.mk.inj h
    cases k <;> cases l <;> simp [ket,val,level]
  · simp [ket,h]

omit [DecidableEq F] in
theorem center (m : Mᴴ*(W*M)=chart a b) (i j : Bool) :
    dot (col M i j) (W * col M i j) = val a i*val b j := by
  unfold col dot
  rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc W,← Matrix.mul_assoc Mᴴ,
    m,mode,Matrix.mul_smul,Matrix.smul_apply,smul_eq_mul,Complex.re_ofReal_mul]
  change _ * dot (ket i j) (ket i j) = _
  rw [basis,mul_one]

theorem again (s : Returns J W) (e : Band (block J W) D a b) (i j : Bool) :
    W^2 * col (J*D) i j =
    ((2*(val a i*val b j):ℝ):ℂ) • (W * col (J*D) i j) - col (J*D) i j := by
  have h := congrArg (fun B : Matrix F Space ℂ => W*(B*ket i j)) (band s e).2.2
  rw [Matrix.add_mul,Matrix.add_mul,Matrix.mul_add,Matrix.mul_assoc W (J*D),Matrix.mul_assoc Wᴴ (J*D),← Matrix.mul_assoc W Wᴴ,s.r,
    Matrix.one_mul,Matrix.mul_assoc (J*D),Matrix.add_mul,mode,Matrix.mul_add,
    Matrix.mul_smul,Matrix.mul_add,Matrix.mul_smul] at h
  rw [sq,col,Matrix.mul_assoc,Complex.ofReal_mul,Complex.ofReal_ofNat,
    mul_smul (2:ℂ),two_smul ℂ]
  exact eq_sub_of_add_eq h

def sign (P : Sq F) := P+P-1

theorem flips (m : accepts M P) (i : Bool) :
    sign P * col M i false = col M i true ∧ sign P * col M i true = col M i false := by
  have p := m.2.1 i
  have q := m.2.2 i
  rw [(sides i).1,Matrix.mul_add,Matrix.mul_add] at p
  rw [(sides i).2,Matrix.mul_sub,Matrix.mul_sub,sub_eq_zero] at q
  unfold sign col
  rw [Matrix.sub_mul,Matrix.sub_mul,Matrix.one_mul,Matrix.one_mul,Matrix.add_mul,
    Matrix.add_mul,q] 
  constructor <;> rw [q] at p <;> rw [p] <;> abel

theorem move (m : Meter P) (x y : Vec F) :
    dot x (sign P * y) = dot (sign P * x) y := by
  have h : (sign P)ᴴ = sign P := by
    rw [sign,conjTranspose_sub,conjTranspose_add,conjTranspose_one,m.herm]
  rw [dot,dot,conjTranspose_mul,h,Matrix.mul_assoc]

omit [DecidableEq F] in
theorem expand (x y u v : Vec F) (c d : ℝ) :
    dot ((c:ℂ) • x - u) ((d:ℂ) • y - v) =
    c*d*dot x y - c*dot x v - d*dot u y + dot u v := by
  simp only [dot,conjTranspose_sub,conjTranspose_smul,Matrix.sub_mul,Matrix.mul_sub,
    Matrix.mul_smul,Matrix.smul_mul,Matrix.sub_apply,Matrix.smul_apply,smul_eq_mul,
    Complex.star_def,Complex.conj_ofReal,Complex.sub_re,Complex.re_ofReal_mul]
  ring


def q (M : Matrix F Space ℂ) (W P : Sq F) (i : Bool) (n : ℕ) :=
  dot (W^n * col M i false) (sign P * (W^n * col M i true))

def diff (M : Matrix F Space ℂ) (W P : Sq F) (n : ℕ) :=
  q M W P true n - q M W P false n

theorem second (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P)
    (i : Bool) :
    q (J*D) W P i 2 = 4*(val a i)^2*b*q (J*D) W P i 1 -
    2*(val a i)^2*(1+b^2)+1 := by
  have h := band s e
  have l := center h.2.1 i false
  have r := center h.2.1 i true
  have u := flips m i
  have z : dot (col (J*D) i false) (col (J*D) i false) = 1 := by
    rw [col,LocalMeter.iso h.1,basis]
  rw [q,q,pow_one,again s e,again s e,Matrix.mul_sub,Matrix.mul_smul,expand,
    u.2,move m.1 (col _ i false),u.1,LocalMeter.swap (col _ i false) (W * _),l,r,z]
  simp only [val, Bool.false_eq_true, ↓reduceIte]
  ring

theorem origin (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P) :
    q (J*D) W P false 1 = b := by
  have h := band s e
  let x := col (J*D) false false
  have z : (W*x) = x := by
    apply sub_eq_zero.mp
    rw [← Matrix.trace_conjTranspose_mul_self_eq_zero_iff]
    have b0 : (ket false false)ᴴ*ket false false = 1 := by
      ext y z
      norm_num [ket,Matrix.mul_apply,Fintype.sum_prod_type]
    have hx : xᴴ*x = 1 := by
      unfold x col
      rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc (J*D)ᴴ,h.1,Matrix.one_mul,b0]
    have hy : xᴴ*(W*x) = 1 := by
      unfold x col
      rw [conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc W,← Matrix.mul_assoc (J*D)ᴴ,
        h.2.1,mode]
      simp [val,b0]
    have hz := congrArg Matrix.conjTranspose hy
    rw [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_one] at hz
    rw [conjTranspose_sub,Matrix.sub_mul,Matrix.mul_sub,Matrix.mul_sub,hz,hy,hx,
      conjTranspose_mul,Matrix.mul_assoc,← Matrix.mul_assoc Wᴴ,s.l,Matrix.one_mul,hx,
      sub_self,trace_zero]
  rw [q,pow_one,z,move m.1,(flips m false).1,center h.2.1]
  simp [val]

theorem identity (s : Returns J W) (e : Band (block J W) D a b) (m : accepts (J*D) P) :
    diff (J*D) W P 2 - 4*a^2*b*diff (J*D) W P 1 = 2*(1-a^2)*(1-b^2) := by
  rw [diff,diff,second s e m,second s e m,origin s e m]
  simp [val]
  ring

end PhaseTest

#print axioms PhaseTest.sides
#print axioms PhaseTest.basis
#print axioms PhaseTest.band
#print axioms PhaseTest.mode
#print axioms PhaseTest.center
#print axioms PhaseTest.again
#print axioms PhaseTest.flips
#print axioms PhaseTest.move
#print axioms PhaseTest.expand
#print axioms PhaseTest.second
#print axioms PhaseTest.origin
#print axioms PhaseTest.identity

import Mathlib.LinearAlgebra.Matrix.Gershgorin
import Mathlib.LinearAlgebra.Matrix.Rank
import InsideKernel.Law
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Analysis.SpecialFunctions.Complex.Log
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Positivity
import Mathlib.Analysis.InnerProductSpace.PiL2
open scoped RealInnerProductSpace
open InsideKernel.Reconstruction Matrix Filter Topology
namespace Record255
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 8000

/- Arithmetic of the charge construction, the response and the finite energy estimates. -/
theorem balance (m n a b : ℤ) :
    (m*a-n*b)^2 + (n*a+m*b)^2 = (m*a+n*b)^2 + (-n*a+m*b)^2 := by ring

theorem charge_norm (m n a b : ℤ) :
    (m*a-n*b)^2 + (n*a+m*b)^2 = (m^2+n^2)*(a^2+b^2) := by ring

theorem current_pair (m n t K u v : ℤ)
    (hu : t*n-m=K*u) (hv : t*m+n=K*v) :
    (m-t*n, -n-t*m, n+t*m, m-t*n) = (K*(-u), K*(-v), K*v, K*(-u)) ∧
    (-m+t*n, -n-t*m, n+t*m, -m+t*n) = (K*u, K*(-v), K*v, K*u) := by
  constructor <;> simp only [Prod.mk.injEq] <;> repeat' first | constructor | linarith

theorem parity (K j x y t : ℤ) (hk : K % 2 = 1) (ht : t % 2 = 0)
    (h : K*j = x+t*y) : j % 2 = x % 2 := by
  have s := congrArg (fun a : ℤ => a % 2) h
  rw [Int.mul_emod, hk, Int.add_emod, Int.mul_emod t, ht] at s
  simpa using s

abbrev Four := ℤ × ℤ × ℤ × ℤ
def pack (z : Four) : Four :=
  let (a,b,c,d) := z
  (a+b+c,-a+b+d,a+c-d,b+c+d)
def unpack (z : Four) : Four :=
  let (a,b,c,d) := z
  (a-b-c,a+b-d,-a+c+d,-b-c+d)
def signature (z : Four) : ℤ :=
  let (a,b,c,d) := z
  a^2+b^2-c^2-d^2

theorem left_inverse (z : Four) : unpack (pack z) = z := by
  rcases z with ⟨a,b,c,d⟩
  simp only [unpack,pack,Prod.mk.injEq]
  repeat' first | constructor | ring

theorem right_inverse (z : Four) : pack (unpack z) = z := by
  rcases z with ⟨a,b,c,d⟩
  simp only [unpack,pack,Prod.mk.injEq]
  repeat' first | constructor | ring

theorem lattice_pairing (z : Four) : signature (pack z) = signature z := by
  rcases z with ⟨a,b,c,d⟩
  simp only [pack,signature]
  ring

theorem mirror_difference (G D : ℝ) :
    G * (D/4 - (-D/4-1/2)) = G*(1+D)/2 := by ring

theorem mirror_positive (G D : ℝ) (g : 0 < G) (h : -1 < D) : 0 < G*(1+D)/2 := by
  have hd : 0 < 1+D := by linarith
  positivity

theorem winding (L : ℝ) (h : 0 < L) :
    L/2*(1-Real.cos (2*Real.pi/L)) ≤ Real.pi^2/L := by
  have s : 1 - (2*Real.pi/L)^2/2 ≤ Real.cos (2*Real.pi/L) := Real.one_sub_sq_div_two_le_cos
  calc
    _ ≤ L/2*((2*Real.pi/L)^2/2) := by
      apply mul_le_mul_of_nonneg_left _ (by positivity)
      linarith
    _ = _ := by field_simp

theorem twist_norm (x y A B : ℝ) :
    (A*x+B*y)^2 + (A*y-B*x)^2 = (A^2+B^2)*(x^2+y^2) := by ring

def dim (A B : ℝ) := (1+A^2+B^2)/(4*A)
theorem detuning (A B : ℝ) (h : 0 < A) :
    dim A B - 1/2 = ((A-1)^2+B^2)/(4*A) := by
  unfold dim
  field_simp
  ring

theorem pure_iff (A B : ℝ) (h : 0 < A) : dim A B = 1/2 ↔ A = 1 ∧ B = 0 := by
  constructor
  · intro hd
    have he := detuning A B h
    rw [hd, sub_self, eq_comm, div_eq_zero_iff] at he
    have z := he.resolve_right (by positivity)
    constructor <;> nlinarith [sq_nonneg (A-1), sq_nonneg B]
  · rintro ⟨rfl,rfl⟩
    norm_num [dim]

theorem three_settings (E c f w x : ℝ) (hc : c ≠ 0) (hf : f ≠ 0) (hx : x ≠ 0) :
    -Real.pi * ((E + c*(x-w*f/(2*Real.pi))) - (E + c*(x+w*f/(2*Real.pi)))) /
    (2*f*(c*x)) = w/(2*x) := by
  have hp := Real.pi_pos
  field_simp
  ring

def proj (A B : ℝ) := 2*A^2/(1+A^2+B^2)
def transverse (A B : ℝ) := 2*A*B/(1+A^2+B^2)
def disc (T D : ℝ) := 2*T-T^2-D^2

theorem disk (A B : ℝ) :
    disc (proj A B) (transverse A B) = (2*A/(1+A^2+B^2))^2 := by
  unfold disc proj transverse
  field_simp
  ring

theorem invert (A B : ℝ) (h : 0 < A) :
    let s := Real.sqrt (disc (proj A B) (transverse A B))
    proj A B/s = A ∧ transverse A B/s = B := by
  dsimp
  rw [disk,Real.sqrt_sq (by positivity)]
  unfold proj transverse
  constructor <;> field_simp

theorem identify (A B : ℝ) (h : 0 < A) (ht : proj A B = 1) (hd : transverse A B = 0) :
    A = 1 ∧ B = 0 := by
  have r := invert A B h
  norm_num [ht, hd, disc] at r
  exact ⟨r.1.symm,r.2.symm⟩

theorem finite_balance (X Y : ℝ) :
    (2*X-Y)^2+(2*Y+X)^2=(-2*X-Y)^2+(2*Y-X)^2 := by ring

theorem finite_dependencies (X Y : ℝ) :
    5*(2*X-Y)+3*(-2*X-Y)+4*(2*Y-X)=0 ∧
    5*(2*Y+X)+4*(-2*X-Y)-3*(2*Y-X)=0 := by constructor <;> ring

theorem broken_fourth_moment : (2:ℤ)*(3^4+4^4-5^4) = -576 := by norm_num

theorem spread (L : ℝ) (h : 0 < L) :
    (L/2)*(1-Real.cos ((-2*Real.pi/5)/L)) +
    (L/2)*(1-Real.cos ((Real.pi/5)/L)) ≤ Real.pi^2/(20*L) := by
  have a : 1-((-2*Real.pi/5)/L)^2/2 ≤ Real.cos ((-2*Real.pi/5)/L) :=
    Real.one_sub_sq_div_two_le_cos
  have b : 1-((Real.pi/5)/L)^2/2 ≤ Real.cos ((Real.pi/5)/L) :=
    Real.one_sub_sq_div_two_le_cos
  rw [← mul_add]
  calc
    _ ≤ (L/2)*(((-2*Real.pi/5)/L)^2/2+((Real.pi/5)/L)^2/2) :=
      mul_le_mul_of_nonneg_left (by linarith) (by positivity)
    _ = _ := by field_simp; ring

end

#print axioms balance
#print axioms charge_norm
#print axioms current_pair
#print axioms parity
#print axioms left_inverse
#print axioms right_inverse
#print axioms lattice_pairing
#print axioms mirror_difference
#print axioms mirror_positive
#print axioms winding
#print axioms twist_norm
#print axioms detuning
#print axioms pure_iff
#print axioms three_settings
#print axioms disk
#print axioms invert
#print axioms identify
#print axioms finite_balance
#print axioms finite_dependencies
#print axioms broken_fourth_moment
#print axioms spread
end Record255

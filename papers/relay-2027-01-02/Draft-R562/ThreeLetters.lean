import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.ConjTranspose
import Mathlib.Basic.Complex.Basic
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
Exact three-dimensional certificate. Step uses four independent elements
of the preceding linear space. This is the Kraus-product-space recursion.
The analytic capacity interpretation is stated separately in the paper.
-/
noncomputable section
namespace ThreeLetters
open Matrix
open scoped Matrix
abbrev M := Matrix (Fin 3) (Fin 3) ℂ
def A : M := !![0, 0, 0; 3/5, 0, 0; 4/5, 0, 0]
def B : M := !![0, 1, 0; 0, 0, 4/5; 0, 0, -(3/5)]
def D (a b c : ℂ) : M := !![a, 0, 0; 0, b, 0; 0, 0, c]
def F (a b c u v : ℂ) : M := !![a, 0, u; 0, b, 0; v, 0, c]
def S0 (x : M) : Prop := ∃ a, x = D a a a
def S1 (x : M) : Prop := ∃ a b, x = D a b b
def S2 (x : M) : Prop := ∃ a b c, x = D a b c
def S3 (x : M) : Prop := ∃ a b c u v, x = F a b c u v

def pull (x y z w : M) : M := Aᴴ * x * A + Aᴴ * y * B + Bᴴ * z * A + Bᴴ * w * B
def step (S : M → Prop) (t : M) : Prop :=
  ∃ x y z w, S x ∧ S y ∧ S z ∧ S w ∧ t = pull x y z w
def space : ℕ → M → Prop
  | 0 => S0
  | n+1 => step (space n)

set_option maxHeartbeats 1600000

macro "entries" : tactic =>
  `(tactic| (ext i j : 1
             fin_cases i <;> fin_cases j <;>
               simp only [Matrix.add_apply, Matrix.mul_apply, Fin.sum_univ_succ] <;>
               norm_num [Matrix.one_apply,
                 A, B, D, F, Matrix.conjTranspose_apply, map_ofNat] <;> ring))

theorem tp : Aᴴ * A + Bᴴ * B = 1 := by entries
theorem unital : A * Aᴴ + B * Bᴴ = 1 := by entries
theorem clean : Bᴴ * B = D 0 1 1 := by entries
theorem readback (a b c d : ℂ) :
  let x : M := !![0, 0, 0; 0, a, b; 0, c, d]
  Bᴴ * (A * x * Aᴴ + B * x * Bᴴ) * B = x := by
  dsimp only
  entries

theorem contract (a b c u v e f g j k l m n p r s t w h i : ℂ) :
    pull (F a b c u v) (F e f g j k) (F l m n p r) (F s t w h i) =
      !![(9*b+16*c)/25, 4*k/5, 12*(f-g)/25;
         4*p/5, s, -(3*h/5);
         12*(m-n)/25, -(3*i/5), (16*t+9*w)/25] := by
  unfold pull
  entries


theorem df (a b c : ℂ) : D a b c = F a b c 0 0 := rfl

macro "expand3" : tactic =>
  `(tactic| (simp only [df,contract]
             ext i j : 1
             fin_cases i <;> fin_cases j <;> norm_num [F] <;> ring))

theorem first : space 1 = S1 := by
  change step S0 = S1
  funext t
  apply propext
  constructor
  · rintro ⟨_,_,_,_,⟨a,rfl⟩,⟨b,rfl⟩,⟨c,rfl⟩,⟨d,rfl⟩,rfl⟩
    refine ⟨a,d,?_⟩
    expand3
  · rintro ⟨a,b,rfl⟩
    refine ⟨_,_,_,_,⟨a,rfl⟩,⟨a,rfl⟩,⟨a,rfl⟩,⟨b,rfl⟩,?_⟩
    expand3

theorem second : space 2 = S2 := by
  change step (space 1) = S2
  rw [first]
  funext t
  apply propext
  constructor
  · rintro ⟨_,_,_,_,⟨a,b,rfl⟩,⟨c,d,rfl⟩,⟨e,f,rfl⟩,⟨g,h,rfl⟩,rfl⟩
    refine ⟨b,g,h,?_⟩
    expand3
  · rintro ⟨a,b,c,rfl⟩
    refine ⟨_,_,_,_,⟨a,a,rfl⟩,⟨a,a,rfl⟩,⟨a,a,rfl⟩,⟨b,c,rfl⟩,?_⟩
    expand3

theorem third : space 3 = S3 := by
  change step (space 2) = S3
  rw [second]
  funext t
  apply propext
  constructor
  · rintro ⟨_,_,_,_,⟨a,b,c,rfl⟩,⟨e,f,g,rfl⟩,⟨l,m,n,rfl⟩,⟨s,h,w,rfl⟩,rfl⟩
    refine ⟨(9*b+16*c)/25,s,(16*h+9*w)/25,12*(f-g)/25,12*(m-n)/25,?_⟩
    expand3
  · rintro ⟨a,b,c,u,v,rfl⟩
    refine ⟨_,_,_,_,⟨a,a,a,rfl⟩,⟨0,25*u/12,0,rfl⟩,
            ⟨0,25*v/12,0,rfl⟩,⟨b,c,c,rfl⟩,?_⟩
    expand3

theorem fourth (t : M) : space 4 t := by
  change step (space 3) t
  rw [third]
  refine ⟨_,_,_,_,⟨t 0 0,t 0 0,t 0 0,0,0,rfl⟩,
    ⟨0,25*t 0 2/12,0,0,5*t 0 1/4,rfl⟩,⟨0,25*t 2 0/12,0,5*t 1 0/4,0,rfl⟩,
    ⟨t 1 1,t 2 2,t 2 2,-(5*t 1 2/3),-(5*t 2 1/3),rfl⟩,?_⟩
  rw [contract]
  ext i j : 1
  fin_cases i <;> fin_cases j <;> norm_num <;> ring

theorem later (n : ℕ) (t : M) : space (4+n) t := by
  induction n generalizing t with
  | zero => exact fourth t
  | succ n ih =>
    have h : step (space 3) t := fourth t
    obtain ⟨x,y,z,w,_,_,_,_,rfl⟩ := h
    exact ⟨x,y,z,w,ih x,ih y,ih z,ih w,rfl⟩

end ThreeLetters
#print axioms ThreeLetters.tp
#print axioms ThreeLetters.unital
#print axioms ThreeLetters.clean
#print axioms ThreeLetters.readback
#print axioms ThreeLetters.contract
#print axioms ThreeLetters.first
#print axioms ThreeLetters.second
#print axioms ThreeLetters.third
#print axioms ThreeLetters.fourth
#print axioms ThreeLetters.later

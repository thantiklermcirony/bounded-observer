import Dual
noncomputable section
open Matrix Fresh Reuse ContinuousPair

namespace Balance
variable {n : ℕ} {Z X : Type*} [Fintype Z] [DecidableEq Z]

/-- All amplitudes in one direction between pointer states. The
reverse block is its adjoint, and the diagonal blocks are separate. -/
def edge (n : ℕ) (Z : Type*) [Fintype Z] [DecidableEq Z] (i a b s : ℂ) : Local n Z :=
  i • (1 : Local n Z) + a • P n Z + b • Q n Z + s • S n Z

theorem reverse (i a b s : ℂ) :
    (edge n Z i a b s)ᴴ = edge n Z (star i) (star a) (star b) (star s) := by
  have f : (P n Z)ᴴ = P n Z := by
    ext ⟨⟨r,j⟩,l,z⟩ ⟨⟨u,v⟩,m,w⟩
    simp [P,eq_comm,and_comm,and_left_comm,and_assoc]
    split <;> simp
  have t := (clean n Z).1
  simp only [edge,Q,conjTranspose_add,conjTranspose_smul,conjTranspose_one,
    conjTranspose_mul,f,t,Matrix.mul_assoc]

theorem action (hn : 0 < n) (A : Reuse.In n Z X) (i a b s : ℂ) :
    let U := put A
    let V := exchange U
    edge n Z i a b s * U = (i+a) • U + (b*(n : ℂ)⁻¹+s) • V ∧
    edge n Z i a b s * V = (i+b) • V + (a*(n : ℂ)⁻¹+s) • U := by
  obtain ⟨u,v,c,f⟩ := blocks hn A
  dsimp only
  simp only [edge,Matrix.add_mul,Matrix.smul_mul,Matrix.one_mul,perm,test,other,
    u,v,c,f,back]
  constructor <;> module

omit [Fintype Z] [DecidableEq Z] in
theorem free (hn : 1 < n) (A : Reuse.In n Z X) (nz : put A ≠ 0) {x y : ℂ}
    (h : x • put A + y • exchange (put A) = 0) : x = 0 ∧ y = 0 := by
  obtain ⟨u,v,_,_⟩ := blocks (by omega : 0 < n) A
  have e := congrArg orig h
  rw [map_add,map_smul,map_smul,u,v,map_zero,smul_smul,← add_smul] at e
  have f := congrArg orig (congrArg exchange h)
  rw [map_add,map_smul,map_smul,back,map_zero,map_add,map_smul,map_smul,v,u,
    map_zero,smul_smul,← add_smul] at f
  have l := (smul_eq_zero.mp e).resolve_right nz
  have r := (smul_eq_zero.mp f).resolve_right nz
  have t : (n : ℂ) ≠ 0 := by exact_mod_cast (show n ≠ 0 by omega)
  field_simp at l r
  have neq : (n : ℂ)^2 - 1 ≠ 0 := by
    apply sub_ne_zero.mpr
    exact_mod_cast (show n^2 ≠ 1 by nlinarith)
  have m : x = 0 := (mul_eq_zero.mp (show x * ((n : ℂ)^2 - 1) = 0 by
    linear_combination (n : ℂ)*l - r)).resolve_right neq
  exact ⟨m,by rw [m] at l; simpa using l⟩

/-- With a single pointer branch for each placement, no departure
from the two desired channels in either direction fixes the edge. -/
theorem rule (hn : 1 < n) (A : Reuse.In n Z X) (nz : put A ≠ 0) (i a b s h : ℂ) :
    let U := put A
    let V := exchange U
    let L := edge n Z i a b s
    (L * U = h • V ∧ Lᴴ * V = star h • U) ↔
      i = -a ∧ b = a ∧ h = s + a / (n : ℂ) := by
  have ha := action (by omega : 0 < n) A i a b s
  have hb := action (by omega : 0 < n) A (star i) (star a) (star b) (star s)
  dsimp only
  rw [reverse,ha.1,hb.2]
  constructor
  · rintro ⟨t,w⟩
    rw [← sub_eq_zero,add_sub_assoc,← sub_smul] at t w
    rw [add_comm] at w
    obtain ⟨l,r⟩ := free hn A nz t
    obtain ⟨_,z⟩ := free hn A nz w
    have e : i + b = 0 := by
      simpa only [star_add,star_star,star_zero] using congrArg star z
    refine ⟨by linear_combination l, by linear_combination e - l, ?_⟩
    rw [div_eq_mul_inv]
    linear_combination -r + (e-l)*(n : ℂ)⁻¹
  · rintro ⟨rfl,rfl,rfl⟩
    simp [div_eq_mul_inv,star_mul,mul_comm,add_comm]

end Balance

#print axioms Balance.reverse
#print axioms Balance.action
#print axioms Balance.free
#print axioms Balance.rule

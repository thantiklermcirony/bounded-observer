import Swap

noncomputable section
open Matrix Fresh SwapRead
namespace Reuse

variable {n : ℕ} {Z X : Type*}
abbrev In (n : ℕ) (Z X : Type*) := Matrix (Fin n × Z) X ℂ
abbrev Out (n : ℕ) (Z X : Type*) := Matrix (Pair n × (Fin n × Z)) X ℂ

def put : In n Z X →ₗ[ℂ] Out n Z X where
  toFun := SwapRead.join
  map_add' A B := by
    ext ⟨⟨i,j⟩,k,z⟩ x
    simp [SwapRead.join,mul_add]
    split <;> simp
  map_smul' d A := by
    ext ⟨⟨i,j⟩,k,z⟩ x
    simp [SwapRead.join]
    split <;> ring

def takePair : Out n Z X →ₗ[ℂ] In n Z X where
  toFun := singlet (amplitude n)
  map_add' A B := by
    ext z x
    simp [singlet,Finset.sum_add_distrib,mul_add]
  map_smul' d A := by
    ext z x
    simp [singlet,← Finset.mul_sum]
    ring

def exchange : Out n Z X →ₗ[ℂ] Out n Z X where
  toFun A := Matrix.of fun r x => A ((r.2.1,r.1.2),r.1.1,r.2.2) x
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem back (A : Out n Z X) : exchange (exchange A) = A := rfl

theorem samePair (hn : 0 < n) (A : In n Z X) : takePair (exchange (put A)) = A := by
  have nz : (n : ℂ) ≠ 0 := by exact_mod_cast hn.ne'
  ext ⟨i,z⟩ x
  change singlet (amplitude n) (exchange (SwapRead.join A)) _ _ = _
  change star (amplitude n) * (∑ j : Fin n, SwapRead.join A ((i,j),j,z) x) = A (i,z) x
  simp only [SwapRead.join,Matrix.of_apply,ite_true,
    Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  rw [show star (amplitude n) * ((n : ℂ) * (amplitude n * A (i,z) x)) =
      (star (amplitude n) * amplitude n) * (n : ℂ) * A (i,z) x by ring,scale,inv_mul_cancel₀ nz,one_mul]

def orig : Out n Z X →ₗ[ℂ] Out n Z X := put.comp (takePair.comp exchange)
def cross : Out n Z X →ₗ[ℂ] Out n Z X := exchange.comp (put.comp takePair)

theorem blocks (hn : 0 < n) (A : In n Z X) :
    let U := put A
    let V := exchange U
    let a := (n : ℂ)⁻¹
    orig U = U ∧ orig V = a • U ∧ cross U = a • V ∧ cross V = V := by
  have one : takePair (put A) = (n : ℂ)⁻¹ • A := SwapRead.relay A
  simp only [orig,cross,LinearMap.comp_apply,back,samePair hn,one,map_smul,and_self]

theorem again (hn : 0 < n) (A : In n Z X) :
    let U := put A
    let a := (n : ℂ)⁻¹
    let p := a^2
    let D := exchange U - a • U
    orig (cross U) = p • U ∧
    orig (U - cross U) = (1-p) • U ∧
    cross U - orig (cross U) = a • D ∧
    (U - cross U) - orig (U - cross U) = (-a) • D ∧
    orig (cross D) = ((1-p)*a) • U ∧
    orig (D - cross D) = (-(1-p)*a) • U ∧
    cross D - orig (cross D) = (1-p) • D ∧
    (D - cross D) - orig (D - cross D) = p • D := by
  obtain ⟨u,v,c,f⟩ := blocks hn A
  dsimp only
  simp only [map_sub,map_smul,u,v,c,f]
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_⟩ <;> module


variable [Fintype Z]

theorem overlap (A : In n Z X) (B : Out n Z X) :
    (put A)ᴴ * B = Aᴴ * takePair (exchange B) := by
  ext x y
  change ((SwapRead.join A)ᴴ * B) x y =
    (Aᴴ * singlet (amplitude n) (exchange B)) x y
  have e (i j k : Fin n) (z : Z) :
      exchange B ((i,j),k,z) y = B ((k,j),i,z) y := rfl
  simp only [Matrix.mul_apply,conjTranspose_apply,Fintype.sum_prod_type,singlet,e,
    SwapRead.join,Matrix.of_apply,apply_ite star,star_zero,ite_mul,zero_mul,star_mul,
    Finset.mul_sum,mul_assoc]
  apply Finset.sum_congr rfl
  intro i _
  simp
  rw [Finset.sum_comm]

theorem room (hn : 0 < n) (A : In n Z X) :
    let U := put A
    let a := (n : ℂ)⁻¹
    let D := exchange U - a • U
    Dᴴ * D = (1-a^2) • (Aᴴ * A) := by
  have m : (exchange (put A))ᴴ * exchange (put A) = Aᴴ * A := by
    have e (B : Out n Z X) (i j k : Fin n) (z : Z) (x : X) :
        exchange B ((i,j),k,z) x = B ((k,j),i,z) x := rfl
    have t : (put A)ᴴ * put A = Aᴴ * A := SwapRead.norm hn A
    rw [← t]
    ext x y
    simp only [Matrix.mul_apply,conjTranspose_apply,Fintype.sum_prod_type,e]
    conv_lhs => rw [Finset.sum_comm]
    conv_rhs => rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    rw [Finset.sum_comm]
  have u : (put A)ᴴ * put A = Aᴴ * A := SwapRead.norm hn A
  have v : (put A)ᴴ * exchange (put A) = (n : ℂ)⁻¹ • (Aᴴ * A) := by
    rw [overlap,back,show takePair (put A) = (n : ℂ)⁻¹ • A from SwapRead.relay A,Matrix.mul_smul]
  have w := congrArg Matrix.conjTranspose v
  rw [conjTranspose_mul,conjTranspose_conjTranspose,conjTranspose_smul,
    conjTranspose_mul,conjTranspose_conjTranspose,star_inv₀,star_natCast] at w
  dsimp only
  simp only [conjTranspose_sub,conjTranspose_smul,star_inv₀,star_natCast,Matrix.sub_mul,
    Matrix.mul_sub,Matrix.smul_mul,Matrix.mul_smul,m,u,v,w]
  module

end Reuse

#print axioms Reuse.back
#print axioms Reuse.samePair
#print axioms Reuse.blocks
#print axioms Reuse.again
#print axioms Reuse.overlap
#print axioms Reuse.room

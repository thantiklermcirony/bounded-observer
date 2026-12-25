import Mathlib.Analysis.Complex.Basic
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic.Ring
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.LinearCombination

open Matrix
open scoped ComplexOrder

namespace Turns
variable {D : ℕ}
abbrev Mat (d : ℕ) := Matrix (Fin d) (Fin d) ℂ

structure Axis (A : Mat D) : Prop where
  skew : Aᴴ = -A
  square : A*A = -1
  dark : A.trace = 0

theorem reflect (B : Mat D) (c : Bᴴ*B=1+1) (d : B*Bᴴ=1+1)
    (v : B.trace=(D:ℂ)) (w : (B*B).trace=0) : Axis (B-1) := by
  have stars : Bᴴ.trace=(D:ℂ) := by rw [trace_conjTranspose,v,star_natCast]
  have zero : (Bᴴ*Bᴴ).trace = 0 := by
    rw [← conjTranspose_mul,trace_conjTranspose,w,star_zero]
  let Z := B+Bᴴ-(1+1)
  have self : Zᴴ = Z := by
    simp only [Z,conjTranspose_sub,conjTranspose_add,conjTranspose_conjTranspose,
      conjTranspose_one]
    rw [add_comm Bᴴ B]
  have r : Z=0 := by
    rw [← trace_conjTranspose_mul_self_eq_zero_iff,self]
    have eq : Z*Z = B*B+B*Bᴴ+Bᴴ*B+Bᴴ*Bᴴ
        -(B+B+B+B)-(Bᴴ+Bᴴ+Bᴴ+Bᴴ)+(1+1+1+1) := by
      unfold Z
      noncomm_ring
    rw [eq,d,c]
    simp only [trace_add,trace_sub,trace_one,Fintype.card_fin,zero,stars,v,w]
    ring
  have m : Bᴴ = 1+1-B := eq_sub_of_add_eq (by rw [add_comm]; exact sub_eq_zero.mp r)
  constructor
  · rw [conjTranspose_sub,conjTranspose_one,m]; noncomm_ring
  · calc
      _ = B*B - (1+1)*B + 1 := by noncomm_ring
      _ = -((1+1-B)*B)+1 := by noncomm_ring
      _ = _ := by rw [← m,c]; abel
  · rw [trace_sub,trace_one,Fintype.card_fin,v,sub_self]

theorem midpoint (pos : D ≠ 0) (A : Mat D) (u : Aᴴ*A=1) (v : A*Aᴴ=1)
    (half : 2*(A.trace * star A.trace)=(D:ℂ)^2)
    (dark : (A*A).trace=0) :
    ∃ s : ℂ, s ≠ 0 ∧ Axis (s • A - 1) := by
  let s := 2 * star A.trace / (D:ℂ)
  have nn : (D:ℂ) ≠ 0 := Nat.cast_ne_zero.mpr pos
  have sh : star s * s = 2 := by
    unfold s
    rw [star_div₀,star_mul,star_star,star_natCast,star_ofNat]
    field_simp
    linear_combination half
  have nz : s ≠ 0 := by
    intro h
    rw [h,mul_zero] at sh
    exact (by norm_num : (0:ℂ) ≠ 2) sh
  refine ⟨s,nz,reflect _ ?_ ?_ ?_ ?_⟩
  · rw [conjTranspose_smul,smul_mul_assoc,mul_smul_comm,← mul_smul,sh,u,two_smul]
  · rw [conjTranspose_smul,smul_mul_assoc,mul_smul_comm,← mul_smul,mul_comm s,sh,v,two_smul]
  · rw [trace_smul,smul_eq_mul]
    unfold s
    field_simp
    linear_combination half
  · rw [smul_mul_assoc,mul_smul_comm,trace_smul,trace_smul,dark,smul_zero,smul_zero]

theorem crossed (H G : Mat D) (h : Axis H) (g : Axis G) :
    (G*H*G).trace = 0 ∧ (G*H*G*H).trace=(H*G*H*G).trace ∧
    H*G*G*H=1 ∧ G*H*H*G=1 := by
  have z := h.square
  have w := g.square
  refine ⟨?_,?_,?_,?_⟩
  · rw [trace_mul_comm,← mul_assoc,w,neg_one_mul,trace_neg,h.dark,neg_zero]
  · rw [trace_mul_comm (G*H*G) H,← mul_assoc,← mul_assoc]
  · rw [mul_assoc H G G,w,mul_neg_one,neg_mul,z,neg_neg]
  · rw [mul_assoc G H H,z,mul_neg_one,neg_mul,w,neg_neg]

theorem agree (H G : Mat D) (h : Axis H) (g : Axis G)
    (test : ((1+H)*G*(1+H)*G).trace=0) : H*G=G*H := by
  obtain ⟨a,b,c,d⟩ := crossed H G h g
  have eq : (1+H)*G*(1+H)*G=G*G+H*(G*G)+G*H*G+H*G*H*G := by noncomm_ring
  rw [eq,g.square,mul_neg_one] at test
  simp only [trace_add,trace_neg,h.dark,a,neg_zero,add_zero] at test
  apply sub_eq_zero.mp
  rw [← trace_conjTranspose_mul_self_eq_zero_iff]
  have f : (H*G-G*H)ᴴ * (H*G-G*H) =
      G*H*H*G+H*G*G*H-G*H*G*H-H*G*H*G := by
    rw [conjTranspose_sub,conjTranspose_mul,conjTranspose_mul,h.skew,g.skew]
    noncomm_ring
  rw [f,d,c,trace_sub,trace_sub,trace_add,b]
  linear_combination -2*test

theorem oppose (H G : Mat D) (h : Axis H) (g : Axis G)
    (test : ((1+H)*G*(1-H)*G).trace=0) : H*G= -(G*H) := by
  obtain ⟨a,b,c,d⟩ := crossed H G h g
  have eq : (1+H)*G*(1-H)*G=G*G+H*(G*G)-G*H*G-H*G*H*G := by noncomm_ring
  rw [eq,g.square,mul_neg_one] at test
  simp only [trace_sub,trace_add,trace_neg,h.dark,a,neg_zero,add_zero,sub_zero] at test
  apply eq_neg_of_add_eq_zero_left
  rw [← trace_conjTranspose_mul_self_eq_zero_iff]
  have f : (H*G+G*H)ᴴ * (H*G+G*H) =
      G*H*H*G+H*G*G*H+G*H*G*H+H*G*H*G := by
    rw [conjTranspose_add,conjTranspose_mul,conjTranspose_mul,h.skew,g.skew]
    noncomm_ring
  rw [f,d,c,trace_add,trace_add,trace_add,b]
  linear_combination -2*test


theorem scaleAxis (A : Mat D) (s : ℂ) (h : Axis (s • A - 1)) :
    s • A - 1 = (s*s/2) • (A*A) := by
  have e : (s • A)*(s • A) = (s • A - 1)+(s • A - 1) := by
    let H := s • A - 1
    have z : H*H = -1 := h.square
    have p : s • A = 1+H := by unfold H; abel
    change _ = H+H
    rw [p]
    calc
      _ = 1+H+H+H*H := by noncomm_ring
      _ = _ := by rw [z]; abel
  rw [smul_mul_assoc,mul_smul_comm,← mul_smul] at e
  rw [show s*s/2=(2:ℂ)⁻¹*(s*s) by ring, mul_smul,e,← two_smul ℂ,← mul_smul,
    inv_mul_cancel₀ (by norm_num : (2:ℂ) ≠ 0),one_smul]

theorem scaledZero (A B C : Mat D) (a b c : ℂ) (z:(A*B*C*B).trace=0) :
    ((a•A)*(b•B)*(c•C)*(b•B)).trace=0 := by
  simp only [smul_mul_assoc,mul_smul_comm,trace_smul,z,smul_zero]

theorem pairTest (A B : Mat D) (s t : ℂ)
    (h : Axis (s • A - 1)) (g : Axis (t • B - 1)) :
    let H := s • A - 1
    let G := t • B - 1
    ((A*(B*B)*A*(B*B)).trace=0 → H*G=G*H) ∧
    ((A*(B*B)*Aᴴ*(B*B)).trace=0 → H*G= -(G*H)) := by
  have p : 1+(s • A - 1)=s • A := by abel
  have r : 1-(s • A-1)=star s • Aᴴ := by
    calc
      _ = (1+(s • A-1))ᴴ := by rw [conjTranspose_add,conjTranspose_one,h.skew]; abel
      _ = _ := by rw [p,conjTranspose_smul]
  constructor
  · intro z
    apply agree _ _ h g
    rw [p,scaleAxis B t g]
    exact scaledZero _ _ _ _ _ _ z
  · intro z
    apply oppose _ _ h g
    rw [p,r,scaleAxis B t g]
    exact scaledZero _ _ _ _ _ _ z

end Turns
#print axioms Turns.reflect
#print axioms Turns.midpoint
#print axioms Turns.crossed
#print axioms Turns.agree
#print axioms Turns.oppose
#print axioms Turns.scaleAxis
#print axioms Turns.scaledZero
#print axioms Turns.pairTest

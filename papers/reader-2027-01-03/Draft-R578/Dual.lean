import Mathlib
namespace DualClock
open Matrix
variable {ι : Type*} [Fintype ι] [DecidableEq ι] [Nonempty ι]
local notation "Mat" => Matrix ι ι ℂ

theorem opposite (B C : Mat) (p m : ℂ) (h : trace (B+C) = 0)
    (hp : (1+B)*(1+C) = p • (1 : Mat))
    (hm : (1-B)*(1-C) = m • (1 : Mat)) :
    B+C = 0 ∧ B*B = (1-p) • (1 : Mat) := by
  have he : (B+C)+(B+C) = (p-m) • (1 : Mat) := by
    rw [sub_smul, ← hp, ← hm]
    noncomm_ring
  have ht := congrArg trace he
  rw [trace_add,h,zero_add,trace_smul,trace_one,smul_eq_mul] at ht
  have hc : (Fintype.card ι : ℂ) ≠ 0 := by positivity
  have hz := (mul_eq_zero.mp ht.symm).resolve_right hc
  rw [hz, zero_smul] at he
  have ha : B+C = 0 := by
    have h2 : (2 : ℂ) • (B+C) = 0 := by rw [two_smul, he]
    exact (smul_eq_zero.mp h2).resolve_left (by norm_num)
  refine ⟨ha, ?_⟩
  have ec : C = -B := by exact eq_neg_iff_add_eq_zero.mpr ((add_comm C B).trans ha)
  rw [ec] at hp
  rw [sub_smul,one_smul,← hp]
  noncomm_ring

theorem two_tilts (B M N : Mat) (p m : ℂ)
    (hn : N*M = 1) (hn' : M*N = 1) (ht : trace B = 0)
    (hp : (1+B)*M*(1+B) = p • M)
    (hm : (1-B)*M*(1-B) = m • M) :
    B*M + M*B = 0 ∧ (M+B)*(M+B) = M*M+(1-p) • (1 : Mat) := by
  have ht' : trace (B+M*B*N) = 0 := by
    rw [trace_add, trace_mul_cycle M B N, hn, one_mul, ht, zero_add]
  have hp' : (1+B)*(1+M*B*N) = p • (1 : Mat) := by
    have aux : 1+M*B*N = M*(1+B)*N := by rw [mul_add,mul_one,add_mul,hn']
    rw [aux,← mul_assoc,← mul_assoc,hp,smul_mul_assoc,hn']
  have hm' : (1-B)*(1-M*B*N) = m • (1 : Mat) := by
    have aux : 1-M*B*N = M*(1-B)*N := by rw [mul_sub,mul_one,sub_mul,hn']
    rw [aux,← mul_assoc,← mul_assoc,hm,smul_mul_assoc,hn']
  obtain ⟨ha,hs⟩ := opposite B (M*B*N) p m ht' hp' hm'
  have he : B*M+M*B = 0 := by
    have j := congrArg (fun A : Mat => A*M) ha
    simpa only [add_mul,mul_assoc (M*B) N M,hn,mul_one,zero_mul] using j
  refine ⟨he, ?_⟩
  calc
    _ = M*M + B*B + (B*M+M*B) := by noncomm_ring
    _ = _ := by rw [hs, he, add_zero]

end DualClock
#print axioms DualClock.opposite
#print axioms DualClock.two_tilts

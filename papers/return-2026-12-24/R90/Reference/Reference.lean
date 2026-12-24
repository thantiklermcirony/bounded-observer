import Mathlib

open Finset
noncomputable section
namespace InsideClock

theorem acceptance {u v s t q F G : ℝ} (hu : u^2+s^2=1) (hv : v^2+t^2=1)
    (hq : q ≤ u^2) (hr : q ≤ v^2)
    (pos : 0 ≤ G) (small : G < 1)
    (overlap : F ≤ u*v*G+s*t) : q ≤ (1-F)/(1-G) := by
  rw [le_div_iff₀ (by linarith : 0 < 1-G)]
  have e := mul_nonneg (show 0 ≤ 1-G by linarith)
    (show 0 ≤ u^2+v^2-2*q by linarith)
  have m := mul_nonneg pos (sq_nonneg (u-v))
  nlinarith only [hu,hv,e,m,sq_nonneg (s-t),overlap]

variable {I J : Type} [Fintype I] [Fintype J]

theorem aggregate (m f : I → ℝ) (norm : ∑ i,m i = 1) (G : ℝ) :
    (∑ i, m i * ((1-f i)/(1-G))) = (1-∑ i,m i*f i)/(1-G) := by
  simp only [←mul_div_assoc,mul_sub,mul_one,←sum_div,sum_sub_distrib,norm]

theorem branch {f G : ℝ} (lo : G ≤ f) (hi : f ≤ 1) (hg : G < 1) :
    let q := (1-f)/(1-G)
    0 ≤ q ∧ q ≤ 1 ∧ q*G+(1-q) = f := by
  have hp : 0 < 1-G := by linarith
  refine ⟨div_nonneg (by linarith) hp.le,(div_le_iff₀ hp).mpr (by linarith),?_⟩
  field_simp
  ring

theorem certificate (p : I → ℝ) (c : J → ℝ) (g : J → I → ℝ) (d : ℝ)
    (pr : ∀ i, 0 ≤ p i) (norm : ∑ i,p i = 1)
    (supporting : ∀ j, ∑ i, p i * g j i ≤ c j)
    (floor : ∀ i, d ≤ ∑ j,g j i) : d ≤ ∑ j,c j := by
  calc
    _ = ∑ i,p i*d := by rw [←sum_mul,norm,one_mul]
    _ ≤ ∑ i,p i*(∑ j,g j i) :=
      sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (floor i) (pr i)
    _ ≤ _ := by
      simp_rw [Finset.mul_sum]
      rw [sum_comm]
      exact sum_le_sum fun j _ => supporting j

theorem variance (p x y : I → ℝ) (pr : ∀ i, 0 ≤ p i)
    (h : 0 < ∑ i,p i * x i ^ 2) :
    (∑ i,p i*x i*y i)^2 / (∑ i,p i*x i^2) ≤ ∑ i,p i*y i^2 := by
  let t := (∑ i,p i*x i*y i)/(∑ i,p i*x i^2)
  have a : 0 ≤ ∑ i, p i*y i^2 - 2*t*(∑ i,p i*x i*y i) + t^2*(∑ i,p i*x i^2) := by
    rw [Finset.mul_sum,Finset.mul_sum,←sum_sub_distrib,←sum_add_distrib]
    apply sum_nonneg
    intro i _
    convert mul_nonneg (pr i) (sq_nonneg (y i - t*x i)) using 1
    ring
  dsimp [t] at a
  field_simp at a ⊢
  linarith

theorem span16 (D : ℝ) (hd : 0 ≤ D)
    (required : 16*(15/16)^15/(16+D^2) ≤ 1/1000) :
    7785/100 < D := by
  rw [div_le_iff₀ (by positivity)] at required
  by_contra! ht
  nlinarith

end InsideClock
#print axioms InsideClock.acceptance
#print axioms InsideClock.aggregate
#print axioms InsideClock.branch
#print axioms InsideClock.certificate
#print axioms InsideClock.variance
#print axioms InsideClock.span16

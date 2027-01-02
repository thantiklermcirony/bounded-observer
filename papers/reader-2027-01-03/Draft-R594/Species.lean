import Mathlib
namespace Species
open Finset

theorem shell (e m p s : ℝ) (mass : e^2=m^2+p) :
    (s*e)^2=(s*m)^2+s^2*p := by rw [mul_pow,mass];ring

theorem velocity (e p s : ℝ) (hs : s ≠ 0) :
    (s*p)/(s*e) = p/e := mul_div_mul_left p e hs

theorem normalize (x e c g : ℝ) (he : e ≠ 0) :
    ((e*c)*e-x*(e*g))/e^2 = c-(x/e)*g := by field_simp

theorem split (w u v e s r : ℝ) (eq : u*s+v*r=w) :
    u*(s*e)+v*(r*e)=w*e := by rw [← eq];ring

theorem invisible {I J : Type*} [Fintype I] [Fintype J] [DecidableEq J]
    (x y : I → J) (a b : I → ℝ)
    (matchWeights : ∀ j, (∑ i, if x i=j then a i else 0) =
      ∑ i, if y i=j then b i else 0)
    (response : J → ℝ) :
    ∑ i, a i * response (x i) = ∑ i, b i * response (y i) := by
  have h (u : I → J) (w : I → ℝ) :
      ∑ i, w i * response (u i) =
        ∑ j, (∑ i, if u i=j then w i else 0) * response j := by
    simp_rw [Finset.sum_mul]
    rw [Finset.sum_comm (s := (Finset.univ : Finset J))]
    simp [ite_mul]
  rw [h x a,h y b]
  simp_rw [matchWeights]

theorem supported {X : Type*} [Fintype X] (p q : X → ℝ)
    (hp : ∀ x, 0 ≤ p x) (hq : ∀ x, 0 ≤ q x)
    (zero : (∑ x, p x*q x)=0) {x : X} (pos : 0 < q x) :
    p x=0 := by
  have h : p x*q x ≤ ∑ i, p i*q i := single_le_sum
    (f := fun i ↦ p i*q i) (fun i _ ↦ mul_nonneg (hp i) (hq i)) (mem_univ x)
  have h' : p x*q x=0 := le_antisymm (h.trans_eq zero) (mul_nonneg (hp x) pos.le)
  exact (mul_eq_zero.mp h').resolve_right pos.ne'

theorem separated {X : Type*} [Fintype X] (p q b : X → ℝ) (x : X)
    (atx : b x ≠ 0) (outside : ∀ y, y ≠ x → (p y-q y)*b y=0)
    (obs : ∑ y, p y*b y=∑ y, q y*b y) : p x=q x := by
  have z : ∑ y, (p y-q y)*b y=0 := by
    simp_rw [sub_mul]
    rw [Finset.sum_sub_distrib,obs,sub_self]
  rw [Finset.sum_eq_single x (fun y _ yx ↦ outside y yx) (by simp)] at z
  exact sub_eq_zero.mp ((mul_eq_zero.mp z).resolve_right atx)

end Species
#print axioms Species.shell
#print axioms Species.velocity
#print axioms Species.normalize
#print axioms Species.split
#print axioms Species.invisible
#print axioms Species.supported
#print axioms Species.separated

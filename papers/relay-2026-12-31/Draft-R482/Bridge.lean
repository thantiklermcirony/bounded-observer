import Exchange
import Moving

namespace Bridge482
open Cycle481 Return481 InsideKernel.Reconstruction Matrix
open scoped Matrix Kronecker
variable {ι : Type*}
abbrev Big (ι : Type*) := UnitMat (ι × ι)
noncomputable def swapCols (a : Big ι) : Big ι := fun i j => a i (j.2,j.1)

section
variable [Fintype ι]

theorem on_right (a b : Big ι) : a * swapCols b = swapCols (a*b) := rfl

theorem through (m : Big ι) (v w : UnitMat ι) :
    swapCols m * (v ⊗ₖ w) = swapCols (m * (w ⊗ₖ v)) := by
  ext i j
  change (swapCols m * (v ⊗ₖ w)) i j = (m * (w ⊗ₖ v)) i (j.2,j.1)
  rw [Matrix.mul_apply, Matrix.mul_apply]
  refine Fintype.sum_equiv (Equiv.prodComm ι ι) _ _ ?_
  intro k
  change m i (k.2,k.1) * (v k.1 j.1 * w k.2 j.2) =
    m i (k.2,k.1) * (w k.2 j.2 * v k.1 j.1)
  rw [mul_comm (v _ _)]

theorem close_pair (a b : UnitMat ι) :
    (swapCols (a ⊗ₖ b)).trace = (a*b).trace := by
  change (∑ i : ι × ι, a i.1 i.2 * b i.2 i.1) = ∑ j, (a*b) j j
  simp only [Fintype.sum_prod_type, Matrix.mul_apply]

theorem two_paths (a b v w : UnitMat ι) :
    ((a ⊗ₖ b) * (swapCols (v ⊗ₖ w) * (vᴴ ⊗ₖ wᴴ))).trace =
    (a*(v*wᴴ)*(b*(v*wᴴ)ᴴ)).trace := by
  rw [through,on_right, ← Matrix.mul_kronecker_mul, ← Matrix.mul_kronecker_mul,close_pair]
  simp only [Matrix.conjTranspose_mul,Matrix.conjTranspose_conjTranspose]

theorem as_triple (x y z a b c : UnitMat ι) :
    triple x y z * (triple a b c)ᴴ = triple (x*aᴴ) (y*bᴴ) (z*cᴴ) := by
  rw [show (triple a b c)ᴴ = triple aᴴ bᴴ cᴴ by
    simp only [triple,Matrix.conjTranspose_kronecker],product]
end

variable {M : Type*} [Monoid M] [StarMul M] {W : M → ℂ}
def arm (l r p a b : M) := (l*a*p) * star (r*b*p)
theorem same_start (l r p a b : M) (hp : p*star p=1) :
    arm l r p a b = l*(a*star b)*star r := by
  simp only [arm, star_mul, mul_assoc]
  rw [← mul_assoc p (star p),hp,one_mul]

theorem common_ends (l r a b : M) (hl : star l*l=1) (hr : star r*r=1)
    (h : Law W) :
    W (star (l*a*star r)*(l*b*star r)) = W (star a*b) := by
  simp only [star_mul,star_star,mul_assoc]
  rw [← mul_assoc (star l) l,hl,one_mul, cyclic h r, mul_assoc, mul_assoc,hr,mul_one]

theorem link (l r a b : M) (hl : star l*l=1) :
    star (l*a*star r)*(l*b*star r) = r*(star a*b)*star r := by
  simp only [star_mul,star_star,mul_assoc]
  rw [← mul_assoc (star l) l,hl,one_mul]

theorem concat (r x y : M) (hr : star r*r=1) :
    r*x*star r*(r*y*star r) = r*(x*y)*star r := by
  simp only [mul_assoc]
  rw [← mul_assoc (star r) r,hr,one_mul]

theorem reversed (l r a b c : M) (hl : star l*l=1) (hr : star r*r=1)
    (h : Law W) :
    W (star (l*a*star r)*(l*b*star r) * (star (l*c*star r)*(l*a*star r)) *
      (star (l*b*star r)*(l*c*star r))) = W (star a*b*(star c*a)*(star b*c)) := by
  rw [link l r a b hl,link l r c a hl,link l r b c hl,concat r _ _ hr,concat r _ _ hr]
  rw [mul_assoc r,cyclic h r,mul_assoc,hr,mul_one]

theorem law_to_moving (h : Law W) :
    ∃ (d : ℕ) (q : QuantumWeb M d), W 1 = d ∧ (∀ g, (q.act g).trace = W g) ∧
      ∀ a b c u v w : M,
      let leftPaths := triple (q.act a) (q.act b) (q.act c)
      let rightPaths := triple (q.act u) (q.act v) (q.act w)
      let x := a*star u
      let y := b*star v
      let z := c*star w
      (rot (leftPaths*rightPathsᴴ)ᴴ * rot (leftPaths*rightPathsᴴ)).trace =
        star (W ((star x*y)*(star z*x)*(star y*z))) := by
  obtain ⟨d,q,h1,hq,hv⟩ := measured_return h
  refine ⟨d,q,h1,hq,?_⟩
  intro a b c u v w
  dsimp only
  rw [as_triple]
  have e := hv (a*star u) (b*star v) (c*star w)
  simp only [map_mul, q.echo] at e
  exact e

end Bridge482

#print axioms Bridge482.on_right
#print axioms Bridge482.through
#print axioms Bridge482.close_pair
#print axioms Bridge482.two_paths
#print axioms Bridge482.as_triple
#print axioms Bridge482.same_start
#print axioms Bridge482.common_ends
#print axioms Bridge482.link
#print axioms Bridge482.concat
#print axioms Bridge482.reversed
#print axioms Bridge482.law_to_moving

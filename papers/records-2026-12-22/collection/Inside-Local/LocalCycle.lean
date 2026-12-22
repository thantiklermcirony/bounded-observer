import ConeOrbit
noncomputable section
open Matrix QuietLift LocalMeter PathTime ConeOrbit
namespace LocalCycle

variable {F : Type*} [Fintype F] [DecidableEq F] {C : Prefix F}
  {W X : Sq F} {o : Vec F} {n r : ℕ}

def repeats (W : Sq F) (x : Vec F) (r : ℕ) : Prop :=
  ∃ c : Fin r → ℂ, W^r * x = ∑ i, c i • (W^i.val * x)

theorem reduce (e : repeats W o r) (k : ℕ) :
    ∃ c : Fin r → ℂ, W^k * o = ∑ i, c i • (W^i.val * o) := by
  induction k using Nat.strong_induction_on with
  | ind k ih =>
    by_cases l : k < r
    · refine ⟨fun j => if j = ⟨k,l⟩ then 1 else 0,?_⟩
      simp [ite_smul]
    obtain ⟨b,h⟩ := e
    have f (i : Fin r) := ih (k-r+i.val) (by omega)
    choose d p using f
    refine ⟨fun i => ∑ j, b j * d j i,?_⟩
    conv_lhs => lhs;rw [← Nat.sub_add_cancel (Nat.le_of_not_gt l),pow_add]
    rw [Matrix.mul_assoc,h,Matrix.mul_sum]
    simp only [Matrix.mul_smul,← Matrix.mul_assoc,← pow_add,p,Finset.smul_sum,
      smul_smul,Finset.sum_smul]
    rw [Finset.sum_comm]

theorem support (h : Spread C n W) (u : C.near 0 X) (v : W*o=o)
    (e : repeats W (X*o) r) (k : ℕ) :
    ∃ A, C.near (r/2*n) A ∧ C.near ((r+1)/2*n) (act W A) ∧
      A*o = W^k * (X*o) := by
  let p := r/2
  let f (i : Fin r) := act ((Wᴴ)^p * W^i.val) X
  have l := (rangeBound h.up u).1
  obtain ⟨c,t⟩ := reduce e (p+k)
  refine ⟨∑ i, c i • f i, h.linear f c (fun i => shifted h u p i.val _ (by unfold p;omega)
    (by unfold p;omega)),?_,?_⟩
  · rw [act,Matrix.mul_sum,Matrix.sum_mul]
    simp only [Matrix.mul_smul,Matrix.smul_mul]
    apply h.linear (fun i => W * f i * Wᴴ) c
    intro i
    change C.near _ (act W (act ((Wᴴ)^p * W^i.val) X))
    rw [compose,ConeOrbit.next l]
    exact shifted h u p _ _ (by unfold p;omega) (by unfold p;omega)
  · have a (i : Fin r) : f i * o = (Wᴴ)^p * (W^i.val * (X*o)) := by
      have g : (Wᴴ)^p * W^i.val * o = o := by
        rw [Matrix.mul_assoc,fixed v,fixed (undo l v)]
      unfold f
      rw [effect (combine (power (back l) p) (power l i.val)) g,Matrix.mul_assoc]
    rw [Matrix.sum_mul]
    have z := congrArg (fun B => (Wᴴ)^p * B) t
    rw [pow_add,Matrix.mul_assoc,← Matrix.mul_assoc ((Wᴴ)^p),
      ← conjTranspose_pow,(power l p).1,Matrix.one_mul,Matrix.mul_sum] at z
    simp only [Matrix.smul_mul,a,Matrix.mul_smul] at *
    simpa only [conjTranspose_pow] using z.symm

end LocalCycle

#print axioms LocalCycle.reduce
#print axioms LocalCycle.support

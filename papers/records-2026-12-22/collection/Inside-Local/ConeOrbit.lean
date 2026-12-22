import EveryPulse
noncomputable section
open Matrix QuietLift LocalMeter PathTime
namespace ConeOrbit
variable {F : Type*} [Fintype F] [DecidableEq F] {C : Prefix F}
  {W X : Sq F} {o : Vec F} {n k m : ℕ}

def act (U A : Sq F) := U * A * Uᴴ

structure Spread (C : Prefix F) (n : ℕ) (W : Sq F) : Prop where
  up : circuit C n W
  down : circuit C n Wᴴ
  linear : ∀ {k r : ℕ} (f : Fin r → Sq F) (c : Fin r → ℂ),
    (∀ i, C.near k (f i)) → C.near k (∑ i, c i • f i)

theorem more (h : C.near k X) (l : k ≤ m) : C.near m X := by
  induction l with
  | refl => exact h
  | step _ ih => exact C.grow ih

theorem power (h : legal W) (k : ℕ) : legal (W^k) := by
  induction k with
  | zero => simp [legal]
  | succ k ih => rw [pow_succ];exact combine ih h

theorem back (h : legal W) : legal Wᴴ := by
  unfold legal
  rw [conjTranspose_conjTranspose]
  exact ⟨h.2,h.1⟩

theorem fixed (h : W*o=o) (k : ℕ) : W^k * o = o := by
  induction k with
  | zero => simp
  | succ k ih => rw [pow_succ',Matrix.mul_assoc,ih,h]

theorem undo (h : legal W) (p : W*o=o) : Wᴴ*o=o := by
  conv_lhs => rhs;rw [← p]
  rw [← Matrix.mul_assoc,h.1,Matrix.one_mul]

theorem effect (h : legal W) (p : W*o=o) (X : Sq F) :
    act W X * o = W * (X*o) := by
  rw [act,Matrix.mul_assoc,undo h p,Matrix.mul_assoc]

omit [DecidableEq F] in
theorem compose (A B X : Sq F) : act A (act B X) = act (A*B) X := by
  simp only [act,conjTranspose_mul,Matrix.mul_assoc]

theorem radius (h : circuit C n W) (p : C.near 0 X) (k : ℕ) :
    C.near (k*n) (act (W^k) X) := by
  induction k with
  | zero => simpa [act] using p
  | succ k ih =>
    rw [pow_succ',← compose,Nat.succ_mul]
    exact (rangeBound h ih).2

theorem cancel (h : legal W) (p k : ℕ) :
    (Wᴴ)^p * W^k = if p ≤ k then W^(k-p) else (Wᴴ)^(p-k) := by
  split
  next l =>
    conv_lhs => rhs;rw [← Nat.add_sub_of_le l,pow_add]
    rw [← Matrix.mul_assoc,← conjTranspose_pow,(power h p).1,Matrix.one_mul]
  next l =>
    conv_lhs => lhs;rw [← Nat.sub_add_cancel (Nat.le_of_not_ge l),pow_add]
    rw [Matrix.mul_assoc,← conjTranspose_pow,← conjTranspose_pow,(power h k).1,Matrix.mul_one]

theorem shifted (h : Spread C n W) (u : C.near 0 X) (p k r : ℕ)
    (a : p ≤ k+r) (b : k ≤ p+r) :
    C.near (r*n) (act ((Wᴴ)^p * W^k) X) := by
  rw [cancel (rangeBound h.up u).1]
  split
  · exact more (radius h.up u _) (Nat.mul_le_mul_right _ (by omega))
  · exact more (radius h.down u _) (Nat.mul_le_mul_right _ (by omega))

theorem next (h : legal W) (p k : ℕ) :
    W * ((Wᴴ)^p * W^k) = (Wᴴ)^p * W^(k+1) := by
  have t : Commute W Wᴴ := by change W*Wᴴ=Wᴴ*W;rw [h.1,h.2]
  rw [← Matrix.mul_assoc,(t.pow_right p).eq,Matrix.mul_assoc,← pow_succ']

end ConeOrbit

#print axioms ConeOrbit.more
#print axioms ConeOrbit.power
#print axioms ConeOrbit.back
#print axioms ConeOrbit.fixed
#print axioms ConeOrbit.undo
#print axioms ConeOrbit.effect
#print axioms ConeOrbit.compose
#print axioms ConeOrbit.radius
#print axioms ConeOrbit.cancel
#print axioms ConeOrbit.shifted
#print axioms ConeOrbit.next

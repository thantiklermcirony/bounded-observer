import Bridge

/-! R95. Exact algebra inside the prepared charge and spin sectors. -/
namespace BO95.Finite
noncomputable section

def bank (A B J N slope k l : ℝ) :=
  J/2 * (k^2/A+l*(l+2)/B-4*N-slope*k)

def paired (A B J N slope k l : ℝ) :=
  bank A B J N slope k l + bank A B J N slope (-k) l + 4*N*J

theorem reduce (A B J N slope k l : ℝ) :
    paired A B J N slope k l = J*(k^2/A+l*(l+2)/B) := by
  unfold paired bank
  ring

open BO93.Pair in
theorem identified {A B : ℝ} (ha : 0 < A) (hb : 0 < B)
    (J N slope m : ℝ) (n l : ℕ) :
    m + paired A B J N slope (2*(n:ℝ)) l = mass (B/A) (J/B) m n l := by
  rw [reduce]
  unfold mass
  field_simp

theorem rectangle (A B J N slope : ℝ) :
    let e := paired A B J N slope
    e 2 0 + e 4 2 = e 4 0 + e 2 2 := by
  dsimp only
  simp only [reduce]
  ring

theorem readout {A B J m : ℝ} (ha : 0 < A) (hb : 0 < B)
    (hJ : 0 < J) (hm : 0 ≤ m) (N slope : ℝ) :
    let M := fun k l => m + paired A B J N slope k l
    (1/(M 2 0/M 4 0)-1)/(1/(M 2 0/M 2 2)-1) = 3*(B/A)/2 := by
  have h := BO95.Bridge.fromPair hm (div_pos hb ha) (div_pos hJ hb)
  rw [← identified ha hb J N slope m 1 0, ← identified ha hb J N slope m 2 0,
      ← identified ha hb J N slope m 1 2] at h
  norm_num only [Nat.cast_ofNat,Nat.cast_one,Nat.cast_zero,mul_one,show (2:ℝ)*2=4 by norm_num] at h
  exact h

#print axioms reduce
#print axioms identified
#print axioms rectangle
#print axioms readout
end
end BO95.Finite

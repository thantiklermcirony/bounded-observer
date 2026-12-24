import Calibration
namespace Read
noncomputable section

/- b, c are the two nuisance responses on SB and BB, respectively.
   f,k are the actual success probabilities for the sector labels. -/
def plus (f k b c : ℝ) :=
    (4/9)*(2*((1-k)+b+f+c)/4+c)/3
def minus (f b c : ℝ) :=
    (4/9)*((b+c)/2+2*(f+c)/2)/3
def errors (p m : ℝ) := 1 + 27/2*(p-m)

theorem exact_read (f k b c : ℝ) :
    errors (plus f k b c) (minus f b c) = (1-f)+(1-k) := by
  unfold errors plus minus
  ring

theorem both (f k b c : ℝ) (hf : f ≤ 1) (hk : k ≤ 1) :
    errors (plus f k b c) (minus f b c)=0 ↔ f=1 ∧ k=1 := by
  rw [exact_read]
  constructor
  · intro eq
    constructor <;> linarith
  · rintro ⟨rfl,rfl⟩
    norm_num

theorem compare (f k b c a w g : ℝ) :
    Calibration.loss (Calibration.left a g) (Calibration.right f g)
      (Calibration.cross f k a w) - errors (plus f k b c) (minus f b c)
        = 4*a+w/3 := by
  rw [Calibration.certificate,exact_read]
  ring

theorem contrast_cost (z pa pb ma mb : ℝ)
    (eq : z*((pa+pb)-(ma+mb)) = 27/2)
    (hp : pa+pb ≤ 1) (hm : 0 ≤ ma+mb) (hz : 0 ≤ z) :
    27/2 ≤ z := by
  nlinarith [mul_nonneg hz (show 0 ≤ 1-((pa+pb)-(ma+mb)) by linarith)]

theorem finite (p m p' m' e : ℝ) (hp : |p'-p| ≤ e) (hm : |m'-m| ≤ e) :
    |errors p' m'-errors p m| ≤ 27*e := by
  obtain ⟨hp1,hp2⟩ := abs_le.mp hp
  obtain ⟨hm1,hm2⟩ := abs_le.mp hm
  unfold errors
  exact abs_le.mpr ⟨by linarith,by linarith⟩

end
end Read
#print axioms Read.exact_read
#print axioms Read.both
#print axioms Read.compare
#print axioms Read.contrast_cost
#print axioms Read.finite

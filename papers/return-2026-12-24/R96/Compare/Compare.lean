import Lines
namespace BO96.Compare
noncomputable section

def read (a b c d x : ℝ) := (a*x+b)/(c*x+d)

theorem diff {a b c d x y : ℝ} (hx : c*x+d ≠ 0) (hy : c*y+d ≠ 0) :
    read a b c d x-read a b c d y =
    (a*d-b*c)*(x-y)/((c*x+d)*(c*y+d)) := by
  unfold read
  rw [div_sub_div _ _ hx hy]
  congr 1
  ring

def cr (x y z t : ℝ) := ((x-y)*(z-t))/((x-z)*(y-t))

theorem unchanged {a b c d x y z t : ℝ} (h : a*d-b*c ≠ 0)
    (hx : c*x+d ≠ 0) (hy : c*y+d ≠ 0)
    (hz : c*z+d ≠ 0) (ht : c*t+d ≠ 0) :
    cr (read a b c d x) (read a b c d y) (read a b c d z) (read a b c d t) =
    cr x y z t := by
  unfold cr
  rw [diff hx hy, diff hz ht, diff hx hz, diff hy ht]
  generalize ha : a*d-b*c = A at *
  generalize hu : c*x+d = U at *
  generalize hv : c*y+d = V at *
  generalize hw : c*z+d = W at *
  generalize hs : c*t+d = S at *
  rw [div_mul_div_comm, div_mul_div_comm, div_div_div_comm,
      show U*V*(W*S) = U*W*(V*S) by ring, div_self (by exact mul_ne_zero (mul_ne_zero hx hz) (mul_ne_zero hy ht)), div_one]
  rw [show A*(x-y)*(A*(z-t))=A^2*((x-y)*(z-t)) by ring,
      show A*(x-z)*(A*(y-t))=A^2*((x-z)*(y-t)) by ring,
      mul_div_mul_left _ _ (pow_ne_zero 2 h)]

theorem rectangle (x A B : ℝ) :
    cr x (x-A) (x-B) (x-A-B) = (A/B)^2 := by
  unfold cr
  rw [show x-(x-A)=A by ring, show x-(x-B)=B by ring,
      show x-B-(x-A-B)=A by ring, show x-A-(x-A-B)=B by ring,
      div_pow, sq, sq]

theorem both {a b c d x G A B K g : ℝ}
    (h : a*d-b*c ≠ 0) (hx : c*x+d ≠ 0)
    (hy : c*(x-A)+d ≠ 0) (hz : c*(x-B)+d ≠ 0)
    (ht : c*(x-A-B)+d ≠ 0)
    (hg : g > 0) (hk : K > 0) (hb : B > 0)
    {F L : ℝ} (hf : 0 < F) (hl : 0 < L) (hfg : F < G) (hlg : L < G)
    (hA : G^2-F^2 = K*A) (hB : G^2-L^2 = K*B) :
    let ratio := fun s : ℝ => (1/(g/(g+(G-s)/2))-1)*(1/(g/(g+(G+s)/2))-1)
    cr (read a b c d x) (read a b c d (x-A))
       (read a b c d (x-B)) (read a b c d (x-A-B)) = (ratio F/ratio L)^2 := by
  have h₁ := (BO96.Lines.pairedLines hg hf hfg).2
  have h₂ := (BO96.Lines.pairedLines hg hl hlg).2
  dsimp only
  rw [unchanged h hx hy hz ht, rectangle, h₁, h₂, hA, hB]
  field_simp

#print axioms diff
#print axioms unchanged
#print axioms rectangle
#print axioms both
end
end BO96.Compare

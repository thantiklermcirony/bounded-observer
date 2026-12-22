import Gain
import OneBit
namespace Wire

theorem guard {m c s : ℝ} (p : 0≤ m) (h : 1/8 ≤ m^2-1)
    (u : c^2+s^2=1) : Gain.All m 1 c s (Real.sqrt 34) := by
  have k : 1≤Real.sqrt 34 := (Real.le_sqrt (by norm_num) (by norm_num)).mpr (by norm_num)
  rw [Gain.sharp p k u,Real.sq_sqrt (by norm_num)]
  have z : -1 ≤ c := by nlinarith [sq_nonneg s]
  linarith

theorem lattice (r : ℝ) (h : 2≤r) :
    1/8 ≤ ((r+1)/(2*Real.sqrt r))^2-1 := by
  have p : 0<r := by linarith
  rw [div_pow,mul_pow,Real.sq_sqrt p.le]
  field_simp
  nlinarith

theorem constant {x y : ℝ} (h : Real.sqrt y ≤ Real.sqrt 34 * Real.sqrt x)
    (px : 0≤x) (py : 0≤y) : y ≤ 34*x := by
  have a := pow_le_pow_left₀ (Real.sqrt_nonneg _) h 2
  rwa [mul_pow,Real.sq_sqrt py,Real.sq_sqrt px,Real.sq_sqrt (by norm_num)] at a

theorem majority :
    ((462*9^5+330*9^4+165*9^3+55*9^2+11*9+1:ℝ)/10^11) < 3/10000 := by norm_num

theorem distinguish {m e x y : ℝ} (mass : m ≤ 1/200) (error : e≤3/10000)
    (reference : x ≤ 1-(1-m)^2+e)
    (shifted : 8/9-Real.sqrt (1-(1-m)^2)-e ≤ y) :
    x ≤ 103/10000 ∧ 78/100<y ∧ 34*x<y := by
  have h := OneBit.loss (m:=m)
  have small : Real.sqrt (1-(1-m)^2) ≤ 1/10 :=
    Real.sqrt_le_iff.mpr ⟨by norm_num, by nlinarith⟩
  exact ⟨by linarith,by linarith,by linarith⟩

theorem lift {n k : ℕ} {r e : ℝ} (gap : 0<r) (ep : 0<e)
    (big : (k : ℝ)/(r^2*e) ≤ n) (pn : 0<n) :
    (k : ℝ)/(n*r^2) ≤ e := by
  have a := (div_le_iff₀ (by positivity : 0<r^2*e)).mp big
  apply (div_le_iff₀ (by positivity)).mpr
  linarith

end Wire

#print axioms Wire.guard
#print axioms Wire.lattice
#print axioms Wire.constant
#print axioms Wire.majority
#print axioms Wire.distinguish
#print axioms Wire.lift

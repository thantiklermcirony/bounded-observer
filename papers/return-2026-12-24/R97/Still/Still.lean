import Lines

namespace BO97.Still

theorem contrast (a b d x : ℝ) :
    (a+b*((1+d/x)/2))-(a+b*((1-d/x)/2))=b*d/x := by ring

theorem width {b d G F : ℝ} (hb : b ≠ 0) (hd : 0 < d) (hg : 0 < G) (hf : 0 < F) :
    (b*d/G)/(b*d/F)=F/G := by field_simp

theorem shape {m G F e : ℝ} (hm : 0 < m) (hg : 0 < G) (hf : 0 < F) (hlt : F < G)
    (he : e=F/G) :
    (1/(m/(m+(G-F)/2))-1) = (G/(2*m))*(1-e) ∧
    (1/(m/(m+(G+F)/2))-1) = (G/(2*m))*(1+e) := by
  have dm : 0 < m+(G-F)/2 := by linarith
  have dp : 0 < m+(G+F)/2 := by linarith
  rw [he]
  constructor <;> field_simp <;> ring

theorem orderedRatios {G F L K A B : ℝ} (hg : 0 < G)
    (hk : 0 < K) (hb : 0 < B)
    (hA : G^2-F^2=K*A) (hB : G^2-L^2=K*B) :
    (1-(F/G)^2)/(1-(L/G)^2)=A/B := by
  have re (y : ℝ) : 1-(y/G)^2=(G^2-y^2)/G^2 := by field_simp
  rw [re, re, hA, hB]
  field_simp

theorem normalizedDrift {x y p q : ℝ} (hy : y < x)
    (hp : 0 < 1+p*x) (hq : 0 < 1+q*x)
    (h : (1+p*y)/(1+p*x)=(1+q*y)/(1+q*x)) : p=q := by
  have diff : (x-y)*(p-q)=0 := by
    linear_combination -((div_eq_div_iff hp.ne' hq.ne').mp h)
  exact sub_eq_zero.mp ((mul_eq_zero.mp diff).resolve_left (sub_ne_zero.mpr hy.ne'))

#print axioms contrast
#print axioms width
#print axioms shape
#print axioms orderedRatios
#print axioms normalizedDrift
end BO97.Still

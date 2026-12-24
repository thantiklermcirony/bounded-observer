import Mathlib
namespace BO97.Bank
noncomputable section

def changed (N D h : ℝ) := (N-1)*(N*(D-4)-h)
def unchanged (N e h : ℝ) := 4*N^2-e+N*h

theorem split (N D e h : ℝ) :
    changed N D h + unchanged N e h = D*N*(N-1)+4*N-e+h := by
  unfold changed unchanged
  ring

theorem complexBank {N k m : ℝ} (hm : 3*m=2*N+3*k) :
    (N-1)*(3*m+6*(N-m)) = changed N 8 (3*k) := by
  unfold changed
  linear_combination -(N-1)*hm

theorem trade (N D e h : ℝ) :
    (N-1)*(unchanged N e h - unchanged N e (-h)) =
    N*(changed N D (-h) - changed N D h) := by
  unfold unchanged changed
  ring

theorem fraction {N D h : ℝ} (hn : 1 < N) (hd : 4 < D) :
    changed N D h / (changed N D h + changed N D (-h)) =
    1/2-h/(2*N*(D-4)) := by
  have hn' : 0 < N := by linarith
  have ha : 0 < N-1 := by linarith
  have hb : 0 < D-4 := by linarith
  rw [show changed N D h + changed N D (-h)=2*(N-1)*N*(D-4) by unfold changed; ring]
  unfold changed
  field_simp

theorem bias {x y a b : ℝ} (hx : 0 < x) (hy : 0 < y) (ha : 0 < a) (hb : 0 < b) :
    (a*x/(b*y))/(a*y/(b*x)) = (x/y)^2 := by field_simp

theorem fixed {N D h : ℝ} (hn : 1 < N) :
    changed N D h=changed N D (-h) ↔ h=0 := by
  unfold changed
  rw [mul_right_inj' (by linarith : N-1 ≠ 0)]
  constructor <;> intro e <;> linarith

theorem branchZero (N k : ℝ) :
    6*(N-(2*N/3+k))=0 ↔ k=N/3 := by constructor <;> intro h <;> linarith

theorem gainCancel {p q e f x y u v : ℝ} (hp : 0 < p) (hq : 0 < q)
    (he : 0 < e) (hf : 0 < f) (hy : 0 < y) (hu : 0 < u) :
    (p*e*x*(q*f*v))/(p*f*y*(q*e*u)) = x*v/(y*u) := by field_simp

#print axioms branchZero
#print axioms gainCancel
#print axioms split
#print axioms complexBank
#print axioms trade
#print axioms fraction
#print axioms bias
#print axioms fixed
end
end BO97.Bank

import SharedLaw
noncomputable section
namespace Fork

def linear (v : ℝ) := v*(1+v^2)/(1+3*v^2)
def cubic (v : ℝ) := -2*v^3/(1+3*v^2)
def rho (v : ℝ) := (1-v^2)/(1+3*v^2)
def predict (v x y z : ℝ) := linear v*(x+y)+(linear v + cubic v*x*y)*z
def gain (v p : ℝ) := v*(1-p+rho v*p)

theorem contrast (v : ℝ) :
    linear v - cubic v = v ∧ linear v + cubic v = v*rho v := by
  unfold linear cubic rho
  constructor <;> field_simp <;> ring

theorem response {v : ℝ} (h : 0 < v) (k : v < 1) :
    let z := (1+v)/(1-v)
    predict v 1 1 1 = Junction.response (z^3) ∧
    predict v 1 1 (-1) = v ∧ cubic v < 0 := by
  obtain ⟨e,l⟩ := Junction.equalThree h k
  have c := (contrast v).1
  have d : Junction.response ((1+v)/(1-v)) = v := by
    have u : 0 < 1-v := by linarith
    unfold Junction.response
    field_simp
    ring
  change (Junction.response (((1+v)/(1-v))^3)-3*Junction.response ((1+v)/(1-v)))/4 =
    cubic v at e
  rw [d] at e
  refine ⟨?_,?_,l⟩ <;> unfold predict <;> linarith

theorem symmetric (v x y z : ℝ) :
    predict v (-x) (-y) (-z) = -predict v x y z ∧
    predict v y z x = predict v x y z ∧ predict v y x z = predict v x y z := by
  unfold predict
  refine ⟨?_,?_,?_⟩ <;> ring

def redraw (v p z : ℝ) :=
  (1-p)/2 * (predict v 1 (-1) z + predict v (-1) 1 z) +
    p/2 * (predict v 1 1 z + predict v (-1) (-1) z)

theorem update (v p z : ℝ) : redraw v p z = gain v p * z := by
  obtain ⟨c,d⟩ := contrast v
  unfold redraw gain predict
  linear_combination (1-p)*z*c+p*z*d

def sweep (v p z : ℝ) : ℕ → ℝ
| 0 => z
| k+1 => redraw v p (sweep v p z k)

theorem passage (v p z : ℝ) (k : ℕ) : sweep v p z k = gain v p ^ k * z := by
  induction k with
  | zero => simp [sweep]
  | succ k ih => rw [sweep,update,ih,pow_succ]; ring

def project (v : ℝ) : ℕ → ℝ
| 0 => 1
| k+1 => (redraw v 1 (project v k) - redraw v 0 (project v k))/2

theorem parity (v : ℝ) (d : ℕ) : project v d = (cubic v)^d := by
  induction d with
  | zero => simp [project]
  | succ k ih =>
    rw [project,ih,update,update,pow_succ]
    obtain ⟨m,n⟩ := contrast v
    unfold gain
    linear_combination (cubic v ^ k / 2) * (m-n)

end Fork

#print axioms Fork.contrast
#print axioms Fork.response
#print axioms Fork.symmetric
#print axioms Fork.update
#print axioms Fork.passage
#print axioms Fork.parity

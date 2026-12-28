import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-! R351. Sign-only quarter clock in real coordinates.
The algebraic word identities need no commutation of the two gates.
The signal uses the physical port and an initially blank three-way pointer. -/

namespace Clock351
noncomputable section

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
variable (Q F : E →ₗᵢ[ℝ] E)

def J := Q.comp Q
def W := (J Q).comp (F.comp (Q.comp (F.comp (J Q))))
def A := (J Q).comp (F.comp ((J Q).comp (F.comp (J Q))))

theorem W_apply (x : E) : W Q F x = J Q (F (Q (F (J Q x)))) := rfl

theorem A_apply (x : E) : A Q F x = J Q (F (J Q (F (J Q x)))) := rfl

theorem quarter (hq : ∀ x, Q x + Q (J Q x) = x + J Q x) (x : E) :
    J Q (J Q x) = x := by
  have h : J Q x + J Q (J Q x) = Q x + Q (J Q x) := by
    have p := congrArg Q (hq x)
    rw [map_add,map_add] at p
    exact p
  rw [hq x,add_comm x] at h
  exact add_left_cancel h

theorem square (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x) (x : E) :
    W Q F (W Q F x) = A Q F x := by
  simp only [W_apply,A_apply,hj,hf]
  rfl

theorem fourth (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x) (x : E) :
    W Q F (W Q F (W Q F (W Q F x))) = x := by
  rw [square Q F hj hf, square Q F hj hf]
  simp only [A_apply,hj,hf]

/-- The quarter-clock relation rules out a -1 mode of Q. Fourth order alone
    would not suffice. Conjugation by J F transports it to W. -/
theorem symmetric (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    (hq : ∀ x, Q x + Q (J Q x) = x + J Q x) (x : E) :
    W Q F x + W Q F (W Q F (W Q F x)) = x + A Q F x := by
  rw [square Q F hj hf x]
  have p := congrArg (fun y => J Q (F y)) (hq (F (J Q x)))
  simp only [map_add,hf,hj] at p
  simp only [W_apply,A_apply,hj,hf]
  exact p

theorem third_return (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    (hq : ∀ x, Q x + Q (J Q x) = x + J Q x) {e : E} (he : ‖e‖ = 1) :
    inner ℝ e (W Q F (W Q F (W Q F e))) = (1 + inner ℝ e (A Q F e))/2 := by
  have p := congrArg (inner ℝ e) (symmetric Q F hj hf hq e)
  rw [inner_add_right,inner_add_right,real_inner_self_eq_norm_sq,he] at p
  have q := (W Q F).inner_map_map e (W Q F (W Q F (W Q F e)))
  rw [fourth Q F hj hf, real_inner_comm] at q
  linarith


def P (e x : E) := inner ℝ e x • e

theorem outside {e x : E} (h : inner ℝ e x = 0) : P e x = 0 := by
  rw [P,h,zero_smul]

theorem inside {e x : E} (he : ‖e‖ = 1) (hx : ‖x‖ = 1)
    (h : inner ℝ e x = 1 ∨ inner ℝ e x = -1) : P e x = x := by
  rcases h with one | neg
  · rw [P,one,one_smul]
    apply sub_eq_zero.mp
    apply norm_eq_zero.mp
    apply sq_eq_zero_iff.mp
    rw [norm_sub_sq_real,he,hx,one]
    norm_num
  · rw [P,neg,neg_one_smul]
    suffices e + x = 0 from neg_eq_of_add_eq_zero_right this
    apply norm_eq_zero.mp
    apply sq_eq_zero_iff.mp
    rw [norm_add_sq_real,he,hx,neg]
    norm_num

def step (z : E × E × E) := (W Q F z.1,W Q F z.2.1,W Q F z.2.2)

def swap01 (e : E) (z : E × E × E) :=
  (z.1 - P e z.1 + P e z.2.1, z.2.1 - P e z.2.1 + P e z.1, z.2.2)

def swap12 (e : E) (z : E × E × E) :=
  (z.1, z.2.1 - P e z.2.1 + P e z.2.2, z.2.2 - P e z.2.2 + P e z.2.1)

def trit (e : E) :=
  step Q F (swap12 e (step Q F (swap01 e (step Q F (step Q F (e,0,0))))))

theorem P_zero (e : E) : P e 0 = 0 := outside (inner_zero_right _)


theorem label0 (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    {e : E} (first : P e (W Q F (W Q F e)) = 0) :
    trit Q F e = (e,0,0) := by
  simp only [trit,step,swap01,swap12,map_zero,P_zero,first,sub_zero,add_zero,
    fourth Q F hj hf]

theorem label1 (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    {e : E} (first : P e (W Q F (W Q F e)) = W Q F (W Q F e))
    (second : P e (W Q F (W Q F (W Q F e))) = 0) :
    trit Q F e = (0,e,0) := by
  simp only [trit,step,swap01,swap12,map_zero,P_zero,first,second,sub_zero,sub_self,
    add_zero,zero_add,fourth Q F hj hf]

theorem label2 (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    {e : E} (first : P e (W Q F (W Q F e)) = W Q F (W Q F e))
    (second : P e (W Q F (W Q F (W Q F e))) = W Q F (W Q F (W Q F e))) :
    trit Q F e = (0,0,e) := by
  simp only [trit,step,swap01,swap12,map_zero,P_zero,first,second,sub_self,
    add_zero,zero_add,fourth Q F hj hf]

theorem path (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    {e : E} (c : inner ℝ e (A Q F e) = 0) :
    trit Q F e = (e,0,0) := by
  apply label0 Q F hj hf
  rw [square Q F hj hf]
  exact outside c

theorem star (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    (hq : ∀ x, Q x + Q (J Q x) = x + J Q x) {e : E} (he : ‖e‖ = 1)
    (c : inner ℝ e (A Q F e) = -1) :
    trit Q F e = (0,e,0) := by
  apply label1 Q F hj hf
  · rw [square Q F hj hf]
    exact inside he (by rw [LinearIsometry.norm_map,he]) (Or.inr c)
  · apply outside
    rw [third_return Q F hj hf hq he,c]
    norm_num

theorem triangle (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    (hq : ∀ x, Q x + Q (J Q x) = x + J Q x) {e : E} (he : ‖e‖ = 1)
    (c : inner ℝ e (A Q F e) = 1) :
    trit Q F e = (0,0,e) := by
  apply label2 Q F hj hf
  · rw [square Q F hj hf]
    exact inside he (by rw [LinearIsometry.norm_map,he]) (Or.inl c)
  · apply inside he (by simp only [LinearIsometry.norm_map,he])
    left
    rw [third_return Q F hj hf hq he,c]
    norm_num

/-- Arithmetic only. The split-time restrictions require separate justification
    for the particular allowed gates and decision procedures under study. -/
theorem split_bound {N t s : ℕ} (first : t = 6 ∨ N - t = 6)
    (middle : t + 5 ≤ s) (last : s + 5 ≤ N) : 16 ≤ N := by omega


theorem shift (L : E →ₗᵢ[ℝ] E) (hl : ∀ x, L (L x) = x) (x y : E) :
    inner ℝ x (L y) = inner ℝ (L x) y := by
  rw [← L.inner_map_map x (L y),hl]

/-- Only the return port e and the two sites f,g where the signs are changed
    enter. The incidence inner products are a,b,d in the half-period convention. -/
theorem marked (hj : ∀ x, J Q (J Q x) = x) (hf : ∀ x, F (F x) = x)
    {e f g : E} (flip : ∀ x, F x = x - (2 : ℝ) • (P f x + P g x))
    (ef : inner ℝ e f = 0) (eg : inner ℝ e g = 0)
    (ee : inner ℝ e (J Q e) = 0) (ff : inner ℝ f (J Q f) = 0)
    (gg : inner ℝ g (J Q g) = 0)
    {a b d : ℝ} (fe : inner ℝ f (J Q e) = -a/2) (ge : inner ℝ g (J Q e) = -b/2)
    (fg : inner ℝ f (J Q g) = -d/2) :
    inner ℝ e (A Q F e) = -(a*b*d) := by
  have gf : inner ℝ g (J Q f) = -d/2 := by rw [shift _ hj,real_inner_comm,fg]
  have je : inner ℝ (J Q e) e = 0 := by rw [real_inner_comm,ee]
  have fe0 : inner ℝ f e = 0 := by rw [real_inner_comm,ef]
  have ge0 : inner ℝ g e = 0 := by rw [real_inner_comm,eg]
  rw [A_apply,shift _ hj,shift _ hf,flip]
  simp only [P,fe,ge,map_sub,map_add,map_smul,hj,inner_sub_left,inner_sub_right,
    inner_add_left,inner_add_right,real_inner_smul_left,real_inner_smul_right,
    LinearIsometry.inner_map_map,ef,eg,je,ff,gg,fg,gf,fe0,ge0]
  ring


theorem flip_twice {f g : E} (hf : ‖f‖ = 1) (hg : ‖g‖ = 1) (fg : inner ℝ f g = 0)
    (flip : ∀ x, F x = x - (2 : ℝ) • (P f x + P g x)) (x : E) : F (F x) = x := by
  have gf : inner ℝ g f = 0 := by rw [real_inner_comm,fg]
  have pf : P f (F x) = - P f x := by
    have s : inner ℝ f (F x) = -inner ℝ f x := by
      rw [flip]
      simp only [P,inner_sub_right,inner_add_right,real_inner_smul_right,
        real_inner_self_eq_norm_sq,hf,fg]
      ring
    rw [P,s,neg_smul,P]
  have pg : P g (F x) = - P g x := by
    have s : inner ℝ g (F x) = -inner ℝ g x := by
      rw [flip]
      simp only [P,inner_sub_right,inner_add_right,real_inner_smul_right,
        real_inner_self_eq_norm_sq,hg,gf]
      ring
    rw [P,s,neg_smul,P]
  rw [flip,pf,pg,flip,← neg_add,smul_neg,sub_neg_eq_add,sub_add_cancel]

/-- Every allowed incidence product gives the corresponding output, with the
    signal exactly restored. Paths, stars and triangles have products 0,1,-1. -/
theorem classify (hq : ∀ x, Q x + Q (J Q x) = x + J Q x)
    {e f g : E} (he : ‖e‖ = 1) (hf : ‖f‖ = 1) (hg : ‖g‖ = 1)
    (ef : inner ℝ e f = 0) (eg : inner ℝ e g = 0) (orth : inner ℝ f g = 0)
    (flip : ∀ x, F x = x - (2 : ℝ) • (P f x + P g x))
    (ee : inner ℝ e (J Q e) = 0) (ff : inner ℝ f (J Q f) = 0)
    (gg : inner ℝ g (J Q g) = 0)
    {a b d : ℝ} (fe : inner ℝ f (J Q e) = -a/2) (ge : inner ℝ g (J Q e) = -b/2)
    (fg : inner ℝ f (J Q g) = -d/2) :
    (a*b*d = 0 → trit Q F e = (e,0,0)) ∧
    (a*b*d = 1 → trit Q F e = (0,e,0)) ∧
    (a*b*d = -1 → trit Q F e = (0,0,e)) := by
  have hj := quarter Q hq
  have h := flip_twice F hf hg orth flip
  have c := marked Q F hj h flip ef eg ee ff gg fe ge fg
  refine ⟨fun z => path Q F hj h ?_,fun s => star Q F hj h hq he ?_,
    fun t => triangle Q F hj h hq he ?_⟩
  · rw [c,z,neg_zero]
  · rw [c,s]
  · rw [c,t,neg_neg]

end
end Clock351
#print axioms Clock351.W_apply
#print axioms Clock351.A_apply
#print axioms Clock351.quarter
#print axioms Clock351.square
#print axioms Clock351.fourth
#print axioms Clock351.symmetric
#print axioms Clock351.third_return
#print axioms Clock351.outside
#print axioms Clock351.inside
#print axioms Clock351.P_zero
#print axioms Clock351.label0
#print axioms Clock351.label1
#print axioms Clock351.label2
#print axioms Clock351.path
#print axioms Clock351.star
#print axioms Clock351.triangle
#print axioms Clock351.split_bound
#print axioms Clock351.shift
#print axioms Clock351.marked
#print axioms Clock351.flip_twice
#print axioms Clock351.classify

import Mathlib.Basic.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.LinearCombination

namespace Mirror

theorem kick (j L p q v : ℝ) (energy : j*p+L*q=v*(p+q)) :
    (j-v)*p=(v-L)*q := by linarith

theorem attainable (j L v h : ℝ) (lo : L<v) (hi : v<j) (size : 0<h) :
    ∃ p q : ℝ, 0<p ∧ 0<q ∧ p+q=h ∧ j*p+L*q=v*h := by
  have h₁ := sub_pos.mpr lo
  have h₂ := sub_pos.mpr hi
  have h₃ := sub_pos.mpr (lt_trans lo hi)
  refine ⟨h*(v-L)/(j-L),h*(j-v)/(j-L),by positivity,by positivity,?_,?_⟩
  · field_simp
    ring
  · field_simp
    ring

theorem factor (a b c d : ℝ) : (a*c)*(b*d)=(a*d)*(b*c) := by ring

def residual (p q r s L j : ℝ) : ℝ :=
  (j-p)*(j-q)*((r-L)*(s-L))-(j-r)*(j-s)*((p-L)*(q-L))

theorem test (p q r s L j a b c d : ℝ)
    (ac : j-p=(p-L)*(a*c)) (bd : j-q=(q-L)*(b*d))
    (ad : j-r=(r-L)*(a*d)) (bc : j-s=(s-L)*(b*c)) :
    residual p q r s L j=0 := by
  unfold residual
  rw [ac, bd, ad, bc]
  ring

theorem interpolate (p q r s L C R : ℝ) :
    (r-p)*(q-r)*(r-L)*(s-L)*((C-L)*(R-L)*(R-C)) =
      (r-L)*(C-r)*(C-L)*residual p q r s L R -
      (r-L)*(R-r)*(R-L)*residual p q r s L C := by
  unfold residual
  ring

theorem twoFail (p q r s L C R : ℝ)
    (lo : L<p) (a : p<r) (b : r<q) (mid : L<s) (hi : q<C) (sep : C<R)
    (c0 : residual p q r s L C=0) (r0 : residual p q r s L R=0) : False := by
  have h := interpolate p q r s L C R
  rw [c0,r0,mul_zero,mul_zero,sub_zero] at h
  have ra := sub_pos.mpr a
  have qb := sub_pos.mpr b
  have rl : 0<r-L := by linarith
  have sl := sub_pos.mpr mid
  have cl : 0<C-L := by linarith
  have rl' : 0<R-L := by linarith
  have rc := sub_pos.mpr sep
  exact (ne_of_gt (by positivity)) h

theorem onePair (p q r s L C R : ℝ)
    (lo : L<p) (a : p<r) (b : r<q) (mid : L<s) (hi : q<C) (sep : C<R)
    (fit : ∀ j : ℝ, j=C ∨ j=R → ∃ x y z w : ℝ,
        j-p=(p-L)*(x*z) ∧ j-q=(q-L)*(y*w) ∧
        j-r=(r-L)*(x*w) ∧ j-s=(s-L)*(y*z)) : False := by
  apply twoFail p q r s L C R lo a b mid hi sep
  · obtain ⟨x,y,z,w,h,i,k,l⟩ := fit C (Or.inl rfl)
    exact test _ _ _ _ _ _ _ _ _ _ h i k l
  · obtain ⟨x,y,z,w,h,i,k,l⟩ := fit R (Or.inr rfl)
    exact test _ _ _ _ _ _ _ _ _ _ h i k l

theorem floor (d a b e x y : ℝ) (h : d=a*x-b*y)
    (ha : 0≤a) (hb : 0≤b) (hx : |x|≤e) (hy : |y|≤e) :
    d≤(a+b)*e := by
  linarith [mul_le_mul_of_nonneg_left (abs_le.mp hx).2 ha,
    mul_le_mul_of_nonneg_left (abs_le.mp hy).1 hb]

theorem rectangle {ι κ : Type} (S : ι → κ → ℝ) (i : ι) (k : κ)
    (pos : 0 < S i k)
    (minor : ∀ a b, S a b * S i k = S a k * S i b) :
    ∃ u : ι → ℝ, ∃ v : κ → ℝ, ∀ a b, S a b = u a * v b := by
  refine ⟨fun a => S a k, fun b => S i b / S i k, ?_⟩
  intro a b
  rw [← mul_div_assoc]
  exact (eq_div_iff pos.ne').mpr (minor a b)

theorem chord (a b f g A B K : ℝ)
    (left : (a-A)*(f-B)=K) (right : (b-A)*(g-B)=K) :
    (f-g)*((a-A)*(b-A))=K*(b-a) := by
  linear_combination (b-A)*left - (a-A)*right

theorem shell (a b f g A B K : ℝ)
    (left : (a-A)*(f-B)=K) (right : (b-A)*(g-B)=K)
    (hx : 0 < a-A) (hy : 0 < b-A) (hab : a<b) :
    (f-g)/(b-a) = (K/(a-A))*(1/(b-A)) := by
  have hd := sub_pos.mpr hab
  have t := chord a b f g A B K left right
  field_simp
  linarith

theorem anchorError (n d y ε c : ℝ) (low : 0<c) (den : c≤|d|)
    (bound : |d*y-n|≤ε) : c*|y-n/d|≤ε := by
  have nz : d≠0 := ne_of_apply_ne abs (by rw [abs_zero]; linarith)
  calc
    _ ≤ |d| * |y-n/d| := mul_le_mul_of_nonneg_right den (abs_nonneg _)
    _ = |d*y-n| := by rw [← abs_mul, mul_sub, mul_div_cancel₀ _ nz]
    _ ≤ ε := bound

/-- Oriented area of three points on the energy graph in the two signal coordinates. -/
def area (a b c u v w : ℝ) := (b-a)*(w-u)-(c-a)*(v-u)

/-- The cross product of the four directed gains, cleared of their denominators. -/
def loop (a b c d u v w z : ℝ) :=
  (u-w)*(v-z)*(d-a)*(c-b)-(u-z)*(v-w)*(c-a)*(d-b)

/-- The two parameters solve the two linear intercept equations. -/
theorem fit (a b c u v w : ℝ) (nz : area a b c u v w ≠ 0) :
    ∃ A B : ℝ, (b-A)*(v-B)=(a-A)*(u-B) ∧ (c-A)*(w-B)=(a-A)*(u-B) := by
  refine ⟨((b-a)*(c*w-a*u)-(c-a)*(b*v-a*u))/area a b c u v w,
    ((b*v-a*u)*(w-u)-(c*w-a*u)*(v-u))/area a b c u v w, ?_, ?_⟩
  · field_simp
    unfold area
    ring
  · field_simp
    unfold area
    ring

theorem identity (a b c d u v w z A B : ℝ)
    (h : (b-A)*(v-B)=(a-A)*(u-B)) (k : (c-A)*(w-B)=(a-A)*(u-B)) :
    area a b c u v w * ((d-A)*(z-B)-(a-A)*(u-B)) =
      -loop a b c d u v w z := by
  unfold area loop
  linear_combination -((c-a)*(z-u)-(d-a)*(w-u))*h + ((b-a)*(z-u)-(d-a)*(v-u))*k

/-- Three anchors and one test for each other state. No smoothness. -/
theorem recover {ι : Type} (X Y : ι → ℝ) (a b c : ι)
    (nz : area (X a) (X b) (X c) (Y a) (Y b) (Y c) ≠ 0)
    (comparisons : ∀ i, loop (X a) (X b) (X c) (X i) (Y a) (Y b) (Y c) (Y i)=0) :
    ∃ A B K : ℝ, ∀ i, (X i-A)*(Y i-B)=K := by
  obtain ⟨A,B,h,k⟩ := fit _ _ _ _ _ _ nz
  refine ⟨A,B,(X a-A)*(Y a-B),fun i => ?_⟩
  have t := identity _ _ _ (X i) _ _ _ (Y i) A B h k
  rw [comparisons i, neg_zero] at t
  exact sub_eq_zero.mp ((mul_eq_zero.mp t).resolve_left nz)

theorem positiveBranch (a b c u v w A B m n : ℝ) (ab : a<b) (bc : b<c)
    (ord : n<m) (pos : 0<n)
    (first : u-v=m*(b-a)) (second : v-w=n*(c-b))
    (h : (b-A)*(v-B)=(a-A)*(u-B)) (k : (c-A)*(w-B)=(b-A)*(v-B)) :
    0 < a-A ∧ 0 < (a-A)*(u-B) := by
  have ih : (b-a)*((v-B)-m*(a-A))=0 := by
    linear_combination h + (a-A)*first
  have ik : (c-b)*((v-B)-n*(c-A))=0 := by
    linear_combination k + (c-A)*second
  have hi := sub_eq_zero.mp ((mul_eq_zero.mp ih).resolve_left (sub_pos.mpr ab).ne')
  have hk := sub_eq_zero.mp ((mul_eq_zero.mp ik).resolve_left (sub_pos.mpr bc).ne')
  have t : 0<(m-n)*(a-A) := by
    nlinarith [mul_pos pos (sub_pos.mpr (lt_trans ab bc))]
  have ha := pos_of_mul_pos_right t (sub_pos.mpr ord).le
  have hp : 0 < u-B := by nlinarith [mul_pos (lt_trans pos ord) (sub_pos.mpr ab), mul_pos (lt_trans pos ord) ha]
  exact ⟨ha,mul_pos ha hp⟩

/-- Energy graph in conventional coordinates, keeping both translations. -/
theorem expandShell (E P L R A B K : ℝ) (h : (E-L*P-A)*(E-R*P-B)=K) :
    (E - (A+B)/2 - (R+L)/2*P)^2 = K + ((R-L)/2*P+(B-A)/2)^2 := by
  linear_combination h

theorem energyLaw {ι : Type} (P E : ι → ℝ) (L R : ℝ)
    (a b c : ι)
    (X Y : ι → ℝ)
    (incoming : ∀ i, X i=E i-L*P i) (outgoing : ∀ i, Y i=E i-R*P i)
    (nz : area (X a) (X b) (X c) (Y a) (Y b) (Y c) ≠ 0)
    (comparisons : ∀ i, loop (X a) (X b) (X c) (X i) (Y a) (Y b) (Y c) (Y i)=0) :
    ∃ A B K : ℝ, ∀ i,
      (E i - (A+B)/2 - (R+L)/2*P i)^2 = K + ((R-L)/2*P i+(B-A)/2)^2 := by
  obtain ⟨A,B,K,h⟩ := recover X Y a b c nz comparisons
  refine ⟨A,B,K,fun i => expandShell _ _ _ _ _ _ _ ?_⟩
  rw [← incoming, ← outgoing]
  exact h i

/-- The first derivative of the shell fixes both phase factors. -/
theorem phase (x y v L R : ℝ) (tangent : (v-L)*y=x*(R-v)) :
    (R-v)*(x+y)=(R-L)*y ∧ (v-L)*(x+y)=(R-L)*x := by
  constructor
  · linear_combination -tangent
  · linear_combination tangent

structure Impact (L R u v e f : ℝ) where
  p : ℝ
  q : ℝ
  right : 0 < p
  left : 0 < q
  momentum : u+p=v-q
  energy : e+R*p=f-L*q

theorem nullSteps {L R u v e f : ℝ} (g : Impact L R u v e f) :
    (f-L*v)-(e-L*u)=(R-L)*g.p ∧ (e-R*u)-(f-R*v)=(R-L)*g.q := by
  constructor
  · linear_combination L*g.momentum - g.energy
  · linear_combination g.energy - R*g.momentum

/-- Four actual reflections. The cross test is stated in momentum magnitudes. -/
def passes (L R a b c d u v w z : ℝ) : Prop :=
  ∃ (ac : Impact L R a c u w) (bd : Impact L R b d v z)
    (ad : Impact L R a d u z) (bc : Impact L R b c v w),
    ac.q*bd.q*ad.p*bc.p = ad.q*bc.q*ac.p*bd.p

theorem observed {L R a b c d u v w z : ℝ} (h : passes L R a b c d u v w z) :
    loop (u-L*a) (v-L*b) (w-L*c) (z-L*d) (u-R*a) (v-R*b) (w-R*c) (z-R*d)=0 := by
  obtain ⟨ac,bd,ad,bc,agree⟩ := h
  unfold loop
  rw [(nullSteps ac).2, (nullSteps bd).2, (nullSteps ad).1, (nullSteps bc).1,
      (nullSteps ad).2, (nullSteps bc).2, (nullSteps ac).1, (nullSteps bd).1]
  linear_combination (R-L)^4*agree

/-- An arbitrary set of states with three fixed anchors. Every additional state
    is reached from either of the first two anchors. -/
theorem fromImpacts {ι : Type} (P E : ι → ℝ) (L R : ℝ) (a b c : ι)
    (nz : area (E a-L*P a) (E b-L*P b) (E c-L*P c)
               (E a-R*P a) (E b-R*P b) (E c-R*P c) ≠ 0)
    (runs : ∀ i, i≠a → i≠b → i≠c →
      passes L R (P a) (P b) (P c) (P i) (E a) (E b) (E c) (E i)) :
    ∃ A B K : ℝ, ∀ i,
      (E i - (A+B)/2 - (R+L)/2*P i)^2 = K + ((R-L)/2*P i+(B-A)/2)^2 := by
  refine energyLaw P E L R a b c (fun i => E i-L*P i)
    (fun i => E i-R*P i) (fun _ => rfl) (fun _ => rfl) nz ?_
  intro i
  by_cases ha : i=a
  · subst i
    unfold loop
    ring
  by_cases hb : i=b
  · subst i
    unfold loop
    ring
  by_cases hc : i=c
  · subst i
    unfold loop
    ring
  exact observed (runs i ha hb hc)

/-- Single starting state. The affine response is a separate test. -/
theorem singleStart (x y p q g α β : ℝ) (hb : 0<β)
    (response : p=q*(α+β*p)) :
    (x+g*p-(x-g*α/β))*(y-g*q-(y-g/β))=g^2*α/β^2 := by
  field_simp
  linear_combination g^2*β*response

theorem responseLine (p q x y g : ℝ)
    (hy : 0<y) (hg : 0<g)
    (shell : (x+g*p)*(y-g*q)=x*y) :
    p=q*(x/y+g/y*p) := by
  field_simp
  apply mul_left_cancel₀ hg.ne'
  linear_combination shell

/-- Coefficients of the adjacent secants force the middle one to lie between. -/
theorem interior (m a b h k : ℝ) (ha : 0<h) (hb : 0<k)
    (asc : a<b) (law : (h+k)*m=h*a+k*b) : a<m ∧ m<b := by
  constructor
  · exact lt_of_mul_lt_mul_left (show (h+k)*a < (h+k)*m by
      nlinarith [mul_pos hb (sub_pos.mpr asc)]) (by positivity)
  · exact lt_of_mul_lt_mul_left (show (h+k)*m < (h+k)*b by
      nlinarith [mul_pos ha (sub_pos.mpr asc)]) (by positivity)

end Mirror
#print axioms Mirror.kick
#print axioms Mirror.attainable
#print axioms Mirror.factor
#print axioms Mirror.test
#print axioms Mirror.interpolate
#print axioms Mirror.twoFail
#print axioms Mirror.onePair
#print axioms Mirror.floor
#print axioms Mirror.rectangle
#print axioms Mirror.chord
#print axioms Mirror.shell
#print axioms Mirror.anchorError
#print axioms Mirror.fit
#print axioms Mirror.identity
#print axioms Mirror.recover
#print axioms Mirror.positiveBranch
#print axioms Mirror.expandShell
#print axioms Mirror.energyLaw
#print axioms Mirror.phase
#print axioms Mirror.nullSteps
#print axioms Mirror.observed
#print axioms Mirror.fromImpacts
#print axioms Mirror.singleStart
#print axioms Mirror.responseLine
#print axioms Mirror.interior

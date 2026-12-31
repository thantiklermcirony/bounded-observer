import InsideKernel.Tensor
import Mathlib.Tactic.NoncommRing
import Mathlib.Tactic.Module

open scoped BigOperators

namespace Keeper504

variable {C : Type*} [Ring C] [Algebra ℝ C] [StarRing C] [StarModule ℝ C]
variable {S : C →ₗ[ℝ] ℝ} {x z u v w k : C}

def Sharp (x : C) : Prop := star x = x ∧ x*x = 1

def Turn (u : C) : Prop := star u = -u ∧ u*u = -1

def Full (S : C →ₗ[ℝ] ℝ) : Prop := ∀ x ≠ 0, 0 < S (star x*x)

def Sandwich (S : C →ₗ[ℝ] ℝ) (x z : C) : ℝ :=
  S ((z+x*z*x)*z + z*(z+x*z*x))

omit [Algebra ℝ C] [StarModule ℝ C] in
theorem square (hx : Sharp x) (hz : Sharp z) :
    star (x*z+z*x)*(x*z+z*x) = (z+x*z*x)*z + z*(z+x*z*x) := by
  have h1 : z*x*(x*z) = 1 := by
    rw [← mul_assoc, mul_assoc z x x, hx.2, mul_one, hz.2]
  have h2 : x*z*(z*x) = 1 := by
    rw [← mul_assoc, mul_assoc x z z, hz.2, mul_one, hx.2]
  rw [star_add,star_mul,star_mul,hx.1,hz.1,add_mul,mul_add,mul_add,h1,h2,
      add_mul,mul_add z z,hz.2]
  noncomm_ring

omit [StarModule ℝ C] in
theorem calibrate (hs : Full S) (hx : Sharp x) (hz : Sharp z) :
    Sandwich S x z = 0 ↔ Turn (x*z) := by
  unfold Sandwich
  rw [← square hx hz]
  constructor
  · intro h
    have ha : x*z+z*x=0 := by
      by_contra hn
      exact (hs _ hn).ne' h
    have he : z*x= -(x*z) := eq_neg_of_add_eq_zero_left ((add_comm _ _).trans ha)
    constructor
    · rw [star_mul,hz.1,hx.1,he]
    · rw [← mul_assoc,mul_assoc x z x,he,mul_neg,neg_mul,← mul_assoc,hx.2,one_mul,hz.2]
  · rintro ⟨h,_⟩
    rw [star_mul,hz.1,hx.1] at h
    rw [h,add_neg_cancel,mul_zero,map_zero]

omit [Algebra ℝ C] [StarModule ℝ C] in
theorem together (hu : Turn u) (hv : Turn v) (h : u*v=v*u) :
    Sharp (u*v) := by
  constructor
  · rw [star_mul,hu.1,hv.1,neg_mul_neg,h]
  · rw [← mul_assoc,mul_assoc u v u,← h,← mul_assoc,hu.2,
        neg_one_mul,neg_mul,hv.2,neg_neg]

omit [StarModule ℝ C] in
theorem deficit (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w) (k : C) :
    S (star (w*k-k*w)*(w*k-k*w)) =
      2*(S (star k*k) - S (w*(star k*w*k))) := by
  have l : star k*w*(w*k) = star k*k := by
    rw [← mul_assoc,mul_assoc (star k) w w,hw.2,mul_one]
  have r : S (w*star k*(k*w)) = S (star k*k) := by
    rw [← mul_assoc,cyc _ w,← mul_assoc,← mul_assoc,hw.2,one_mul]
  have c : S (star k*w*(k*w)) = S (w*(star k*w*k)) := by
    rw [← mul_assoc,cyc _ w]
  have d : w*star k*(w*k) = w*(star k*w*k) := by simp only [mul_assoc]
  rw [star_sub,star_mul,star_mul,hw.1,sub_mul,mul_sub,mul_sub,l,d,
      map_sub,map_sub,map_sub,r,c]
  ring

variable {ι : Type*} [Fintype ι] {K : ι → C}

def Read (S : C →ₗ[ℝ] ℝ) (w : C) (K : ι → C) : ℝ :=
  ∑ i, S (w*(star (K i)*w*K i))

omit [StarModule ℝ C] in
theorem budget (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w)
    (norm : ∑ i, star (K i)*K i = 1) :
    (∑ i, S (star (w*K i-K i*w)*(w*K i-K i*w))) = 2*(S 1-Read S w K) := by
  simp_rw [deficit cyc hw]
  rw [← Finset.mul_sum,Finset.sum_sub_distrib,← map_sum,norm]
  rfl

omit [StarModule ℝ C] in
theorem protect (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w)
    (norm : ∑ i, star (K i)*K i = 1) :
    Read S w K = S 1 ↔ ∀ i, w*K i=K i*w := by
  have e := budget cyc hw norm
  constructor
  · intro h
    rw [h,sub_self,mul_zero] at e
    have n : ∀ i ∈ Finset.univ, 0 ≤ S (star (w*K i-K i*w)*(w*K i-K i*w)) := by
      intro i _
      by_cases eq : w*K i-K i*w=0
      · rw [eq,mul_zero,map_zero]
      exact (hs _ eq).le
    intro i
    by_contra hn
    exact (hs _ (sub_ne_zero.mpr hn)).ne' ((Finset.sum_eq_zero_iff_of_nonneg n).mp e i
      (Finset.mem_univ i))
  · intro h
    simp only [h,sub_self,mul_zero,map_zero,Finset.sum_const_zero] at e
    linarith

omit [StarModule ℝ C] in
theorem unilateral (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a))
    (hu : Turn u) (hv : Turn v) (uv : u*v=v*u)
    (norm : ∑ i, star (K i)*K i = 1) (away : ∀ i, v*K i=K i*v) :
    Read S (u*v) K = S 1 ↔ ∀ i, u*K i=K i*u := by
  rw [protect hs cyc (together hu hv uv) norm]
  constructor
  · intro h i
    have e := congrArg (fun y => y*v) (h i)
    change u*v*K i*v = K i*(u*v)*v at e
    rw [mul_assoc u v _,away,← mul_assoc u (K i) v,mul_assoc (u*K i),
        mul_assoc (K i),mul_assoc u v v,hv.2,mul_neg_one,mul_neg_one,mul_neg,neg_inj] at e
    exact e
  · intro h i
    rw [mul_assoc,away,← mul_assoc,h, mul_assoc]

omit [StarModule ℝ C] in
theorem fromReadings (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a))
    {y r : C} (hx : Sharp x) (hz : Sharp z) (hy : Sharp y) (hr : Sharp r)
    (a : Sandwich S x z = 0) (b : Sandwich S y r = 0)
    (uv : (x*z)*(y*r)=(y*r)*(x*z))
    (norm : ∑ i, star (K i)*K i = 1) (away : ∀ i, (y*r)*K i=K i*(y*r)) :
    Turn (x*z) ∧ Turn (y*r) ∧
      (Read S ((x*z)*(y*r)) K = S 1 ↔ ∀ i, (x*z)*K i=K i*(x*z)) := by
  have h := (calibrate hs hx hz).mp a
  have g := (calibrate hs hy hr).mp b
  exact ⟨h,g,unilateral hs cyc h g uv norm away⟩

variable {A B : StarSubalgebra ℝ C}

def Across (A B : StarSubalgebra ℝ C) : Prop :=
  ∀ a ∈ A, ∀ b ∈ B, a*b=b*a

def Keeps (A : StarSubalgebra ℝ C) (u x : C) : Prop := x ∈ A ∧ u*x=x*u

def Sector (S : C →ₗ[ℝ] ℝ) (w : C) : Prop :=
  (∀ a, S (star a)=S a) ∧ ∀ a, S (w*a)=S a

theorem closedStar (hu : Turn u) (ha : Keeps A u x) : Keeps A u (star x) := by
  refine ⟨star_mem ha.1,?_⟩
  have h := congrArg star ha.2
  rw [star_mul,star_mul,hu.1,neg_mul,mul_neg,neg_inj] at h
  exact h.symm

theorem split (hu : Turn u) (ua : u ∈ A) (ha : Keeps A u x) :
    (Keeps A u (x+star x) ∧ star (x+star x)=x+star x) ∧
    (Keeps A u (u*(x-star x)) ∧ star (u*(x-star x))=u*(x-star x)) := by
  have h := closedStar hu ha
  have eq : u*(x-star x) = (x-star x)*u := by rw [mul_sub,ha.2,h.2,sub_mul]
  refine ⟨⟨⟨add_mem ha.1 h.1,?_⟩,?_⟩,⟨⟨mul_mem ua (sub_mem ha.1 h.1),?_⟩,?_⟩⟩
  · rw [mul_add,add_mul,ha.2,h.2]
  · rw [star_add,star_star,add_comm]
  · rw [mul_assoc u (x-star x) u, ← eq]
  · rw [star_mul,star_sub,star_star,hu.1,mul_neg,← neg_mul,neg_sub,eq]

omit [StarModule ℝ C] in
theorem orientation (hv : Turn v) (sec : Sector S (u*v)) (x : C) :
    S (u*x)= -S (v*x) := by
  have e := sec.2 (v*x)
  rw [← mul_assoc, mul_assoc u v v,hv.2,mul_neg_one,neg_mul,map_neg] at e
  exact neg_eq_iff_eq_neg.mp e

theorem expand (cross : Across A B) (vb : v ∈ B)
    (sec : Sector S (u*v)) {a b : C} (ha : a ∈ A) (hb : b ∈ B) :
    S ((a+star a)*(b+star b)) + S ((u*(a-star a))*(v*(b-star b))) =
      4*S (a*b) := by
  have ec : u*(a-star a)*(v*(b-star b)) = (u*v)*((a-star a)*(b-star b)) := by
    rw [← mul_assoc,mul_assoc u (a-star a) v,cross _ (sub_mem ha (star_mem ha)) _ vb,
      ← mul_assoc, mul_assoc (u*v)]
  rw [ec,sec.2,← map_add]
  have e : (a+star a)*(b+star b)+(a-star a)*(b-star b) =
      (a*b+star (a*b))+(a*b+star (a*b)) := by
    rw [star_mul,← cross _ (star_mem ha) _ (star_mem hb)]
    noncomm_ring
  rw [e,map_add,map_add,sec.1]
  ring

def Table (A B : StarSubalgebra ℝ C) (u v : C) (S T : C →ₗ[ℝ] ℝ) : Prop :=
  ∀ a b, Keeps A u a → Keeps B v b → star a=a → star b=b → S (a*b)=T (a*b)

def Joint (A B : StarSubalgebra ℝ C) (u v : C) : Submodule ℝ C :=
  Submodule.span ℝ {x | ∃ a b, Keeps A u a ∧ Keeps B v b ∧ x=a*b}

theorem tomography (cross : Across A B) (ua : u ∈ A) (vb : v ∈ B)
    (hu : Turn u) (hv : Turn v) {T : C →ₗ[ℝ] ℝ}
    (hs : Sector S (u*v)) (ht : Sector T (u*v)) :
    Table A B u v S T ↔ ∀ x ∈ Joint A B u v, S x=T x := by
  constructor
  · intro h x hx
    unfold Joint at hx
    induction hx using Submodule.span_induction with
    | mem y hy =>
      obtain ⟨a,b,ha,hb,rfl⟩ := hy
      obtain ⟨⟨pa,sa⟩,⟨qa,ta⟩⟩ := split hu ua ha
      obtain ⟨⟨pb,sb⟩,⟨qb,tb⟩⟩ := split hv vb hb
      have e := expand cross vb hs ha.1 hb.1
      rw [h _ _ pa pb sa sb,h _ _ qa qb ta tb,expand cross vb ht ha.1 hb.1] at e
      linarith
    | zero => rw [map_zero,map_zero]
    | add a b _ _ ha hb => rw [map_add,map_add,ha,hb]
    | smul r a _ ha => rw [map_smul,map_smul,ha]
  · intro h a b ha hb _ _
    exact h _ (Submodule.subset_span ⟨a,b,ha,hb,rfl⟩)

def Probe (S : C →ₗ[ℝ] ℝ) (t : ℝ) (w : C) (K : ι → C) : ℝ :=
  ∑ i, S ((1 + t • w)*(star (K i)*w*K i))

noncomputable def Paired (S : C →ₗ[ℝ] ℝ) (t : ℝ) (w : C) (K : ι → C) : ℝ :=
  t * (Probe S t w K - Probe S (-t) w K) / 2

omit [StarModule ℝ C] in
theorem contrast (t : ℝ) (w : C) (K : ι → C) :
    Paired S t w K = t^2 * Read S w K := by
  unfold Paired Probe Read
  rw [← Finset.sum_sub_distrib,Finset.mul_sum,Finset.sum_div,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [add_mul,one_mul,smul_mul_assoc,map_add,map_smul,smul_eq_mul]
  ring

omit [Algebra ℝ C] [StarModule ℝ C] in
theorem energy (hu : Turn u) (hg : star k = -k) :
    u*k=k*u ↔ star (u*k)=u*k ∧ k= -(u*(u*k)) := by
  rw [star_mul,hg,hu.1,neg_mul_neg,← mul_assoc u u k,hu.2,neg_one_mul,neg_neg]
  simp only [and_true]
  exact eq_comm

omit [StarModule ℝ C] in
theorem normalizing (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a))
    (hu : Turn u) (hv : Turn v) (uv : u*v=v*u)
    (norm : ∑ i, star (K i)*K i = 1) (away : ∀ i, v*K i=K i*v)
    {r : ℝ} (nonzero : r ≠ 0) :
    r^2 * Read S (u*v) K = r^2 * S 1 ↔ ∀ i, u*K i=K i*u := by
  rw [← unilateral hs cyc hu hv uv norm away]
  exact mul_right_inj' (pow_ne_zero 2 nonzero)

theorem bridge (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a))
    {y r : C} (hx : Sharp x) (hz : Sharp z) (hy : Sharp y) (hr : Sharp r)
    (a : Sandwich S x z = 0) (b : Sandwich S y r = 0)
    (cross : Across A B) (ua : x*z ∈ A) (vb : y*r ∈ B)
    {κ : Type*} [Fintype κ] {L : κ → C}
    (ka : ∀ i, K i ∈ A) (lb : ∀ i, L i ∈ B)
    (nk : ∑ i, star (K i)*K i = 1) (nl : ∑ i, star (L i)*L i = 1)
    {t : ℝ} (pos : t ≠ 0)
    (left : Paired S t ((x*z)*(y*r)) K = t^2 * S 1)
    (right : Paired S t ((x*z)*(y*r)) L = t^2 * S 1) :
    Turn (x*z) ∧ Turn (y*r) ∧ (∀ i, Keeps A (x*z) (K i)) ∧
    (∀ i, Keeps B (y*r) (L i)) ∧
    ∀ P Q : C →ₗ[ℝ] ℝ, Sector P ((x*z)*(y*r)) → Sector Q ((x*z)*(y*r)) →
      (Table A B (x*z) (y*r) P Q ↔
        ∀ c ∈ Joint A B (x*z) (y*r), P c=Q c) := by
  have h := (calibrate hs hx hz).mp a
  have g := (calibrate hs hy hr).mp b
  have uv := cross _ ua _ vb
  rw [contrast] at left right
  rw [uv] at right
  have e := (normalizing hs cyc h g uv nk
    (fun i => (cross _ (ka i) _ vb).symm) pos).mp left
  have d := (normalizing hs cyc g h uv.symm nl
    (fun i => cross _ ua _ (lb i)) pos).mp right
  exact ⟨h,g,fun i => ⟨ka i,e i⟩,fun i => ⟨lb i,d i⟩,
    fun _ _ hp hq => tomography cross ua vb h g hp hq⟩

def Noise (k x : C) : C :=
  star k*x*k + star k*x*k - star k*k*x - x*(star k*k)

def Rate (K : ι → C) (g x : C) : C :=
  (x*g-g*x) + ∑ i, Noise (K i) x

omit [Algebra ℝ C] [StarModule ℝ C] in
theorem commuteEcho (hw : Sharp w) (h : w*k=k*w) : w*star k=star k*w := by
  have e := congrArg star h
  rw [star_mul,star_mul,hw.1] at e
  exact e.symm

omit [Algebra ℝ C] [StarModule ℝ C] in
theorem noNoise (hw : Sharp w) (h : w*k=k*w) : Noise k w=0 := by
  unfold Noise
  rw [mul_assoc (star k) w k,h,← mul_assoc (star k) k w,← mul_assoc w (star k),
      commuteEcho hw h,mul_assoc (star k) w k,h,← mul_assoc]
  abel

omit [StarModule ℝ C] in
theorem cost (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w) (k : C) :
    S (w*Noise k w) = -S (star (w*k-k*w)*(w*k-k*w)) := by
  have a : S (w*(star k*k*w)) = S (star k*k) := by
    rw [← mul_assoc,cyc _ w,← mul_assoc,hw.2,one_mul]
  unfold Noise
  rw [deficit cyc hw,mul_sub,mul_sub,mul_add,← mul_assoc w w,hw.2,one_mul,
      map_sub,map_sub,map_add,a]
  ring

omit [StarModule ℝ C] in
theorem slope (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w) (K : ι → C) (g : C) :
    S (w*Rate K g w) = -∑ i, S (star (w*K i-K i*w)*(w*K i-K i*w)) := by
  have a : S (w*(g*w)) = S g := by rw [← mul_assoc,cyc _ w,← mul_assoc,hw.2,one_mul]
  unfold Rate
  rw [mul_add,mul_sub,← mul_assoc w w,hw.2,one_mul,Finset.mul_sum,map_add,
    map_sub,a,sub_self,zero_add,map_sum,← Finset.sum_neg_distrib]
  exact Finset.sum_congr rfl fun i _ => cost cyc hw (K i)

omit [StarModule ℝ C] in
theorem odd (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w)
    (h : w*k=k*w) (d : w*x= -(x*w)) : S (w*Noise k x)=0 := by
  have z : w*Noise k x= -(Noise k x*w) := by
    have a : w*(star k*x*k) = -(star k*x*k*w) := by
      rw [← mul_assoc, ← mul_assoc,commuteEcho hw h,mul_assoc (star k) w x,d,
          mul_neg,neg_mul,mul_assoc, mul_assoc x w k,h]
      simp only [mul_assoc]
    have b : w*(star k*k*x) = -(star k*k*x*w) := by
      rw [← mul_assoc,← mul_assoc,commuteEcho hw h,mul_assoc (star k) w k,h,
        ← mul_assoc (star k) k w, mul_assoc (star k*k) w x,d,mul_neg,mul_assoc (star k*k) x w]
    have c : w*(x*(star k*k)) = -(x*(star k*k)*w) := by
      rw [← mul_assoc,d,neg_mul,mul_assoc x,← mul_assoc w,commuteEcho hw h]
      simp only [mul_assoc,h]
    unfold Noise
    rw [mul_sub,mul_sub,mul_add,a,b,c,sub_mul,sub_mul,add_mul]
    abel
  have e := congrArg S z
  rw [map_neg,cyc _ w] at e
  linarith

omit [StarModule ℝ C] in
theorem curvature (cyc : ∀ a b, S (a*b)=S (b*a)) (hw : Sharp w)
    (h : ∀ i, w*K i=K i*w) {g : C} (hg : star g = -g) :
    S (w*Rate K g (Rate K g w)) = -S (star (w*g-g*w)*(w*g-g*w)) := by
  have e : Rate K g w = w*g-g*w := by
    unfold Rate
    rw [Finset.sum_eq_zero (fun i _ => noNoise hw (h i)),add_zero]
  have c : w*(w*g-g*w)= -((w*g-g*w)*w) := by
    rw [mul_sub,sub_mul,← mul_assoc w w,mul_assoc g w w,hw.2,one_mul,mul_one,← mul_assoc]
    abel
  have d : star (w*g-g*w)=w*g-g*w := by
    rw [star_sub,star_mul,star_mul,hw.1,hg,neg_mul,mul_neg]
    abel
  rw [e,d]
  unfold Rate
  rw [mul_add, Finset.mul_sum,map_add,map_sum,
    Finset.sum_eq_zero (fun i _ => odd cyc hw (h i) c),add_zero,
    mul_sub,map_sub,← mul_assoc w (w*g-g*w),cyc _ g,← mul_assoc g w,← mul_assoc w g,sub_mul,
    map_sub]
  ring

omit [StarModule ℝ C] in
theorem criterion (hs : Full S) (cyc : ∀ a b, S (a*b)=S (b*a))
    (hw : Sharp w) {g : C} (hg : star g = -g) :
    S (w*Rate K g w) = 0 ∧ S (w*Rate K g (Rate K g w)) = 0 ↔
      (∀ i, w*K i=K i*w) ∧ w*g=g*w := by
  constructor
  · rintro ⟨a,b⟩
    rw [slope cyc hw,neg_eq_zero] at a
    have h : ∀ i, w*K i=K i*w := by
      have n : ∀ i ∈ Finset.univ, 0 ≤ S (star (w*K i-K i*w)*(w*K i-K i*w)) := by
        intro i _
        by_cases eq : w*K i-K i*w=0
        · rw [eq,mul_zero,map_zero]
        exact (hs _ eq).le
      intro i
      by_contra hn
      exact (hs _ (sub_ne_zero.mpr hn)).ne' ((Finset.sum_eq_zero_iff_of_nonneg n).mp a i
        (Finset.mem_univ i))
    refine ⟨h,?_⟩
    rw [curvature cyc hw h hg,neg_eq_zero] at b
    by_contra hn
    exact (hs _ (sub_ne_zero.mpr hn)).ne' b
  · rintro ⟨h,hg'⟩
    rw [slope cyc hw,curvature cyc hw h hg]
    simp only [h,hg',sub_self,mul_zero,map_zero,Finset.sum_const_zero,neg_zero,and_self]

end Keeper504

#print axioms Keeper504.square
#print axioms Keeper504.calibrate
#print axioms Keeper504.together
#print axioms Keeper504.deficit
#print axioms Keeper504.budget
#print axioms Keeper504.protect
#print axioms Keeper504.unilateral
#print axioms Keeper504.fromReadings
#print axioms Keeper504.closedStar
#print axioms Keeper504.split
#print axioms Keeper504.orientation
#print axioms Keeper504.expand
#print axioms Keeper504.tomography
#print axioms Keeper504.contrast
#print axioms Keeper504.energy
#print axioms Keeper504.normalizing
#print axioms Keeper504.bridge
#print axioms Keeper504.commuteEcho
#print axioms Keeper504.noNoise
#print axioms Keeper504.cost
#print axioms Keeper504.slope
#print axioms Keeper504.odd
#print axioms Keeper504.curvature
#print axioms Keeper504.criterion

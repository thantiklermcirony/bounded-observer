import Witness
import Second

/- Two uses with one returned reference. The operators are reduced to the
   cone and scalar readout identities in the companion paper. -/
namespace Echo
open Real Second
noncomputable section

theorem three (q g a b v : ℝ) (hq : 0≤q)
    (lo : q≤a) (mid : q≤g*b) (hi : q≤g*v)
    (ball : a^2+b^2+v^2≤1) :
    (2+g^2)*q^2 ≤ g^2 := by
  have hx := (sq_le_sq₀ hq (hq.trans lo)).mpr lo
  have hy := (sq_le_sq₀ hq (hq.trans mid)).mpr mid
  have hz := (sq_le_sq₀ hq (hq.trans hi)).mpr hi
  linarith only [mul_le_mul_of_nonneg_left (show q^2+b^2+v^2≤1 by
    linarith only [hx,ball]) (sq_nonneg g),hy,hz]

theorem limitingUse (u v : ℝ) (pair : feasible u v) :
    u^2 ≤ 3/16 ∨ v^2 ≤ 3/16 := by
  obtain ⟨hu,hv,_,_,_,_,_,_,_,_,h⟩ := pair
  rcases le_total u v with e|e
  · have cap := minimumBound h
    rw [min_eq_left e] at cap
    exact Or.inl (by rw [← target_sq]; exact (sq_le_sq₀ hu target_pos.le).mpr cap)
  · have cap := minimumBound h
    rw [min_eq_right e] at cap
    exact Or.inr (by rw [← target_sq]; exact (sq_le_sq₀ hv target_pos.le).mpr cap)

theorem isolated (q u v : ℝ) (pair : feasible u v)
    (f : (2+u^2)*q^2≤u^2) (s : (2+v^2)*q^2≤v^2) :
    q^2 ≤ 3/35 := by
  have aux : ∀ g : ℝ, g^2≤3/16 → (2+g^2)*q^2≤g^2 → q^2≤3/35 := by
    intro g cap h
    by_contra! bad
    nlinarith only [cap,h,bad,mul_nonneg (sq_nonneg g) (sub_nonneg.mpr bad.le)]
  exact (limitingUse u v pair).elim (fun k => aux u k f) (fun k => aux v k s)

theorem separateSix (q u v a b t x y z : ℝ) (pair : feasible u v) (hq : 0≤q)
    (h1 : a^2+b^2+t^2≤1) (h2 : x^2+y^2+z^2≤1)
    (a1 : q≤a) (b1 : q≤u*b) (t1 : q≤u*t)
    (a2 : q≤x) (b2 : q≤v*y) (t2 : q≤v*z) :
    q^2 ≤ 3/35 :=
  isolated q u v pair (three q u a b t hq a1 b1 t1 h1)
    (three q v x y z hq a2 b2 t2 h2)

theorem joint (q u v : ℝ) (pair : feasible u v)
    (f : 2*q^2≤u^2) (s : 2*q^2≤v^2) : q^2≤3/32 := by
  rcases limitingUse u v pair with h|h <;> linarith

theorem costs (q : ℝ) (pos : 0≤q) (sq : q^2=3/32) :
    3/10 < q ∧ q^2 > 3/35 ∧ feasible (sqrt 2*q) (sqrt 2*q) := by
  have eq : sqrt 2*q=target := by
    have h0 := Real.sq_sqrt (show (0:ℝ)≤2 by norm_num)
    have h1 : (sqrt 2*q)^2=target^2 := by rw [mul_pow,h0,sq,target_sq]; norm_num
    exact (sq_eq_sq₀ (by positivity) target_pos.le).mp h1
  rw [eq]
  exact ⟨by nlinarith,by linarith,attained⟩

theorem bias (P T U W L R : ℝ)
    (a : U=(P*(L-W)+(1-P)*(T-R))/2) :
    (L-R+W-T)/4 = U-(T-W)/2-(P-1/2)*((L+R-T-W)/2) := by
  rw [a]
  ring

theorem coherenceCap (u C : ℝ) (pair : feasible u C) (first : 0.18≤u^2) :
    C^2≤0.19115 := by
  have h := ((frontier pair.1 pair.2.1).mp pair).2
  have x : sqrt (1/4-u^2)≤0.2646 := by
    apply Real.sqrt_le_iff.mpr
    exact ⟨by norm_num,by linarith⟩
  linarith

theorem innerLimit (u C t : ℝ) (pair : feasible u C) (first : 0.18≤u^2)
    (second : 0.18+(C*t)^2≤C^2) : t≤0.242 := by
  have c := coherenceCap u C pair first
  by_contra! high
  have h : (0.242:ℝ)^2 ≤ t^2 := by nlinarith
  nlinarith only [second,c,mul_le_mul_of_nonneg_left h (sq_nonneg C)]

theorem retained (u C t a m P d H : ℝ)
    (pair : feasible u C) (first : 0.18≤u^2)
    (second : 0.18+(C*t)^2≤C^2) (tag : 0.3≤a)
    (biasBound : |m|≤2) (population : |P-1/2|≤0.005)
    (gap : 0.24≤d) (echo : H=d*(a-t-(P-1/2)*m)) :
    0.01152≤H := by
  have est := innerLimit u C t pair first second
  have b : (P-1/2)*m≤0.01 := by
    have h := mul_le_mul population biasBound (abs_nonneg m) (by norm_num)
    rw [← abs_mul] at h
    linarith only [h,le_abs_self ((P-1/2)*m)]
  rw [echo]
  have bound : 0.048≤a-t-(P-1/2)*m := by linarith only [tag,est,b]
  linarith only [mul_le_mul gap bound (by norm_num) (by linarith : 0≤d)]

theorem population (p₀ p₁ a b x y z w u C A B : ℝ)
    (pair : Pair p₀ p₁ a b x y z w u C) (hu : target≤u) (hc : target≤C)
    (lo : A≤a) (hi : B≤b) (matchC : 2*C≤A*x+B*w) :
    A^2+y^2=5/8 ∧ w^2+(b^2-B^2)=3/8 ∧ C=target := by
  obtain ⟨p,r,hz,hy,_,ct⟩ := forcedSplit pair hu hc
  have h1 : a^2=1/2 := pair.left.trans p
  have h2 : b^2=1/2 := pair.right.trans r
  have hz2 : z^2=1/8 := by rw [← hz] at h1; linarith only [h1]
  have hy2 : y^2=1/8 := by rw [← hy] at h2; linarith only [h2]
  have hx : x^2=3/8 := by linarith only [pair.outA,hy2,r]
  have hw : w^2=3/8 := by linarith only [pair.outB,hz2,p]
  have px : 0<x := by nlinarith only [hx,pair.x0]
  have pw : 0<w := by nlinarith only [hw,pair.w0]
  have ex : a*x=target := by
    apply (sq_eq_sq₀ (mul_nonneg pair.a0 pair.x0) target_pos.le).mp
    rw [mul_pow,h1,hx,target_sq]
    norm_num
  have ew : b*w=target := by
    apply (sq_eq_sq₀ (mul_nonneg pair.b0 pair.w0) target_pos.le).mp
    rw [mul_pow,h2,hw,target_sq]
    norm_num
  have da := mul_le_mul_of_nonneg_right lo px.le
  have db := mul_le_mul_of_nonneg_right hi pw.le
  have e1 : A=a := mul_right_cancel₀ px.ne' (by linarith only [db,ex,ew,ct,matchC,da] : A*x=a*x)
  have e2 : B=b := mul_right_cancel₀ pw.ne' (by linarith only [db,ex,ew,ct,matchC,da] : B*w=b*w)
  rw [e1,e2]
  exact ⟨by linarith only [h1,hy2],by linarith only [hw],ct⟩

theorem forcedEcho (p₀ p₁ a b x y z w u C A B P₀ P₁ t tag m H : ℝ)
    (pair : Pair p₀ p₁ a b x y z w u C) (hu : target≤u)
    (second : 3/16+(C*t)^2≤C^2) (cpos : 0≤C)
    (lo : A≤a) (hi : B≤b) (matchC : 2*C≤A*x+B*w)
    (left : P₀=A^2+y^2) (right : P₁=w^2+(b^2-B^2))
    (echo : H=(P₀-P₁)*(tag-t-((P₀+P₁)/2-1/2)*m)) :
    P₀=5/8 ∧ P₁=3/8 ∧ H=tag/4 := by
  have hc : target≤C := by
    apply (sq_le_sq₀ target_pos.le cpos).mp
    linarith only [target_sq,second,sq_nonneg (C*t)]
  obtain ⟨e,f,r⟩ := population _ _ _ _ _ _ _ _ _ _ _ _ pair hu hc lo hi matchC
  have zero : C*t=0 := sq_eq_zero_iff.mp (by
    rw [r] at second ⊢
    linarith only [second,target_sq,sq_nonneg (target*t)])
  have h0 : t=0 := (mul_eq_zero.mp zero).resolve_left (by rw [r]; exact target_pos.ne')
  have p := left.trans e
  have q := right.trans f
  exact ⟨p,q,by rw [echo,h0,p,q]; ring⟩

end
end Echo

#print axioms Echo.three
#print axioms Echo.limitingUse
#print axioms Echo.isolated
#print axioms Echo.separateSix
#print axioms Echo.joint
#print axioms Echo.costs
#print axioms Echo.bias
#print axioms Echo.coherenceCap
#print axioms Echo.innerLimit
#print axioms Echo.retained
#print axioms Echo.population
#print axioms Echo.forcedEcho

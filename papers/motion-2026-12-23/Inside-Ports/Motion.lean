import Orbit

namespace Motion
open Real

def Independent (a b c : ℝ) : Prop :=
  ∀ i j k : ℤ, i*a + j*b + k*c = 0 → i = 0 ∧ j = 0 ∧ k = 0

-- A nonzero real multiple of three independent durations cannot live in
-- the same two-generator integer group.
theorem collapse {a b c z u v : ℝ} (ind : Independent a b c)
    (i j k l m n : ℤ) (ha : a*z = i*u + l*v)
    (hb : b*z = j*u + m*v) (hc : c*z = k*u + n*v) : z = 0 := by
  by_contra hz
  have rel (r s t : ℤ) (h : r*(a*z)+s*(b*z)+t*(c*z)=0) :
      r = 0 ∧ s = 0 ∧ t = 0 := by
    apply ind
    apply mul_right_cancel₀ hz
    rw [zero_mul]
    linear_combination h
  have p := rel (j*n-k*m) (k*l-i*n) (i*m-j*l) (by
    rw [ha,hb,hc]
    push_cast
    ring)
  obtain ⟨_,q,w⟩ := p
  have f : (k:ℝ)*l-i*n=0 := by exact_mod_cast q
  have g : (i:ℝ)*m-j*l=0 := by exact_mod_cast w
  obtain ⟨r,s,_⟩ := rel j (-i) 0 (by
    rw [ha,hb]
    push_cast
    linear_combination -v*g)
  have t := (rel k 0 (-i) (by
    rw [ha,hc]
    push_cast
    linear_combination v*f)).1
  have e : i = 0 := by omega
  have d := rel m (-l) 0 (by rw [ha,hb,e,r];push_cast;ring)
  have l0 : l=0 := by omega
  have bad := rel 1 0 0 (by rw [ha,e,l0];simp)
  omega

theorem unique {a b c x y : ℝ} (ind : Independent a b c)
    (h : ∃ i : ℤ, a*(x-y)=i) (g : ∃ j : ℤ, b*(x-y)=j) : x=y := by
  obtain ⟨i,h⟩ := h
  obtain ⟨j,g⟩ := g
  by_contra ne
  have e := ind j (-i) 0 (by
    apply mul_right_cancel₀ (sub_ne_zero.mpr ne)
    rw [zero_mul]
    push_cast
    linear_combination j*h-i*g)
  have i0 : i=0 := by omega
  have aa : a=0 := (mul_eq_zero.mp (by rw [h,i0];simp : a*(x-y)=0)).resolve_right (sub_ne_zero.mpr ne)
  have bad := ind 1 0 0 (by simp [aa])
  omega

variable {I : Type} [Fintype I]

def Pass (p f : I → ℝ) (o : I) (t : ℝ) : Prop :=
  ∃ k : ℝ, 1 ≤ k ∧ TimeLaw.Phases
     (Orbit.trials (fun i => log (p i)) (fun i => t*f i) o) k

theorem exact (p f : I → ℝ) (o : I) (a b c : ℝ) (ind : Independent a b c) :
    (Pass p f o a ∧ Pass p f o b ∧ Pass p f o c) ↔
    ∃ s : ℝ, ∀ i, f i-f o = s*(log (p i)-log (p o)) := by
  constructor
  · rintro ⟨h,g,v⟩
    obtain ⟨x,hx⟩ := (Orbit.one p (fun i => a*f i) o).mp h
    obtain ⟨y,hy⟩ := (Orbit.one p (fun i => b*f i) o).mp g
    obtain ⟨z,hz⟩ := (Orbit.one p (fun i => c*f i) o).mp v
    by_cases ne : ∃ j, log (p j) - log (p o) ≠ 0
    · obtain ⟨j,nj⟩ := ne
      refine ⟨(f j-f o)/(log (p j)-log (p o)),?_⟩
      intro i
      obtain ⟨d,hd⟩ := hx i
      obtain ⟨e,he⟩ := hy i
      obtain ⟨r,hr⟩ := hz i
      obtain ⟨u,hu⟩ := hx j
      obtain ⟨w,hw⟩ := hy j
      obtain ⟨s,hs⟩ := hz j
      rw [div_mul_eq_mul_div,eq_div_iff nj,← sub_eq_zero]
      apply collapse (u:=log (p j)-log (p o)) (v:=-(log (p i)-log (p o))) ind d e r u w s
      · linear_combination (log (p j)-log (p o))*hd - (log (p i)-log (p o))*hu
      · linear_combination (log (p j)-log (p o))*he - (log (p i)-log (p o))*hw
      · linear_combination (log (p j)-log (p o))*hr - (log (p i)-log (p o))*hs
    · push Not at ne
      refine ⟨0,?_⟩
      intro i
      rw [zero_mul,sub_eq_zero]
      apply unique ind
      · obtain ⟨d,hd⟩ := hx i
        exact ⟨d,by rw [ne i,mul_zero,zero_add] at hd; rwa [mul_sub]⟩
      · obtain ⟨e,he⟩ := hy i
        exact ⟨e,by rw [ne i,mul_zero,zero_add] at he; rwa [mul_sub]⟩
  · rintro ⟨s,hs⟩
    have all (t : ℝ) : Pass p f o t := by
      apply (Orbit.one p (fun i => t*f i) o).mpr
      refine ⟨t*s,fun i => ⟨0,?_⟩⟩
      rw [← mul_sub,hs]
      simp [mul_assoc]
    exact ⟨all _,all _,all _⟩

end Motion

#print axioms Motion.collapse
#print axioms Motion.unique
#print axioms Motion.exact

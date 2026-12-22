import Mathlib
namespace Turns

/-- Log-odds difference, phase difference in turns. Include all integer lifts. -/
structure Tests (R : ℝ → ℝ → Prop) : Prop where
  zero : R 0 0
  plus : ∀ {x y z w}, R x y → R z w → R (x+z) (y+w)
  sub : ∀ {x y z w}, R x y → R z w → R (x-z) (y-w)
  copies : ∀ {x y}, R x y → ∀ m : ℤ, R (m*x) (m*y)
  lift : ∀ {x y}, R x y → ∀ m : ℤ, R x (y-m)

def Guard (R : ℝ → ℝ → Prop) (d : ℝ) : Prop :=
  ∀ x y, R x y → |x| ≤ d → ∃ k : ℤ, |y-k| ≤ 1/8

variable {R : ℝ → ℝ → Prop} {d : ℝ}

theorem small (g : Guard R d) {x y : ℝ} (h : R x y) (hx : 0 ≤ x) (hd : x ≤ d)
    (hy : |y| ≤ 3/8) : |y| ≤ 1/8 := by
  obtain ⟨k,hk⟩ := g x y h (by rwa [abs_of_nonneg hx])
  rw [abs_le] at hk hy
  have kl : (-1:ℤ) < k := by exact_mod_cast (show (-1:ℝ) < k by linarith)
  have ku : k < (1:ℤ) := by exact_mod_cast (show (k:ℝ) < 1 by linarith)
  have : k = 0 := by omega
  rw [abs_le]
  subst k
  push_cast at hk
  constructor <;> linarith

theorem squeeze {u v : ℝ} (bound : ∀ n : ℕ, |n*u| ≤ v) : u=0 := by
  by_contra h
  have pos := abs_pos.mpr h
  obtain ⟨m,hm⟩ := exists_nat_gt (v/|u|)
  have z := bound m
  rw [abs_mul,abs_of_nonneg (Nat.cast_nonneg _)] at z
  exact (not_lt_of_ge z) ((div_lt_iff₀ pos).mp hm)

theorem tie (a : Tests R) (g : Guard R d) (pd : 0<d) {y : ℝ} (h : R 0 y) :
    ∃ k : ℤ, y=(k:ℝ) := by
  obtain ⟨k,hk⟩ := g 0 y h (by simpa using pd.le)
  refine ⟨k,sub_eq_zero.mp (squeeze (v:=1/8) ?_)⟩
  intro n
  induction n with
  | zero => norm_num
  | succ n ih =>
    have j := a.copies (a.lift h k) (n+1 : ℤ)
    push_cast at j
    simp only [mul_zero] at j
    push_cast
    apply small g j le_rfl pd.le
    rw [abs_le] at ih hk ⊢
    constructor <;> linarith

theorem line (a : Tests R) (g : Guard R d) {h u r v : ℝ}
    (rh : R h u) (ph : 0<h) (hd : h ≤ d) (hu : |u| ≤ 1/8)
    (rv : R r v) (pr : 0 ≤ r) (lt : r<h) (hv : |v| ≤ 1/8) :
    h*v=r*u := by
  have iterate (n : ℕ) : ∃ x y, R x y ∧ 0 ≤ x ∧ x < h ∧ |y| ≤ 1/8 ∧
      h*y-x*u = n*(h*v-r*u) := by
    induction n with
    | zero => exact ⟨0,0,a.zero,le_rfl,ph,by norm_num,by simp⟩
    | succ n ih =>
      obtain ⟨x,y,z,px,xh,py,e⟩ := ih
      have t := a.plus z rv
      by_cases c : x+r < h
      · refine ⟨_,_,t,by linarith,c,small g t (by linarith) (by linarith) ?_,?_⟩
        · rw [abs_le] at py hv ⊢
          constructor <;> linarith
        · push_cast; linarith
      · have b := a.sub t rh
        refine ⟨_,_,b,by linarith,by linarith,small g b (by linarith) (by linarith) ?_,?_⟩
        · rw [abs_le] at py hv hu ⊢
          constructor <;> linarith
        · push_cast; linarith
  apply sub_eq_zero.mp
  apply squeeze (v:=h/4)
  intro n
  obtain ⟨x,y,_,px,xh,py,e⟩ := iterate n
  rw [← e, abs_le]
  rw [abs_le] at py hu
  constructor <;> nlinarith

theorem residual (a : Tests R) {h u x y : ℝ} (rh : R h u) (ph : 0<h) (xy : R x y) :
    ∃ k : ℤ, R (x-k*h) (y-k*u) ∧ 0 ≤ x-k*h ∧ x-k*h<h := by
  let k := ⌊x/h⌋
  have l : (k:ℝ)*h ≤ x := (le_div_iff₀ ph).mp (Int.floor_le _)
  have z : x < (k+1:ℝ)*h := (div_lt_iff₀ ph).mp (Int.lt_floor_add_one _)
  exact ⟨k,a.sub xy (a.copies rh k),by linarith,by linarith⟩

theorem common (a : Tests R) (g : Guard R d) (pd : 0<d) :
    ∃ t : ℝ, ∀ x y, R x y → ∃ k : ℤ, y = t*x+k := by
  by_cases short : ∃ h u, R h u ∧ 0<h ∧ h≤d
  · obtain ⟨h,w,rh,ph,hd⟩ := short
    obtain ⟨j,hj⟩ := g h w rh (by rwa [abs_of_pos ph])
    let u := w - j
    have r := a.lift rh j
    refine ⟨u/h,?_⟩
    intro x y xy
    obtain ⟨k,rv,pr,lt⟩ := residual a r ph xy
    obtain ⟨l,hl⟩ := g _ _ rv (by rw [abs_of_nonneg pr]; linarith)
    have eq := line a g r ph hd hj (a.lift rv l) pr lt hl
    refine ⟨l,?_⟩
    dsimp [u]
    field_simp
    linarith
  let S := {x : ℝ | 0<x ∧ ∃ y, R x y}
  by_cases ne : S.Nonempty
  · have low : BddBelow S := ⟨0, fun x hx => hx.1.le⟩
    obtain ⟨h,mem,upper⟩ := exists_lt_of_csInf_lt ne (show sInf S < sInf S+d by linarith)
    obtain ⟨ph,u,rh⟩ := mem
    refine ⟨u/h,?_⟩
    intro x y xy
    obtain ⟨k,rv,pr,lt⟩ := residual a rh ph xy
    have zero : x-k*h=0 := by
      by_contra h0
      have lb := csInf_le low (show x-k*h ∈ S from ⟨lt_of_le_of_ne pr (Ne.symm h0),_,rv⟩)
      exact short ⟨_,_,a.sub rh rv,by linarith,by linarith⟩
    rw [zero] at rv
    obtain ⟨j,hj⟩ := tie a g pd rv
    refine ⟨j,?_⟩
    rw [sub_eq_zero.mp zero]
    field_simp
    linarith
  · refine ⟨0,?_⟩
    intro x y xy
    have hx : x=0 := by
      rcases lt_trichotomy x 0 with l|eq|r
      · exact False.elim (ne ⟨_,sub_pos.mpr l,_,a.sub a.zero xy⟩)
      · exact eq
      · exact False.elim (ne ⟨_,r,_,xy⟩)
    subst x
    simpa using tie a g pd xy

end Turns

#print axioms Turns.small
#print axioms Turns.squeeze
#print axioms Turns.tie
#print axioms Turns.line
#print axioms Turns.residual
#print axioms Turns.common

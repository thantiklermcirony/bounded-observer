import Schedule
namespace Lines
open Real
variable {I : Type} [Fintype I]

-- S i w records a frequency supported by the transition from the baseline to i.
-- g gives the measured phases in turns. The two predicates do not assert that
-- the phase frequencies are unique. This is an output.
def Read (p : I → ℝ) (o : I) (S : I → ℝ → Prop) (t : ℝ) : Prop :=
  ∃ g : I → ℝ, (∃ k : ℝ, 1 ≤ k ∧ TimeLaw.Phases
    (Orbit.trials (fun i => log (p i)) g o) k) ∧
    ∀ i w, S i w → ∃ r : ℤ, t*w = g i - g o + r

theorem reduce (p : I → ℝ) (o : I) (S : I → ℝ → Prop) (t : ℝ) :
    Read p o S t ↔ ∃ s : ℝ, ∀ i w, S i w →
      ∃ r : ℤ, t*w = s*(log (p i)-log (p o))+r := by
  constructor
  · rintro ⟨g,h,k⟩
    obtain ⟨s,e⟩ := (Orbit.one p g o).mp h
    refine ⟨s,?_⟩
    intro i w a
    obtain ⟨r1,h1⟩ := e i
    obtain ⟨r2,h2⟩ := k i w a
    exact ⟨r1+r2,by push_cast;rw [h2,h1,add_assoc]⟩
  · rintro ⟨s,e⟩
    refine ⟨fun i => s*log (p i), (Orbit.one _ _ _).mpr ⟨s,fun i =>
       ⟨0, by simp [mul_sub]⟩⟩,?_⟩
    intro i w a
    simpa [mul_sub] using e i w a

theorem allTimes (p : I → ℝ) (o : I) (S : I → ℝ → Prop) (full : ∀ i, ∃ w, S i w)
    (a b c : ℝ) (ind : Motion.Independent a b c) :
    (Read p o S a ∧ Read p o S b ∧ Read p o S c) ↔
    ∃ s : ℝ, ∀ i w, S i w → w = s*(log (p i)-log (p o)) := by
  simp only [reduce]
  constructor
  · rintro ⟨⟨x,hx⟩,⟨y,hy⟩,⟨z,hz⟩⟩
    by_cases ne : ∃ j, log (p j) - log (p o) ≠ 0
    · obtain ⟨j,nj⟩ := ne
      obtain ⟨w,hw⟩ := full j
      refine ⟨w/(log (p j)-log (p o)),?_⟩
      intro i v hv
      obtain ⟨r,hr⟩ := hx i v hv
      obtain ⟨s,hs⟩ := hy i v hv
      obtain ⟨t,ht⟩ := hz i v hv
      obtain ⟨d,hd⟩ := hx j w hw
      obtain ⟨e,he⟩ := hy j w hw
      obtain ⟨f,hf⟩ := hz j w hw
      rw [div_mul_eq_mul_div,eq_div_iff nj,← sub_eq_zero]
      apply Motion.collapse (u:=log (p j)-log (p o)) (v:=-(log (p i)-log (p o))) ind r s t d e f
      · linear_combination (log (p j)-log (p o))*hr - (log (p i)-log (p o))*hd
      · linear_combination (log (p j)-log (p o))*hs - (log (p i)-log (p o))*he
      · linear_combination (log (p j)-log (p o))*ht - (log (p i)-log (p o))*hf
    · push Not at ne
      refine ⟨0,?_⟩
      intro i w s
      rw [zero_mul]
      apply Motion.unique ind
      · simpa [ne i] using hx i w s
      · simpa [ne i] using hy i w s
  · rintro ⟨s,rate⟩
    have each (t : ℝ) : ∃ u : ℝ, ∀ i w, S i w →
        ∃ r : ℤ, t*w = u*(log (p i)-log (p o))+r :=
      ⟨t*s,fun i w h => ⟨0,by rw [rate i w h];simp [mul_assoc]⟩⟩
    exact ⟨each a,each b,each c⟩

theorem select (p : I → ℝ) (o : I) (S : I → ℝ → Prop) (full : ∀ i, ∃ w, S i w) :
    (Read p o S 1 ∧ Read p o S (√2/4) ∧ Read p o S (√3/4)) ↔
    ∃ s : ℝ, ∀ i w, S i w → w = s*(log (p i)-log (p o)) :=
  allTimes p o S full _ _ _ Schedule.schedule

end Lines
#print axioms Lines.reduce
#print axioms Lines.allTimes
#print axioms Lines.select

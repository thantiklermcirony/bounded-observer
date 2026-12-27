import FromInside.FromTheLaw
open Matrix InsideKernel InsideKernel.Reconstruction InsideKernel.Balls InsideKernel.FromTheLaw
namespace Record274
noncomputable section
set_option maxHeartbeats 3000000
set_option maxRecDepth 16000

/-! Keeping the entire Directions object and every named edge fixed,
change only the operation performed inside each ball. -/

def tune (t x : ℝ) : ℝ := x + (t-1)*x^2

theorem tune_zero (t : ℝ) : tune t 0 = 0 := by simp [tune]

theorem tune_at_one (t : ℝ) : tune t 1 = t := by unfold tune; ring

theorem tune_slope (t : ℝ) : HasDerivAt (tune t) 1 0 := by
  have h := (hasDerivAt_id' (0:ℝ)).add (((hasDerivAt_id' (0:ℝ)).pow 2).const_mul (t-1))
  simp only [Nat.cast_ofNat, Nat.reduceSub, pow_one, mul_zero, zero_mul, add_zero] at h
  exact h

theorem same_slope {f : ℝ → ℝ} {c : ℝ} (t : ℝ) (h : HasDerivAt f c 0) :
    HasDerivAt (fun x => f (tune t x)) c 0 := by
  have hf : HasDerivAt f c (tune t 0) := by rwa [tune_zero]
  simpa [Function.comp_def] using hf.comp (0:ℝ) (tune_slope t)

universe u v
section
variable {V : Type u} {L : Links.{u,v} V} {W : ∀ x, L.Hom x x → ℂ}
   {D : Directions L W} (B : Edges D)

def adjust (t : ℝ) : Edges D :=
  { B with
    bring := fun z => B.bring (tune t z)
    at_rest := by intro x m; rw [tune_zero]; exact B.at_rest x m
    still_there := fun z => B.still_there (tune t z) }

theorem adjusted_doubt (t z : ℝ) (x : Place) (m : Mover D x) :
    (adjust B t).doubt z x m = B.doubt (tune t z) x m := rfl

theorem adjusted_read (t z : ℝ) (x : Place) (m : Mover D x) :
    (adjust B t).reads z x m = B.reads (tune t z) x m := by
  simp only [Edges.reads, Edges.chance, adjust, tune_zero]
  rfl

theorem keep_rulers (t η : ℝ) (h : TwoRulersAgree B η) : TwoRulersAgree (adjust B t) η := by
  intro x m
  exact same_slope t (h x m)

theorem keep_table (t : ℝ) (T : Place → Matrix (Fin 4) (Fin 4) ℝ)
    (h : ClocksRead B T) : ClocksRead (adjust B t) T := by
  refine ⟨h.1, ?_⟩
  intro x m
  simp only [adjusted_read]
  exact same_slope t (h.2 x m)

theorem any_reachable_answer (t : ℝ) (x : Place) (m : Mover D x) :
    (adjust B t).reads 1 x m = B.reads t x m := by rw [adjusted_read,tune_at_one]

theorem independent_of_finite_control (η : ℝ) (T : Place → Matrix (Fin 4) (Fin 4) ℝ)
    (h : TwoRulersAgree B η) (hT : ClocksRead B T)
    (x : Place) (m : Mover D x) (v : ℝ) (hv : v ≠ 0)
    (hd : HasDerivAt (fun ε => B.reads ε x m) v 0) :
    ∃ t, TwoRulersAgree (adjust B t) η ∧ TwoRulersAgree (adjust B 0) η ∧
      ClocksRead (adjust B t) T ∧ ClocksRead (adjust B 0) T ∧
      (adjust B t).reads 1 x m ≠ (adjust B 0).reads 1 x m := by
  have hn : ∃ t, B.reads t x m ≠ B.reads 0 x m := by
    by_contra! h0
    have he : (fun ε => B.reads ε x m) = (fun _ : ℝ => B.reads 0 x m) := funext h0
    rw [he] at hd
    exact hv (hd.unique (hasDerivAt_const _ _))
  obtain ⟨t,ht⟩ := hn
  refine ⟨t, keep_rulers B t η h, keep_rulers B 0 η h,
    keep_table B t T hT,keep_table B 0 T hT, ?_⟩
  rwa [any_reachable_answer,any_reachable_answer]

end

/-- Two admissible interiors on a single example of the actual released web. -/
theorem same_web_different_finite_readings {η : ℝ} (hη : 0 < η) :
    ∃ (D : Directions (rooms cap) (left cap)) (B : Edges D) (t : ℝ) (m : Mover D 0),
    (∀ F : Finset _, Law (anyStep (L := (rooms cap).sub F) fun x w => left cap x w)) ∧
    Enough D ∧ TwoRulersAgree (adjust B t) η ∧ TwoRulersAgree (adjust B 0) η ∧
    ClocksRead (adjust B t) (fun _ => diagonal ![6*η/Real.pi,0,0,0]) ∧
    ClocksRead (adjust B 0) (fun _ => diagonal ![6*η/Real.pi,0,0,0]) ∧
    (adjust B t).reads 1 0 m ≠ (adjust B 0).reads 1 0 m := by
  obtain ⟨D,B,law,enough,pays,table,_⟩ := a_lawful_world_with_gravity hη
  obtain ⟨m,hm⟩ := enough 0
  have h := table.2 0 (m 0)
  have ht : (fun a => (m 0).motion a 0) = ten 0 := funext (hm 0)
  have ht' : seen (diagonal ![6*η/Real.pi,0,0,0]) (ten 0) = 6*η/Real.pi := by
    simp [seen, ten, Fin.sum_univ_four]
  rw [ht,ht'] at h
  have hw := B.wide_pos
  obtain ⟨t,k⟩ := independent_of_finite_control B η _ pays table 0 (m 0) _ (by positivity) h
  exact ⟨D,B,t,m 0,law,enough,k⟩

theorem coin_slope (a b : ℝ) :
    HasDerivAt (fun x : ℝ => (1-x)*a+x*b) (b-a) 0 := by
  have h := (((hasDerivAt_id' (0:ℝ)).const_sub 1).mul_const a).add
    ((hasDerivAt_id' (0:ℝ)).mul_const b)
  convert h using 1
  ring

theorem rare_versus_weak (a b c d η : ℝ)
    (h : HasDerivAt (fun x : ℝ => (1-x)*a+x*b) (η*(d-c)) 0) :
    b-a = η*(d-c) := (coin_slope a b).unique h

theorem tidal_combination (k phi : ℝ) :
    2*k + 2*(-k-phi) = -2*phi := by ring

theorem invert_Q (K q g dq : ℝ) (hq : q ≠ 0) (h : dq=K-q*g) :
    (K-dq)/q = g := by rw [h]; field_simp; ring

theorem tidal_mass (k r m : ℝ) (hr : 0 < r) (h : k=m/r^3) :
    k*r^3=m := by rw [h]; field_simp

theorem history_P (p r dr dp M : ℝ) (hp : 0 < p) (hr : 0 < r)
    (h : dr = ((1-2*M/r)*p^2-1)/(2*p)) (hd : dp = -M*p^2/r^2) :
    (dr*p-r*dp)/p^2 = (1-(1/p)^2)/2 := by rw [h,hd]; field_simp; ring

theorem history_accel (p r M dp : ℝ) (hp : 0 < p) (hr : 0 < r)
    (h : dp = -M*p^2/r^2) : dp/p^3 = -(M/r^3)*(r/p) := by rw [h]; field_simp

theorem first_order_reduction (h dh P dP K : ℝ) (he : dh = 2*K-h^2) :
    -K*P+dh*P/2+h*dP/2=h*(dP+h*P/2)/2-3*h^2*P/4 := by rw [he]; ring

theorem weight_from_p (p r M dp : ℝ) (hp : 0 < p) (hr : 0 < r)
    (h : dp = -M*p^2/r^2) : M = -(r/p)^2*dp := by rw [h]; field_simp

theorem averaged_balance (p w P dP dw dp M : ℝ) (h : M = -P^2*dp) :
    w*M = p*(dw*P^2+2*w*P*dP) - (dp*w*P^2+p*dw*P^2+2*p*w*P*dP) := by
  rw [h]; ring

theorem kernel_from_radial (K q g dq : ℝ) (h : dq=K-q*g) :
    2*K+q^2+2*q*g=4*K+q^2-2*dq := by rw [h]; ring

theorem reciprocal_radius (p r v K : ℝ) (hp : 0 < p) (hr : 0 < r)
    (h : v=((1-2*K*r^2)*p^2-1)/(2*p)) :
    2*K+(1/(p*r))^2+2*(1/(p*r))*(v/r)=1/r^2 := by
  rw [h]; field_simp; ring

theorem recover_Q (K w r p s n dU dN : ℝ) (hk : K ≠ 0)
    (hr : 0 < r) (hp : 0 < p) (hn : n=s+1/p)
    (hU : dU=w-3*K*s/r) (hN : dN=w-3*K*n/r) :
    (dU-dN)/(3*K)=1/(p*r) := by rw [hU,hN,hn]; field_simp; ring

theorem recover_flux (r p q g K md kU : ℝ)
    (hr : 0 < r) (hp : 0 < p) (hq : q=1/(p*r)) (hk : kU=md*p/r^3-3*K*g) :
    q*r^4*(kU+3*g*K)=md := by rw [hq,hk]; field_simp; ring

theorem first_jet_difference (x y P B : ℝ) :
    (x*B/2-3*x^2*P/4)-(y*B/2-3*y^2*P/4)=(x-y)*(B/2-3*(x+y)*P/4) := by ring

theorem quotient_difference (x y a b : ℝ) (hx : 0 < x) (hy : 0 < y)
    (ha : a=x^2) (hb : b=y^2) :
    1/x-1/y = (b-a)/(x*y*(x+y)) := by
  have : 0 < x+y := by positivity
  rw [ha,hb]; field_simp; ring

theorem branch_covariance (a b c d t : ℝ) :
    (1-t)*(a*b)+t*(c*d) - ((1-t)*a+t*c)*((1-t)*b+t*d)
      = t*(1-t)*(a-c)*(b-d) := by ring

theorem memory_monotone_integrand (a b x : ℝ) (ha : 0 < a) (hab : a<b)
    (hx : 0<x) (hy : x<1) :
    a*x/(1-x+a*x) < b*x/(1-x+b*x) := by
  have hb := ha.trans hab
  have h : 0<1-x := by linarith
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  nlinarith [mul_pos (mul_pos (sub_pos.mpr hab) hx) h]

theorem local_late_estimates (v s h B : ℝ) (hs : 0<s) (hh : 0<h)
    (hB : v^3=4*h*B) :
    (s*v)^3/(4*(s*h))=s^2*B ∧ (s*v)^3/(4*h)=s^3*B := by
  constructor <;> rw [mul_pow,hB] <;> field_simp

theorem two_plateau_data (J H G v s B : ℝ) (hs : 0<s) (hh : 0<H)
    (hJ : J=s*v) (hG : G=s*H) (hB : v^3=4*H*B) :
    G/H=s ∧ (J/(G/H))^3/(4*H)=B := by
  have e : G/H=s := by rw [hG]; field_simp
  refine ⟨e,?_⟩
  rw [e,hJ,mul_div_cancel_left₀ _ hs.ne',hB]
  field_simp

theorem label_ambiguity (J H G k : ℝ) (h : 0<k) :
    J/k / ((G/k)/H)=J/(G/H) := by
  by_cases hH : H=0
  · simp [hH]
  by_cases hG : G=0
  · simp [hG]
  field_simp

theorem late_first_correction (s F c : ℝ) (h : 3*c*F/2=s) :
    -c+3*c^2*F/2+c*(s-1)=2*c*(s-1) := by
  linear_combination c*h

end

#print axioms tune_zero
#print axioms tune_at_one
#print axioms tune_slope
#print axioms same_slope
#print axioms adjusted_doubt
#print axioms adjusted_read
#print axioms keep_rulers
#print axioms keep_table
#print axioms any_reachable_answer
#print axioms independent_of_finite_control
#print axioms same_web_different_finite_readings
#print axioms coin_slope
#print axioms rare_versus_weak
#print axioms tidal_combination
#print axioms invert_Q
#print axioms tidal_mass
#print axioms history_P
#print axioms history_accel
#print axioms first_order_reduction
#print axioms weight_from_p
#print axioms averaged_balance
#print axioms kernel_from_radial
#print axioms reciprocal_radius
#print axioms recover_Q
#print axioms recover_flux
#print axioms first_jet_difference
#print axioms quotient_difference
#print axioms branch_covariance
#print axioms memory_monotone_integrand
#print axioms local_late_estimates
#print axioms two_plateau_data
#print axioms label_ambiguity
#print axioms late_first_correction
end Record274

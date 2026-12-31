import Mathlib

/-! One unread interval and exchange dynamics. Selected algebraic results. -/
noncomputable section
namespace Motion462

def Readable (a b g : ℝ → ℝ) : Prop :=
  ∃ u v z : ℝ, ∀ x, g x = u + v * a x + z * b x

theorem readableLinear {a b f g : ℝ → ℝ} (hf : Readable a b f) (hg : Readable a b g)
    (c d : ℝ) : Readable a b (fun x => c * f x + d * g x) := by
  obtain ⟨u,v,z,h⟩ := hf
  obtain ⟨r,s,t,k⟩ := hg
  refine ⟨c*u+d*r,c*v+d*s,c*z+d*t,fun x => ?_⟩
  dsimp
  rw [h,k]
  ring

theorem touch (x a b c : ℝ) (h : ∀ y : ℝ, 0 ≤ a*y^2+b*y+c)
    (hz : ∀ y : ℝ, a*y^2+b*y+c = 0 ↔ x = y) :
    0 < a ∧ ∀ y : ℝ, a*y^2+b*y+c = a*(x-y)^2 := by
  have d := (hz x).mpr rfl
  have inc : 0 < a*(x+1)^2+b*(x+1)+c :=
    lt_of_le_of_ne (h _) (Ne.symm (mt (hz _).mp (by linarith)))
  have ha : 0 < a := by linarith [h (x-1)]
  have hs : 2*a*x+b=0 := by
    have hv := h (-b/(2*a))
    field_simp at hv
    have du := congrArg (fun r : ℝ => 4*a*r) d
    nlinarith [sq_nonneg (2*a*x+b)]
  refine ⟨ha,fun y => ?_⟩
  linarith [congrArg (fun r : ℝ => r*(x-y)) hs]

theorem extract (a b w : ℝ → ℝ)
    (h : ∀ y : ℝ, Readable a b (fun x => w x*(x-y)^2)) :
    Readable a b w ∧ Readable a b (fun x => x*w x) ∧
    Readable a b (fun x => x^2*w x) := by
  have u := readableLinear (h (-1)) (h 1) (1/2) (1/2)
  have v := readableLinear u (h 0) 1 (-1)
  have z := readableLinear (h (-1)) (h 1) (1/4) (-1/4)
  refine ⟨?_,?_,?_⟩
  · convert v using 1
    funext x
    ring
  · convert z using 1
    funext x
    ring
  · convert h 0 using 1
    funext x
    ring

theorem oddPart {a b g : ℝ → ℝ} (ha : ∀ x, a (-x) = a x)
    (hb : ∀ x, b (-x) = -b x) (h : Readable a b g) :
    ∃ z : ℝ, ∀ x, g x - g (-x) = 2*z*b x := by
  obtain ⟨u,v,z,hg⟩ := h
  refine ⟨z,fun x => ?_⟩
  rw [hg, hg, ha, hb]
  ring

theorem evenWeight {a b w : ℝ → ℝ} (ha : ∀ x, a (-x) = a x)
    (hb : ∀ x, b (-x) = -b x) (hw : ∀ x, 0 < w x)
    (h : ∀ y : ℝ, Readable a b (fun x => w x*(x-y)^2)) :
    ∀ x, w (-x) = w x := by
  obtain ⟨f,g,k⟩ := extract a b w h
  obtain ⟨r,hr⟩ := oddPart ha hb f
  obtain ⟨s,hs⟩ := oddPart ha hb g
  obtain ⟨t,ht⟩ := oddPart ha hb k
  have b1 : b 1 ≠ 0 := by
    intro e
    have u := hs 1
    rw [e] at u
    linarith [hw 1, hw (-1)]
  have b2 : b 2 ≠ 0 := by
    intro e
    have u := hs 2
    rw [e] at u
    linarith [hw 2, hw (-2)]
  have e1 : t-r = 0 := by
    exact (mul_eq_zero.mp (show (t-r)*b 1=0 by linarith [ht 1,hr 1])).resolve_right b1
  have e2 : t-4*r = 0 := by
    exact (mul_eq_zero.mp (show (t-4*r)*b 2=0 by linarith [ht 2,hr 2])).resolve_right b2
  have h0 : r=0 := by linarith
  intro x
  have q := hr x
  rw [h0] at q
  linarith

theorem evenPart {a b g : ℝ → ℝ} (ha : ∀ x, a (-x) = a x)
    (hb : ∀ x, b (-x) = -b x) (h : Readable a b g)
    (he : ∀ x, g (-x) = g x) :
    ∃ v : ℝ, ∀ x, g x - g 0 = v*(a x-a 0) := by
  obtain ⟨u,v,z,hg⟩ := h
  refine ⟨v,fun x => ?_⟩
  have c := hg (-x)
  have d := hg (-0)
  rw [he,ha,hb] at c d
  linarith [hg x,hg 0]

theorem forceScale (w : ℝ → ℝ) (hw : 0 < w 0) (q B : ℝ) (hB : 0 < B)
    (he : ∀ x : ℝ, w x*(1+q*x^2) = w 0)
    (hcap : ∀ x : ℝ, x^2*w x ≤ B) (hp : ∀ x, 0 < w x) : 0 < q := by
  by_contra! hn
  let x := B / w 0 + 1
  have hx : B < x*w 0 := by
    dsimp [x]
    rw [add_mul,div_mul_cancel₀ _ hw.ne']
    linarith
  have h1 : 1 ≤ x := by dsimp [x]; linarith [div_pos hB hw]
  have h2 : w 0 ≤ w x := by
    have neg := mul_nonpos_of_nonpos_of_nonneg hn
      (mul_nonneg (sq_nonneg x) (hp x).le)
    linarith [he x]
  have h3 := mul_le_mul_of_nonneg_left h2 (sq_nonneg x)
  have h4 := mul_le_mul_of_nonneg_right (show x ≤ x^2 by nlinarith) hw.le
  linarith [hcap x]

/-- Rational frequency response from readability, parity and boundedness alone. -/
theorem forcedShape {a b w : ℝ → ℝ} (ha : ∀ x, a (-x) = a x)
    (hb : ∀ x, b (-x) = -b x) (hz : a 0 = 1) (hcap : ∀ x, -1 ≤ a x ∧ a x ≤ 1)
    (hw : ∀ x, 0 < w x) (h : ∀ y : ℝ, Readable a b (fun x => w x*(x-y)^2)) :
    ∃ q u v : ℝ, 0 < q ∧ 0 < u ∧ v ≠ 0 ∧ ∀ x : ℝ,
      w x = w 0 / (1+q*x^2) ∧ 1-a x = u*x^2*w x ∧ b x = v*x*w x := by
  have he := evenWeight ha hb hw h
  obtain ⟨f,g,k⟩ := extract a b w h
  obtain ⟨c,hc⟩ := evenPart ha hb f he
  obtain ⟨r,hr⟩ := evenPart ha hb k (fun x => by rw [neg_sq,he])
  obtain ⟨s,hs⟩ := oddPart ha hb g
  have hi (x : ℝ) : x^2*w x = -r*(1-a x) := by
    have u := hr x
    rw [hz] at u
    linarith
  have h1 : 0 < -r := by
    by_contra! hh
    have hh' := mul_nonpos_of_nonpos_of_nonneg hh (sub_nonneg.mpr (hcap 1).2)
    linarith [hi 1,hw 1]
  have h2 (x : ℝ) : x*w x = s*b x := by
    have e := hs x
    rw [he] at e
    linarith
  have sn : s ≠ 0 := by
    intro e
    have u := h2 1
    rw [e] at u
    linarith [hw 1]
  have rn : r ≠ 0 := by linarith
  have eq (x : ℝ) : w x*(1+c/(-r)*x^2) = w 0 := by
    field_simp
    linarith [congrArg (fun z : ℝ => c*z) (hi x),
      congrArg (fun z : ℝ => r*z) (hc x),congrArg (fun z : ℝ => r*c*z) hz]
  have qpos : 0 < c/(-r) := by
    apply forceScale w (hw 0) _ (2*(-r)) (by positivity) eq _ hw
    intro x
    rw [hi]
    exact (mul_le_mul_of_nonneg_left (show 1-a x ≤ 2 by linarith [(hcap x).1]) h1.le).trans_eq
      (mul_comm _ _)
  refine ⟨c/(-r),1/(-r),1/s,qpos,by positivity,one_div_ne_zero sn,fun x => ⟨?_,?_,?_⟩⟩
  · exact (eq_div_iff (by positivity)).mpr (eq x)
  · field_simp
    linarith [hi x]
  · field_simp
    linarith [h2 x]

theorem oneRead (a b c d e : ℝ → ℝ)
    (ha : ∀ x, a (-x) = a x) (hb : ∀ x, b (-x) = -b x)
    (hz : a 0 = 1) (hcap : ∀ x, -1 ≤ a x ∧ a x ≤ 1)
    (h : ∀ y : ℝ, Readable a b (fun x => c x*y^2+d x*y+e x))
    (hp : ∀ x y : ℝ, 0 ≤ c x*y^2+d x*y+e x)
    (hs : ∀ x y : ℝ, c x*y^2+d x*y+e x = 0 ↔ x = y) :
    ∃ q u v : ℝ, 0 < q ∧ 0 < u ∧ v ≠ 0 ∧ 0 < c 0 ∧ ∀ x y : ℝ,
      c x*y^2+d x*y+e x = c 0 / (1+q*x^2)*(x-y)^2 ∧
      1-a x = u*x^2*c x ∧ b x = v*x*c x := by
  have ht (x : ℝ) := touch x (c x) (d x) (e x) (hp x) (hs x)
  have hr (y : ℝ) : Readable a b (fun x => c x*(x-y)^2) := by
    convert h y using 1
    exact funext (fun x => ((ht x).2 y).symm)
  obtain ⟨q,u,v,hq,hu,hv,g⟩ := forcedShape ha hb hz hcap (fun x => (ht x).1) hr
  refine ⟨q,u,v,hq,hu,hv,(ht 0).1,fun x y => ⟨?_,(g x).2⟩⟩
  rw [(ht x).2 y, (g x).1]

theorem exponentialScore (x y l : ℝ) (hl : 0 < l) :
    1 - ((1-(y/l)^2) * (l^2/(l^2+x^2)) + 2*(y/l)*(l*x/(l^2+x^2)))
    = (x-y)^2/(l^2+x^2) := by
  field_simp
  ring

section Operators
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
local notation "ip" => @inner ℝ E _

/-- R applied to p-c gives z. This balance holds for a skew generator. -/
theorem energyIdentity (p c z : E) (g : E → E)
    (skew : ∀ x, ip x (g x) = 0) (eq : p - c = z - g z) :
    ip (p-c) z = ‖z‖^2 := by
  rw [eq,inner_sub_left, real_inner_comm z (g z),skew,sub_zero,real_inner_self_eq_norm_sq]

/-- A single resolvent correlation evaluates a square plus dissipated energy. -/
theorem oneBell (p c z : E) (g : E → E) (eq : p - c = z - g z) :
    ‖p‖^2 - ip (p+c) z = ‖z-p‖^2 - ip z (g z) := by
  have h := congrArg (fun x => ip x z) eq
  simp only [inner_sub_left,real_inner_self_eq_norm_sq] at h
  rw [inner_add_left,norm_sub_sq_real,real_inner_comm p z, real_inner_comm (g z) z]
  linarith

theorem detects (p c z : E) (g : E → E)
    (diss : ∀ x, ip x (g x) ≤ 0) (eq : p - c = z - g z) :
    0 ≤ ‖p‖^2 - ip (p+c) z := by
  rw [oneBell p c z g eq]
  linarith [diss z,sq_nonneg ‖z-p‖]

theorem exactBell (p c z : E) (g : E → E)
    (diss : ∀ x, ip x (g x) ≤ 0) (eq : p - c = z - g z)
    (zero : ‖p‖^2 - ip (p+c) z = 0) : g p = c := by
  rw [oneBell p c z g eq] at zero
  have hn : ‖z-p‖=0 := by nlinarith [diss z]
  have h := sub_eq_zero.mp (norm_eq_zero.mp hn)
  rw [h] at eq
  exact (sub_right_inj.mp eq).symm

theorem exactConverse (p c z : E) (g : E → E)
    (inj : Function.Injective (fun x => x - g x)) (eq : p - c = z - g z)
    (matchG : g p = c) (skew : ip p c = 0) :
    ‖p‖^2 - ip (p+c) z = 0 := by
  have h : p=z := inj (show p - g p = z - g z by rw [matchG,eq])
  rw [← h,inner_add_left,real_inner_comm p c,skew,real_inner_self_eq_norm_sq]
  ring
end Operators

theorem phaseCost (x y l t e : ℝ) (hl : 0 < l)
    (he : |e| ≤ 2) (hd : |e| ≤ t * |x-y|) :
    e^2 ≤ ((l*t)^2 + (2+t * |y|)^2) * ((x-y)^2/(l^2+x^2)) := by
  have hu : |e| * |x| ≤ (2+t * |y|) * |x-y| := by
    calc
      _ ≤ |e| * (|x-y| + |y|) := by
        apply mul_le_mul_of_nonneg_left _ (abs_nonneg _)
        simpa using (abs_add_le (x-y) y)
      _ ≤ _ := by
        linarith [mul_le_mul_of_nonneg_right he (abs_nonneg (x-y)),
          mul_le_mul_of_nonneg_right hd (abs_nonneg y)]
  have h1 := pow_le_pow_left₀ (by positivity) hu 2
  have h2 := pow_le_pow_left₀ (abs_nonneg _) hd 2
  simp only [mul_pow, sq_abs] at h1 h2
  rw [← mul_div_assoc, le_div_iff₀ (by positivity)]
  linarith [mul_le_mul_of_nonneg_right h2 (sq_nonneg l)]

theorem graphStar (n b x : ℝ) :
    b * (2*(n-1)*((n-2)*x)-(n-2)^2*x) = n*b*((n-2)*x) := by ring

theorem reuseCeiling (r p e : ℝ) (large : e^2 ≤ r) (cap : r ≤ 4*(1-p)) :
    p ≤ 1-e^2/4 := by linarith

theorem clockBias (r eta a q : ℝ) (h : |a-q| ≤ eta) (hr : 0 < r) :
    |a/r-q/r| ≤ eta/r := by
  rw [← sub_div,abs_div,abs_of_pos hr]
  exact div_le_div_of_nonneg_right h hr.le

theorem shapeConverse (x y l : ℝ) (hl : 0 < l) :
    (x-y)^2/(l^2+x^2) = 0 ↔ x=y := by
  have h : l^2+x^2 ≠ 0 := by positivity
  rw [div_eq_zero_iff, or_iff_left h, sq_eq_zero_iff, sub_eq_zero]

theorem fitCurvature (c z : ℝ) (hc : 0 < z) (h : z^2 ≤ c) :
    0 < c := by linarith [sq_pos_of_pos hc]

theorem sumGap {ι : Type*} (s : Finset ι) (m e loss : ι → ℝ) (C : ℝ)
    (hm : ∀ i ∈ s, 0 ≤ m i) (gap : ∀ i ∈ s, (e i)^2 ≤ C*loss i) :
    2*(∑ i ∈ s, m i*(e i)^2) ≤ (2*C)*(∑ i ∈ s, m i*loss i) := by
  rw [Finset.mul_sum,Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i hi
  linarith [mul_le_mul_of_nonneg_left (gap i hi) (hm i hi)]

theorem calibration (v ahat q h : ℝ)
    (estimate : |ahat-q| ≤ h) (pass : ahat+h ≤ v) : q ≤ v := by
  linarith [(abs_le.mp estimate).1]

theorem pairLimit (C q t m : ℝ) (hc : 0 ≤ C)
    (certificate : t ≤ C*q) (accuracy : q ≤ m) : t ≤ C*m :=
  certificate.trans (mul_le_mul_of_nonneg_left accuracy hc)

theorem mixtureError (p q r : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (hr : 0 ≤ r)
    (h : p*q+r=0) : p*q=0 ∧ r=0 := by
  have g := mul_nonneg hp hq
  constructor <;> linarith

/-- A bounded tail cannot sustain the growing solution of the clock recurrence. -/
theorem shrinking (u : ℕ → ℝ) (r : ℝ) (hr : |r| < 1)
    (h : ∀ k, u k = r*u (k+1)) (bd : ∀ k, |u k| ≤ 2) :
    ∀ k, u k = 0 := by
  intro k
  have it (n : ℕ) : u k = r^n * u (k+n) := by
    induction n with
    | zero => simp
    | succ n ih =>
      calc
        _ = r^n * u (k+n) := ih
        _ = r^n * (r * u (k+n+1)) := by rw [← h]
        _ = _ := by rw [pow_succ, mul_assoc, ← Nat.add_assoc]
  by_contra ne
  have pos := abs_pos.mpr ne
  obtain ⟨n,hn⟩ := exists_pow_lt_of_lt_one (show 0 < |u k|/2 by positivity) hr
  have up : |u k| ≤ |r|^n * 2 := by
    calc
      _ = |r|^n * |u (k+n)| := by rw [← abs_pow, ← abs_mul, ← it]
      _ ≤ _ := mul_le_mul_of_nonneg_left (bd _) (by positivity)
  linarith

theorem geometricTail (p : ℕ → ℝ) (r : ℝ) (hr : |r| < 1) (bd : ∀ k, |p k| ≤ 1)
    (recurrence : ∀ k, (1+r^2)*p (k+1) = r*(p k+p (k+2))) :
    ∀ k, p k = p 0*r^k := by
  let u := fun k => p (k+1)-r*p k
  have eq : ∀ k, u k = r*u (k+1) := by
    intro k
    dsimp [u]
    linarith [recurrence k]
  have h : ∀ k, |u k| ≤ 2 := by
    intro k
    apply (abs_sub _ _).trans
    rw [abs_mul]
    have q := mul_le_mul hr.le (bd k) (abs_nonneg _) zero_le_one
    linarith [bd (k+1)]
  have z := shrinking u r hr eq h
  intro k
  induction k with
  | zero => simp
  | succ k ih =>
    have a : p (k+1) = r*p k := sub_eq_zero.mp (z k)
    rw [a,ih,pow_succ]
    ring

theorem coarsen (r : ℝ) (m j : ℕ) : r^(m*j) = (r^m)^j := pow_mul r m j

theorem readoutMemory (v : ℕ → ℕ) (h : ∀ k, v k + 1 ≤ v (k+1)) (m : ℕ) :
    m + 1 ≤ v m + 1 := by
  induction m with
  | zero => omega
  | succ k ih =>
    have := h k
    omega

theorem discreteRead (r a b c d : ℝ) (hr : |r| < 1)
    (circle : a^2+b^2 = 1) (model : c^2+d^2 = 1) :
    let D := 1-2*r*a+r^2
    let h := (1-r)*(a-r)/D
    let j := (1-r)*b/D
    ((a-c)^2+(b-d)^2)/D =
      2*(1-r*c)*(1+2*r*h/(1-r))/(1-r^2)-2*(c*h+d*j)/(1-r) := by
  have small := abs_lt.mp hr
  have h1 : 0 < 1-r := by linarith
  have h2 : 0 < 1-r^2 := by nlinarith [mul_pos h1 (show 0 < 1+r by linarith)]
  have h3 : 0 < 1-2*r*a+r^2 := by
    by_contra! h
    have he : (a-r)^2+b^2 ≤ 0 := by linarith
    have hb : b = 0 := by nlinarith [sq_nonneg (a-r)]
    have ha : a = r := by nlinarith [sq_nonneg b]
    rw [ha,hb] at circle
    linarith
  have h4 : (a-c)^2+(b-d)^2 = 2*(1-a*c-b*d) := by linarith
  dsimp only
  rw [h4]
  generalize hD : 1-2*r*a+r^2 = D at h3 ⊢
  field_simp [h3.ne']
  rw [← hD]
  ring

end Motion462

#print axioms Motion462.readableLinear
#print axioms Motion462.touch
#print axioms Motion462.extract
#print axioms Motion462.oddPart
#print axioms Motion462.evenWeight
#print axioms Motion462.evenPart
#print axioms Motion462.forceScale
#print axioms Motion462.forcedShape
#print axioms Motion462.oneRead
#print axioms Motion462.exponentialScore
#print axioms Motion462.energyIdentity
#print axioms Motion462.oneBell
#print axioms Motion462.detects
#print axioms Motion462.exactBell
#print axioms Motion462.exactConverse
#print axioms Motion462.phaseCost
#print axioms Motion462.graphStar
#print axioms Motion462.reuseCeiling
#print axioms Motion462.clockBias
#print axioms Motion462.shapeConverse
#print axioms Motion462.fitCurvature
#print axioms Motion462.sumGap
#print axioms Motion462.calibration
#print axioms Motion462.pairLimit
#print axioms Motion462.mixtureError
#print axioms Motion462.shrinking
#print axioms Motion462.geometricTail
#print axioms Motion462.coarsen
#print axioms Motion462.readoutMemory
#print axioms Motion462.discreteRead

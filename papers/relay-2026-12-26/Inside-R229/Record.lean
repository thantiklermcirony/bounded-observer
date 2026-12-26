import Mathlib.Analysis.Real.Sqrt
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.Linarith

namespace Record229
noncomputable section
set_option maxHeartbeats 1400000
set_option maxRecDepth 6000

/- Rows: 00,01,02,03,11,12,13,22,23,33.
   Unknowns: isotropic, Ricci, RR, RP, PP, RRR, RRP, RPP, PPP, flow.
   Each row's denominators are cleared in certificate.py. -/
theorem local_matrix (x0 x1 x2 x3 x4 x5 x6 x7 x8 x9 : ℝ)
    (h0 : 16 * x0 + 173 * x1 - 11536 * x2 - 112832 * x3 - 16384 * x4 - 1152 * x5 + 71168 * x6 - 1998848 * x7 - 131072 * x8 + 16 * x9 = 0)
    (h1 : - 90 * x2 - 3920 * x3 + 218884 * x4 - 801 * x5 - 48504 * x6 + 907392 * x7 + 10844160 * x8 = 0)
    (h2 : 366 * x2 - 24752 * x3 - 156128 * x4 + 3204 * x5 - 93144 * x6 - 1875840 * x7 - 6475776 * x8 = 0)
    (h3 : - 36 * x2 - 4208 * x3 + 64500 * x4 - 267 * x5 - 24624 * x6 + 197888 * x7 + 2951168 * x8 = 0)
    (h4 : - 384 * x0 + 1432 * x1 - 603243 * x2 - 5713492 * x3 + 56458112 * x4 - 6817632 * x5 - 96779520 * x6 + 30480384 * x7 + 2295988224 * x8 = 0)
    (h5 : 24 * x1 - 384 * x2 + 1001179 * x3 + 18622992 * x4 + 1536 * x5 + 7093392 * x6 + 146908416 * x7 + 743817216 * x8 = 0)
    (h6 : 12 * x1 - 96 * x2 + 1024123 * x3 + 4735920 * x4 - 192 * x5 + 7668576 * x6 + 85896960 * x7 + 219168768 * x8 = 0)
    (h7 : - 384 * x0 + 1432 * x1 - 645291 * x2 - 17806168 * x3 - 101131008 * x4 - 6840672 * x5 - 175737600 * x6 - 1491234816 * x7 - 4236509184 * x8 = 0)
    (h8 : 24 * x1 - 384 * x2 + 883579 * x3 + 12924816 * x4 + 1536 * x5 + 7065648 * x6 + 120212736 * x7 + 562151424 * x8 = 0)
    (h9 : - 384 * x0 + 1432 * x1 - 693483 * x2 - 7127380 * x3 + 44279680 * x4 - 6817632 * x5 - 95852544 * x6 + 7821312 * x7 + 1937375232 * x8 = 0)
    : x0 = 0 ∧ x1 = 0 ∧ x2 = 0 ∧ x3 = 0 ∧ x4 = 0 ∧ x5 = 0 ∧ x6 = 0 ∧ x7 = 0 ∧ x8 = 0 ∧ x9 = 0 := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,?_,?_,?_⟩
  · have cert : 7429945259357128207592848834560 * x0 = 0 := by
      linear_combination - 122249595298502100591320026505984 * h1 - 90347106711935273956889521177600 * h2 - 166131333996708209098959391381248 * h3 + 134667156267413840269083684023 * h4 - 5976922588322856678627501705976 * h5 - 10046209974098199096211964642816 * h6 - 167638473488594219208921211936 * h7 + 12154506916886648890934108976504 * h8 + 13622501441604524232564484073 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 2418601972446981838409130480 * x1 = 0 := by
      linear_combination - 9161333483030472458477768512 * h1 - 6046226771133674150992966400 * h2 - 38324136380760779201160362304 * h3 + 15013516386576353955281299 * h4 - 614688702504233229787257098 * h5 - 1117487730072819892473846148 * h6 - 24902747136946248237755138 * h7 + 1274207649725934085957893942 * h8 + 9889230750369894282473839 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 58046447338727564121819131520 * x2 = 0 := by
      linear_combination - 121599392135454176428322048 * h1 - 738753039268585042109440 * h2 + 368175011842114827530475264 * h3 + 726454672484111791377041 * h4 - 3930642614582491702825672 * h5 - 998271889909475546694912 * h6 - 100270780592418124203232 * h7 + 4429778559537229476173128 * h8 - 626183891891693667173809 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 1209300986223490919204565240 * x3 = 0 := by
      linear_combination 22401201140001615049856 * h1 - 91724916790072549852160 * h2 - 1074615601889578732591488 * h3 + 202658779363555580563 * h4 - 7017874854426538677776 * h5 - 16062655197023294556576 * h6 - 411783021478900130426 * h7 + 15049202452938185956064 * h8 + 209124242115344549863 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 154790526236606837658184350720 * x4 = 0 := by
      linear_combination 1526591636983789474551488 * h1 + 2010778877121118258312960 * h2 + 16915300058096369875333056 * h3 - 7385081634653580997331 * h4 + 311086750024510411424632 * h5 + 415452960438725078624832 * h6 + 13216825674441870587032 * h7 - 518813230243872950737048 * h8 - 5831744039788289589701 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 2638474879033071096446324160 * x5 = 0 := by
      linear_combination - 556271507794832254516064 * h1 - 651913938368197812729760 * h2 - 14408893231740636213775008 * h3 + 890979241202117523053 * h4 - 118410545340531272120296 * h5 - 260542730231154040988736 * h6 - 8000787583526844797656 * h7 + 248681910456108292614664 * h8 + 7109808342324727274603 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 29023223669363782060909565760 * x6 = 0 := by
      linear_combination 1640213683700107961800576 * h1 + 1309492991902508957190080 * h2 + 9277210695129359770453632 * h3 - 4091480188346279089897 * h4 + 136007354016309744321614 * h5 + 248506472876414792708064 * h6 + 7214536278253253547044 * h7 - 260260590454517140675646 * h8 - 3123056089906974457147 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 675449569032466200690258984960 * x7 = 0 := by
      linear_combination - 4799805677784453828550208 * h1 - 2765669476848639755898880 * h2 - 15513630087968623397487936 * h3 + 9476064597767678732141 * h4 - 308639449053042817987432 * h5 - 520732168918833200569152 * h6 - 16255144976909372463352 * h7 + 569005533512459418272008 * h8 + 6779080379141693731211 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 237758248299428102642971162705920 * x8 = 0 := by
      linear_combination 169823554322163528098748992 * h1 + 56216889273867042354947200 * h2 + 112668697604793481169749824 * h3 - 155032196618894564275739 * h4 + 3008822710508927817742648 * h5 + 8652997123538649822017088 * h6 + 247431715379342638745368 * h7 - 7335321272278252728751192 * h8 - 92399518760448074469629 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)
  · have cert : 7429945259357128207592848834560 * x9 = 0 := by
      linear_combination 464371578709820512974553052160 * h0 + 407842973044401641026501550428928 * h1 + 281825526265686147120486567838720 * h2 + 1392579617944037700375984690644736 * h3 - 540073400699003146181073242231 * h4 + 25140652574276015093343570767992 * h5 + 45347843700286826757682908998912 * h6 + 936250552764868657186600849312 * h7 - 52316398895800744000743886800888 * h8 - 376828336286289656298254563241 * h9
    exact (mul_eq_zero.mp cert).resolve_left (by norm_num)

theorem same_slope {J : Set ℝ} (op : IsOpen J) (conn : IsPreconnected J)
    (a : ℝ → ℝ) (d : ℝ) (h : ∀ x ∈ J, HasDerivAt a d x)
    {x y : ℝ} (hx : x ∈ J) (hy : y ∈ J) : a x-d*x = a y-d*y := by
  have zero (u : ℝ) (hu : u ∈ J) : HasDerivAt (fun t => a t - d*t) 0 u := by
    have e := (h u hu).sub ((hasDerivAt_id' u).const_mul d)
    simpa [Pi.sub_def] using e
  let b := fun t => a t - d*t
  change b x = b y
  refine op.is_const_of_fderiv_eq_zero conn
    (fun u hu => (zero u hu).differentiableAt.differentiableWithinAt) ?_ hx hy
  intro u hu
  rw [(zero u hu).hasFDerivAt.fderiv]
  simp

/- A is the measured response on an event patch. z comprises the ten
   coefficients of a candidate after eliminating the common scalar stress.
   It suffices that every pair in the rectangle has one regular witness. -/
abbrev Coeff := Fin 10 → ℝ
theorem law_on_patch {Event : Type*} {I J : Set ℝ}
    (oi : IsOpen I) (ci : IsPreconnected I)
    (oj : IsOpen J) (cj : IsPreconnected J)
    {x y : ℝ} (hx : x ∈ I) (hy : y ∈ J)
    (R P : Event → ℝ) (A : Event → Coeff → Coeff)
    (cover : ∀ r ∈ I, ∀ p ∈ J, ∃ e, R e = r ∧ P e = p ∧
      ∀ z, A e z = 0 → z = 0)
    (a : ℝ) (F Fr Fp Fpp : ℝ → ℝ → ℝ)
    (dr : ∀ r ∈ I, ∀ p ∈ J, HasDerivAt (fun t => F t p) (Fr r p) r)
    (dp : ∀ p ∈ J, HasDerivAt (F x) (Fp x p) p)
    (dpp : ∀ p ∈ J, HasDerivAt (Fp x) (Fpp x p) p)
    (z : Event → Coeff) (field : ∀ e, A e (z e) = 0)
    (ric : ∀ e, z e 1 = Fr (R e) (P e) - a)
    (square : ∀ e, z e 4 = Fpp (R e) (P e)) :
    ∃ b c : ℝ, ∀ r ∈ I, ∀ p ∈ J, F r p = a*r + b*p + c := by
  have fixed (r : ℝ) (hr : r ∈ I) (p : ℝ) (hp : p ∈ J) :
      Fr r p = a ∧ Fpp r p = 0 := by
    obtain ⟨e,he,ke,reg⟩ := cover r hr p hp
    have zero := reg (z e) (field e)
    have m := ric e
    have n := square e
    rw [he,ke,zero,Pi.zero_apply] at m n
    exact ⟨sub_eq_zero.mp m.symm,n.symm⟩
  have flat (p : ℝ) (hp : p ∈ J) : Fp x p = Fp x y := by
    have t := same_slope oj cj (Fp x) 0
      (fun q hq => (fixed x hx q hq).2 ▸ dpp q hq) hp hy
    simpa using t
  refine ⟨Fp x y,F x y - a*x - Fp x y*y,?_⟩
  intro r hr p hp
  have h := same_slope oi ci (fun t => F t p) a
    (fun t ht => (fixed t ht p hp).1 ▸ dr t ht p hp) hr hx
  have k := same_slope oj cj (F x) (Fp x y)
    (fun q hq => flat q hq ▸ dp q hq) hp hy
  linarith

theorem ripple_response (beta k h : ℝ) (hk : k ≠ 0)
    (eq : (1+144*beta*k^2)*h=8) (same : h=8) : beta=0 := by
  rw [same] at eq
  have aux : beta*k^2=0 := by linarith
  exact (mul_eq_zero.mp aux).resolve_right (pow_ne_zero _ hk)

theorem fifth_coefficient (h x y : ℝ)
    (wave : x = 2*(h-8)) (readout : 560*y=x) :
    280*y = h-8 := by linarith



theorem family_covers (r p : ℝ) :
    ∃ a v s : ℝ, 0 < a ∧ 0 < v ∧
      r = v^2 - 5/2*a^2 - 35/4 ∧ p = 48*s := by
  let a : ℝ := |r| + 1
  let q : ℝ := r + 5/2*a^2 + 35/4
  have h : 0 < q := by
    dsimp [q,a]
    nlinarith [neg_le_abs r,abs_nonneg r,sq_nonneg |r|]
  refine ⟨a, Real.sqrt q, p/48, add_pos_of_nonneg_of_pos (abs_nonneg _) zero_lt_one,
    Real.sqrt_pos.2 h,?_,?_⟩
  · rw [Real.sq_sqrt h.le]
    dsimp [q]
    ring
  · ring

end

#print axioms local_matrix
#print axioms same_slope
#print axioms law_on_patch
#print axioms ripple_response
#print axioms fifth_coefficient
#print axioms family_covers
end Record229

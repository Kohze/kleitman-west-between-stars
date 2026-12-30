import Std

namespace BetweenStars

/-- The number of intervals on the dyadic grid at scale n. -/
def width : Nat → Nat
  | 0 => 1
  | n+1 => width n + width n

/-- Integer numerator of the Takagi function at dyadic k / 2^n.
The recursion folds the second half onto the first. -/
def tent : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, k =>
    if k ≤ width n then
      k + tent n k
    else
      (width n + width n - k) + tent n (width n + width n - k)

theorem width_pow (n : Nat) : width n = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [width, ih, Nat.pow_succ, Nat.mul_two]

theorem reflect (n k : Nat) (h : k ≤ width n) :
    tent n (width n - k) = tent n k := by
  cases n with
  | zero => rfl
  | succ n =>
    rw [width] at h ⊢
    rw [tent, tent]
    by_cases hk : k ≤ width n
    · by_cases he : k = width n
      · rw [show width n + width n - k = k by omega, ite_eq_left hk, ite_eq_left hk]
      · rw [ite_eq_right (by omega), ite_eq_left hk, Nat.sub_sub_self h]
    · rw [ite_eq_left (by omega), ite_eq_right hk]

theorem first (n k : Nat) (h : k ≤ width n) :
    tent (n+1) k = k + tent n k := by
  rw [tent, ite_eq_left h]

theorem second (n k : Nat) (h : width n ≤ k) (u : k ≤ width (n+1)) :
    tent (n+1) k = (width (n+1) - k) + tent n (k - width n) := by
  rw [width] at u ⊢
  rw [← reflect (n+1) k (by rw [width]; omega), width,
      first n _ (by omega)]
  have he : width n + width n - k = width n - (k - width n) := by omega
  rw [he, reflect n _ (by omega)]

theorem strong_triangle (n x y : Nat) (h : x + y ≤ width n) :
    tent n (x+y) + 2 * min x y ≤ tent n x + tent n y := by
  induction n generalizing x y with
  | zero =>
    rw [width] at h
    simp only [tent]
    omega
  | succ n ih =>
    have h' := h
    rw [width] at h'
    by_cases small : x + y ≤ width n
    · have step := ih x y small
      rw [first n _ small, first n x (by omega), first n y (by omega)]
      omega
    rw [second n _ (by omega) h, width]
    by_cases xl : width n ≤ x
    · have step := ih (x - width n) y (by omega)
      rw [second n x xl (by rw [width]; omega), width,
          first n y (by omega),
          show x + y - width n = x - width n + y by omega]
      omega
    by_cases yl : width n ≤ y
    · have step := ih x (y - width n) (by omega)
      rw [first n x (by omega), second n y yl (by rw [width]; omega), width,
          show x + y - width n = x + (y - width n) by omega]
      omega
    have step := ih (width n - x) (width n - y) (by omega)
    rw [reflect n x (by omega), reflect n y (by omega),
        show width n - x + (width n - y) = width n - (x+y-width n) by omega,
        reflect n _ (by omega)] at step
    rw [first n x (by omega), first n y (by omega)]
    omega

/-- A simultaneous estimate accounting for the next folding step. -/
theorem tent_bound (n k : Nat) (h : k ≤ width n) :
    3 * tent n k ≤ 2 * width n ∧
    3 * (tent n k + k) ≤ 4 * width n := by
  induction n generalizing k with
  | zero =>
    rw [width] at h
    rw [width, tent]
    omega
  | succ n ih =>
    have hh := h
    rw [width] at hh
    by_cases small : k ≤ width n
    · have step := ih k small
      rw [first n k small, width]
      omega
    · have left := ih (width n + width n - k) (by omega)
      have right := ih (k - width n) (by omega)
      rw [second n k (by omega) h, width]
      rw [show width n + width n - k = width n - (k - width n) by omega,
          reflect n _ (by omega)] at left
      omega

/-- All grid values in the first quarter above the midpoint
are bounded below by the height of the midpoint. -/
theorem plateau_floor (n k : Nat)
    (lo : 2 * width n ≤ k) (hi : k ≤ 3 * width n) :
    2 * width n ≤ tent (n+2) k := by
  rw [second (n+1) k (by rw [width]; omega) (by rw [width, width]; omega),
      width, width, first n _ (by omega)]
  omega

#print axioms first
#print axioms second
#print axioms tent_bound
#print axioms plateau_floor
#print axioms width_pow
#print axioms reflect
#print axioms strong_triangle
/-- A form using powering directly for evaluation by the kernel. -/
def fast : Nat → Nat → Nat
  | 0, _ => 0
  | n+1, k =>
    if k ≤ 2^n then k + fast n k
    else (2^(n+1)-k) + fast n (2^(n+1)-k)

theorem fast_eq (n k : Nat) : fast n k = tent n k := by
  induction n generalizing k with
  | zero => rfl
  | succ n ih =>
    rw [fast, tent, width_pow, Nat.pow_succ, Nat.mul_two, ih, ih]

def scale : Nat := 10^23

/-- 24 terms rounded down individually, with ratio u/v. -/
def lower (u v : Nat) : Nat → Nat
  | 0 => 0
  | j+1 => lower u v j +
    (2 * scale * u^(2*j+1)) / ((2*j+1)*v^(2*j+1))

def floorLog (k d : Nat) : Nat :=
  lower (2*k - d) (2*k+d) 24

def target : Nat := 491775211697915

def testAt (n : Nat) : Bool :=
  let q := target / 2^(49-n)
  let k := 2 * (q / 2) + 1
  let d := 2^n
  let t := fast n k
  let a := floorLog k d
  if q % 2 = 1 then
    decide (k * scale < t * scale + k * a)
  else
    decide (t * scale + k * (a + 25) < k * scale)

set_option maxHeartbeats 2000000
set_option maxRecDepth 8192

theorem remainder_units : 2 * scale * 9 < 49 * 8 * 3^49 := by
  decide +kernel

theorem signs : (List.range 48).all (fun i => testAt (i+2)) = true := by
  decide +kernel

theorem bracket :
    5579781743460 * 10^10 < floorLog target (2^49) ∧
    floorLog (target+1) (2^49) + 25 < 5579781743461 * 10^10 := by
  decide +kernel

#print axioms fast_eq
#print axioms remainder_units
#print axioms signs
#print axioms bracket

end BetweenStars

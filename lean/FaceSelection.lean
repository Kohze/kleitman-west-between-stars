import Mathlib.Basic.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

open Finset
noncomputable section
namespace FaceSelection

/-- A nonempty intersection attaining the ratio of expectations or better. -/
theorem select {ι : Type} (I : Finset ι) (size loss : ι → ℝ)
    (rate : ℝ) (nonneg : ∀ i ∈ I, 0 ≤ size i)
    (empty : ∀ i ∈ I, size i = 0 → loss i = 0)
    (mass : 0 < ∑ i ∈ I, size i)
    (bound : ∑ i ∈ I, loss i ≤ rate * ∑ i ∈ I, size i) :
    ∃ i ∈ I, 0 < size i ∧ loss i ≤ rate * size i := by
  by_contra bad
  have strict : ∀ i ∈ I, 0 < size i → rate * size i < loss i := by
    intro i hi hp
    exact lt_of_not_ge (fun hn => bad ⟨i,hi,hp,hn⟩)
  have ex : ∃ i ∈ I, 0 < size i := by
    by_contra hn
    have le : ∑ i ∈ I, size i ≤ 0 := by
      exact sum_nonpos (fun i hi => le_of_not_gt (fun hp => hn ⟨i,hi,hp⟩))
    exact (not_lt_of_ge le) mass
  obtain ⟨i,hi,hp⟩ := ex
  rw [mul_sum] at bound
  apply (not_lt_of_ge bound)
  apply sum_lt_sum _ ⟨i,hi,strict i hi hp⟩
  intro j hj
  rcases (nonneg j hj).eq_or_lt with h | h
  · rw [empty j hj h.symm, ← h, mul_zero]
  · exact (strict j hj h).le

/-- A union of two endpoints hit with the same marginal probability. -/
theorem hit (p both d P : ℝ) (joint : both * P = p * d) :
    (p+p-both)*P = p*(2*P-d) := by
  linarith only [joint]

/-- The arithmetic comparison common to the two choices of larger error set.
The term K includes the integrated rounding loss. -/
theorem margin (D U P Q K n cost : ℝ)
    (up : U ≤ P) (q : Q ≤ P) (pos : 0 < P)
    (est : P*cost ≤ 2*U*P - U*Q + P*K)
    (gap : P-D+K+2*n < D-U) :
    cost + Q + 2*n < 2*D := by
  apply lt_of_mul_lt_mul_left _ pos.le
  have hh := mul_nonneg (sub_nonneg.mpr up) (sub_nonneg.mpr q)
  have hgap := mul_lt_mul_of_pos_left gap pos
  linarith only [hh,hgap,est]

/-- Count a simultaneous removal and insertion in edge units. -/
theorem improve (D Q n loss t old new : ℝ)
    (room : 2*loss + t*Q + 2*n*t < 2*D*t)
    (change : old + D*t - loss - t*Q/2 - n*t ≤ new) : old < new := by
  linarith only [room,change]

/-- At a prefix the smaller part pays for the cut. -/
theorem prefixCut (u v : ℝ) (hu : 0 ≤ u) (hv : 0 ≤ v) :
    (u+v)*min u v ≤ 2*u*v := by
  rcases le_total u v with h | h
  · rw [min_eq_left h]
    linarith only [mul_le_mul_of_nonneg_left h hu]
  · rw [min_eq_right h]
    linarith only [mul_le_mul_of_nonneg_left h hv]

/-- Counting pairs at the first splitting position telescopes. -/
theorem splitPairs (u v : ℝ) :
    (u+v)*(u+v-1) - u*(u-1) - v*(v-1) = 2*u*v := by ring

/-- In doubled edge units, one compares deleting holes in a subface
with placing a full star disjointly outside. -/
theorem outsideGain (D P N U t Q q : ℝ) :
    (D*N - 2*D*U + P*U + t*Q) -
    (D*N - 2*D*(U-t) + P*U - 2*P*t + t*q) = t*(Q-q-2*(D-P)) := by ring

/-- Exact comparison for a single exterior class and a mixed face. -/
theorem switchScore (b s t S T : ℝ) :
    b*(b-2)*((b-1)*(s+t)) + 2*(b-1)*s + 2*S -
    ((b-1)^2*(b*(s+t)) - 2*(b-1)^2*t + 2*T) =
    (b-1)*(b-2)*(t-s) + 2*(S-T) := by ring

theorem midpoint (b s S : ℝ) :
    b*(b-2)*((b-1)*(s+s)) + 2*(b-1)*s + 2*S =
      (b-1)^2*(b*(s+s)) - 2*(b-1)^2*s + 2*S := by
  linarith only [switchScore b s s S S]

#print axioms prefixCut
#print axioms splitPairs
#print axioms outsideGain
#print axioms switchScore
#print axioms midpoint
#print axioms select
#print axioms hit
#print axioms margin
#print axioms improve
end FaceSelection

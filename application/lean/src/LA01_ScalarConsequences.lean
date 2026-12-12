import Mathlib.Algebra.Module.Basic

/-!
Draft translation of LA-01, `lem:lin-aksjomaty-konsekwencje`.
The source assumes an arbitrary field K and vector space V over K.
This module covers all four clauses, including zero divisors for scalar action.
Semantic correspondence with the LaTeX source remains under review.
-/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_zero_smul (v : V) : (0 : K) • v = 0 := by
  simp

theorem la01_smul_zero (a : K) : a • (0 : V) = 0 := by
  simp

theorem la01_neg_smul (a : K) (v : V) :
    (-a) • v = -(a • v) ∧ -(a • v) = a • (-v) := by
  constructor <;> simp

theorem la01_smul_eq_zero (a : K) (v : V) :
    a • v = 0 → a = 0 ∨ v = 0 := by
  intro h
  by_cases ha : a = 0
  · exact Or.inl ha
  · right
    have h' := congrArg (fun w : V => a⁻¹ • w) h
    simpa [smul_smul, ha] using h'

#print axioms la01_zero_smul
#print axioms la01_smul_zero
#print axioms la01_neg_smul
#print axioms la01_smul_eq_zero

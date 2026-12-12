import Mathlib.LinearAlgebra.Span.Basic

/-! Draft translation of LA-01, `prop:lin-span-reguly`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_span_mono {A B : Set V} (h : A ⊆ B) :
    Submodule.span K A ≤ Submodule.span K B :=
  Submodule.span_mono h

theorem la01_span_idempotent (A : Set V) :
    Submodule.span K (Submodule.span K A : Set V) = Submodule.span K A :=
  Submodule.span_eq _

theorem la01_span_union_eq_sum (A B : Set V) :
    (Submodule.span K (A ∪ B) : Set V) =
      {x : V | ∃ a ∈ Submodule.span K A, ∃ b ∈ Submodule.span K B, a + b = x} := by
  ext x
  change x ∈ Submodule.span K (A ∪ B) ↔
    ∃ a ∈ Submodule.span K A, ∃ b ∈ Submodule.span K B, a + b = x
  rw [Submodule.span_union, Submodule.mem_sup]

#print axioms la01_span_mono
#print axioms la01_span_idempotent
#print axioms la01_span_union_eq_sum

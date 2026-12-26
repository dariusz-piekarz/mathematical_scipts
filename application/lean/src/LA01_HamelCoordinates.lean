import Mathlib.LinearAlgebra.Basis.Defs

/-! Draft translation of LA-01, `thm:lin-wspolrzedne-hamela`. -/

universe u v w

variable {K : Type u} {V : Type v} {I : Type w}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_hamel_basis_coordinates (B : Module.Basis I K V) :
    (∃ coordinates : V ≃ₗ[K] Finsupp I K, ∀ v : V,
      (coordinates v).sum (fun i a => a • B i) = v ∧
      ∀ a : Finsupp I K, a.sum (fun i c => c • B i) = v → a = coordinates v) ∧
    (IsEmpty I → Subsingleton V ∧ Subsingleton (Finsupp I K)) := by
  constructor
  · refine ⟨B.repr, ?_⟩
    intro v
    constructor
    · simpa only [Finsupp.linearCombination_apply] using B.linearCombination_repr v
    · intro a ha
      have hvector : B.repr.symm a = v := by
        simpa only [B.repr_symm_apply, Finsupp.linearCombination_apply] using ha
      exact (B.repr.apply_symm_apply a).symm.trans (congrArg B.repr hvector)
  · intro hempty
    letI : IsEmpty I := hempty
    have hcoefficients : Subsingleton (Finsupp I K) :=
      ⟨fun _ _ => Finsupp.ext (fun i => isEmptyElim i)⟩
    exact ⟨⟨fun _ _ => B.repr.injective (hcoefficients.elim _ _)⟩, hcoefficients⟩

#print axioms la01_hamel_basis_coordinates

import Mathlib.LinearAlgebra.LinearIndependent.Defs

/-! Draft translation of LA-01, `prop:lin-skonczony-charakter`. -/

open scoped BigOperators

universe u v w

variable {K : Type u} {V : Type v} {I : Type w}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_span_eq_union_finite_subfamilies (family : I → V) :
    (Submodule.span K (Set.range family) : Set V) =
      ⋃ s : Finset I,
        (Submodule.span K (Set.range (family ∘ (Subtype.val : s → I))) : Set V) := by
  ext x
  constructor
  · intro hx
    obtain ⟨a, ha⟩ := Finsupp.mem_span_range_iff_exists_finsupp.mp hx
    refine Set.mem_iUnion.mpr ⟨a.support, ?_⟩
    rw [← ha]
    change (∑ i ∈ a.support, a i • family i) ∈
      Submodule.span K (Set.range (family ∘ (Subtype.val : a.support → I)))
    apply Submodule.sum_mem
    intro i hi
    exact Submodule.smul_mem _ (a i) (Submodule.subset_span ⟨⟨i, hi⟩, rfl⟩)
  · intro hx
    obtain ⟨s, hs⟩ := Set.mem_iUnion.mp hx
    have hsubset : Set.range (family ∘ (Subtype.val : s → I)) ⊆ Set.range family := by
      rintro _ ⟨i, rfl⟩
      exact ⟨i.val, rfl⟩
    exact Submodule.span_mono hsubset hs

theorem la01_linearIndependent_iff_finite_subfamilies (family : I → V) :
    LinearIndependent K family ↔
      ∀ s : Finset I, LinearIndependent K (family ∘ (Subtype.val : s → I)) :=
  linearIndependent_iff_finset_linearIndependent

#print axioms la01_span_eq_union_finite_subfamilies
#print axioms la01_linearIndependent_iff_finite_subfamilies

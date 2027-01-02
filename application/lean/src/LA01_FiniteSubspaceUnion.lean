import Mathlib.Algebra.Module.Submodule.Union

/-! Draft translation of LA-01, `thm:lin-skonczona-unia-nieskonczone-cialo`. -/

universe u v

variable {K : Type u} {V : Type v}
variable [Field K] [Infinite K] [AddCommGroup V] [Module K V]

-- A family indexed by Fin (n + 1) has positive finite size.
theorem la01_finite_proper_subspace_union_ne_univ {n : ℕ}
    (U : Fin (n + 1) → Submodule K V) (hproper : ∀ i, U i ≠ ⊤) :
    (⋃ i, (U i : Set V)) ≠ Set.univ := by
  obtain ⟨x, hx⟩ := Submodule.exists_forall_notMem_of_forall_ne_top U hproper
  intro hcover
  have hmem : x ∈ ⋃ i, (U i : Set V) := by
    rw [hcover]
    exact Set.mem_univ x
  obtain ⟨i, hi⟩ := Set.mem_iUnion.mp hmem
  exact hx i hi

#print axioms la01_finite_proper_subspace_union_ne_univ

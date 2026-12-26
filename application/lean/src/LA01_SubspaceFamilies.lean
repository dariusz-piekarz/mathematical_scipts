import Mathlib.Algebra.Module.Submodule.Basic

/-! Draft translations of the LA-01 results on intersections and directed unions. -/

universe u v w

variable {K : Type u} {V : Type v} {I : Type w}
variable [Field K] [AddCommGroup V] [Module K V]

theorem la01_subspace_intersection (W : I → Submodule K V) :
    ∃ S : Submodule K V, (S : Set V) = {x : V | ∀ i : I, x ∈ W i} := by
  let S : Submodule K V :=
    { carrier := {x : V | ∀ i : I, x ∈ W i}
      zero_mem' := fun i => (W i).zero_mem
      add_mem' := fun hu hv i => (W i).add_mem (hu i) (hv i)
      smul_mem' := fun a _ hu i => (W i).smul_mem a (hu i) }
  exact ⟨S, rfl⟩

theorem la01_subspace_directed_union [Nonempty I] (W : I → Submodule K V)
    (hdir : ∀ i j : I, ∃ k : I, W i ≤ W k ∧ W j ≤ W k) :
    ∃ S : Submodule K V, (S : Set V) = {x : V | ∃ i : I, x ∈ W i} := by
  let S : Submodule K V :=
    { carrier := {x : V | ∃ i : I, x ∈ W i}
      zero_mem' := by
        obtain ⟨i⟩ := ‹Nonempty I›
        exact ⟨i, (W i).zero_mem⟩
      add_mem' := by
        rintro x y ⟨i, hx⟩ ⟨j, hy⟩
        obtain ⟨k, hik, hjk⟩ := hdir i j
        exact ⟨k, (W k).add_mem (hik hx) (hjk hy)⟩
      smul_mem' := by
        rintro a x ⟨i, hx⟩
        exact ⟨i, (W i).smul_mem a hx⟩ }
  exact ⟨S, rfl⟩

theorem la01_subspace_chain_union [Nonempty I] (W : I → Submodule K V)
    (hchain : ∀ i j : I, W i ≤ W j ∨ W j ≤ W i) :
    ∃ S : Submodule K V, (S : Set V) = {x : V | ∃ i : I, x ∈ W i} := by
  apply la01_subspace_directed_union W
  intro i j
  rcases hchain i j with hij | hji
  · exact ⟨j, hij, le_rfl⟩
  · exact ⟨i, le_rfl, hji⟩

#print axioms la01_subspace_intersection
#print axioms la01_subspace_directed_union
#print axioms la01_subspace_chain_union

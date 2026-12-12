import CandidateAudit
import OddCheck

open CountEnclosure D1Whole
set_option autoImplicit false

example : check (emit Fixtures.unitRows) (generated Fixtures.unitRows) = true :=
  example_report _ _ ((file_iff _ _).mpr ⟨two_tables_admitted.1,rfl⟩)

example : check (emit Fixtures.prefixRows) (generated Fixtures.prefixRows) = true :=
  example_report _ _ ((file_iff _ _).mpr ⟨two_tables_admitted.2,rfl⟩)

example : combine (-2) (4,8) (7,9) = (-14,-6) := by decide +kernel
example : decision (9/16) = .lt := by decide +kernel
example : N2.returned 1 3 3 = (4,8) := by decide +kernel
example : checkItem 1 1 ⟨1,.eq,0,1/(3*2^160)⟩ = true := by decide +kernel
example : checkItem 1 1 ⟨1,.lt,0,0⟩ = false := by decide +kernel
example : checkItem 1 1 ⟨1,.eq,1,1⟩ = false := by decide +kernel
example : checkItem 1 1 ⟨1,.eq,0,1⟩ = false := by decide +kernel

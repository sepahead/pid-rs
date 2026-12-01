prelude
import StateProof
open D1Array
set_option maxRecDepth 12000
set_option maxHeartbeats 400000

example (w : Bytes) (ts : List Bytes) (r : Bytes) :
    read token 64 w = some (ts,r) ↔ ts ≠ [] ∧ ts.length ≤ 64 ∧
      (∀ t ∈ ts, D1Token.Admissible t) ∧ w = put token ts ++ r := state_iff w ts r
example (w : Bytes) (ts : List Bytes) (r : Bytes) (h : read token 64 w = some (ts,r)) :
    5 ≤ (put token ts).length ∧ (put token ts).length ≤ 8385 ∧
      w.length = (put token ts).length + r.length := consumed_size w ts r h
example : read token 64 [91,34,65,34,93,44,0,255] = some ([[65]],[44,0,255]) := by decide +kernel
example : read token 64 [91,34,65,34,44,34,65,34,93] = some ([[65],[65]],[]) := by decide +kernel
example : read token 64 [91,34,65,65,34,93] = some ([[65,65]],[]) := by decide +kernel
example : read token 64 [91,34,58,45,46,48,95,122,90,34,93] = some ([[58,45,46,48,95,122,90]],[]) := by decide +kernel
example : read token 64 (put token [List.replicate 128 65] ++ [255]) = some ([List.replicate 128 65],[255]) := by decide +kernel
example : read token 64 (put token [List.replicate 129 65]) = none := by decide +kernel
example : read token 64 (put token (List.replicate 64 [65]) ++ [91,34,65]) = some (List.replicate 64 [65],[91,34,65]) := by decide +kernel
example : read token 64 (put token (List.replicate 65 [65])) = none := by decide +kernel
example : read token 64 [91,93] = none := by decide +kernel
example : read token 64 [] = none := by decide +kernel
example : read token 64 [91,34,34,93] = none := by decide +kernel
example : read token 64 [91,34,65,34,44,93] = none := by decide +kernel
example : read token 64 [91,34,65,34,44,44,34,66,34,93] = none := by decide +kernel
example : read token 64 [91,34,65,34,34,66,34,93] = none := by decide +kernel
example : read token 64 [91,34,65,34,32,93] = none := by decide +kernel
example : read token 64 [91,34,65,34] = none := by decide +kernel
example : read token 64 [91,34,92,110,34,93] = none := by decide +kernel
example : read token 64 [91,34,255,34,93] = none := by decide +kernel
example : read token 0 [91,34,65,34,93] = none := by decide +kernel
example : read token 1 (put token [[65],[66]]) = none := by decide +kernel
example : (put token [[65]]).length = 5 := by decide +kernel

set_option pp.proofs true
set_option pp.deepTerms true
set_option pp.maxSteps 3000000
#print axioms D1Array.tail_complete
#print axioms D1Array.tail_sound
#print axioms D1Array.array_iff
#print axioms D1Array.state_iff
#print axioms D1Array.state_prefix_free
#print axioms D1Array.tail_length
#print axioms D1Array.state_length
#print axioms D1Array.token_mass_bounds
#print axioms D1Array.consumed_size
#print D1Array.tail_complete
#print D1Array.tail_sound
#print D1Array.array_iff
#print D1Array.state_iff
#print D1Array.state_prefix_free
#print D1Array.tail_length
#print D1Array.state_length
#print D1Array.token_mass_bounds
#print D1Array.consumed_size

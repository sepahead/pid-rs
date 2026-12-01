prelude
import StateProof
open D1Array
set_option maxRecDepth 12000 in
example : read token 64 (put token (List.replicate 65 [65])) =
    some (List.replicate 65 [65], []) := by decide +kernel

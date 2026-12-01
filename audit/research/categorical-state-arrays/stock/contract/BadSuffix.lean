prelude
import StateProof
open D1Array
example : read token 64 [91,34,65,34,93,44] = some ([[65]],[]) := by decide +kernel

prelude
import OrderProof

namespace A2
abbrev Node := Fin 18
abbrev Term := Bool × Node
abbrev Word := List Term

def zeta (i : Node) : Word :=
  match i.val with
  | 0 => [(true, 0), (true, 7), (true, 8), (true, 9), (true, 16)]
  | 1 => [(true, 1), (true, 7), (true, 10), (true, 11), (true, 16)]
  | 2 => [(true, 0), (true, 1), (true, 2), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 13), (true, 14), (true, 16), (true, 17)]
  | 3 => [(true, 3), (true, 8), (true, 10), (true, 12), (true, 16)]
  | 4 => [(true, 0), (true, 3), (true, 4), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 13), (true, 15), (true, 16), (true, 17)]
  | 5 => [(true, 1), (true, 3), (true, 5), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 14), (true, 15), (true, 16), (true, 17)]
  | 6 => [(true, 0), (true, 1), (true, 2), (true, 3), (true, 4), (true, 5), (true, 6), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 13), (true, 14), (true, 15), (true, 16), (true, 17)]
  | 7 => [(true, 7), (true, 16)]
  | 8 => [(true, 8), (true, 16)]
  | 9 => [(true, 7), (true, 8), (true, 9), (true, 16)]
  | 10 => [(true, 10), (true, 16)]
  | 11 => [(true, 7), (true, 10), (true, 11), (true, 16)]
  | 12 => [(true, 8), (true, 10), (true, 12), (true, 16)]
  | 13 => [(true, 0), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 13), (true, 16), (true, 17)]
  | 14 => [(true, 1), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 14), (true, 16), (true, 17)]
  | 15 => [(true, 3), (true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 15), (true, 16), (true, 17)]
  | 16 => [(true, 16)]
  | _ => [(true, 7), (true, 8), (true, 9), (true, 10), (true, 11), (true, 12), (true, 16), (true, 17)]

def mobius (i : Node) : Word :=
  match i.val with
  | 0 => [(true, 0), (false, 9)]
  | 1 => [(true, 1), (false, 11)]
  | 2 => [(true, 2), (false, 13), (false, 14), (true, 17)]
  | 3 => [(true, 3), (false, 12)]
  | 4 => [(true, 4), (false, 13), (false, 15), (true, 17)]
  | 5 => [(true, 5), (false, 14), (false, 15), (true, 17)]
  | 6 => [(false, 2), (false, 4), (false, 5), (true, 6), (true, 13), (true, 14), (true, 15), (false, 17)]
  | 7 => [(true, 7), (false, 16)]
  | 8 => [(true, 8), (false, 16)]
  | 9 => [(false, 7), (false, 8), (true, 9), (true, 16)]
  | 10 => [(true, 10), (false, 16)]
  | 11 => [(false, 7), (false, 10), (true, 11), (true, 16)]
  | 12 => [(false, 8), (false, 10), (true, 12), (true, 16)]
  | 13 => [(false, 0), (true, 9), (true, 13), (false, 17)]
  | 14 => [(false, 1), (true, 11), (true, 14), (false, 17)]
  | 15 => [(false, 3), (true, 12), (true, 15), (false, 17)]
  | 16 => [(true, 16)]
  | _ => [(true, 7), (true, 8), (false, 9), (true, 10), (false, 11), (false, 12), (false, 16), (true, 17)]
end A2

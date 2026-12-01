prelude
import EventModel

namespace CountedEvent.Fixtures
open D1Whole (Key State Table Bytes ascii)
open CountedEvent

def value (s : String) : State := [ascii s]
def key (a b c t : String) : Key := (value a, value b, value c, value t)
def zero : Key := key "0" "0" "0" "0"
def changeS2 : Key := key "0" "1" "0" "0"
def changeT : Key := key "0" "0" "0" "1"
def missing : Key := key "0" "0" "1" "0"
def noTarget : Key := key "0" "0" "0" "absent"
def sourceTable : Table := [(1,zero),(1,changeS2)]
def targetTable : Table := [(1,zero),(1,changeT)]
def weighted : Table := [(2,zero),(5,changeT),(7,changeS2)]
def sourceWord : Bytes := D1Whole.emit sourceTable
def targetWord : Bytes := D1Whole.emit targetTable
def weightedWord : Bytes := D1Whole.emit weighted
def onlyCounts (w : Bytes) (i : Nat) (z : Key) : Option Counts :=
  (readCounts w i z).map Prod.snd
def allMasks : List Mask := [.s1,.s2,.s12,.s3,.s13,.s23,.s123]
def agreement (n : Nat) : Key :=
  key (if n % 2 = 1 then "0" else "x") (if n / 2 % 2 = 1 then "0" else "x")
      (if n / 4 % 2 = 1 then "0" else "x") "unseen"
end CountedEvent.Fixtures

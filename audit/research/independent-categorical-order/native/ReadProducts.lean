prelude
import EventFixtures
import Init.System.IO
open CountedEvent CountedEvent.Fixtures

def main (args : List String) : IO Unit := do
  let mut fileIndex := 0
  for path in args do
    let bytes := (← IO.FS.readBinFile path).data.toList
    for i in List.range 18 do
      for t in ["0", "1"] do
        match onlyCounts bytes i (key "0" "0" "0" t) with
        | none => throw (IO.userError "original decoded count function returned none")
        | some r => IO.println s!"{fileIndex} {i} {t} {r.n} {r.u} {r.t} {r.v}"
    fileIndex := fileIndex + 1

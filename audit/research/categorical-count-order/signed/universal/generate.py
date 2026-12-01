"""Construct six original three-key binary categorical examples."""
import json
from pathlib import Path
import sys

out=Path(sys.argv[1])
for pattern in range(1,7):
    y=["0" if pattern & (1<<i) else "1" for i in range(3)]
    entries=[(["0","0","0"],"a"),(["0","0","0"],"b"),(y,"a")]
    rows=[dict(count="1",source_states=[[v] for v in source],target_state=[target])
          for source,target in sorted(entries)]
    word=dict(definition_revision="makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1",rows=rows,
              schema="pid-rs/categorical-sxpid3-count-table/v1",sources=3,units="nats")
    with (out/f"pattern-{pattern}.json").open("x",encoding="ascii",newline="\n") as f:
        json.dump(word,f,sort_keys=True,ensure_ascii=True,separators=(",",":")); f.write("\n")

"""Print three designed binary count words, preserving each occupied joint multiplicity."""
from pathlib import Path
from itertools import product
import json,sys


def main(directory):
    for fixed in range(3):
        free=(fixed+1)%3
        other=(fixed+2)%3
        rows=[]
        for values in product(("0","1"),repeat=4):
            # At a specified target the free source coordinate carries one unit of relative weight.
            c=(7 if values[fixed]=="0" else 1)*(7 if values[other]=="1" else 1)
            rows.append({"count":str(c),"source_states":[[value] for value in values[:3]],"target_state":[values[3]]})
        obj={"definition_revision":"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1","rows":rows,
             "schema":"pid-rs/categorical-sxpid3-count-table/v1","sources":3,"units":"nats"}
        if free in (fixed,other):
            raise ValueError("bad coordinate selection")
        with (directory/f"chain-{fixed+1}.json").open("xb") as dest:
            dest.write((json.dumps(obj,sort_keys=True,separators=(",",":"))+"\n").encode("ascii"))


if __name__=="__main__":main(Path(sys.argv[1]))

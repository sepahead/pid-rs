import json,sys
from pathlib import Path

def insist(test,what):
    if not test: raise ValueError(what)

def evaluate(r):
    insist(r["rules"]==18 and r["logical_true"]==129 and r["logical_false"]==195, "false carrier")
    all_tables=r["all_four_independent"]
    insist(len(all_tables)==6, "six separate experiments")
    for ix,t in enumerate(all_tables,1):
        insist(t["favored_pattern"]==ix and t["cells"]==16 and t["N"]==1024,"size or pattern")
        insist(t["factors_into_four"] is True and t["incomparabilities_lost"]>0,"factorization or failure")
        insist(t["source_target_factorizes"] is True and t["all_signed_zero"] is True,"per-target independence")
        insist(t["target_lowest_positive_event_weight"]>0,"positive anchors")
    insist(r["simultaneous_wrong_pairs"]==0,"class versus one table")
    x=r["noisy_xor"]
    insist(x["separate_target_source_independences"]==[True,True,True] and x["source_target_factorizes"] is False,"pairwise/full difference")
    insist(x["N"]==32 and x["cells"]==16 and x["singleton_counts"]==[[8,8],[8,8],[8,8]] and x["full_counts"]==[3,1] and x["incomparabilities_lost"]>0,"noisy XOR controls")
    c=r["one_neutral_target"]
    insist(c["N"]==12 and c["cells"]==6 and c["all_zero_by_target"]==[True,False,False] and c["full_counts"]==[2,3,1],"one-target neutral condition")

if __name__=="__main__":
    evaluate(json.loads(Path(sys.argv[1]).read_text()))
    print("Checked six fully factorized tables, noisy XOR and the single-target contrast.")

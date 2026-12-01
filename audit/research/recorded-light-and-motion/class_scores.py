"""Show how the fixed later-record scores are distributed over the four target classes."""
import importlib.util
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location("scientific_prime_counts",ROOT/"audit.py")
audit=importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)


def main():
    document=(ROOT/"RESULT.json").read_bytes()
    if sha256(document).hexdigest() != "452bd766540d8bec7647b8961634b449ece6d35ccec61892c79df3700f7b679e":
        raise ValueError("original results differ")
    r=json.loads(document)
    out={}
    all_states=r["forecasts"]["light_motion"]["later_counts"]
    added=[0]*4
    lost=[0]*4
    for t in range(4):
        n=sum(v[t] for v in all_states)
        row={"rows":n,"fitted_models":{}}
        for model,report in r["forecasts"].items():
            right=0
            log_factors=Counter()
            for g,fit in enumerate(report["train_counts"]):
                count=report["later_counts"][g][t]
                p=audit.cell_pmf(fit)[t]
                audit.add(log_factors,audit.exp_ratio(p.denominator,p.numerator),count)
                if audit.classify(fit)==t: right+=count
            row["fitted_models"][model]={"correct":right,"mean_log_loss":
                                         audit.interval(log_factors,n) if n else None}
        for g,v in enumerate(all_states):
            first=r["forecasts"]["light"]["guesses"][g//4]==t
            full=r["forecasts"]["light_motion"]["guesses"][g]==t
            if first and not full: lost[t]+=v[t]
            if full and not first: added[t]+=v[t]
        out[str(t)]=row
    audit.check(sum(added)-sum(lost)==r["change_light_motion_minus_light"]["correct"],
                "paired decisions differ from total")
    for name,expected in r["forecasts"].items():
        audit.check(sum(v["fitted_models"][name]["correct"] for v in out.values())==expected["correct"],
                    "class counts do not recover the total")
    return {"denominator":audit.WIRE,"later_target_classes":out,"light_motion_turns_wrong_to_correct":added,
            "light_motion_turns_correct_to_wrong":lost,
            "empty_class_mean":None,"design":"same fixed later rows and same four fitted probabilities"}


if __name__=="__main__":
    print(json.dumps(main(),sort_keys=True,indent=2))

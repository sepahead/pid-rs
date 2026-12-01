"""Evaluate the fixed measured-light design on the unmodified UCI recording."""
import argparse
from collections import Counter
from datetime import datetime
from decimal import Decimal
from fractions import Fraction
from hashlib import sha256
import importlib.util
import io
import csv
import json
from pathlib import Path
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("selected_event_reference", HERE / "event_reference.py")
ev = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ev)
EVENT_SOURCE = "4dd7d8c4c3c00898ef797f2bcdad06d45ea216e0242c880bc7d08292eef53f9f"
CLASSES = (0, 1, 2, 3)
MODELS = {"none":1, "light":2, "light_motion":8}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def original_file(archive):
    raw = archive.read_bytes()
    require(sha256(raw).hexdigest() == ev.ZIP_HASH, "incorrect donor ZIP")
    with ZipFile(io.BytesIO(raw)) as zipped:
        require(zipped.namelist() == ["Occupancy_Estimation.csv"], "donor member differs")
        raw = zipped.read("Occupancy_Estimation.csv")
    require(sha256(raw).hexdigest() == ev.CSV_HASH, "incorrect donor CSV")
    return raw


def prepare(archive):
    require(sha256((HERE / "event_reference.py").read_bytes()).hexdigest() == EVENT_SOURCE,
            "the original event source has changed")
    daily = {}
    previous = None
    first_time = last_time = None
    largest_gap = 0
    bounds = None
    for row in csv.DictReader(io.TextIOWrapper(io.BytesIO(original_file(archive)), newline="",encoding="utf-8")):
        date, clock = row["Date"], row["Time"]
        current = datetime.strptime(date+" "+clock,"%Y/%m/%d %H:%M:%S")
        if previous is not None:
            gap = int((current-previous).total_seconds())
            require(gap > 0,"timestamps must increase strictly")
            if gap > largest_gap:
                largest_gap, bounds = gap, [previous.isoformat(" "),current.isoformat(" ")]
        if first_time is None:
            first_time = current.isoformat(" ")
        last_time = current.isoformat(" ")
        previous = current
        level = Decimal(row["S1_Light"])
        require(level.is_finite() and level >= 0, "light reading must be finite and nonnegative")
        a,b,target = (int(row[k]) for k in ("S6_PIR", "S7_PIR","Room_Occupancy_Count"))
        require(a in (0,1) and b in (0,1) and target in CLASSES, "donor category out of range")
        daily.setdefault(date,Counter())[int(level > 0),a,b,target] += 1
    fit_dates = list(daily)[:2]
    require(fit_dates == ["2017/12/22","2017/12/23"] and len(daily) > 2, "original split differs")
    train = sum((daily[d] for d in fit_dates), Counter())
    later = sum((c for d,c in daily.items() if d not in fit_dates), Counter())
    return daily, train, later, {"fit_dates":fit_dates,"first":first_time,"last":last_time,
                                "longest_gap_seconds":largest_gap,"gap_endpoints":bounds}


def group_rows(table, name):
    data = [[0]*4 for _ in range(MODELS[name])]
    for (x,a,b,t), weight in table.items():
        group = 0 if name=="none" else x if name=="light" else 4*x+2*a+b
        data[group][t] += weight
    return data


def forecasts(fit, later):
    scores = {}
    tables = {}
    detail = {}
    total = sum(later.values())
    for name in MODELS:
        tr = group_rows(fit,name)
        test = group_rows(later,name)
        means, modal, empty = [],[],[]
        product = Fraction(1)
        by_class = [[0]*4 for _ in CLASSES]
        for g, (learn, evaluated) in enumerate(zip(tr,test)):
            n = sum(learn)
            prob = [Fraction(2*c+1,2*n+4) for c in learn]
            require(sum(prob)==1 and min(prob)>0,"forecast probabilities")
            guess = prob.index(max(prob))
            modal.append(guess)
            means.append([str(p) for p in prob])
            if n==0:
                empty.append(g)
            for t, weight in enumerate(evaluated):
                product *= (1/prob[t])**weight
                by_class[t][guess] += weight
        correct = sum(by_class[t][t] for t in CLASSES)
        scores[name] = product
        tables[name] = {"train_counts":tr,"later_counts":test,
                        "empty_train_groups":len(empty),"later_rows_in_empty_train_groups":
                        sum(sum(test[g]) for g in empty),"guesses":modal,"correct":correct,
                        "mean_log_loss":ev.grid(product,total)}
        detail[name] = {"probabilities_in_target_order":means,"absent_fit_group_ids":empty,
                        "later_confusion_actual_by_predicted":by_class}
    change = {"correct":tables["light_motion"]["correct"]-tables["light"]["correct"],
              "mean_log_loss":ev.grid(scores["light_motion"]/scores["light"],total)}
    return tables,change,detail


def event_case(table):
    n = sum(table.values())
    metrics, marginal, _, old, new, delta = ev.calculations(table)
    two = (2,4)
    three = (1,2,4)
    require(delta[two]*delta[three]==marginal["shared"],"two-node signed sum differs")
    require(max(delta[two],delta[three])**2>=marginal["shared"],"shared-group half-sum bound")
    metrics.update(A_or_B=delta[two],X_or_A_or_B=delta[three],shared_sum=marginal["shared"])
    summary = {"rows":n,"occupied_joint_cells":len(table),
               "light_on":sum(w for (x,_,_,_),w in table.items() if x)}
    summary.update({key:ev.grid(r,n) for key,r in metrics.items()})
    detail = {"counts_X_A_B_T":[[*key,w] for key,w in sorted(table.items())],
              "nodes":{ev.node_name(k):[ev.grid(old[k],n),ev.grid(new[k],n),ev.grid(delta[k],n)]
                       for k in delta},
              "two_source_measured_atoms":{k:ev.grid(v,n) for k,v in marginal.items()},
              "half_shared_sum":ev.grid(marginal["shared"],2*n)}
    return summary,detail


def compute(archive):
    daily,fit,later,times = prepare(archive)
    all_rows = fit + later
    dates = {d:sum(rows.values()) for d,rows in daily.items()}
    main = {"denominator":ev.SCALE,"source_csv":ev.CSV_HASH,"dates":dates,
            "fit_dates":times["fit_dates"],"train":sum(fit.values()),"test":sum(later.values())}
    details = {"input_zip":ev.ZIP_HASH,"times":times,"class_order":list(CLASSES),
               "date_class_counts":{d:group_rows(rows,"none")[0] for d,rows in daily.items()},
               "fit_class_counts":group_rows(fit,"none")[0],
               "later_class_counts":group_rows(later,"none")[0],
               "whole_class_counts":group_rows(all_rows,"none")[0]}
    for name, table in (("whole",all_rows),("later",later)):
        main[name],details[name] = event_case(table)
    main["forecasts"],main["change_light_motion_minus_light"],details["forecasts"] = forecasts(fit,later)
    return main,details


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("archive", type=Path)
    args.add_argument("--details",type=Path)
    parsed = args.parse_args()
    result,details = compute(parsed.archive)
    if parsed.details:
        parsed.details.write_text(json.dumps(details, indent=2, sort_keys=True)+"\n")
    print(json.dumps(result, indent=2, sort_keys=True))

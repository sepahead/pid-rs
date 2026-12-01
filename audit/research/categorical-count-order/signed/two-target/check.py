"""Read an eight-key artificial count table as 18 different signed target profiles."""

import argparse
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import runpy


HERE = Path(__file__).resolve().parent
STUDY = HERE.parents[1]


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def check_profiles(rows, families, reference):
    queries = [tuple((v,) for v in ("0", "0", "0", t)) for t in ("a", "b")]
    occupied = dict(rows)
    require(all(occupied.get(query, 0) > 0 for query in queries), "both complete query keys must be occupied")
    results = []
    for family in families:
        targets = []
        for z in queries:
            counts = reference["concrete"](rows, z, family)
            require(counts == tuple(reference["direct"](rows, z, family)), "both count routes")
            n,u,t,v = counts
            require(min(counts) > 0, "positive counts for both logarithmic terms")
            targets.append((Fraction(v,u), Fraction(n*v,t*u)))
        require(sum(row[0] for row in targets)==1, "complete normalized target profile")
        results.append(tuple(targets))
    return results


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--contract", type=Path, default=STUDY.parent/"categorical-counted-events/stock/contract")
    parser.add_argument("--word",type=Path,default=HERE/"word.json")
    parser.add_argument("--self-test",action="store_true")
    opts=parser.parse_args()
    originals={}
    for name,hash_value in (("original/wire.py","de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608"),
                           ("reference.py","d5cba9a8686562669e64a13196e4613f26dc43cab39d4c275ba367c3270b2a3f")):
        path=opts.contract/name
        require(sha256(path.read_bytes()).hexdigest()==hash_value, "original source "+name)
        originals[name]=runpy.run_path(str(path))
    wire=originals['original/wire.py']; ref=originals['reference.py']; families=ref['FAMILIES']
    word=opts.word.read_bytes();rows=wire['decode'](word)
    require(wire['encode'](rows)==word, "canonical word")
    mask_at=lambda key: sum((key[j]==('0',))<<j for j in range(3))
    source_counts={(mask_at(key),key[3]):c for key,c in rows}
    weights={i:1<<(i-1) for i in range(1,7)}
    expected={(i,('a',)):c for i,c in weights.items()};expected.update({(7,('a',)):1,(7,('b',)):1})
    require(len(rows)==8 and source_counts==expected and sum(c for _,c in rows)==65,"specified eight rows and positive counts")
    require(len(families)==18 and len(set(families))==18,"original source-rule roster")
    profiles=check_profiles(rows,families,ref)
    data=[]
    for family, pair in zip(families,profiles,strict=True):
        total=sum(weight for pat,weight in weights.items() if any(pat&member==member for member in family))
        require(pair[1][0]==Fraction(1,2+total), "exact binary-weight subset sum")
        data.append({'family':family,'accepted_proper_weight':total,'target_conditionals':[str(row[0]) for row in pair],
                     'signed_factors':[str(row[1]) for row in pair]})
    require(len({row[1][0] for row in profiles})==18,"the target-b forecast distinguishes all rules")
    crossings=sum((a[0][1]-b[0][1])*(a[1][1]-b[1][1])<0 for a,b in combinations(profiles,2))
    require(crossings==153,"every distinct pair crosses")
    controls={}
    if opts.self_test:
        for pat in range(1,7):
            cut=tuple((key,c) for key,c in rows if mask_at(key)!=pat)
            changed=check_profiles(cut,families,ref)
            duplicates=[(i,j) for i,j in combinations(range(18),2) if changed[i]==changed[j]]
            require(bool(duplicates),"one proper pattern absent")
            controls['omit-pattern-'+str(pat)]=duplicates[0]
        flat=check_profiles(tuple((key,1) for key,_ in rows),families,ref)
        controls['all-unit-number-distinct']=len(set(flat));require(len(set(flat))<18,"unit weights fail identification")
        for target in (('a',),('b',)):
            cut=tuple((key,c) for key,c in rows if (mask_at(key),key[3])!=(7,target))
            try:check_profiles(cut,families,ref)
            except ValueError as exc:require(str(exc)=="both complete query keys must be occupied","wrong rejection");controls['omit-occupied-'+target[0]]=str(exc)
            else:raise ValueError("missing complete query failed to be rejected")
    print(json.dumps(dict(word_sha256=sha256(word).hexdigest(),word_bytes=len(word),rows=8,total=65,
                          targets=2,distinct_profiles=18,opposite_signs_across_unordered_pairs=crossings,
                          individual_profiles=data,controls=controls),sort_keys=True,indent=2))


if __name__=='__main__':
    main()

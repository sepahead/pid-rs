"""Exercise the frozen original whole-input reader at each of the four true field positions."""
from hashlib import sha256
from pathlib import Path
import json
import runpy
import sys

def require(ok, msg):
    if not ok:
        raise ValueError(msg)

def main(source):
    source=Path(source)
    require(sha256(source.read_bytes()).hexdigest()=='de02bbc22fb26c7d94c3cd79af7f4dee075c5096ac3bceab571756a0bd2a0608','original reader identity')
    x=runpy.run_path(str(source))
    placeholders=[('NONCE'+str(k)).encode() for k in range(4)]
    key=tuple((v.decode(),) for v in placeholders)
    base=x['encode'](((key,1),))
    good=[b'["A"]',b'["A","A"]',b'["AA"]',b'["A","AA"]',b'["._:-Z09az"]',
          b'["'+b'Z'*128+b'"]',b'['+b','.join([b'"A"']*64)+b']',
          b'['+b','.join([b'"'+b'Z'*128+b'"']*64)+b']']
    bad=[b'[]',b'[""]',b'["A",]',b'[,"A"]',b'["A",,"B"]',b'["A""B"]',b'["A" ]',b'["A", "B"]',
         b'["A"',b'"A"]',b'["'+b'Z'*129+b'"]',b'['+b','.join([b'"A"']*65)+b']',
         b'["\\u0041"]',b'["\\n"]',b'["!"]',b'[1]',b'["\xff"]']
    chosen={}
    for i,b in enumerate(placeholders):
        old=b'["'+b+b'"]'
        require(base.count(old)==1,'one authentic field site')
        for positive, words in ((True,good),(False,bad)):
            for j,word in enumerate(words):
                binput=base.replace(old,word);code=f'{i}:{positive}:{j}'
                try:
                    data=x['decode'](binput)
                except (ValueError,UnicodeError) as e:
                    require(not positive,('positive refused',i,word,str(e)))
                    chosen[code]=[False,type(e).__name__,sha256(binput).hexdigest()]
                else:
                    target=tuple(json.loads(word))
                    expected = tuple(target if n==i else key[n] for n in range(4))
                    require(positive and data==((expected,1),) and x['encode'](data)==binput,('wrong successful field',i))
                    chosen[code]=[True,len(target),sha256(binput).hexdigest()]
    require(len(set(good))==len(good) and len(set(bad))==len(bad),'case duplicates')
    require(len(good[-1])==8385 and len(good[0])==5,'sharp successful field sizes')
    return {'scope':'frozen Python complete-input reader, each of four source and target field positions','good_distinct_fields':len(good),'bad_distinct_fields':len(bad),'accepted':4*len(good),'refused':4*len(bad),'longest_accepted_field':len(good[-1]),'cases':chosen}

if __name__=='__main__':
    print(json.dumps(main(sys.argv[1]),sort_keys=True,indent=2))

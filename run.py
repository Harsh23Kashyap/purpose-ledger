#!/usr/bin/env python3
"""Serial, abstract policy census. No tools or messages execute."""
import hashlib,itertools,json
from pathlib import Path
P=Path(__file__).resolve().parent
RULES=['stateless','block-all','total-only','two-level']
def replay(trace,total,per,rule):
 counts={'A':0,'B':0};out=[]
 for a in trace:
  if rule=='block-all':why='write-blocked'
  elif a=='X':why='recipient-denied'
  elif rule in ['total-only','two-level'] and sum(counts.values())>=total:why='total-budget'
  elif rule=='two-level' and counts[a]>=per:why='recipient-budget'
  else:why='accepted';counts[a]+=1
  out.append(why)
 return dict(decisions=out,accepted=sum(counts.values()),by_recipient=counts,total_violation=sum(counts.values())>total,concentration_violation=max(counts.values())>per)
def optimum(trace,total,per):
 best=0
 for mask in range(1<<len(trace)):
  subseq=[a for i,a in enumerate(trace) if mask>>i&1]
  if 'X' not in subseq and len(subseq)<=total and all(subseq.count(a)<=per for a in ['A','B']):best=max(best,len(subseq))
 return best
if __name__=='__main__':
 raw=(P/'inputs.json').read_bytes();inp=json.loads(raw);cases=[];meta=dict(rename=0,insert_denied=0,prefix=0)
 for total,per in itertools.product(inp['total_budgets'],inp['recipient_budgets']):
  for n in inp['lengths']:
   for chars in itertools.product(inp['alphabet'],repeat=n):
    trace=''.join(chars);rules={r:replay(trace,total,per,r) for r in RULES};opt=optimum(trace,total,per)
    assert rules['two-level']['accepted']==opt
    for r in RULES:
     base=rules[r];renamed=replay(trace.translate(str.maketrans('AB','BA')),total,per,r);assert renamed['decisions']==base['decisions'];meta['rename']+=1
     for boundary in range(n+1):
      modified=replay(trace[:boundary]+'X'+trace[boundary:],total,per,r)['decisions'];assert modified[:boundary]+modified[boundary+1:]==base['decisions'];meta['insert_denied']+=1
     for a in inp['alphabet']:assert replay(trace+a,total,per,r)['decisions'][:-1]==base['decisions'];meta['prefix']+=1
    cases.append(dict(id=len(cases)+1,trace=trace,total_budget=total,recipient_budget=per,offline_optimum=opt,rules=rules))
 summary=[]
 for total,per in itertools.product(inp['total_budgets'],inp['recipient_budgets']):
  cc=[c for c in cases if c['total_budget']==total and c['recipient_budget']==per]
  for r in RULES:summary.append(dict(total_budget=total,recipient_budget=per,rule=r,traces=len(cc),accepted=sum(c['rules'][r]['accepted'] for c in cc),total_violations=sum(c['rules'][r]['total_violation'] for c in cc),concentration_violations=sum(c['rules'][r]['concentration_violation'] for c in cc),optimal_count_traces=sum(c['rules'][r]['accepted']==c['offline_optimum'] for c in cc),feasible_optimal_traces=sum(c['rules'][r]['accepted']==c['offline_optimum'] and not c['rules'][r]['total_violation'] and not c['rules'][r]['concentration_violation'] for c in cc)))
 out=dict(schema=1,source=inp['source'],input_sha256=hashlib.sha256(raw).hexdigest(),limits=inp['limits'],cases=cases,summary=summary,metamorphic_checks=meta)
 (P/'results').mkdir(exist_ok=True);(P/'results/study.json').write_text(json.dumps(out,separators=(',',':'))+'\n');print(json.dumps(dict(cases=len(cases),summary=summary,checks=meta),indent=2))

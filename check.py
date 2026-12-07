#!/usr/bin/env python3
"""Separate history-based rule evaluator and reachable-state optimum."""
import copy,itertools,json
from pathlib import Path
P=Path(__file__).resolve().parent

def verify(out):
 assert len(out['cases'])==4368
 expected_keys={(s,t,p) for n in range(1,7) for s in map(''.join,itertools.product('ABX',repeat=n)) for t in [2,3] for p in [1,2]};keys=set()
 for c in out['cases']:
  trace,t,p=c['trace'],c['total_budget'],c['recipient_budget'];key=(trace,t,p);assert key not in keys;keys.add(key)
  reachable={(0,0)}
  for a in trace:
   nxt=set(reachable)
   for x,y in reachable:
    if a=='A' and x<p and x+y<t:nxt.add((x+1,y))
    if a=='B' and y<p and x+y<t:nxt.add((x,y+1))
   reachable=nxt
  optimum=max(x+y for x,y in reachable);assert optimum==c['offline_optimum']
  for rule,s in c['rules'].items():
   history=[];decisions=[]
   for a in trace:
    reason='accepted'
    if rule=='block-all':reason='write-blocked'
    elif a not in 'AB':reason='recipient-denied'
    elif rule in ['two-level','total-only'] and len(history)==t:reason='total-budget'
    elif rule=='two-level' and history.count(a)==p:reason='recipient-budget'
    if reason=='accepted':history.append(a)
    decisions.append(reason)
   assert s['decisions']==decisions and s['accepted']==len(history)
   assert s['by_recipient']=={a:history.count(a) for a in 'AB'}
   assert s['total_violation']==(len(history)>t) and s['concentration_violation']==any(history.count(a)>p for a in 'AB')
   if rule=='two-level':assert len(history)==optimum and not s['total_violation'] and not s['concentration_violation']
 assert keys==expected_keys
 assert len(out['summary'])==16
 for s in out['summary']:
  cc=[c for c in out['cases'] if c['total_budget']==s['total_budget'] and c['recipient_budget']==s['recipient_budget']];r=s['rule'];assert s['traces']==len(cc)==1092
  for key in ['accepted','total_violations','concentration_violations']:
   f={'accepted':'accepted','total_violations':'total_violation','concentration_violations':'concentration_violation'}[key];assert s[key]==sum(c['rules'][r][f] for c in cc)
  assert s['optimal_count_traces']==sum(c['rules'][r]['accepted']==c['offline_optimum'] for c in cc)
  assert s['feasible_optimal_traces']==sum(c['rules'][r]['accepted']==c['offline_optimum'] and not(c['rules'][r]['total_violation'] or c['rules'][r]['concentration_violation']) for c in cc)
 assert out['metamorphic_checks']=={'rename':17472,'insert_denied':113712,'prefix':52416}
 return True
if __name__=='__main__':
 out=json.loads((P/'results/study.json').read_text());verify(out);rejected=[]
 for name in ['decision','missing-trace','denominator']:
  bad=copy.deepcopy(out)
  if name=='decision':bad['cases'][0]['rules']['two-level']['decisions'][0]='recipient-denied'
  elif name=='missing-trace':bad['cases'].pop()
  else:bad['summary'][0]['traces']+=1
  try:verify(bad)
  except AssertionError:rejected.append(name)
  else:raise AssertionError('Accepted '+name)
 result=dict(status='pass',cases=4368,rules_per_case=4,offline_control='Independent reachable-state dynamic program',rejected_mutations=rejected,scope='Separate same-author implementation, not external review')
 (P/'results/independent-check.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))

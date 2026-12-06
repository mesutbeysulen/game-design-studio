#!/usr/bin/env python3
"""Arena validation CLI. Stdlib only; fixture simulation is not a production engine."""
import argparse, copy, hashlib, json, math, random, sys
from pathlib import Path
from gds import validate_schema


def load(p):
    return json.loads(Path(p).read_text())


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()).hexdigest()


def validate(spec):
    validate_schema(spec, 'arena-combat')
    errors=[]
    def unique(items, label):
        ids=[x['id'] for x in items]
        if len(ids)!=len(set(ids)): errors.append(f'duplicate {label} id')
    unique(spec['moves'], 'move'); unique(spec['characters'], 'character')
    ids={m['id'] for m in spec['moves']}
    for c in spec['characters']:
        if not set(c['moves'])<=ids: errors.append(f"{c['id']}: unknown move")
    for m in spec['moves']:
        total=m['startup']+m['active']+m['recovery']
        for box in m['hitboxes']:
            if not m['startup']<=box['start']<box['end']<=m['startup']+m['active']:
                errors.append(f"{m['id']}: hitbox outside active interval")
        for window in m['cancels']:
            if not 0<=window['start']<window['end']<=total: errors.append(f"{m['id']}: invalid cancel interval")
            if window['target'] not in ids: errors.append(f"{m['id']}: unknown cancel target")
        if m['telegraph_tick']>m['startup']: errors.append(f"{m['id']}: telegraph after activation")
    if spec['network']['history_ticks']<spec['network']['max_rollback_ticks']+1:
        errors.append('history must contain rollback window plus current state')
    return {'status':'failed' if errors else 'passed','errors':errors,'moves':len(spec['moves']),
            'scope':'Static contract validation; readability and target-engine behavior unverified'}


def require_valid(spec):
    r=validate(spec)
    if r['errors']: raise ValueError('; '.join(r['errors']))


def frames(spec):
    require_valid(spec)
    return {'tick_hz':spec['tick_hz'],'intervals':'zero-based, half-open; duration excludes hitstop',
            'moves':[{'id':m['id'],'first_active_tick':m['startup'],
                      'last_active_tick':m['startup']+m['active']-1,
                      'actionable_tick':m['startup']+m['active']+m['recovery'],
                      'startup_ms':1000*m['startup']/spec['tick_hz'],
                      'advantage_note':'Contact tick, travel, hitstop policy, cancels and defense determine advantage.'}
                     for m in spec['moves']]}


def replay(a,b):
    for trace in (a,b): validate_schema(trace,'arena-trace')
    keys=('build','rules_hash','tick_hz','seed')
    if any(a[k]!=b[k] for k in keys): raise ValueError('incompatible replay metadata')
    for t in (a,b):
        ticks=[f['tick'] for f in t['frames']]
        if ticks!=list(range(ticks[0],ticks[0]+len(ticks))): raise ValueError('non-contiguous trace')
    if [f['tick'] for f in a['frames']] != [f['tick'] for f in b['frames']]:
        return {'status':'failed','reason':'tick coverage differs'}
    for x,y in zip(a['frames'],b['frames']):
        if x['state_hash']!=y['state_hash'] or x['events']!=y['events']:
            return {'status':'failed','first_divergent_tick':x['tick'],'expected':x,'actual':y}
    return {'status':'passed','compared_ticks':len(a['frames']),
            'scope':'Supplied canonical hashes/events only; cross-platform determinism requires independent engine captures.'}


def percentile(values,p):
    return sorted(values)[max(0,math.ceil(len(values)*p)-1)]


def telemetry(data):
    validate_schema(data,'arena-telemetry')
    metrics={k:{'p95':percentile([s[k] for s in data['samples']],.95),
                'p99':percentile([s[k] for s in data['samples']],.99),
                'budget':v} for k,v in data['budgets'].items()}
    for v in metrics.values():v['passed']=v['p99']<=v['budget']
    return {'status':'passed' if all(v['passed'] for v in metrics.values()) else 'failed',
            'build':data['build'],'device':data['device'],'samples':len(data['samples']),
            'metrics':metrics,'method':'nearest rank; project-defined p99 budgets, not industry universal thresholds'}


def initial():
    return {'tick':0,'players':[{'x':-120,'hp':100,'cooldown':0},{'x':120,'hp':100,'cooldown':0}], 'events':[]}


def step(state, inputs, attacks):
    """Integer-only 1D duel fixture, simultaneous hits. No rendering or network sockets."""
    s=copy.deepcopy(state); s['events']=[]
    for i,p in enumerate(s['players']):
        if p['cooldown']:p['cooldown']-=1
        p['x']=max(-1000,min(1000,p['x']+inputs[i]['move']*8))
    pending=[]
    for i,p in enumerate(s['players']):
        m=attacks[i];other=s['players'][1-i]
        if inputs[i]['attack'] and p['cooldown']==0:
            p['cooldown']=m['startup']+m['active']+m['recovery']
            if abs(p['x']-other['x'])<=m['bot_range']:
                pending.append((i,m['damage']))
    for i,damage in pending:
        s['players'][1-i]['hp']=max(0,s['players'][1-i]['hp']-damage)
        s['events'].append(f"{s['tick']}:{i}:hit")
    s['tick']+=1
    return s


def rollback_fixture(spec, delay):
    require_valid(spec)
    if not 0<=delay<=spec['network']['max_rollback_ticks']: raise ValueError('delay exceeds rollback budget')
    attacks=[spec['moves'][0]]*2
    rng=random.Random(73)
    tape=[[{'move':rng.choice([-1,0,1]),'attack':rng.random()<.3} for _ in range(2)] for _ in range(80)]
    truth=initial();states=[copy.deepcopy(truth)]
    for inp in tape: truth=step(truth,inp,attacks);states.append(copy.deepcopy(truth))
    client=initial();history={0:copy.deepcopy(client)};used={};known={}; corrections=0; peak_history=1; confirmed_checks=0; mismatches=[]
    for wall in range(len(tape)+delay):
        arrived=wall-delay
        if 0<=arrived<len(tape):
            known[arrived]=tape[arrived][1]
            if arrived in used and used[arrived][1]!=known[arrived]:
                corrections+=1;head=client['tick'];client=copy.deepcopy(history[arrived])
                for t in range(arrived,head):
                    used[t][1]=known.get(t,used[t][1]);client=step(client,used[t],attacks);history[t+1]=copy.deepcopy(client)
        if 0<=arrived<len(tape) and arrived+1 in history:
            confirmed_checks+=1
            if history[arrived+1]!=states[arrived+1]:mismatches.append(arrived+1)
        if wall<len(tape):
            remote=known.get(wall,{'move':0,'attack':False})
            used[wall]=[tape[wall][0],remote];client=step(client,used[wall],attacks);history[wall+1]=copy.deepcopy(client)
        oldest=max(0,client['tick']-spec['network']['history_ticks']+1)
        history={t:v for t,v in history.items() if t>=oldest}
        peak_history=max(peak_history,len(history))
    return {'status':'passed' if client==truth and not mismatches else 'failed','delay_ticks':delay,'corrections':corrections,
            'authoritative_hash':digest(truth),'client_hash':digest(client),
            'confirmed_tick_checks':confirmed_checks,'divergent_ticks':mismatches,'peak_history_states':peak_history,
            'scope':'Synthetic delayed-input rollback fixture, no sockets, no packet loss or production physics'}


def wilson(wins,n):
    z=1.96;p=wins/n;d=1+z*z/n;center=(p+z*z/(2*n))/d
    half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
    return [center-half,center+half]


def bots(spec, matches, seed):
    require_valid(spec)
    if not 2<=matches<=10000 or matches%2: raise ValueError('matches must be even, 2..10000')
    if len(spec['characters'])<2:raise ValueError('two characters required')
    byid={m['id']:m for m in spec['moves']}
    attacks=[byid[c['moves'][0]] for c in spec['characters'][:2]]
    rng=random.Random(seed);wins=[0,0];draws=0;durations=[]
    for game in range(matches):
        swapped=game%2;order=[attacks[swapped],attacks[1-swapped]];s=initial()
        for tick in range(600):
            inp=[]
            for i in range(2):
                delta=s['players'][1-i]['x']-s['players'][i]['x']
                direction=(delta>0)-(delta<0)
                inp.append({'move':direction if abs(delta)>order[i]['bot_range']//2 else 0,'attack':rng.random()<.65})
            s=step(s,inp,order)
            if any(p['hp']==0 for p in s['players']):break
        hp=[p['hp'] for p in s['players']];durations.append(s['tick'])
        if hp[0]==hp[1]:draws+=1
        else:wins[(0 if hp[0]>hp[1] else 1)^swapped]+=1
    return {'status':'exploratory','fixture':True,'seed':seed,'matches':matches,'side_swapped':True,
            'characters':[c['id'] for c in spec['characters'][:2]],'wins':wins,'draws':draws,
            'win_rate_per_all_matches':[w/matches for w in wins],
            'wilson95_win_probability':[wilson(w,matches) for w in wins],
            'median_ticks':percentile(durations,.5),
            'limitations':['1D HP duel proxy; not a platform-fighter balance verdict',
              'First move only; instantaneous damage proxy ignores startup contact, knockback, stun and platforms',
              'One stochastic policy; replace step and policies with target-game headless adapter before tuning']}


def rubric(data, root):
    validate_schema(data,'arena-review')
    root=Path(root).resolve();scores=[];blocked=[];seen=set()
    expected={c['id'] for c in load(Path(__file__).resolve().parents[1]/'examples/arena-toolkit/review-template.json')['criteria']}
    if {c['id'] for c in data['criteria']} != expected: raise ValueError('review must include all arena domain IDs')
    for c in data['criteria']:
        if c['id'] in seen:raise ValueError('duplicate criterion')
        seen.add(c['id'])
        if c['status']=='not-applicable':continue
        if c['status']=='unassessed':blocked.append(c['id']);continue
        if not c['evidence']:raise ValueError('assessed criterion requires evidence')
        for rel in c['evidence']:
            p=(root/rel).resolve()
            if not p.is_relative_to(root) or not p.is_file():raise ValueError('missing/escaping evidence')
        if c['score'] is None:raise ValueError('assessed criterion requires score')
        scores.append(c['score'])
        if (c['critical'] or c['id'] in {'authority','determinism','rollback','collision','regression'}) and c['score']<100:blocked.append(c['id'])
    applicable=sum(c['status']!='not-applicable' for c in data['criteria'])
    return {'score':sum(scores)/len(scores) if scores else None,'coverage':len(scores)/applicable if applicable else None,
            'release_blockers':blocked,'release_ready':bool(scores) and not blocked and sum(scores)/len(scores)>=data['minimum_score'],
            'scope':'Reviewer-entered rubric; evidence existence checked, content and visual truth require inspection'}


def main():
    ap=argparse.ArgumentParser(description=__doc__);sub=ap.add_subparsers(dest='cmd',required=True)
    for c in ['validate','frames','bots','rollback']:
        p=sub.add_parser(c);p.add_argument('input')
        if c=='bots':p.add_argument('--matches',type=int,default=200);p.add_argument('--seed',type=int,default=7)
        if c=='rollback':p.add_argument('--delay',type=int,default=6)
    p=sub.add_parser('replay');p.add_argument('input');p.add_argument('other')
    p=sub.add_parser('telemetry');p.add_argument('input')
    p=sub.add_parser('rubric');p.add_argument('input');p.add_argument('--root',required=True)
    a=ap.parse_args()
    try:
        d=load(a.input)
        if a.cmd=='validate':r=validate(d)
        elif a.cmd=='frames':r=frames(d)
        elif a.cmd=='bots':r=bots(d,a.matches,a.seed)
        elif a.cmd=='rollback':r=rollback_fixture(d,a.delay)
        elif a.cmd=='replay':r=replay(d,load(a.other))
        elif a.cmd=='telemetry':r=telemetry(d)
        else:r=rubric(d,a.root)
        print(json.dumps(r,indent=2,allow_nan=False));return 1 if r.get('status')=='failed' or r.get('release_ready') is False else 0
    except (ValueError,KeyError,OSError,TypeError) as e:
        print(json.dumps({'status':'invalid','error':str(e)}));return 2
if __name__=='__main__':sys.exit(main())

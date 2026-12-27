from pathlib import Path
from collections import Counter
import json
r=json.loads(Path('live.json').read_text())
log={e['id']:e for e in r['log']}
counts=Counter(c['action'] for c in r['cases'])
out=['# AuditIQ decision report','Synthetic queue. No purchase orders were placed. All agents are deterministic and incur zero model tokens or fees.',' · '.join(f'{k} {v}' for k,v in counts.items())]
for c in r['cases']:
    x=c['request']
    ops=[log[i] for i in c['events']]
    assert ops[-1]['role']=='Auditor' and ops[-1]['op']=='read'
    assert sum(e['key']==x['id']+'-final' and e['op']=='write' for e in ops)==1
    out.extend([f"## {x['id']} — {c['action']}",f"{x['item']} · USD {x['amount']} · Quote {'attached' if x['quote'] else 'missing'} · {c['rule']}",c['why']])
    if c['resumed']:out.append('A simulated interruption followed the checkpoint. Routing resumed from Meko and wrote one final decision.')
    out.append('| Event | Agent | Operation | Record | Rank | ms |\n|---|---|---|---|---|---|\n'+'\n'.join(f"| {e['id']} | {e['role']} | {e['op']} | {e['key']} | {e['rank'] or '-'} | {e['ms']} |" for e in ops))
Path('audit.md').write_text('\n\n'.join(out)+'\n')

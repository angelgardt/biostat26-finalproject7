from pathlib import Path
import json, csv, graphlib
from html import escape
base=Path(__file__).resolve().parent
nodes={}
for line in (base/'model.txt').read_text().splitlines():
    if line.startswith('#'):
        group=line[2:]
        continue
    item,_,parents=line.partition('|')
    key,label=item.strip().split(' ',1)
    assert key not in nodes
    nodes[key]=dict(label=label,p=parents.split(),g=group,c=[])
for k,v in nodes.items():
    for parent in v['p']:
        nodes[parent]['c'].append(k)
order=list(graphlib.TopologicalSorter({k:v['p'] for k,v in nodes.items()}).static_order())
edges=[(p,k) for k,v in nodes.items() for p in v['p']]
print(len(order),len(edges))
(base/'completion.dag').write_text('dag {\n'+'\n'.join(k+' [label="'+v['label']+'"]' for k,v in nodes.items())+'\n'+'\n'.join(a+' -> '+b for a,b in edges)+'\n}\n')
with (base/'edges.csv').open('w',encoding='utf-8-sig') as f:
    w=csv.writer(f)
    w.writerow(['from','to','причина','следствие'])
    for a,b in edges:w.writerow([a,b,nodes[a]['label'],nodes[b]['label']])
template=base/'template.html'
if template.exists():
    (base/'index.html').write_text(template.read_text().replace('DATA_JSON',json.dumps(nodes,ensure_ascii=False)).replace('N_EDGES',str(len(edges))))

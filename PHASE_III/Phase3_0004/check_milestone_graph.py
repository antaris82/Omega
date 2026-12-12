import csv,sys,pathlib,collections
D=pathlib.Path(__file__).resolve().parent
expected={r['declaration']:(D.parent/f'Phase3_000{i}').name+'.'+pathlib.Path(r['file']).stem for i in range(1,4) for r in csv.DictReader((D.parent/f'Phase3_000{i}'/'CANDIDATE_INDEX.tsv').open(),delimiter='\t')}
assert len(expected)==121
nodes={}; counts=collections.Counter(); edges=collections.defaultdict(set)
for l in pathlib.Path(sys.argv[1]).open():
 f=l.rstrip('\n').split('\t'); counts[f[0]]+=1
 if f[0]=='N':assert len(f)==5 and f[1] not in nodes;nodes[f[1]]=f[2]
 else:assert f[0] in ('T','V') and len(f)==3;edges[f[1]].add(f[2])
assert set(edges)<=nodes.keys();assert all(nodes.get(n)==m for n,m in expected.items()),[(n,m,nodes.get(n)) for n,m in expected.items() if nodes.get(n)!=m]
def closure(n):
 seen=set();todo=list(edges[n]);
 while todo:
  x=todo.pop()
  if x not in seen:seen.add(x);todo.extend(edges.get(x,()))
 return seen
ends=set(expected)-set().union(*(closure(n)-{n} for n in expected))
assert set(expected)<=ends|set().union(*(closure(n) for n in ends))
out=pathlib.Path(sys.argv[1]).parent/'PHASE3_ENDPOINT_PROPOSAL.tsv'
out.write_text('declaration\tmodule\tstatus\n'+''.join(f'{n}\t{expected[n]}\tactual_graph_maximum_within_phase3_not_semantic_thread_endpoint\n' for n in sorted(ends)))
print('PASS graph coverage: 121 public declarations;',len(ends),'relative maxima;',dict(counts))

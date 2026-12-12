from pathlib import Path
import zipfile,json,hashlib,sys
source=Path(sys.argv[1]);out=Path(sys.argv[2]);sha=lambda s:hashlib.sha256(s).hexdigest()
terms={
 'unit_metric':['unit edge','unit-edge','unit_edge','unitedge','unit metric','unitmetric','unit distance','unitdistance','unit resistance','unit conductance','unit lower bound','einheitskante','einheitsmetrik','einheitsabstand','einheitswiderstand','discrete metric'],
 'unit_foundation':['unitSum','edgeFold','pathSum_eq_depth','pathSum_self','first_edge_unit'],
 'local_gram':['gramRes','star_gram','nbr_gram','gramCoord','resistance_center_leaf','resistance_leaf_leaf','isolated_star_simplex'],
 'global_unit':['globalR_ge_one','globalR_parent_child','globalR_siblings','globalR_depth','globalR_eq_path_length','globalR_not_ultrametric','rdist_globalR','rdist_parent','rdist_path_length','r194PrimitiveAdjacent_iff_distance_one','omegaGreen_recovers_terminal_distance'],
 'boundary':['bdR_formula','bdR_ultrametric','gcoord_lca','vertex_vs_ray','vertex_completion_trivial','r165CommonPrefixDepth','r181CylinderDistance','r182Resistance_scaled','r182Resistance_refine','p3am_cap_is_common_depth','p3am_ul_agree_iff','p3am_ul_strong'],
 'arithmetic':['padic','p-adic','p adic','p-adisch','q-adisch','vladimirov','residue','divmod','carry','übertrag','digit','psum','encode','first_diff','first-diff','first diff','quotN','quotZ','DvdN','CoprimeN','bezout'],
}
needles={k:[t.lower().encode() for t in v] for k,v in terms.items()}
def found(raw):
 low=raw.lower();return {k:[t.decode() for t in v if t in low] for k,v in needles.items()}
with zipfile.ZipFile(source) as z:
 members=[n for n in z.namelist() if not n.endswith('/')];prefix=members[0].split('/')[0]+'/';reg=json.loads(z.read(prefix+'RESEARCH_REGISTRY.json')); hits={};counts={'lean':0,'knowledge':0};prestate={}
 for n in members:
  path=n.removeprefix(prefix); ext=Path(n).suffix.lower()
  if ext=='.lean':kind='lean'
  elif ext in {'.md','.txt','.tsv','.json','.jsonl'}:kind='knowledge'
  else:continue
  counts[kind]+=1;raw=z.read(n);cats={k:v for k,v in found(raw).items() if v}
  if not cats:continue
  samples=[];low=raw.lower()
  if kind=='lean' or len(raw)<2_000_000:
   for k,v in cats.items():
    for t in v[:2]:
     i=low.find(t.encode());start=raw.rfind(b'\n',0,i)+1;end=raw.find(b'\n',i);end=len(raw) if end<0 else end
     samples.append({'line':raw.count(b'\n',0,i)+1,'term':t,'text':raw[start:min(end,start+350)].decode(errors='replace').strip()})
  hits[path]={'kind':kind,'sha256':sha(raw),'categories':cats,'samples':samples}
 for p in ['RESEARCH_REGISTRY.json','CLEAN_MANIFEST.tsv','PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/KNOWLEDGE_PROJECTION.json']:prestate[p]=sha(z.read(prefix+p))
 th={}
 for name,record in reg['satzindex'].items():
  cats={k:v for k,v in found((name+' '+record.get('typ','')).encode()).items() if v}
  if cats:th[name]={'module':record.get('modul'),'categories':cats}
 result={'kind':'IMMUTABLE_SOURCE_LITERAL_SUBSTRING_PREFLIGHT_NOT_SEMANTIC_EXHAUSTIVENESS','source_archive_sha256':sha(source.read_bytes()),'source_counts':counts,'registered_modules':len(reg['modules']),'theorem_records_scanned':len(reg['satzindex']),'patterns':terms,'prestate_hashes':prestate,'file_hits':hits,'theorem_hits':th}
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(counts,'registered',result['registered_modules'],'satzindex',result['theorem_records_scanned'],'file hits',len(hits),'theorem hits',len(th))

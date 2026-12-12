#!/usr/bin/env python3
"""Rebuild the evidence-first CNNA knowledge projection; never promote review hints to theorems."""
import argparse, collections, csv, hashlib, json, pathlib, re, sys
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
OUT=HERE/'GENERATED'
SRC={
 'registry':'RESEARCH_REGISTRY.json',
 'taxonomy':'PHASE_II/FADENKLASSIFIKATION_REV41/ERGEBNISSE/TAXONOMIE_REV41_KANDIDAT.json',
 'tranche1':'PHASE_II/FADENKLASSIFIKATION_REV41/ERGEBNISSE/TRANCHE1_QUELLGEPRUEFT_45.tsv',
 'old_members':'PHASE_II/FADENKLASSIFIKATION_REV41/ERGEBNISSE/ALLE_ALTEN_MITGLIEDSCHAFTEN_REVIEW.tsv',
 'tranche2_index':'PHASE_II/PUBLICATION_PREP_REV42/TRANCHE2_THEOREM_EVIDENCE_INDEX.tsv',
 'tranche2_members':'PHASE_II/KNOWLEDGE_BASE_REV43/INPUTS/TRANCHE2_MITGLIEDSCHAFTEN_T39_T43.tsv',
 'tranche2_relations':'PHASE_II/KNOWLEDGE_BASE_REV43/INPUTS/TRANCHE2_BEZIEHUNGEN.tsv',
 'tranche2_targets':'PHASE_II/KNOWLEDGE_BASE_REV43/INPUTS/TRANCHE2_ZIELSAETZE_T39_T43.tsv',
 'supersessions':'PHASE_II/KNOWLEDGE_BASE_REV43/INPUTS/SUPERSESSIONS.tsv',
 'tranche1_members':'PHASE_II/FADENKLASSIFIKATION_REV41/CLAUDE_ORIGINAL/TRANCHE1_MITGLIEDSCHAFT_T16_T17_T18.tsv',
 'tranche1_relations':'PHASE_II/FADENKLASSIFIKATION_REV41/CLAUDE_ORIGINAL/TRANCHE1_BEZIEHUNGEN.tsv',
 'future':'FUTURE_RESEARCH/FUTURE_TASKS.json',
 'consolidated':'PHASE_II/CONSOLIDATION_R50/CONSOLIDATION_INDEX.json',
 'consolidated_results':'PHASE_II/CONSOLIDATION_R50/RESULT_STATUS.tsv',
 'consolidated_gaps':'PHASE_II/CONSOLIDATION_R50/OPEN_PROOF_OBLIGATIONS.tsv',
 'r52_closed':'PHASE_II/CONSOLIDATION_R52/CLOSED_PROOF_OBLIGATIONS.tsv',
 'r51_status':'PHASE_II/RESEARCH_R51/R51_STATUS.json',
 'r52_index':'PHASE_II/CONSOLIDATION_R52/R52_INTEGRATION_INDEX.json',
 'r53_findings':'PHASE_II/RESEARCH_R53/FINDINGS.json',
 'r53_candidates':'PHASE_II/RESEARCH_R53/R53_CANDIDATES.json',
 'r53_proof_obligations':'PHASE_II/RESEARCH_R53/R53_PROOF_OBLIGATIONS.tsv',
 'r54_findings':'PHASE_II/RESEARCH_R54/FINDINGS.json',
 'r54_candidates':'PHASE_II/RESEARCH_R54/CANDIDATES.json',
 'r54_obligations':'PHASE_II/RESEARCH_R54/R54_OBLIGATIONS.tsv',
 'r54_closed':'PHASE_II/CONSOLIDATION_R54/CLOSED_PROOF_OBLIGATIONS.tsv',
 'r54_status':'PHASE_II/RESEARCH_R54/STATUS.json',
 'r54_integration':'PHASE_II/CONSOLIDATION_R54/INTEGRATION_INDEX.json',
 'r55_findings':'PHASE_II/RESEARCH_R55/FINDINGS.json',
 'r55_gaps':'PHASE_II/RESEARCH_R55/OPEN_PROOF_OBLIGATIONS.tsv',
 'r55_pb':'PHASE_II/RESEARCH_R55/PB_GATE_STATUS.json',
 'r55_carriers':'PHASE_II/RESEARCH_R55/CARRIER_LAYER_MAP.tsv',
 'r55_integration':'PHASE_II/CONSOLIDATION_R55/INTEGRATION_INDEX.json',
 'r56_findings':'PHASE_II/RESEARCH_R56/FINDINGS.json',
 'r56_candidates':'PHASE_II/RESEARCH_R56/CANDIDATES.json',
 'r56_gaps':'PHASE_II/RESEARCH_R56/OPEN_PROOF_OBLIGATIONS.tsv',
 'r56_base':'PHASE_II/RESEARCH_R56/BASELINE_HOST.json',
 'r57_findings':'PHASE_II/RESEARCH_R57/FINDINGS.json',
 'r57_candidates':'PHASE_II/RESEARCH_R57/CANDIDATES.json',
 'r57_gaps':'PHASE_II/RESEARCH_R57/OPEN_PROOF_OBLIGATIONS.tsv',
 'r57_supersessions':'PHASE_II/RESEARCH_R57/REVIEW_SUPERSESSIONS.tsv',
 'r58_integration':'PHASE_II/CONSOLIDATION_R58/INTEGRATION_INDEX.json',
 'r58_findings':'PHASE_II/CONSOLIDATION_R58/FINDINGS.json',
 'r58_obligations':'PHASE_II/CONSOLIDATION_R58/OPEN_PROOF_OBLIGATIONS.tsv',
 'r58_status':'PHASE_II/CONSOLIDATION_R58/STATUS.json',
 'r59_status':'PHASE_II/CONSOLIDATION_R59/STATUS.json',
 'r59_source_findings':'PHASE_II/CONSOLIDATION_R59/SOURCE_SCOPE_FINDINGS.json',
 'r61_provenance':'PHASE_II/CONSOLIDATION_R61/PROVENANCE.json',
 'r63_provenance':'PHASE_II/CONSOLIDATION_R63/PROVENANCE.json',
 'r63_obligations':'PHASE_II/CONSOLIDATION_R63/OPEN_PROOF_OBLIGATIONS.tsv',
 'r63_axiom_profiles':'PHASE_II/CONSOLIDATION_R63/R62_AXIOMPROFILES.tsv',
 'r63_faden_delta':'PHASE_II/RESEARCH_R63/FADEN_DELTA_VORSCHLAG.tsv',
 'r64_provenance':'PHASE_II/CONSOLIDATION_R64/PROVENANCE.json',
 'r64_obligations':'PHASE_II/CONSOLIDATION_R64/OPEN_PROOF_OBLIGATIONS.tsv',
 'r64_axiom_profiles':'PHASE_II/CONSOLIDATION_R64/R63_R62_AXIOM_PROFILE_ACTUAL.tsv',
 'r64_faden_delta':'PHASE_II/RESEARCH_R64/FADEN_DELTA_PROPOSALS.tsv',
 'r65_provenance':'PHASE_II/CONSOLIDATION_R65/PROVENANCE.json',
 'r65_research_report':'PHASE_II/RESEARCH_R65/FORSCHUNGSBERICHT.md',
 'r65_axioms':'PHASE_II/CONSOLIDATION_R65/R64_THEOREM_AXIOMS_FROM_HOST.tsv',
 'r66_provenance':'PHASE_II/CONSOLIDATION_R66/PROVENANCE.json',
 'r61_open_obligations':'PHASE_II/CONSOLIDATION_R61/OPEN_PROOF_OBLIGATIONS.tsv',
 'r61_faden_delta_proposal':'PHASE_II/CONSOLIDATION_R61/FADEN_DELTA_PROPOSAL.tsv',
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def load_tsv(key):
 with (ROOT/SRC[key]).open(encoding='utf-8',newline='') as f: return list(csv.DictReader(f,delimiter='\t'))
def norm(s):return ' '.join((s or '').split())
def review_record_id(source,owner,decl):
  """Stable editorial review identity, not a Lean object; collisions fail closed."""
  payload=json.dumps([source,owner,decl],ensure_ascii=False,separators=(',',':')).encode('utf-8')
  return 'RVW-'+hashlib.sha256(payload).hexdigest()[:24]

def validate_source(path,decl,line):
 p=ROOT/path
 if not p.is_file():raise ValueError(f'Missing source {path}')
 lines=p.read_text().splitlines()
 if not 1<=line<=len(lines):raise ValueError(f'Invalid source line {path}:{line}')
 if not re.search(r'\b(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+(?:\S*\.)?'+re.escape(decl.split('.')[-1])+r'(?![A-Za-z0-9_\x27])',lines[line-1]):
  raise ValueError(f'Wrong anchor: {decl} @ {path}:{line}')
 return sha(p)
def build():
 registry=json.loads((ROOT/SRC['registry']).read_text())
 taxonomy=json.loads((ROOT/SRC['taxonomy']).read_text())
 theorem_index=registry['satzindex'];modules={m['m']:m for m in registry['modules']}
 threads=sorted(taxonomy['faeden'],key=lambda x:x['id']); ids={x['id'] for x in threads}
 if len(threads)!=70 or len(ids)!=70:raise ValueError('Thread inventory changed; review the expected 70 threads')
 dis={x['id'] for x in taxonomy['disziplinen']}
 complexes={x['id']:x for x in taxonomy['komplexe']}
 sub={x['id']:x for x in taxonomy['unterfaeden']}
 if len(complexes)!=len(taxonomy['komplexe']) or len(dis)!=len(taxonomy['disziplinen']) or len(sub)!=len(taxonomy['unterfaeden']):
  raise ValueError('Duplicate discipline, complex or subthread IDs')
 for c in complexes.values():
  if not set(c['disziplinen'])<=dis:raise ValueError('Unresolved discipline in '+c['id'])
 for t in threads:
  if not set(t['komplexe'])<=set(complexes):raise ValueError('Unknown complex on '+t['id'])
  if any(v not in ('haupt','neben') for v in t['komplexe'].values()):raise ValueError('Unknown role '+t['id'])
 for u in sub.values():
  x=u['id'];seen=set()
  while x in sub:
   if x in seen:raise ValueError('Subthread cycle '+u['id'])
   seen.add(x)
   x=sub[x]['teil_von']
  if x not in ids:raise ValueError('Orphan subthread '+u['id'])
 evidence=[];bad=[]
 for r in load_tsv('tranche1'):
  name=r['zieldeklaration'];ref=r['faden_oder_unterfaden'];mod=r['modul'];p,n=r['quellort'].rsplit(':',1)
  if name not in theorem_index:raise ValueError(f'Tranche1 missing theorem {name}')
  if theorem_index[name]['modul']!=mod:raise ValueError(f'Tranche1 wrong module {name}')
  hash_source=validate_source(p,name,int(n))
  if hash_source!=r['quellen_hash']:raise ValueError(f'Tranche1 source hash drift: {name}')
  # Existing source/types are authoritative. Review paraphrases are not converted into theorem types.
  proof_role='reviewed_goal_candidate' if r['als_endziel_quellbestaetigt']=='ja' else 'rejected_or_reassigned_candidate'
  evidence.append(dict(thread=ref,full_declaration=name,module=mod,source_path=p,source_line=int(n),sha256=hash_source,
    type=theorem_index[name]['typ'],role=proof_role,review_status=r['status'],
    review_reason=r['begruendung'],review_uncertainty=r['restunsicherheit'],
    axioms_reported=r['axiome'], editorial_approved=False, proof_source='registry.environment_export',review_source='Rev41/Tranche1',
    reviewer_fields=dict(r),review_record_id=review_record_id('Rev41/Tranche1',ref,name)))
 # Reviewer columns of the original tranche-2 table (role, limits, misassignment, open bridge) are carried over verbatim.
 t2targets={(x['faden'],x['voller_name']):x for x in load_tsv('tranche2_targets')}
 if len(t2targets)!=40:raise ValueError('Tranche2 target table cardinality changed')
 for r in load_tsv('tranche2_index'):
  name=r['full_declaration'];ref=r['thread'];mod=r['module'];p,n=r['source_anchor'].rsplit(':',1)
  o=t2targets.get((ref,name))
  if o is None:raise ValueError(f'Tranche2 index entry without reviewer record: {ref} {name}')
  if o['Quelldatei:Zeile']!=r['source_anchor']:raise ValueError(f'Tranche2 anchor mismatch: {name}')
  if norm(o['vollstaendiger_typ'])!=norm(theorem_index[name]['typ']):
   raise ValueError(f'Tranche2 reviewer type differs from environment type: {name}')
  if any(not norm(o[k]) for k in ('fachliche_Rolle','Voraussetzungen','Axiome','Gegenfall/Grenze','Fehlzuordnung','offene_Bruecke')):
   raise ValueError(f'Missing original reviewer data: {name}')
  if name not in theorem_index:raise ValueError(f'Tranche2 missing theorem {name}')
  if theorem_index[name]['modul']!=mod:raise ValueError(f'Tranche2 wrong module {name}')
  h=validate_source(p,name,int(n))
  evidence.append(dict(thread=ref,full_declaration=name,module=mod,source_path=p,source_line=int(n),sha256=h,
    type=theorem_index[name]['typ'],role='review_evidence_not_approved_target',
    review_status=r['publication_status'], review_reason=o['fachliche_Rolle'],review_uncertainty=o['Gegenfall/Grenze'],
    misassignment_note=o['Fehlzuordnung'],open_bridge=o['offene_Bruecke'],
    scope_review=r['scope_review'],axioms_reported=r['kernel_axioms_reported'], editorial_approved=False,
    proof_source='registry.environment_export',review_source='Rev41/Tranche2',
    reviewer_fields=dict(o),review_record_id=review_record_id('Rev41/Tranche2',ref,name)))
 # Reviewer source labels are preserved and, where necessary, resolved explicitly.
 valid_owners=ids|{x['id'] for x in taxonomy['unterfaeden']}|{x['id'] for x in taxonomy['komplexe']}
 for e in evidence:
  raw=e['thread']
  e['review_owner_raw']=raw
  if raw=='U-42-SPLIT (neu)':
   e['thread']='U-42-SPLIT'
   e['normalization_note']='Reviewer explicitly marked a newly introduced subthread with (neu).'
  if e['thread'] not in valid_owners:
   raise ValueError(f'Unresolved review owner: {raw}')
 # Supersession is a typed edge between EXACT review records, never a fuzzy name match.
 index={e['review_record_id']:e for e in evidence}
 if len(index)!=len(evidence):raise ValueError('Duplicate stable review IDs')
 supersessions=[];old_seen=set();new_seen=set()
 for row in load_tsv('supersessions'):
  old_id,new_id=row['old_record_id'],row['new_record_id']
  if old_id not in index or new_id not in index:raise ValueError(f'Supersession dangling link {old_id} -> {new_id}')
  if old_id==new_id or old_id in old_seen:raise ValueError(f'Supersession self-link/duplicate old {old_id}')
  old,new=index[old_id],index[new_id]
  if old['full_declaration']!=new['full_declaration'] or old['full_declaration']!=row['full_declaration']:
   raise ValueError('Supersession crosses theorem identities')
  if not norm(row['reason']):raise ValueError('Supersession must explain the correction')
  old_seen.add(old_id);new_seen.add(new_id)
  old['superseded_by']=new_id;old['supersession_reason']=row['reason'];old['effective_status']='superseded'
  supersessions.append(dict(old_record_id=old_id,new_record_id=new_id,full_declaration=row['full_declaration'],reason=row['reason'],
                            old_owner=old['thread'],new_owner=new['thread']))
 for e in evidence:
  e.setdefault('effective_status','active')
 for id_ in old_seen:
  seen=set();cursor=id_
  while cursor in old_seen:
   if cursor in seen:raise ValueError(f'Supersession cycle {id_}')
   seen.add(cursor);cursor=index[cursor]['superseded_by']
 for record in supersessions:
  cursor=record['new_record_id'];depth=1
  while cursor in old_seen:
   cursor=index[cursor]['superseded_by'];depth+=1
  record['resolved_new_record_id']=cursor
  record['resolved_new_owner']=index[cursor]['thread']
  record['chain_depth']=depth
 supersessions.sort(key=lambda x:(x['old_record_id'],x['new_record_id']))
 evidence.sort(key=lambda x:(x['thread'],x['full_declaration'],x['review_source']))
 if len(evidence)!=85:raise ValueError(f'Unexpected reviewed evidence count {len(evidence)}')
 memberships=load_tsv('old_members'); t2=load_tsv('tranche2_members');t1=load_tsv('tranche1_members')
 if len(memberships)!=1481 or len(t2)!=103 or len(t1)!=158:raise ValueError('Membership input cardinality changed')
 reviewed2={ (x['faden'],x['modul']):x for x in t2 }
 reviewed1={ (x['faden'],x['modul']):x for x in t1 }
 mrows=[]
 for x in memberships:
  t=reviewed2.get((x['faden'],x['modul']))
  if t:
   if t['pfad']!=x['pfad'] or sha(ROOT/x['pfad'])!=t['quellenhash']:raise ValueError('Tranche2 membership source mismatch')
  u=reviewed1.get((x['faden'],x['modul']))
  mrows.append(dict(thread=x['faden'],module=x['modul'],source=x['pfad'],
     review_status=(t['entscheidung'] if t else ('tranche1_reviewed_no_automatic_membership_promotion' if u else x['status'])),
     classification='external_review_tranche2' if t else ('external_review_tranche1' if u else 'unreviewed_historical_membership'),
     editorial_approved=False,original_registry_membership=True,
     evidence_note=(t['grund'] if t else (u['befund']+' | '+u['empfehlung'] if u else x['befund'])),
     reassign_to=(t['ziel_faden_rolle'] if t and t['entscheidung']=='verschieben' else ''),
     reviewer_fields=(dict(t) if t else (dict(u) if u else None))))
 mrows.sort(key=lambda x:(x['thread'],x['module']))
 rel=[]
 for r in load_tsv('tranche1_relations'):
  rel.append(dict(relation_type=r['relationstyp'],from_ref=r['von'],to_ref=r['nach'],
                  witness_claim=r['zeugensatz'],review_status=r['status'],scope=r['geltungsbereich'],
                  source_path=r['quellort'], provenance='Rev40/Tranche1',editorial_approved=False,reviewer_fields=dict(r)))
 for r in load_tsv('tranche2_relations'):
  rel.append(dict(relation_type=r['relationstyp'],from_ref=r['von'],to_ref=r['nach'],
                  witness_claim=r['zeugensatz'],review_status=r['status'],scope=r['geltungsbereich'],
                  provenance='Rev41/Tranche2',editorial_approved=False,reviewer_fields=dict(r)))
 # Formulaic theorem refs in edge strings are supporting reviewer claims; don't promote to validated exact identities here.
 bundle={
  'schema':'cnna.knowledge-projection.v1',
  'origin':'R64 latest jointly host-green release, 1529-module T/V DAG exported; R65 1531-module R197 integration not built; Rev38 theorem index remains historical',
  'epistemic_policy':{
   'source_of_truth':'Original Lean source and environment export; reviews are editorial evidence, not kernel objects',
   'all_editorial_approvals_default_false':True,
   'automatic_mathematical_novelty_claims':False,
   'user_facing_astra_output_language':'English',
   'raw_source_language_policy':'unrestricted: preserve original text, no mandatory pre-translation',
   'article_abstract_introduction_conclusion':'manual editorial input only',
   'temporal_growth_of_omega':'not formalized',
  },
  'source_hashes':{key:sha(ROOT/path) for key,path in sorted(SRC.items())},
  'disciplines':taxonomy['disziplinen'],'complexes':taxonomy['komplexe'],
  'threads':threads,'subthreads':taxonomy['unterfaeden'],
  'main_threads':registry.get('main_threads',[]),
  'research_endpoint_policy':registry.get('research_endpoint_policy',{}),
  'research_interpretation_guards':registry.get('research_interpretation_guards',{}),
  'thread_review_evidence':evidence,'review_supersessions':supersessions,'module_memberships':mrows,
  'consolidated_proof_results':load_tsv('consolidated_results'),
  'consolidated_open_obligations':load_tsv('consolidated_gaps'),
  'r52_closed_obligations':load_tsv('r52_closed'),
  'r51_host_status':json.loads((ROOT/SRC['r51_status']).read_text()),
  'r52_integration_status':json.loads((ROOT/SRC['r52_index']).read_text()),
  'r53_findings':json.loads((ROOT/SRC['r53_findings']).read_text())['items'],
  'r53_candidates':json.loads((ROOT/SRC['r53_candidates']).read_text())['candidates'],
  'r53_proof_obligations':load_tsv('r53_proof_obligations'),
  'r54_findings':json.loads((ROOT/SRC['r54_findings']).read_text())['items'],
  'r54_candidates':json.loads((ROOT/SRC['r54_candidates']).read_text())['candidates'],
  'r54_obligations':load_tsv('r54_obligations'),
  'r54_closed_obligations':load_tsv('r54_closed'),
  'r54_status':json.loads((ROOT/SRC['r54_status']).read_text()),
  'r54_integration':json.loads((ROOT/SRC['r54_integration']).read_text()),
  'r55_findings':json.loads((ROOT/SRC['r55_findings']).read_text())['items'],
  'r55_gaps':load_tsv('r55_gaps'),
  'r55_pb':json.loads((ROOT/SRC['r55_pb']).read_text())['tasks'],
  'r55_carriers':load_tsv('r55_carriers'),
  'r55_integration':json.loads((ROOT/SRC['r55_integration']).read_text()),
  'r56_findings':[dict(x, effective_review_status=('KERNEL_CHECKED_PATCHED_LOCAL_HSELECTION; ORIGINAL_UNPATCHED_LOGICALLY_IMPOSSIBLE' if x.get('id')=='R56-D3' else x.get('status',''))) for x in json.loads((ROOT/SRC['r56_findings']).read_text())['items']],
  'r56_candidates':json.loads((ROOT/SRC['r56_candidates']).read_text())['candidates'],
  'r56_gaps':load_tsv('r56_gaps'),
  'r56_baseline':json.loads((ROOT/SRC['r56_base']).read_text()),
  'r57_findings':json.loads((ROOT/SRC['r57_findings']).read_text())['items'],
  'r57_candidates':json.loads((ROOT/SRC['r57_candidates']).read_text())['candidates'],
  'r57_gaps':load_tsv('r57_gaps'),
  'r57_supersessions':load_tsv('r57_supersessions'),
  'r58_integration':json.loads((ROOT/SRC['r58_integration']).read_text()),
  'r58_findings':json.loads((ROOT/SRC['r58_findings']).read_text())['items'],
  'r58_obligations':load_tsv('r58_obligations'),
  'r58_status':json.loads((ROOT/SRC['r58_status']).read_text()),
  'r59_status':json.loads((ROOT/SRC['r59_status']).read_text()),
  'r59_source_findings':json.loads((ROOT/SRC['r59_source_findings']).read_text())['items'],
  'r61_provenance':json.loads((ROOT/SRC['r61_provenance']).read_text()),
  'r63_provenance':json.loads((ROOT/SRC['r63_provenance']).read_text()),
  'r63_obligations':load_tsv('r63_obligations'),
  'r63_axiom_profiles':load_tsv('r63_axiom_profiles'),
  'r63_faden_delta':load_tsv('r63_faden_delta'),
  'r64_provenance':json.loads((ROOT/SRC['r64_provenance']).read_text()),
  'r64_obligations':load_tsv('r64_obligations'),
  'r64_axiom_profiles':load_tsv('r64_axiom_profiles'),
  'r64_faden_delta':load_tsv('r64_faden_delta'),
  'r65_provenance':json.loads((ROOT/SRC['r65_provenance']).read_text()),
  'r65_axioms':load_tsv('r65_axioms'),
  'r65_research_report_sha256':sha(ROOT/SRC['r65_research_report']),
  'r66_provenance':json.loads((ROOT/SRC['r66_provenance']).read_text()),
  'r61_open_obligations':load_tsv('r61_open_obligations'),
  'r61_faden_delta_proposals':load_tsv('r61_faden_delta_proposal'),
  'consolidation_source_index':json.loads((ROOT/SRC['consolidated']).read_text()),
  'typed_relations':rel,'future_research':json.loads((ROOT/SRC['future']).read_text()),
  'unreviewed_or_conditional_principles':{k:v for k,v in registry['praemissen_klassen'].items() if v.get('kanonizitaet')!='kanonisch_im_geltungsbereich'},
 }
 if 'current_release_0200' in registry:
  bundle['current_release_evidence']=registry['current_release_0200']
  bundle['semiclassical_interface']=registry['research_interface_3_0200']
 elif 'current_release_0199r' in registry:
  bundle['current_release_evidence']=registry['current_release_0199r']
 OUT.mkdir(exist_ok=True)
 p=OUT/'KNOWLEDGE_PROJECTION.json';p.write_text(json.dumps(bundle,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
 report={
  'schema':'cnna.knowledge-validation.v1','source_bundle_sha256':sha(p),
  'source_files':bundle['source_hashes'],
  'counts':{k:len(bundle[k]) for k in ('disciplines','complexes','threads','subthreads','thread_review_evidence','review_supersessions','module_memberships','typed_relations','unreviewed_or_conditional_principles','consolidated_proof_results','consolidated_open_obligations','r52_closed_obligations','r53_findings','r53_candidates','r53_proof_obligations','r54_findings','r54_candidates','r54_obligations','r54_closed_obligations','r55_findings','r55_gaps','r55_pb','r55_carriers','r56_findings','r56_candidates','r56_gaps','r57_findings','r57_candidates','r57_gaps','r57_supersessions','r58_findings','r58_obligations','r59_source_findings','r61_open_obligations','r61_faden_delta_proposals')},
  'reviewed_theorem_endgoal_candidates':sum(x['role']=='reviewed_goal_candidate' for x in evidence),
  'editorially_approved_endgoals':0,
  'reviewed_evidence_active':sum(e['effective_status']=='active' for e in evidence),
  'reviewed_evidence_superseded':sum(e['effective_status']=='superseded' for e in evidence),
  'policy':'No Astra or paper-ready claims follow from generation',
  'gate_status':'NOT_READY',
  'blockers':['Incomplete editorial target review for 70 threads and subthreads',
              'Historical module memberships not all reviewed',
              'Open premise dispositions and local nonvacuity obligations',
              'R64 host Environment/Binder/T/V export of 1529 modules confirmed; R65 1531-module environment export awaits R197 full host build. R56-D3 noninstantiable original and corrected version remain separate; Rev38 index remains historical'],
  'non_blockers':['German legacy documentation','Non-temporal historical growth identifiers (documented glossary)']}
 if 'current_release_0200' in registry:
  report['blockers'][-1]='0200 native release reproduced; warning-free downstream build and audit, scoped replay and full imported comparison-environment replay passed (HOST_BROTKASTEN_0200d). O4 additivity and O6 contraction remain open; historical R56-D3 variants remain separate.'
  report['current_release_evidence']=registry['current_release_0200']
  if 'release_readiness' in registry['current_release_0200']:
   readiness=registry['current_release_0200']['release_readiness']
   report['gate_scope']='verified research checkpoint, not mathematical closure or strict narrative publication'
   report['gate_status']=readiness['checkpoint_release']
   report['mathematical_completion_status']=readiness['mathematical_completion']
   report['strict_narrative_publication_gate']=readiness['strict_narrative_publication_gate']
   report['release_readiness']=readiness
   report['completion_blockers']=report.pop('blockers')
 elif 'current_release_0199r' in registry:
  report['blockers'][-1]='0199R full native exports are available. Semantic scope, five import-migrated continuum candidates and downstream validation remain open. R56-D3 original and corrected versions remain separate.'
  report['current_release_evidence']=registry['current_release_0199r']
 (OUT/'VALIDATION_REPORT.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
 print(f"PASS deterministic knowledge projection: {len(threads)} threads; {len(evidence)} reviewed theorem evidence records; {len(mrows)} historical membership records; checkpoint gate {report['gate_status']}")
 return bundle

def select(bundle,ids):
 threads={x['id']:x for x in bundle['threads']};subthreads={x['id']:x for x in bundle['subthreads']};complexes={x['id']:x for x in bundle['complexes']}
 chosen=set()
 for i in ids:
  if i in {x['id'] for x in bundle.get('main_threads',[])}:
   chosen.update(next(x['threads'] for x in bundle['main_threads'] if x['id']==i))
  elif i in threads:chosen.add(i)
  elif i in subthreads:
   t=subthreads[i].get('teil_von')
   while t in subthreads:t=subthreads[t].get('teil_von')
   if t in threads:chosen.add(t)
  elif i in complexes:
   chosen.update(t['id'] for t in threads.values() if i in t.get('komplexe',{}))
  else:raise ValueError('Unknown thread/subthread/complex ID: '+i)
 return sorted(chosen)
def compose(bundle,ids):
 chosen=select(bundle,ids)
 sub={x['id']:x for x in bundle['subthreads']}
 def belongs(sid):
  current=sid
  while current in sub:
   if current in ids:return True
   current=sub[current]['teil_von']
  return current in chosen
 included_subs={sid for sid in sub if belongs(sid)}
 included_owners=set(chosen)|included_subs|set(ids)
 # This is a mathematical evidence bundle, never a ready-made paper.
 return dict(schema='cnna.composable-research-pack.v1', requested_ids=ids,selected_threads=chosen,
  chapter_data=[x for x in bundle['threads'] if x['id'] in chosen],
  main_thread_data=[x for x in bundle.get('main_threads',[]) if x['id'] in ids],
  research_endpoint_policy=bundle.get('research_endpoint_policy',{}),
  research_interpretation_guards=bundle.get('research_interpretation_guards',{}),
  subthread_data=[x for x in bundle['subthreads'] if x['id'] in included_subs],
  evidence=[x for x in bundle['thread_review_evidence'] if x['thread'] in included_owners and x['effective_status']=='active'],
  supersession_history=[x for x in bundle['review_supersessions'] if x['old_owner'] in included_owners or x['new_owner'] in included_owners],
  supersession_resolutions=[dict(link=x,active_review=next(e for e in bundle['thread_review_evidence'] if e['review_record_id']==x['resolved_new_record_id']))
    for x in bundle['review_supersessions'] if x['old_owner'] in included_owners and x['resolved_new_owner'] not in included_owners],
  source_memberships=[x for x in bundle['module_memberships'] if x['thread'] in chosen],
  consolidation_results=[x for x in bundle['consolidated_proof_results'] if set(x.get('thread_refs','').split(';')) & included_owners],
  consolidation_open_obligations=bundle['consolidated_open_obligations'],
  r52_closed_obligations=bundle['r52_closed_obligations'],
  r51_host_status=bundle['r51_host_status'],
  r52_integration_status=bundle['r52_integration_status'],
  r53_findings=[x for x in bundle['r53_findings'] if set(x.get('threads',[])) & included_owners],
  r53_candidates=bundle['r53_candidates'],
  r53_proof_obligations=bundle['r53_proof_obligations'],
  r54_findings=[x for x in bundle['r54_findings'] if set(x.get('threads',[])) & included_owners],
  r54_candidates=bundle['r54_candidates'],
  r54_obligations=bundle['r54_obligations'],
  r54_closed_obligations=bundle['r54_closed_obligations'],
  r54_integration=bundle['r54_integration'],
  r55_findings=bundle['r55_findings'],
  r55_gaps=bundle['r55_gaps'],
  r55_pb=bundle['r55_pb'],
  r55_carriers=bundle['r55_carriers'],
  r55_integration=bundle['r55_integration'],
  r56_findings=bundle['r56_findings'],
  r56_candidates=bundle['r56_candidates'],
  r56_gaps=bundle['r56_gaps'],
  r56_baseline=bundle['r56_baseline'],
  r57_findings=bundle['r57_findings'],
  r57_candidates=bundle['r57_candidates'],
  r57_gaps=bundle['r57_gaps'],
  r57_supersessions=bundle['r57_supersessions'],
  r58_integration=bundle['r58_integration'],
  r58_findings=bundle['r58_findings'],
  r58_obligations=bundle['r58_obligations'],
  r58_status=bundle['r58_status'],
  r59_status=bundle['r59_status'],
  r63_provenance=bundle['r63_provenance'],
  r63_obligations=bundle['r63_obligations'],
  r63_axiom_profiles=bundle['r63_axiom_profiles'],
  r63_faden_delta=bundle['r63_faden_delta'],
  r64_provenance=bundle['r64_provenance'],
  r64_obligations=bundle['r64_obligations'],
  r64_axiom_profiles=bundle['r64_axiom_profiles'],
  r64_faden_delta=bundle['r64_faden_delta'],
  r59_source_findings=bundle['r59_source_findings'],
  relation_evidence=[x for x in bundle['typed_relations'] if any(
    re.search(r'(?<![A-Za-z0-9_-])'+re.escape(t)+r'(?![A-Za-z0-9_-])', x['from_ref']+' '+x['to_ref'])
    for t in included_owners)],
  editorial_sections={'abstract':None,'introduction':None,'conclusion':None,'novelty_assessment':None,'references':None},
  warnings=['No scientific originality or completeness certified','Reviewed evidence != editorially approved publication target',
            'Historical unreviewed module membership != mathematically confirmed belonging'])
def main():
 parser=argparse.ArgumentParser(description='Deterministic CNNA evidence layer; not a theorem prover or manuscript writer')
 sub=parser.add_subparsers(dest='cmd',required=True)
 sub.add_parser('build'); s=sub.add_parser('search');s.add_argument('query')
 s=sub.add_parser('assemble');s.add_argument('ids',nargs='+');s.add_argument('--output')
 s=sub.add_parser('validate');a=parser.parse_args()
 if a.cmd=='build':build();return
 bundle=json.loads((OUT/'KNOWLEDGE_PROJECTION.json').read_text())
 if a.cmd=='validate':
  old=(OUT/'KNOWLEDGE_PROJECTION.json').read_bytes(); old_report=(OUT/'VALIDATION_REPORT.json').read_bytes()
  build()
  assert old==(OUT/'KNOWLEDGE_PROJECTION.json').read_bytes(),'nondeterministic or changed projection'
  assert old_report==(OUT/'VALIDATION_REPORT.json').read_bytes(),'nondeterministic or changed validation report'
  print('PASS byte-for-byte rebuild (projection and report)');return
 if a.cmd=='search':
  q=a.query.casefold()
  found=[]
  for kind,key in [('interpretation_guard','research_interpretation_guards'),('main_thread','main_threads'),('thread','threads'),('subthread','subthreads'),('theorem','thread_review_evidence'),('premise','unreviewed_or_conditional_principles'),('run_result','consolidated_proof_results'),('open_obligation','consolidated_open_obligations'),('closed_obligation','r52_closed_obligations'),('r53_finding','r53_findings'),('r53_candidate','r53_candidates'),('r53_obligation','r53_proof_obligations'),('r54_finding','r54_findings'),('r54_candidate','r54_candidates'),('r54_obligation','r54_obligations'),('r54_closed','r54_closed_obligations'),('r55_finding','r55_findings'),('r55_gap','r55_gaps'),('r55_pb','r55_pb'),('r55_carrier','r55_carriers'),('r56_finding','r56_findings'),('r56_candidate','r56_candidates'),('r56_gap','r56_gaps'),('r57_finding','r57_findings'),('r57_candidate','r57_candidates'),('r57_gap','r57_gaps'),('r57_supersession','r57_supersessions'),('r58_finding','r58_findings'),('r58_obligation','r58_obligations'),('r59_source_finding','r59_source_findings'),('r61_gap','r61_open_obligations'),('r61_thread_proposal','r61_faden_delta_proposals')]:
   values=bundle[key].items() if isinstance(bundle[key],dict) else enumerate(bundle[key])
   for id,x in values:
    if kind=='theorem' and x.get('effective_status')!='active':continue
    if q in json.dumps(x,ensure_ascii=False).casefold() or q in str(id).casefold():
     label=x.get('id',x.get('full_declaration',str(id))) if isinstance(x,dict) else str(id)
     found.append({'kind':kind,'id':label,'review_status':x.get('review_status',x.get('status','')) if isinstance(x,dict) else ''})
  print(json.dumps(found,ensure_ascii=False,indent=2));return
 pack=compose(bundle,a.ids);s=json.dumps(pack,ensure_ascii=False,indent=2,sort_keys=True)+'\n'
 if a.output:pathlib.Path(a.output).write_text(s)
 else:print(s,end='')
if __name__=='__main__':main()

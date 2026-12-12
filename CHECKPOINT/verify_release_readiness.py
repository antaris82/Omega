#!/usr/bin/env python3
"""Check readiness dimensions against the current evidence and generated knowledge report.
This is a status consistency gate, not a new kernel check. The enclosing checkpoint
validators independently check the source and retained host evidence.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def verify_status(status, registry_status, report):
    require(status == registry_status == report['current_release_evidence'], 'Current release status mismatch')
    r = status['release_readiness']
    require(r['checkpoint_release'] == 'READY_WITH_DECLARED_LIMITATIONS', 'Checkpoint gate mismatch')
    require(r['technical_verification'] == r['reproducibility'] == 'PASS', 'Technical gate mismatch')
    for key in ('mathematical_completion', 'semantic_thread_review', 'canonical_premise_closure', 'fundamental_conjecture'):
        require(r[key] == 'OPEN', f'Unsupported closure: {key}')
    require(r['physical_validation'] == 'NOT_CLAIMED' and r['strict_narrative_publication_gate'] == 'NOT_READY', 'Physical/narrative scope mismatch')
    require(r['scope'] and r['publication_preconditions'] and r['limitations'], 'Missing declared limits')
    h = status['reproduction_0200c']; c = status['full_comparison_brotkasten_0200d']
    require(h['native'] == 'PASS' and h['comparison_build_only'] == 'PASS_ZERO_WARNINGS' and h['comparison_scoped'] == 'PASS_9_GROUPS_78_ENDPOINTS', 'Host reproduction gate')
    require(status['lake_check'] == 'HOST_0200c_REPRODUCED_PASS' and status['audits'] == 'HOST_LOG_PASS', 'Native kernel/audit gate')
    require(status['global_axioms'] == status['global_graph'] == status['global_premises'] == 'HOST_0200c_REPRODUCED_HASH_MATCH', 'Global export gate')
    require(c['result'] == 'PASS' and c['warnings'] == 0 and c['classical_endpoints'] == 78 and c['audited_declarations'] == 15746, 'Full comparison gate')
    require(set(c['axioms']) == {'propext', 'Quot.sound', 'Classical.choice'} and c['export_payload'] == 'NOT_SUPPLIED; retained digest only', 'Comparison scope mismatch')
    require(r['evidence_hosts'] == [h['host'], c['host']], 'Evidence host mismatch')
    require(status['semantic_review'] == 'OPEN', 'Unexpected semantic promotion')
    require(report['gate_status'] == r['checkpoint_release'] and report['mathematical_completion_status'] == r['mathematical_completion'] and report['strict_narrative_publication_gate'] == r['strict_narrative_publication_gate'], 'Knowledge gate dimensions differ')
    require(report['release_readiness'] == r and report['completion_blockers'] and report['counts']['unreviewed_or_conditional_principles'] == 292, 'Knowledge limits mismatch')
    print('PASS readiness: READY_WITH_DECLARED_LIMITATIONS; mathematical completion OPEN; strict narrative NOT_READY; physical validation NOT_CLAIMED')


def main():
    load = lambda p: json.loads(p.read_text())
    s = load(ROOT / 'CURRENT_RELEASE_EVIDENCE/STATUS.json')
    require(s == load(ROOT / 'CHECKPOINT/STATUS.json'), 'Checkpoint status mirror differs')
    reg = load(ROOT / 'RESEARCH_REGISTRY.json')
    report = load(ROOT / 'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json')
    verify_status(s, reg['current_release_0200'], report)


if __name__ == '__main__':
    main()

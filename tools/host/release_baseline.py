#!/usr/bin/env python3
"""Called only after all release checks and exports succeeded."""
import json,sys
from pathlib import Path
from plan_incremental import ROOT,inventory,sha,clean_hashes
out=Path(sys.argv[1]);release=sys.argv[2];clean_hashes(ROOT);cfg,libs,mods=inventory(ROOT)
base={'release':release,'last_full_release':release,'baseline_kind':'FULL_RELEASE_HOST_CONFIRMED','toolchain':(ROOT/'lean-toolchain').read_text().strip(),'lake_manifest_sha256':sha(ROOT/'lake-manifest.json'),'package_settings':{k:v for k,v in cfg.items() if k not in ('defaultTargets','lean_lib')},'libraries':libs,'defaultTargets':cfg['defaultTargets'],'modules':mods,'host_environment_sha256':sha(out/'environment_export.log'),'host_graph_sha256':sha(out/'graph.tsv')}
(out/'HOST_BASELINE.json').write_text(json.dumps(base,indent=2)+'\n')
print(f'Full release source snapshot: {release}, {len(mods)} modules')

import json,re,sys
from pathlib import Path
src,dst,data=map(Path,sys.argv[1:4])
assert __debug__ and src.resolve()!=dst.resolve() and data.is_absolute()
s=src.read_text()
needle='  let env ← getEnv\n'
assert s.count(needle)==1 and s.count('IO.println')>=3
payload=s.replace(needle,needle+'  let output ← IO.FS.Handle.mk '+json.dumps(str(data))+' .write\n',1)
payload=payload.replace('IO.println','output.putStrLn')
assert payload.count('output.putStrLn')==s.count('IO.println')
dst.write_text(payload)
print('Prepared file-output-only variant; computations and selection unchanged.')

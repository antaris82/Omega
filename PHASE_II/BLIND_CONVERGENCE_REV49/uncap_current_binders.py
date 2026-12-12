#!/usr/bin/env python3
"""Remove the old Rev40 *display* truncation in a generated temporary Lean exporter.
Do not touch existing mathematical modules or historic Faden classification tools.
"""
from pathlib import Path
import sys
file=Path(sys.argv[1])
text=file.read_text()
needle='let tStr := if tStr.length > 160 then String.ofList (tStr.toList.take 160) ++ "…" else tStr'
assert text.count(needle)==1,'expected old fixed-width binder printer changed: manual review required'
text=text.replace(needle,'let tStr := tStr')
file.write_text(text)
print('PASS untruncated generated binder display',file)

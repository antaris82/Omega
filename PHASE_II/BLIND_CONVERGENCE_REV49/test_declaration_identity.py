#!/usr/bin/env python3
"""Synthetic negative controls; NOT a kernel check of project declarations."""
from pathlib import Path
from tempfile import TemporaryDirectory
from check_declaration_identity import run

def emit(p,lines):
    p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text('\n'.join(lines)+'\n')

with TemporaryDirectory() as tmp:
    root=Path(tmp); f=root/'formal_extract'
    # The raw owner is B; projection owner A, as in the genuine failed Stage 1.
    raw='C\tExample.h.congr_simp\ttheorem\tExample.B\tfalse\t[]\t101\t202\t\t\t\t'
    emit(root/'environment_export.log',[raw])
    emit(f/'graph.tsv',['N\tExample.h.congr_simp\tExample.A\tthm\t1'])
    emit(f/'declaration_identity.tsv',['Example.h.congr_simp\tthm\tExample.A\t101\t202'])
    emit(f/'binder_identity.tsv',['Example.h.congr_simp\tExample.A\t101\t202'])
    emit(root/'theorem_identity.tsv',['Example.h.congr_simp\tExample.A\t101\t202'])
    def expect_fail(tag):
        try:run(root,min_raw=1,min_nodes=1)
        except AssertionError as exc:
            return str(exc)
        raise AssertionError('FAILED TO REJECT '+tag)
    assert 'MODULE CONFLICT' in expect_fail('generated owner attribution')
    # Repair by agreeing on the owner, NOT by whitelisting the special name.
    emit(f/'graph.tsv',['N\tExample.h.congr_simp\tExample.B\tthm\t1'])
    emit(f/'declaration_identity.tsv',['Example.h.congr_simp\tthm\tExample.B\t101\t202'])
    emit(f/'binder_identity.tsv',['Example.h.congr_simp\tExample.B\t101\t202'])
    emit(root/'theorem_identity.tsv',['Example.h.congr_simp\tExample.B\t101\t202'])
    assert run(root,min_raw=1,min_nodes=1)==1
    emit(root/'theorem_identity.tsv',['Example.h.congr_simp\tExample.B\t101\t999'])
    assert 'TYPE/VALUE HASH CONFLICT' in expect_fail('proof hash tampering')
    emit(root/'theorem_identity.tsv',['Example.h.congr_simp\tExample.B\t101\t202'])
    emit(f/'binder_identity.tsv',['Example.h.congr_simp\tExample.B\t999\t202'])
    assert 'TYPE/VALUE HASH CONFLICT' in expect_fail('binder type hash tampering')
    emit(f/'binder_identity.tsv',['Example.h.congr_simp\tExample.B\t101\t202'])
    emit(f/'declaration_identity.tsv',['Example.h.congr_simp\tthm\tExample.B\t101\t999'])
    assert 'TYPE/VALUE HASH CONFLICT' in expect_fail('graph proof hash tampering')
    emit(f/'declaration_identity.tsv',['Example.h.congr_simp\tthm\tExample.B\t101\t202'])
    emit(f/'graph.tsv',['N\tExample.h.congr_simp\tExample.B\tdef\t1'])
    assert 'graph identity vs graph node' in expect_fail('node-kind mismatch')
print('PASS generated-owner conflict rejected, matching identity accepted, five negative controls')

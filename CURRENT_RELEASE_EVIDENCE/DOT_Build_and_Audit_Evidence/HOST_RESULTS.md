# CNNA 3.0199R native host results

Source SHA-256: df0d7a6fd2adfb78040442b50045a481838d67cd1c2860673bba5939aa6d9cfe.
Toolchain: Lean 4.35.0. No mathematical source changes.

- Default Lake build: PASS (2603 jobs).
- Fresh restore of the default target set: PASS (2603 jobs up to date, no rebuilding).
- Phase III milestone: PASS (1887 jobs).
- All 263 registered libraries: PASS (2721 jobs). Cache snapshot contains all 2457 registered module objects.
- All 141 exact scripts: exit code 0; independent finite checks, not a second Lean build.
- Phase III kernel audit: PASS (816 modules, 31,728 constants; the only nonempty axiom profiles are subsets of propext and Quot.sound).
- R253 sector audit: PASS (84 modules, 2626 constants).
- Layer check: PASS with the supplied tooling patch (2,457 modules).
- Original CLEAN_VERIFY.py: FAIL on legacy registry census (2340 rather than 2457), before applying any tooling patch.
- Neither the independent lake check replay nor the remaining export/registry workflow is certified by this evidence package.

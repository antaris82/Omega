# Host-confirmed vendor-warning migration (0200b)

The 128-file migration addresses all 513 historical warnings and includes both minimal corrections from [HOST_0200b](../../../RECOVERY_EVIDENCE/HOST_0200b/CLAUDE_TO_CHATGPT_PHASE3_0200b_HOST_RECONCILED_REVIEW.md). It is **already applied** in the current complete project. This tool is retained to migrate an exact older HOST_0200 bridge while keeping its build cache. No native or FoilCandidate source is changed. The original failing candidate and intermediate correction are documented in the host evidence. The corrected build passed with zero warnings and all 78 profiles; the 15,746-declaration vendor audit passed. The full independent proof export was resource-blocked, not accepted. HOST_0200c subsequently passed the independent scoped replay of all 78 comparison endpoint closures.

```bash
python3 -B tools/host/vendor_cleanup/apply.py /path/to/old/CONTINUUM_RESEARCH/MATHLIB_BRIDGE
python3 -B tools/host/vendor_cleanup/apply.py /path/to/old/CONTINUUM_RESEARCH/MATHLIB_BRIDGE --apply
```

The overlay is hash-bound and refuses unknown or mixed source states. An older worktree with the overlay applied is not the current complete release tree; use the complete archive for the static release checks. Keep pinned caches; do not clean or update dependencies merely to reproduce the build.

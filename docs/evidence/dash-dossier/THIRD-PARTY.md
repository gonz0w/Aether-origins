# Third-party research inputs

2026-10-04. This explanatory document uses BSD-2-Clause; retained third-party
bytes keep their original licenses and notices.

`archive-text/*.gz` are unmodified, gzip-compressed excerpts from the existing
dash 0.5.13.5 archive. COPYING contains the main three-clause BSD terms and
separately describes GPL-2-or-later mksignames.c and its linked generated output.
Source headers retain their authors/notices. Generated configure/Makefile inputs
retain GNU Autotools notices and exceptions. This is a research subset, not a
complete redistribution license inventory or a legal clearance.

Gentoo's retained ebuild has its original GPL v2 notice. The complete GPL v2 text
is retained in the existing [license reference](../desktop-core-sources/retrieval-05/gentoo-gpl2.gz).
The pkgsrc Makefile declares modified-bsd AND gnu-gpl-v2 for dash; donor files and
patch notices remain unchanged. Their permission/attribution obligations must be
resolved before adopting any donor code. No donor patch or recipe is executed or
selected here. Kernel Git responses preserve the corresponding upstream text;
Debian's descriptor and public signature are metadata, not private key material.

[references.json](references.json) and numbered retrieval receipts identify every
URL and exact response hash, including failed requests. Archive member hashes and
retained-text hashes are in [archive-inspection.json](archive-inspection.json).
Gzip is storage only: decompress as text for review, never execute these inputs.

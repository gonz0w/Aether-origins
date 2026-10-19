# Source package authoring tree

SPDX-License-Identifier: BSD-2-Clause.

Start with the [local v1 contract](../docs/contracts/PACKAGE-TREE.md). These are real
source pins and **unintegrated recipe drafts**, not admitted or build-ready packages.
Repository checks never download, build or install an upstream package.
Do not execute package.mk.in or phases.sh.in by hand. The .in suffix marks pending
owner integration; no text-substitution engine exists.

- [base/dash 0.5.13.5](base/dash/0.5.13.5/README.md): small shell, explicit configure
  arguments and manual payload choice.
- [base/toybox 0.8.14](base/toybox/0.8.14/README.md): six selected applets plus bracket
  alias, concrete miniconfig and regular-file multicall stage proposal.

Inspect metadata as text; never source it or invoke Make to read it. Ordinary
`sh tests/check.sh` applies ShellCheck and sh -n to the recipe text without executing
it. Separate synthetic phase controls execute first-party drafts with recording
tools and private test payloads only. Source authority, extraction, native test/SDK
closure and consumer integration
remain required; test/extract phases currently fail explicitly. No desktop build
gate, source/standards pin or sibling implementation is changed by this tree.

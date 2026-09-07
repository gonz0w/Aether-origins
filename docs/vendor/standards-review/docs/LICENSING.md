# Aether licensing policy

Accepted by the project maintainer on 2026-09-05: BSD-2-Clause is the default
license for existing and future original work in Aether, Aether-standards,
Aether-userland, sys-init and pkg-mgr. This covers original source code,
documentation, specifications, examples, tests, build tools and package recipes.
Each repository carries the standard text in LICENSE. SPDX identifier:
`BSD-2-Clause`. Use that identifier on new original source files where the format
supports comments; preserve existing attribution. Root licensing covers original
files without individual headers. Do not add headers to immutable releases,
historical evidence or machine fixtures whose bytes are part of their contract.

## Ownership and contributions

The collective notice "Aether contributors" describes the contributors, not a
separate legal entity or an assignment of copyright. Each contributor retains
copyright in their own copyrightable contributions. Existing named notices remain
in place. Original contributions intentionally submitted for inclusion are offered
under BSD-2-Clause unless explicitly identified otherwise and reviewed before
acceptance. Submit only work you have the right to license; identify imported or
derived material and preserve its provenance and terms. No copyright assignment
or separate contributor agreement is introduced by this decision.

## Third-party boundaries

This default does not relicense upstream code, firmware, compiler/runtime code,
third-party documentation or quotations, research source snapshots, vendored
packages, or modifications subject to upstream terms. A package recipe's license
is distinct from the software it builds. Generated artifacts may combine multiple
licenses. Preserve applicable upstream copyright, license and attribution notices;
record origin, revision, local changes, included artifacts and redistribution
requirements before distribution. Do not infer permission from a URL, checksum,
public availability or the language of an interface.

Original Aether-authored standards content is covered by this decision, including
its existing release copies. Third-party excerpts/source snapshots within releases
retain their own terms. Release bytes, manifests and consumer pins remain
unchanged; this policy records the maintainer's licensing decision outside those
immutable releases. Future published releases should carry appropriate licensing
metadata through the normal versioning process.

## Proprietary firmware and drivers

Maintainer decision, 2026-09-05: proprietary firmware and drivers are permitted
in the Aether ecosystem when useful for hardware support. An entirely open-source
system is not a distribution requirement. This applies across the five projects;
original Aether work continues to use BSD-2-Clause.

Before shipping a specific component, record its supplier, exact version and
artifact digest, applicable license, redistribution permission and conditions,
required notices, and any restrictions on modification or packaging. Permission
to download or use an artifact is not treated as permission to redistribute it.
If redistribution is not permitted, do not bundle it; evaluate a vendor-authorized
user acquisition route separately. Keep proprietary components clearly identified
in package metadata and distribution notices, preserving their upstream terms.

This decision does not approve a particular NVIDIA artifact or establish native
RTX 3060 support. Review firmware and driver code separately. Availability of a
binary does not establish compatibility with Aether's native interfaces or
capability boundaries. Actual support requires an executable target witness.

## Distribution

Supply the applicable LICENSE with source distributions, and reproduce required
notices with binary distributions. Include the first-party license in generated
Aether images as well as their third-party notices. Review linked runtime code and
optional musl, firmware or other bundles separately. No complete third-party
inventory, release authorization, security support or patent clearance is implied
by selecting this license. BSD-2-Clause permits proprietary derivatives and does
not require downstream source publication or contributions back.

Canonical license text: https://opensource.org/license/bsd-2-clause

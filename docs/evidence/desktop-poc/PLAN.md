# Native desktop POC feasibility study

SPDX-License-Identifier: BSD-2-Clause

2026-09-07. User-authorized research scope: native Aether, a functional terminal,
minimal Wayland desktop and browser, common modern terminal tools. No X server or
X11 backend in the initial POC; Xwayland is a later compatibility possibility.
No content-creation suite. All candidate package builds wait for working native
NVIDIA drivers, followed by applicable owner/interface and source-admission gates.
No build, configure, package-manager invocation, dependency installation, service
activation, source archive intake or sibling modification is selected in this study.

Read upstream architecture/build documents and donor recipes as inert text only.
Record exact fetched source-reference bytes, dates, URL/hash, failed retrievals and
licenses. Reference snapshots are not selected versions, authenticated distfiles or
executable origins recipes. Separate host tools, target libraries, OS interfaces,
mandatory POC applications, alternatives and optional conveniences. Record unresolved
transitive closure, effort as qualitative inference, and native acceptance tests that
remain NOT RUN. Do not infer portable behavior from Linux/FreeBSD package availability.

Use existing PROJECT/ROADMAP/STATE and documentation inventory; no separate planning
tree or autonomous build queue. Validate matrix records/reference identities, no
build-ready/admission claims, X policy and the NVIDIA gate; run sh tests/check.sh and
git diff --check. Preserve release pins and earlier evidence. No implementation tests
beyond the normal project gate are affected by this documentation/data-only study.

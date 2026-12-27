# Working on Aether-origins

Start with [PROJECT.md](PROJECT.md#stage-specific-guidance), the
[pinned Agent Temper method](.agent-temper/METHOD.md#start-here) and the
selected finite [GitHub issue](https://github.com/gonz0w/Aether-origins/issues)
with its discussion. PROJECT selects the tracker, profiles, authority and
action-specific policy. Upstream changes do not activate new rules.

GitHub Issues owns live work. [Project intent](.planning/PROJECT.md) and
[architecture](docs/ARCHITECTURE.md) describe product scope and contracts;
[ROADMAP](.planning/ROADMAP.md) and [STATE](.planning/STATE.md) retain
historical context and evidence, not a second backlog. Preserve user work
and failed evidence. Before major work read those four project references,
[README](README.md), [CONTRIBUTING](CONTRIBUTING.md) and
[development](docs/DEVELOPMENT.md), with the applicable
[standards](docs/STANDARDS.md) and offline pinned profiles before interfaces,
build/evidence, trust or presentation changes. Aether-standards owns shared
rules; never edit immutable vendor bytes to make a check pass.

Origins owns source collection and distribution; pkg-mgr owns the build
engine, local state, client enforcement and installation. Userland owns base
selection, sys-init lifecycle, and Aether native mechanisms. Follow the
[product and source policy](docs/policy/product.md), including precise owner
decisions and integration constraints. Recipes are trusted executable code:
do not run package code or Make, including make -n, while inspecting metadata.

Keep private scratch roots; no secrets in Git or unrequested deployment,
remote push, service activation, real-prefix mutation or deletion. Preserve
authority checks, native acceptance and security; use the smallest justified
change and the applicable [simplicity rules](docs/STANDARDS.md#simplicity-extension--local-process-adoption-2026-09-07).

Run `sh tests/check.sh` and affected implementation tests under the
[verification policy](docs/policy/verification.md). Record the exact inputs,
commands, tool identities, logs and failures, update the
[documentation inventory](docs/development-inventory.json), and require
separate review under the integration policy. No fabricated reviews or
qualification. First-party docs use Markdown, future mdoc manuals and Hearth;
upstream behavior remains upstream-owned. Original work uses BSD-2-Clause
with SPDX headers where appropriate; preserve third-party terms.

## System source organization — 2026-10-22

See [system source organization](docs/policy/product.md#system-source-organization--2026-10-22).
Component names and backlog IDs denote responsibilities, not repositories.

## Codex routing

Use the selected [routing policy](docs/policy/routing.md), including exact
role/model/effort, handoff, resource and fallback rules. Runtime discovery
requires observed evidence, not merely installation.

## Bounded delivery and discoveries

Use the [integration policy](docs/policy/integration.md#bounded-delivery-and-discoveries)
and pinned workflow, including finite WIP, explicit acceptance, discoveries and
stopping rules. Before substantial output, apply the
[artifact retention policy](docs/policy/retention.md) and pinned lifecycle.

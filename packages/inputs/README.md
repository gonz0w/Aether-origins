# Developer toolchain and Helix source inventory

SPDX-License-Identifier: BSD-2-Clause.

These indexes describe vanilla inputs for the [source catalog](../README.md).
Select a consumer from the tables below, then use its name to find the
matching rows. Multiple versions can coexist because each consumer keeps
its own upstream pins. No dependency is installed or selected globally.

## Rust and Cargo

The [crate index](crates.json) covers 1,680 distinct crate versions.
The first nine application locks account for 1,121. The remaining 559
come from the four toolchain locks. A row's `locks` lists every consumer
that pins those exact bytes. The SHA-256 of each original .crate archive
matched the checksum in each applicable Cargo.lock. Local workspace
members come from their enclosing source archives.

| Application lock | Registry entries | Application lock | Registry entries |
| --- | ---: | --- | ---: |
| bat | 256 | bottom | 218 |
| dust | 113 | eza | 215 |
| fd | 129 | helix | 308 |
| hyperfine | 134 | procs | 301 |
| ripgrep | 49 | | |

| Toolchain lock | Upstream path | Registry entries |
| --- | --- | ---: |
| rust | Cargo.lock | 525 |
| rust-bootstrap | src/bootstrap/Cargo.lock | 120 |
| rust-library | library/Cargo.lock | 31 |
| cargo | Cargo.lock | 500 |

The [full release](../base/rustc-src/1.100.1/source.kv) was collected later.
This index does not cover its bundled sources. The [Rust source](../base/rust/1.100.1/source.kv)
uses the release commit in the [stable manifest](https://static.rust-lang.org/dist/channel-rust-stable.toml).
The [Cargo source](../base/cargo/0.101.0/source.kv) follows the
[src/tools/cargo submodule](https://github.com/rust-lang/rust/tree/20ddd01716a87c0fcf06ae4752d85a4abc15bcdf/src/tools).
The directory version is Cargo's crate version. The
[measurements](../../docs/evidence/catalog-03/observations.json) also pin
the library/backtrace archive and identify the [LLVM fork](#compiler-bootstrap-sources).
Rust's other submodules, optional tools and bootstrap compiler remain open.
Helix requests Rust 1.82.0 in rust-toolchain.toml. Its file is unchanged.
The cataloged Rust version is a separate source candidate.

## Go

The [module index](modules.json) covers 329 distinct versions required by
the six root go.mod files. The `required_by` field distinguishes direct
from indirect requirements. Append `.mod`, `.zip` or `.info` to the recorded
proxy path for each upstream object. Module paths retain case and the
proxy path uses Go's uppercase escaping.

| Consumer | Direct | Indirect |
| --- | ---: | ---: |
| direnv | 3 | 1 |
| duf | 8 | 5 |
| fzf | 7 | 4 |
| rclone | 107 | 163 |
| shfmt | 8 | 5 |
| yq | 24 | 9 |

Each .zip and .mod matched its [Go content hash](https://go.dev/ref/mod#authenticating)
in go.sum. The separate SHA-256 and byte count identify the downloaded
file itself. For .info the version was checked and the bytes recorded.
[Additional go.sum entries](go-sums.json) cover 233 other versions.
Only the files carrying those checksums were collected. A historical
checksum alone does not make a module a build requirement.

The [Go source](../base/go/1.27.5/source.kv) matched the size and SHA-256
in the [Go release list](https://go.dev/dl/). No bootstrap binary or
installed module cache is included.

## Compiler bootstrap sources

Each link identifies an unchanged original by byte count and SHA-256.
These are build inputs under review. A source archive cannot serve as a
running bootstrap compiler. Existing compiler and lock selections stay fixed.

| Source | Reason for collection | License review starts with |
| --- | --- | --- |
| [Rust LLVM fork](../base/rust-llvm/0a5579eb649d3634a9c30ac873300cc2944fa070/source.kv) | Rust 1.100.1 pins this exact `src/llvm-project` submodule. The archive's Git comment and root name matched the [recorded revision](../../docs/evidence/catalog-03/observations.json). Keep separate from the [LLVM releases](../LLVM.md). | Apache-2.0 WITH LLVM-exception and component notices |
| [Rust compiler 1.99.0](../base/rust-bootstrap-src/1.99.0/source.kv) | The [stage0 file](https://github.com/rust-lang/rust/blob/20ddd01716a87c0fcf06ae4752d85a4abc15bcdf/src/stage0) names this version. Its manifest hash and compiler revision matched the [dated manifest](https://static.rust-lang.org/dist/2026-10-01/channel-rust-stable.toml). The full compiler source matched its [separate checksum](https://static.rust-lang.org/dist/rustc-1.99.0-src.tar.xz.sha256). | MIT OR Apache-2.0 and vendored terms |
| [Go 1.26.12](../base/go-bootstrap-src/1.26.12/source.kv) | Go 1.27.5's `src/make.bash` requires a working Go 1.24.6 or newer. The earlier stable line in the retained Go release list meets that version floor. Its size and SHA-256 matched. | BSD-3-Clause and third-party notices |

The Rust fork comparison identifies the requested revision by metadata only.
The stage0 manifest describes distributed tools. It does not authenticate
the separate compiler source. Earlier compiler prerequisites, compatible
host tools and an approved bootstrap path remain open for both languages.

## Python build tools

[Meson 1.12.1](../base/meson/1.12.1/source.kv) declares `setuptools>=42`
and `setuptools.build_meta` in pyproject.toml. The other five sources
support an offline wheel workflow for [CPython 3.14.11](../base/python/3.14.11/source.kv).
They are separate from Meson's runtime requirements.

| Original source distribution | Declared role or requirement | License to check |
| --- | --- | --- |
| [setuptools 84.2.1](../base/python-setuptools/84.2.1/source.kv) | Meson backend. Uses its own in-tree backend. | MIT |
| [build 1.6.1](../base/python-build/1.6.1/source.kv) | Build frontend. Requires packaging ≥24 and pyproject_hooks on this Python profile. | MIT |
| [packaging 26.4](../base/python-packaging/26.4/source.kv) | Version and metadata handling for build | Apache-2.0 OR BSD-2-Clause |
| [pyproject_hooks 1.3.3](../base/python-pyproject-hooks/1.3.3/source.kv) | Calls build backends | MIT |
| [installer 1.1.0](../base/python-installer/1.1.0/source.kv) | Candidate wheel installer for isolated staging | MIT |
| [flit_core 4.2.0](../base/python-flit-core/4.2.0/source.kv) | In-tree backend for itself. Satisfies the four preceding projects' declared build constraints. | BSD-3-Clause |

Each original matched the size and SHA-256 of the non-yanked source
distribution in its PyPI project metadata. Only static declarations were
inspected. Dynamic requirements, bundled code, optional features, license
texts, supported platform markers, staging and offline execution need review.
No frontend, backend or installer was run.

## System library options

The following upstream originals give developers a choice when configuring
[CPython](../base/python/3.14.11/source.kv), [Cargo](../base/cargo/0.101.0/source.kv)
and [CMake](../base/cmake/4.5.1/source.kv). No system or bundled provider
is selected. The library constraints below come from those pinned sources
and the [locked Cargo bindings](crates.json).

| Original | Consumer and constraint | License to review |
| --- | --- | --- |
| [mpdecimal 4.0.1](../base/mpdecimal/4.0.1/source.kv) | CPython 3.14.11 checks by default for system libmpdec ≥2.5.0 for `_decimal`. | BSD-2-Clause |
| [libgit2 1.9.8](../base/libgit2/1.9.8/source.kv) | Cargo enables HTTPS and SSH for git2. The system probe in libgit2-sys 0.18.7+1.9.6 accepts ≥1.9.6 and <1.10.0. | GPL-2.0 with linking exception. Check COPYING and component notices. |
| [libssh2 1.11.1](../base/libssh2/1.11.1/source.kv) | libssh2-sys 0.3.4 accepts ≥1.10.0 on its opt-in pkg-config path. libgit2 also offers this SSH provider. | BSD-3-Clause |
| [JsonCpp 1.9.8](../base/jsoncpp/1.9.8/source.kv) | CMake's `CMAKE_USE_SYSTEM_JSONCPP` probe requests JsonCpp ≥1.6.0. | MIT |
| [RHash 1.4.7](../base/rhash/1.4.7/source.kv) | CMake's `CMAKE_USE_SYSTEM_LIBRHASH` probe looks for the library. No command-line tool is selected. | 0BSD |

The original archives matched the SHA-256 values in the retained Homebrew
formula metadata. No formula, downstream patch or binary was imported.
Check linking terms, vendored fallbacks, TLS and compression choices,
target library discovery and API compatibility before selecting any of them.
Cargo's library options add no standalone Git command or network permission.
CMake's bundled cppdap and KWIML remain separate from these records.
The checked release listings supplied no standalone archive checksum for either.

## Helix grammars

The [grammar index](helix-grammars.json) follows the pinned
[Helix 25.07.1 declarations](https://github.com/helix-editor/helix/blob/25.07.1/languages.toml).
It covers all 247 grammar names in 243 archives. Wren and Gemini stay
excluded by default, leaving 245 selected names. Markdown, OCaml,
TypeScript and WebAssembly each share an archive between two grammars.

Use the selected name's value in `grammars` as its directory relative
to the archive's top directory. An empty value means the root. Each
directory contains src/parser.c. The archive commit header matched
the requested revision. These are source files only. Runtime queries,
themes and the tutor are in the Helix tag archive.

The [original gotmpl repository was unavailable](https://github.com/helix-editor/helix/issues/15464).
The [upstream repository](https://github.com/ngalaiko/tree-sitter-go-template/commit/395a33e08e69f4155156f0b90138a6c86764c979)
supplied the same commit. The index preserves the declared repository
and records the actual archive URL separately. No revision changed.

## Offline copies

Git contains the indexes and [source identities](../../docs/evidence/catalog-03/observations.json).
The original Rust, Cargo, Go and grammar index inputs are in the private
[source store](../../docs/contracts/LOCAL-STORE.md) under
`work/catalog-03/store` on the intake host. For the nine compiler bootstrap
and Python records above, use `work/toolchain-inputs-32/store` instead.
[Issue 32](https://github.com/gonz0w/Aether-origins/issues/32) records the
2026-12-21 intake. For the five system library candidates use
`work/native-libs-33/store` from [issue 33](https://github.com/gonz0w/Aether-origins/issues/33).
Cloning Git alone will not copy these bytes. From the repository root, use the recorded digest
and byte count to export one object to a fresh private destination.

```sh
sh tools/source-store.sh get "$PWD/work/catalog-03/store" "$sha256" "$bytes" > "$output"
```

Keep only successful exports. Stop on a missing object or changed hash.
The records preserve identities for later offline preparation. Signer
authorization, license review, vendor layouts, target-specific inputs,
builds and testing remain open. No registry, service or toolchain was
installed.

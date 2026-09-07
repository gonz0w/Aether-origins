# Candidate formatting configurations

These files are inert examples here, not root-wide settings. Copy or adapt them only
in an owning task after review. Preserve upstream/generated exclusions. Record exact
tool versions with the chosen configuration; formats can change between releases.

| Source | Consumer filename / use |
| --- | --- |
| [editorconfig](editorconfig) | .editorconfig: UTF-8, LF, final newline, spaces; tabs for Makefiles |
| [clang-format.yaml](clang-format.yaml) | .clang-format: LLVM-derived C layout with four spaces and Linux brace placement |
| [rustfmt.toml](rustfmt.toml) | rustfmt.toml: Rust 2021 pilot edition and 100-column target |
| [shellcheckrc](shellcheckrc) | .shellcheckrc: explicitly sh, no blanket disabled checks |

Zig uses zig fmt; it has no additional configuration here. Python uses the editor
settings and its language profile; choosing a formatter remains an owning-tooling
decision. EditorConfig is an editor aid, not a semantic validator or security gate.
The column target is a review/formatter preference, not justification to damage a
literal string, URL, table or machine protocol. Make recipe tabs remain literal tabs.

The offline checker uses these configurations only on the named draft examples.
It uses clang-format from PATH, or xcrun's selected developer tool on macOS when
available. It prints the selected tool version; it does not choose a consumer pin.
Run with --require-tools to fail when any required example tool is unavailable.
The --sanitizers option additionally requires a working host C sanitizer runtime.
No check downloads toolchains/packages. A future release must retain its reviewed
tool/version/configuration and validation evidence, including platform differences.

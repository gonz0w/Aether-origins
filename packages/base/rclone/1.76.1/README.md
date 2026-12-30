# rclone 1.76.1

SPDX-License-Identifier: BSD-2-Clause.

Preview the [held source](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/rclone
python3 -B tools/package_choices.py base/rclone --profile lean
```

Build the module root with rclone.go and the shipped Go 1.26.0
directive. Preserve the default tags and go.mod settings. Bind
github.com/rclone/rclone/fs.Version to v1.76.1 from VERSION so the
source fallback does not add a DEV suffix. Retain COPYING as license.txt.

Keep the embedded help, metadata, templates, favicon, GUI archive
and tag, 58 S3 provider YAML files and 70 backend YAML files even
in lean mode. Recheck all embed directives and the provenance of
cmd/gui/dist.zip on updates. Do not regenerate the web interface.
Review network, backend, plugin, mount and self-update behavior before
native use. The recipe starts no service and performs no transfers.

Follow the [offline Go contract](../../../../docs/contracts/PACKAGE-TREE.md#go-storage-tools).
Both profiles stage usr/bin/rclone, license.txt and dependencies.txt.
Lean omits only README.md. Recheck the archive, module requirements,
checksums, version and notices on updates. Only recording tools exercise
this draft. Source admission, dependency review and native support remain open.

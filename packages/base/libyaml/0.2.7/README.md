# libyaml 0.2.7 static development library

SPDX-License-Identifier: BSD-2-Clause.

Preview the unpatched [tag archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/libyaml
python3 -B tools/package_choices.py base/libyaml --profile lean
```

Build the yaml target with testing disabled. Pin the static output
name to yaml. Stage usr/lib/libyaml.a and usr/include/yaml.h. Keep
the generated include/config.h private to the build. Consumers should
carry the YAML_DECLARE_STATIC definition from the upstream CMake target.
Retain the upstream MIT notice from License.

The notice lives at usr/share/licenses/libyaml/license.txt. ORIGINS_DOCS=yes
also copies ReadMe.md to usr/share/doc/libyaml/README.md. Lean omits only
that file. Use libyaml-0.2.7.tar.gz as the local name for the pinned archive.

Follow the [CMake and SDK requirements](../../../../docs/contracts/PACKAGE-TREE.md#data-libraries).
Source admission, license review, extraction, target header and link checks,
YAML round trips and invalid input handling and pkg-mgr integration
remain open.

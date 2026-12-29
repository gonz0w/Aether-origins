# GNU Parallel 20261122 shipped script

SPDX-License-Identifier: BSD-2-Clause.

Preview the unchanged [release archive](source.kv) from the repository root.

```sh
python3 -B tools/package_choices.py base/parallel
python3 -B tools/package_choices.py base/parallel --profile lean
```

Select only the shipped src/parallel script. Configure and build validate that
file and the selected notices without invoking an interpreter, configure script
or Make. The owner first binds the archive identity, extracted tree and private
staging root. It also pins the basic shell, copy, chmod and directory tools used
by these phases. Preserve the selected source bytes and their individual notices.
No generated build directory is needed.

Stage usr/bin/parallel with mode 0755 and the three shipped license files
GPL-3.0-or-later.txt, GFDL-1.3-or-later.txt and CC-BY-SA-4.0.txt under
usr/share/licenses/parallel with mode 0644. Keep all three files in both profiles.
The default also copies the shipped src/parallel.1 to
usr/share/man/man1/parallel.1 with mode 0644. Lean omits that manual.
The release's other scripts, sem link, shell adapters, examples, documentation
formats and configuration are outside this selection. No job is started.

Keep the upstream /usr/bin/env perl shebang unchanged. Before use, bind the target
env and Perl providers, their PATH resolution and the required Perl modules,
including IPC::Open3, POSIX, Symbol, File::Temp, File::Path, Getopt::Long and
File::Basename. Review dependencies needed by each enabled invocation. Parallel
selects a job shell using PARALLEL_SHELL, parent-shell detection and environment
fallbacks. Qualify that shell and the relevant command-line utilities separately.
Preserve upstream citation and configuration behavior. This recipe selects no
interpreter, default shell, remote transport or service policy.

Verify Aether process and job control, pipes, descriptor handling, signals,
terminal behavior, temporary storage, filesystem permissions, resource limits
and the requested job policy before execution. Shell strings and remote job
features need their own consumer review. Source admission, native runtime
support, licensing and actual tool dependency closure remain open. Follow the
[owner environment and confinement seam](../../../../docs/contracts/PACKAGE-TREE.md#owner-environment-and-confinement-seam).
Ordinary recipe checks use synthetic payloads and execute no upstream code.

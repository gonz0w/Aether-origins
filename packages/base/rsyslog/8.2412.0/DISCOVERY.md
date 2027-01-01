# How rsyslog finds librelp

[rsyslog 8.2412.0](source.kv) disables RELP by default. Enabling it
requires relp 1.2.14 or later. [librelp 1.15.0](../../librelp/1.15.0/source.kv)
meets that minimum. Its [static draft](../../librelp/1.15.0/README.md)
stages a header and archive without relp.pc or a complete link command.
Keep the optional transport blocked until both plugins can use the same
verified target inputs.

Both release archives matched the sizes and SHA-256 hashes in their source
records. Paths and line numbers below refer to those releases. This was
an inspection of source text only.

## Two paths to metadata

The generated rsyslog configure script uses the configured `PKG_CONFIG`
for the version constraint and flags. Nonempty `RELP_CFLAGS` and
`RELP_LIBS` override their respective queries. Supplying both skips
that minimum-version check. Configure then runs the literal command
`pkg-config --modversion relp` to set `RELP_VERSION` for the testbench.
That lookup uses PATH even when the earlier queries were overridden.
The script defines the version without checking for an empty or mismatched
answer. See configure.ac lines 1646–1666 and configure lines 26278–26376.

The provider's relp.pc.in lines 1–11 advertise the include and library
directories, -lrelp and the clock library substitution. Copying this
template's generated metadata alone would still omit the TLS dependency
chain, threading flags and any separate socket library. Both
plugins/imrelp/Makefile.am and plugins/omrelp/Makefile.am lines 1–6 use
RELP_CFLAGS and RELP_LIBS for their respective modules.

## What a successful configure can miss

With the RELP flags in effect, configure checks for four distinct functions.
A failed link can leave a feature macro undefined without stopping configure.
See configure.ac lines 1662–1683 and configure lines 26370–26417.

| Function checked | Feature macro |
| --- | --- |
| relpSrvSetOversizeMode | HAVE_RELPSRVSETOVERSIZEMODE |
| relpSrvSetLstnAddr | HAVE_RELPSRVSETLSTNADDR |
| relpEngineSetTLSLibByName | HAVE_RELPENGINESETTLSLIBBYNAME |
| relpSrvSetTlsConfigCmd | HAVE_RELPENGINESETTLSCFGCMD |

The last probe checks the server function twice. The same macro guards
the server call in plugins/imrelp/imrelp.c lines 469–473 and the **client**
call to relpCltSetTlsConfigCmd in plugins/omrelp/omrelp.c lines 265–269.
The provider declares all five symbols in src/librelp.h lines 184–316.
A successful server probe cannot establish client linkage.

## Evidence needed before enabling RELP in a draft

1. Bind both lookup paths to the same reviewed build-host tool and isolated
   target metadata. Record the resolved tool, search paths, metadata and
   version. Reject ambient results, missing output or any disagreement with
   the pinned provider, even with explicit flag overrides.
2. Trace the target header and check all four feature macros. Link both
   server and client calls against the selected archive. Reject a missing
   function or a failed probe even when configure exits successfully.
3. Retain each module's link command and map. Verify target compatibility,
   position-independent code where required, both TLS providers and their
   transitive inputs, threading and platform clock and socket dependencies.
   Reject host libraries and unresolved provider symbols.

These checks remain outstanding. Native support, authentication tests,
runtime TLS selection, listeners and forwarding require separate decisions.

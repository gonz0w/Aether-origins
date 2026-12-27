# Visible terminal host build

[Origins #53](https://github.com/gonz0w/Aether-origins/issues/53).
The [receipt](receipt.json) and [link map](terminal.map) capture a fresh
offline development build. The 155,664-byte ELF matched the exact SHA-256
in the [visible ABI evidence](../../../packages/desktop/visible-abi.json)
and the separately pinned pkg-mgr receipt. No renderer change, installation,
guest run, source approval or release qualification follows.

## Replay boundary

Use the exact revisions and digests in the receipt. Work in a new private
directory. Export userland/experiments/{x11,filesystem-service,
native-service-runtime,command-runner} from the Aether commit under
`buildroot`. Verify the Desktop .c and .h files against those under x11,
including the unused state test. Use the selected Desktop commit, even
when a newer checkout exists. Compare the four archive hashes with the
[visible ledger](../../../packages/inputs/aether-desktop-installed-visible.json).
Verify the SDK seal, every member it lists and the six tool executable
hashes before running the pinned build scripts. This executes the reviewed
host generator and cross-compilers. Do not run the output.

With a private copy of the SDK in sdk and archives in archives, run each
step with a 180-second deadline. The following shows the recipe entry
points. The terminal entry point normally discards its temporary outputs.

```sh
x=buildroot/userland/experiments
python3 -B "$x/x11/build.py" --inputs "$PWD/archives" --sdk "$PWD/sdk"
python3 -B "$x/filesystem-service/desktop-service.py" --sdk "$PWD/sdk" --terminal --output "$PWD/terminal.a"
python3 -B "$x/x11/terminal.py" --sdk "$PWD/sdk" --descriptor "$PWD/terminal.a" --output "$PWD/terminal.elf"
```

For capture, invoke the same terminal module's build function with the
three absolute paths. Before calling it, register a Python audit hook to
record subprocess.Popen argument arrays and copy the temporary directory
containing terminal.o and client.map on the shutil.rmtree event before
cleanup. No recipe bytes changed. Preserve the raw files privately.
The receipt records the final compile and link arrays with tool basenames.
In these arrays and the map, $LINK denotes the terminal temporary directory
and $WORK the private root. Only these path prefixes were replaced in
the map. Private hashes identify this run, including the raw map, runtime
receipt and capture scripts. Different temporary paths can change those
hashes. The ELF must still match exactly.

## Comparison

Bind all 14 staged include files, XCB and Xau archives, descriptor,
desktop runtime, terminal object, map and executable from the same run.
Verify the wrapped symbol list against server_wraps excluding sysconf.
Require the XCB connection and window creation symbols, native startup
and main, connect, writev, recv and poll wrappers in the map. Recheck the
installed terminal digest against both the retained linker output and
the exported ELF. Keep changed or missing inputs ineligible.

These are local observations with the existing host tools and SDK.
They do not authenticate the upstream archives, prove a separate builder
reproduced the dependency chain or replace the 129-file staging evidence.
The headless ledger and the frozen desktop review remain unchanged.

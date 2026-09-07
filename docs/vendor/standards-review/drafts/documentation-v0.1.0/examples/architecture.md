# Why the sample validates before printing

Type: explanation. Status: fictional pilot v0.1.0. Audience: contributors familiar
with files, JSON and standard output. This describes the local Python sample only.

The sample reads at most 4097 bytes, rejects input larger than 4096 bytes, decodes
UTF-8 and validates the complete configuration before printing its message. This
bound keeps an accidentally large file from being read in full. It does not impose
a read deadline or make an arbitrary path safe; a special file may still block.

![The sample reads input, then reports an error or prints a validated message.](flow.svg)

[Mermaid sequence source](flow.mmd) answers: when can the sample print a message?
The sequence starts with a reader invoking the sample. The sample reads the file
using the invoking user's host permissions. Invalid input produces an error and
exit status 1; valid input produces the configured message and exit status 0.
Only the sample's own validated output is shown. The terminal's behavior is outside
this example. Usage errors occur before this sequence and exit with 64.

The file is an input boundary, not a grant of authority. The sample writes no files,
executes no configuration content and controls no services. It deliberately has no
reload loop or configuration layering. Those features would need explicit contracts
and additional failure cases. Printing before validation would risk partial output
for rejected input, so validation precedes the single success write.

The [command manual](doc-sample.1) and [configuration manual](doc-sample.conf.5)
are authoritative for this sample. The SVG is a generated draft preview. Its provenance is recorded in
[render metadata](flow-render.json); this prose also stands on its own.

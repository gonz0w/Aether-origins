# OR-03 host validation

The initial attempt passed the existing offline checks, ShellCheck, all 14 initial
host tests and Python syntax compilation. Attempt 02 repeated those checks after a retained editing-script syntax failure.
The corrected subsequent attempt adds two path/input
mutation cases and checks the final documentation/inventory. Each actual outcome
is recorded in the numbered attempt JSON and raw logs; planned assertions do not
substitute for these results. No failed initial validation attempt occurred. The authoring failure is retained
in edit-failure.txt and did not change runtime behavior.

The suite covers exact binary/empty/16 MiB bytes, oversized and malformed identity,
wrong size/hash, corruption, private-root/path/link/type rejection, missing objects,
concurrent identical puts, actual SIGKILL before/after publication, short writes,
injected ENOSPC and publication failure, help/version/usage and missing Python.
Later cases check input mutation during read and unsafe object/scratch types.
All use disposable private roots and exact output/prior-object observations.
ENOSPC is an injected host I/O error, not a real filesystem exhaustion qualification.
Hardlink rejection applies to input files; retained publication links on stored
objects are intentionally allowed for interrupted retry, as the contract explains.

The maintainer's OR-02 draft review is recorded separately; no OR-03 independent
review, native execution, consumer acceptance, power-loss durability, production
security, TUF verification or package admission is established. The tool has no
network, archive extraction, install, prune or overwrite feature. Tests clean up
only their own disposable roots; production failures retain scratch.

Validation runner manifests bind exact dirty checkout bytes (excluding .git,
Python bytecode and generated numbered OR-03 attempt outputs). Tools, commands,
platform, exit status and raw log hashes are retained per attempt. Existing setup
and OR-02 evidence remains intact. No Git commit or remote push was performed.

Attempt 03 failed the new scratch-path test: its setup tried to remove a directory
containing correctly retained failed-put scratch. This was a harness error, not
lost storage or a missed rejection. The test now retains that directory under
another name before substituting the scratch symlink. Both failed suite logs are
preserved. Attempt 04 reruns all 16 host tests, offline checks and syntax compilation
with that correction; consult its recorded statuses for the final outcome.

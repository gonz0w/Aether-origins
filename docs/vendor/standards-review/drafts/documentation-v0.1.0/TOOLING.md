# Pilot tooling and reproduction

The [npm manifest](tooling/package.json) and [dependency lock](tooling/package-lock.json)
pin Mermaid CLI 11.17.0 and its JavaScript dependencies for this pilot. They add no
Aether runtime dependency. Browser and host fonts remain separate inputs; lockfile
integrity does not establish a reproducible diagram across different platforms.

Provisioning needs network access and is separate from the offline checks. From the
repository root, install into a disposable directory so node_modules stays out of
the standards tree. Use a Node version supported by the locked dependencies.

```sh
doc_tools=$(mktemp -d)
cp drafts/documentation-v0.1.0/tooling/package*.json "$doc_tools/"
npm ci --prefix "$doc_tools" --ignore-scripts --no-audit --no-fund
export PUPPETEER_CACHE_DIR="$doc_tools/browser"
"$doc_tools/node_modules/.bin/puppeteer" browsers install chrome@152.0.7977.75
PATH="$doc_tools/node_modules/.bin:$PATH" python3 drafts/documentation-v0.1.0/conformance/check.py --render-required
```

`--ignore-scripts` makes browser provisioning explicit. Install mandoc through the
host's package tooling if absent; the strict check requires it. Once dependencies
and the browser are provisioned, checking does not fetch packages. Browser process
launch may require permission outside a host sandbox; do not disable the browser's
sandbox in the shared command to work around that restriction.

To render the checked-in preview from the same shell and repository root:

```sh
"$doc_tools/node_modules/.bin/mmdc" -i drafts/documentation-v0.1.0/examples/flow.mmd -o drafts/documentation-v0.1.0/examples/flow.svg
```

The preview is generated; edit flow.mmd. Before releasing, bind source and artifact
hashes to the actual source revision and record fonts, host/browser/tool versions,
visual review and contrast results. The draft preview does not replace those gates.
Remove the disposable tool directory after use if desired.

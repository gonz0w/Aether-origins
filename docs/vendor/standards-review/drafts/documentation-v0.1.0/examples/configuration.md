# Sample configuration reference

Status: fictional pilot v0.1.0. Audience: readers preparing input for doc-sample.py.

The canonical field, encoding, size, precedence and error contract is the
[configuration manual](doc-sample.conf.5). The [valid fixture](valid.json) is an
executable example; the [command manual](doc-sample.1) defines invocation.

To render the canonical reference offline when mandoc is installed, run this from
the repository root:

```sh
mandoc -T ascii drafts/documentation-v0.1.0/examples/doc-sample.conf.5
```

This page is a navigation wrapper. Published HTML should be rendered from the same
manual source so configuration rules have one maintained authoring location.

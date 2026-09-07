#!/usr/bin/env python3
# SPDX-License-Identifier: BSD-2-Clause
"""Offline pilot/record checks. Rendering and human review are separate evidence."""
import argparse
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
FIELDS = {"id", "surface", "kind", "owner", "status", "revision", "documents",
          "evidence", "reviewer", "exclusion"}
KINDS = {"command", "configuration", "api", "protocol", "workflow", "subsystem", "repository"}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def local_file(base, name):
    need(nonempty(name), "empty file path")
    path = PurePosixPath(name)
    need(not path.is_absolute() and ".." not in path.parts and str(path) == name
         and "\\" not in name, "unsafe file path")
    target = base
    for part in path.parts:
        target = target / part
        need(not target.is_symlink(), "symlink path")
    need(target.is_file() and target.resolve().is_relative_to(base.resolve()), "missing/escaping file")


def validate_inventory(data, base, release=False):
    need(isinstance(data, dict) and set(data) == {"schema", "scope", "entries"}, "inventory shape")
    need(data["schema"] == "aether-documentation-coverage-v1" and nonempty(data["scope"]), "schema/scope")
    need(isinstance(data["entries"], list) and bool(data["entries"]), "empty inventory")
    seen = set()
    for row in data["entries"]:
        need(isinstance(row, dict) and set(row) == FIELDS, "entry fields")
        need(all(nonempty(row[k]) for k in ("id", "surface", "owner", "kind", "status")), "entry identity")
        need(row["id"] not in seen, "duplicate entry id")
        seen.add(row["id"])
        need(row["kind"] in KINDS and row["status"] in {"draft", "blocked", "verified", "excluded"}, "kind/status")
        for key in ("revision", "reviewer", "exclusion"):
            need(row[key] is None or nonempty(row[key]), "invalid " + key)
        for key in ("documents", "evidence"):
            need(isinstance(row[key], list), "path list")
            for path in row[key]:
                local_file(base, path)
            need(len(set(row[key])) == len(row[key]), "duplicate file path")
        if row["status"] in {"verified", "excluded"}:
            need(nonempty(row["revision"]) and nonempty(row["reviewer"]) and bool(row["evidence"]), "review evidence required")
        if row["status"] == "verified":
            need(bool(row["documents"]), "verified documents required")
        if row["status"] == "excluded":
            need(nonempty(row["exclusion"]), "exclusion reason required")
        else:
            need(row["exclusion"] is None, "unexpected exclusion")
        if release:
            need(row["status"] in {"verified", "excluded"}, "incomplete release entry")


def run(command, cwd=ROOT):
    return subprocess.run(command, cwd=cwd, capture_output=True, text=True,
                          env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"), timeout=30)


def pilot_checks(tmp):
    command = [sys.executable, "-B", str(ROOT / "examples/doc-sample.py")]
    count = 0

    def check(args, status, output=None, error=None):
        nonlocal count
        result = run(command + args)
        need(result.returncode == status, "sample exit mismatch: " + repr(args))
        need(output is None or result.stdout == output, "sample stdout mismatch")
        need(error is None or result.stderr == error, "sample stderr mismatch")
        count += 1
        return result

    check([str(ROOT / "examples/valid.json")], 0, "Hello from the documentation pilot.\n", "")
    invalid = "FAILED: invalid configuration; see doc-sample.conf(5).\n"
    check([str(ROOT / "examples/invalid.json")], 1, "", invalid)
    check([str(tmp / "missing.json")], 1, "", "FAILED: cannot read configuration.\n")
    check(["--version"], 0, "doc-sample.py 0.1.0 (fictional pilot)\n", "")
    need("config" in check(["--help"], 0, error="").stdout, "help operand missing")
    for args in ([], ["--unknown"], ["a", "b"]):
        need(bool(check(args, 64, "").stderr), "usage diagnostic missing")
    cases = [b'{"message":"a","message":"b"}', b'{"message":"a","extra":1}',
             b'{"message":7}', b'{"message":null}', b'{"message":"\\n"}',
             b'{"message":"' + b'x' * 81 + b'"}', b'{"message":"\\u00e9"}',
             b'[]', b'{}', b'bad json', b'\xff', b'\xef\xbb\xbf{"message":"a"}',
             b'{"message":NaN}', b' ' * 4097]
    for raw in cases:
        path = tmp / "case.json"
        path.write_bytes(raw)
        check([str(path)], 1, "", invalid)
        need(path.read_bytes() == raw, "sample changed input")
    for message in ("x", "x" * 80):
        raw = json.dumps({"message": message}).encode()
        path = tmp / "boundary.json"
        path.write_bytes(raw + b' ' * (4096 - len(raw)))
        check([str(path)], 0, message + "\n", "")
        path.write_bytes(path.read_bytes() + b' ')
        check([str(path)], 1, "", invalid)
    print(f"PASS: {count} pilot command cases (outputs, errors and bounds)")


def inventory_checks(tmp):
    data = json.loads((ROOT / "templates/coverage.json").read_text())
    validate_inventory(data, ROOT)
    rejected = 0

    def reject(candidate, base=ROOT, release=False):
        nonlocal rejected
        try:
            validate_inventory(candidate, base, release)
        except ValueError:
            rejected += 1
        else:
            raise ValueError("invalid inventory accepted")

    reject(data, release=True)
    for field, value in (("status", "verified"), ("status", "excluded"),
                         ("documents", ["../README.md"]), ("documents", ["/etc/passwd"]),
                         ("documents", ["missing.md"]), ("owner", ""),
                         ("exclusion", "not applicable"), ("kind", "unknown")):
        candidate = deepcopy(data)
        candidate["entries"][0][field] = value
        reject(candidate)
    candidate = deepcopy(data)
    candidate["entries"] *= 2
    reject(candidate)
    candidate = deepcopy(data)
    candidate["entries"] = []
    reject(candidate)
    (tmp / "page.md").write_text("Synthetic document; not review evidence.\n")
    (tmp / "review.json").write_text('{"synthetic":true}\n')
    candidate = deepcopy(data)
    row = candidate["entries"][0]
    row.update(status="verified", revision="synthetic-revision", reviewer="synthetic-reviewer",
               documents=["page.md"], evidence=["review.json"])
    validate_inventory(candidate, tmp, release=True)
    row.update(status="excluded", documents=[], exclusion="synthetic out-of-scope surface")
    validate_inventory(candidate, tmp, release=True)
    (tmp / "linked.md").symlink_to(tmp / "page.md")
    row["documents"] = ["linked.md"]
    reject(candidate, tmp)
    print(f"PASS: inventory template, 2 synthetic release shapes, {rejected} rejected records; no authentic review asserted")


def render_checks(tmp, required):
    missing = []
    mandoc = shutil.which("mandoc")
    if mandoc:
        for source in sorted((ROOT / "examples").glob("*.[15]")):
            lint = run([mandoc, "-T", "lint", "-W", "warning", str(source)])
            need(lint.returncode == 0 and not lint.stderr.strip(), "manual lint: " + lint.stdout + lint.stderr)
            for output, options in (("ascii", ["-O", "width=60"]), ("ascii", ["-O", "width=80"]), ("html", [])):
                result = run([mandoc, "-T", output, *options, str(source)])
                need(result.returncode == 0 and bool(result.stdout.strip()) and not result.stderr.strip(), "manual rendering failed")
        print("PASS: 2 pilot manuals linted and rendered as HTML and 60/80-column text; visual review separate")
    else:
        missing.append("mandoc")
    source = ROOT / "examples/flow.mmd"
    text = source.read_text()
    need("accTitle:" in text and "accDescr:" in text, "diagram accessibility metadata missing")
    metadata = json.loads((ROOT / "examples/flow-render.json").read_text())
    need(metadata["schema"] == "aether-documentation-diagram-preview-v1", "preview metadata schema")
    for kind in ("source", "artifact"):
        local_file(ROOT / "examples", metadata[kind])
        path = ROOT / "examples" / metadata[kind]
        need(hashlib.sha256(path.read_bytes()).hexdigest() == metadata[kind + "_sha256"],
             "stale diagram preview: " + kind)
    need(metadata["source"] == "flow.mmd" and metadata["artifact"] == "flow.svg", "preview identity")
    svg = ET.parse(ROOT / "examples/flow.svg").getroot()
    for tag in ("title", "desc"):
        element = svg.find("{http://www.w3.org/2000/svg}" + tag)
        need(element is not None and nonempty(element.text), "SVG accessibility text missing")
    print("PASS: diagram preview source/artifact hashes and SVG title/description")
    mmdc = shutil.which("mmdc")
    if mmdc:
        version = run([mmdc, "--version"])
        need(version.returncode == 0, "cannot identify Mermaid CLI")
        artifact = tmp / "flow.svg"
        result = run([mmdc, "-i", str(source), "-o", str(artifact)])
        need(result.returncode == 0 and artifact.is_file() and "<svg" in artifact.read_text(),
             "Mermaid rendering failed: " + result.stderr)
        print("PASS: pilot Mermaid rendered with CLI " + version.stdout.strip() + "; tool pin/visual/contrast review separate")
    else:
        missing.append("mmdc")
    for tool in missing:
        print("NOT RUN: " + tool + " rendering; tool not installed (no download attempted)")
    need(not required or not missing, "required render tools missing: " + ", ".join(missing))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--render-required", action="store_true")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="aether-documentation-") as directory:
        tmp = Path(directory)
        pilot_checks(tmp)
        inventory_checks(tmp)
        render_checks(tmp, args.render_required)
    print("PASS: documentation draft checks; human review, release acceptance and consumer adoption remain pending")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        sys.exit("FAIL: " + str(error))

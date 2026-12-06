#!/usr/bin/env python3
"""Informal pre-audit check: have publishers changed any retained source file?

Standard library only. Run from the repository root with `python3 -I`.
It reads sources/manifest.json and data/fetched/receipts.json and never writes
into data/, sources/, builder/, scripts/ or tests/. Downloads go to a fresh
directory under SCRATCH (outside the repository and outside /tmp).

Modes:
  --verify-retained   recompute SHA-256 of every retained file against receipts
  (default)           download every receipt URL again and classify each source
                      SAME, CHANGED or UNREACHABLE
  --characterise DIR  describe each CHANGED source using the downloads in DIR
  --check-quotes DIR  check that passages quoted in builder/explain.py are
                      still on the page each source URL now serves

This is not scripts/fetch_sources.py and does not replace it: it accepts
nothing, promotes nothing and changes no receipt.
"""

import argparse
import ast
import csv
import hashlib
import html
import html.parser
import io
import json
import re
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from xml.etree import ElementTree

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
MANIFEST = ROOT / "sources" / "manifest.json"
FETCHED = ROOT / "data" / "fetched"
RECEIPTS = FETCHED / "receipts.json"
SCRATCH = Path("/home/john/scratch/allowance-sprint-2026-12-06")
DEFAULT_OUT = HERE / "source-drift-2026-12-06.json"

USER_AGENT = "source-drift-check"
TIMEOUT_SECONDS = 60
RETRIES = 2
MIN_HOST_INTERVAL = 1.0
DATA_LINK = re.compile(
    r"""(?:href|src)=["']([^"']*(?:/file\?uri=|assets\.publishing\.service\.gov\.uk|"""
    r"""files\.digital\.nhs\.uk)[^"']*)["']"""
)

_host_locks = {}
_host_last = {}
_registry_lock = threading.Lock()


def now_utc():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def sha256_bytes(body):
    return hashlib.sha256(body).hexdigest()


def load_inputs():
    manifest = json.loads(MANIFEST.read_text())["sources"]
    receipts = json.loads(RECEIPTS.read_text())
    return manifest, receipts


def wait_for_host(url):
    """Allow at most one request per second to each host."""
    host = urllib.parse.urlsplit(url).netloc
    with _registry_lock:
        lock = _host_locks.setdefault(host, threading.Lock())
    with lock:
        delay = _host_last.get(host, 0) + MIN_HOST_INTERVAL - time.monotonic()
        if delay > 0:
            time.sleep(delay)
        _host_last[host] = time.monotonic()


def fetch(url):
    """Return a dict with body (or None), status, headers of interest and error."""
    result = {"body": None, "http_status": None, "error": None, "attempts": 0}
    if urllib.parse.urlsplit(url).scheme not in {"http", "https"}:
        result["error"] = "not an HTTP(S) URL"
        return result
    for attempt in range(RETRIES + 1):
        result["attempts"] = attempt + 1
        wait_for_host(url)
        request = urllib.request.Request(
            url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"}
        )
        try:
            with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
                body = response.read()
                length = response.headers.get("Content-Length")
                if length is not None and len(body) != int(length):
                    raise ValueError(f"incomplete response: {len(body)} of {length} bytes")
                result.update(
                    body=body,
                    http_status=response.status,
                    error=None,
                    final_url=response.geturl(),
                    last_modified=response.headers.get("Last-Modified"),
                    etag=response.headers.get("ETag"),
                    content_type=response.headers.get("Content-Type"),
                )
                return result
        except urllib.error.HTTPError as error:
            result["http_status"] = error.code
            result["error"] = f"HTTP {error.code} {error.reason}"
            retry_after = 30 if error.code == 429 else 5 * (attempt + 1)
        except Exception as error:  # timeouts, DNS, TLS, truncated bodies
            result["http_status"] = None
            result["error"] = f"{type(error).__name__}: {error}"
            retry_after = 5 * (attempt + 1)
        if attempt < RETRIES:
            time.sleep(retry_after)
    return result


def resolve_find(source):
    """Re-resolve a page+find manifest entry the way scripts/fetch_sources.py does."""
    page = fetch(source["page"])
    if page["body"] is None:
        return None, page["http_status"], page["error"]
    match = re.search(source["find"], page["body"].decode("utf-8", "replace"))
    if not match:
        return None, page["http_status"], "no link matching the manifest regex"
    link = urllib.parse.urljoin(page["final_url"], match.group(0).replace("&amp;", "&"))
    return link, page["http_status"], None


def check_source(source, receipt, workdir):
    record = {
        "id": source["id"],
        "url": receipt["url"],
        "file": receipt["file"],
        "retained_sha256": receipt["sha256"],
        "retained_bytes": receipt["bytes"],
        "retained_at_utc": receipt["retrieved"],
        "fresh_sha256": None,
        "fresh_bytes": None,
        "http_status": None,
        "last_modified": None,
        "fetched_at_utc": None,
        "classification": "UNREACHABLE",
        "error": None,
    }
    if "find" in source:
        link, status, error = resolve_find(source)
        previous = receipt.get("requested_url", receipt["url"])
        record["find_page"] = source["page"]
        record["find_page_http_status"] = status
        record["find_resolved_url"] = link
        record["find_error"] = error
        record["find_link_changed"] = None if link is None else link != previous
    response = fetch(receipt["url"])
    record["fetched_at_utc"] = now_utc()
    record["http_status"] = response["http_status"]
    record["error"] = response["error"]
    record["attempts"] = response["attempts"]
    body = response["body"]
    if body is None or response["http_status"] != 200:
        return record
    record["fresh_sha256"] = sha256_bytes(body)
    record["fresh_bytes"] = len(body)
    record["last_modified"] = response.get("last_modified")
    record["content_type"] = response.get("content_type")
    if response.get("final_url") != receipt["url"]:
        record["final_url"] = response.get("final_url")
    same = record["fresh_sha256"] == receipt["sha256"]
    record["classification"] = "SAME" if same else "CHANGED"
    target = workdir / source["id"] / Path(receipt["file"]).name
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(body)
    return record


def safe_workdir(requested):
    """Create the download directory; refuse the repository and /tmp."""
    if requested:
        workdir = Path(requested).resolve()
        workdir.mkdir(parents=True, exist_ok=True)
    else:
        workdir = Path(tempfile.mkdtemp(prefix="source-drift-", dir=SCRATCH)).resolve()
    if workdir == ROOT or ROOT in workdir.parents:
        raise SystemExit("refusing to download into the repository")
    if Path("/tmp") in [workdir, *workdir.parents]:
        raise SystemExit("refusing to download into /tmp")
    return workdir


def run_drift(only, workdir, out_path):
    manifest, receipts = load_inputs()
    ids = [source["id"] for source in manifest]
    if only and only - set(ids):
        raise SystemExit("unknown source IDs: " + ", ".join(sorted(only - set(ids))))
    missing = [source_id for source_id in ids if source_id not in receipts]
    if missing:
        raise SystemExit("no receipt for: " + ", ".join(missing))
    chosen = [source for source in manifest if not only or source["id"] in only]
    by_host = {}
    for source in chosen:
        host = urllib.parse.urlsplit(receipts[source["id"]]["url"]).netloc
        by_host.setdefault(host, []).append(source)
    records = {}
    print_lock = threading.Lock()

    def work(sources):
        for source in sources:
            record = check_source(source, receipts[source["id"]], workdir)
            records[source["id"]] = record
            with print_lock:
                print(
                    record["classification"],
                    record["id"],
                    record["http_status"],
                    record["error"] or "",
                    flush=True,
                )

    # One worker per publisher host: hosts run side by side, requests to any
    # single host stay sequential and at least one second apart.
    threads = [threading.Thread(target=work, args=(sources,)) for sources in by_host.values()]
    started = now_utc()
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    ordered = [records[source["id"]] for source in chosen]
    counts = {}
    for record in ordered:
        counts[record["classification"]] = counts.get(record["classification"], 0) + 1
    print(f"run started {started}, finished {now_utc()}; downloads kept in {workdir}")
    print("counts:", json.dumps(counts, sort_keys=True), "of", len(ordered))
    if out_path:
        Path(out_path).write_text(json.dumps(ordered, indent=1) + "\n")
        print("wrote", out_path)
    return 0


def verify_retained():
    manifest, receipts = load_inputs()
    mismatches = []
    for source in manifest:
        receipt = receipts.get(source["id"])
        if receipt is None:
            mismatches.append((source["id"], "no receipt"))
            continue
        path = FETCHED / receipt["file"]
        if not path.is_file():
            mismatches.append((source["id"], f"missing file {receipt['file']}"))
            continue
        body = path.read_bytes()
        digest = sha256_bytes(body)
        if digest != receipt["sha256"] or len(body) != receipt["bytes"]:
            mismatches.append(
                (source["id"], f"{receipt['file']} sha256 {digest} != receipt {receipt['sha256']}")
            )
    total = len(manifest)
    print(f"{total - len(mismatches)}/{total} retained files match receipts.json")
    for source_id, reason in mismatches:
        print("MISMATCH", source_id, reason)
    return 0 if not mismatches and total == 179 else 1


# ---------------------------------------------------------------------------
# Characterising CHANGED sources


def data_links(body):
    """Data-file links on a publisher page, ignoring volatile query noise."""
    text = body.decode("utf-8", "replace")
    return {html.unescape(link) for link in DATA_LINK.findall(text)}


class _TextOnly(html.parser.HTMLParser):
    """Collect text outside script, style and similar non-visible elements."""

    SKIP = {"script", "style", "noscript", "svg", "head", "template"}

    def __init__(self):
        super().__init__()
        self.depth = 0
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth:
            self.depth -= 1

    def handle_data(self, data):
        text = " ".join(data.split())
        if text and not self.depth:
            self.parts.append(text)


def visible_text(body):
    parser = _TextOnly()
    parser.feed(body.decode("utf-8", "replace"))
    return parser.parts


def compare_visible_text(old_body, new_body):
    """Extra to the link-set check: did the words a reader sees change?"""
    old_parts, new_parts = visible_text(old_body), visible_text(new_body)
    old_set, new_set = set(old_parts), set(new_parts)
    removed = [part for part in old_parts if part not in new_set]
    added = [part for part in new_parts if part not in old_set]
    return {
        "visible_text_changed": old_parts != new_parts,
        "text_fragments_removed_count": len(removed),
        "text_fragments_added_count": len(added),
        "text_fragments_removed_sample": [part[:160] for part in removed[:5]],
        "text_fragments_added_sample": [part[:160] for part in added[:5]],
    }


def csv_rows(body):
    text = body.decode("utf-8-sig", "replace")
    return [row for row in csv.reader(io.StringIO(text))]


OBSERVATION_COLUMNS = {
    "OBS_VALUE",
    "OBS_STATUS",
    "OBS_STATUS_NAME",
    "OBSERVATION VALUE",
    "OBSERVATION STATUS",
}


def _row_cells(old_row, new_row, label, header=None):
    cells = []
    for column in range(max(len(old_row), len(new_row))):
        before = old_row[column] if column < len(old_row) else "<absent>"
        after = new_row[column] if column < len(new_row) else "<absent>"
        if before != after:
            name = header[column] if header and column < len(header) else column
            cells.append({"row": label, "column": name, "old": before, "new": after})
    return cells


def _keyed(rows, key_of):
    """Map key -> row; exact duplicate rows collapse, conflicting keys give None."""
    mapping = {}
    for row in rows:
        key = key_of(row)
        if mapping.setdefault(key, row) != row:
            return None
    return mapping


def compare_csv(old_body, new_body):
    """Compare two CSVs by row key so that re-ordered rows are not called revisions.

    Keys tried in order: the observation dimensions (every column except the
    observation value/status columns, for Nomis and SDMX exports), then the
    first column (ONS and Bank of England time series), then row position.
    """
    old_rows, new_rows = csv_rows(old_body), csv_rows(new_body)
    result = {"old_rows": len(old_rows), "new_rows": len(new_rows)}
    header = old_rows[0] if old_rows else []
    old_map = new_map = None
    if any(name.upper() == "OBS_VALUE" for name in header) and new_rows and new_rows[0] == header:
        dims = [i for i, name in enumerate(header) if name.upper() not in OBSERVATION_COLUMNS]

        def dimension_key(row):
            return " | ".join(row[i] if i < len(row) else "" for i in dims)

        old_map, new_map = _keyed(old_rows, dimension_key), _keyed(new_rows, dimension_key)
        result["keyed_on"] = "all columns except observation value and status"
    if old_map is None or new_map is None:
        header = None
        first = lambda row: row[0] if row else ""  # noqa: E731
        old_map, new_map = _keyed(old_rows, first), _keyed(new_rows, first)
        result["keyed_on"] = "first column"
    revised = []
    if old_map is not None and new_map is not None:
        dropped = [key for key in old_map if key not in new_map]
        added = [key for key in new_map if key not in old_map]
        result["rows_only_in_retained_count"] = len(dropped)
        result["rows_only_in_retained_sample"] = dropped[:5]
        result["rows_only_in_fresh_count"] = len(added)
        result["rows_only_in_fresh_sample"] = added[:5] + added[-5:] if len(added) > 10 else added
        for key, old_row in old_map.items():
            new_row = new_map.get(key)
            if new_row is not None and new_row != old_row:
                revised.extend(_row_cells(old_row, new_row, key, header))
    else:
        result["keyed_on"] = "row position (no unique row key found)"
        for index in range(min(len(old_rows), len(new_rows))):
            if old_rows[index] != new_rows[index]:
                revised.extend(_row_cells(old_rows[index], new_rows[index], index))
    result["revised_cells_count"] = len(revised)
    result["revised_cells_sample"] = revised[:5]
    return result


def flatten_json(value, prefix=""):
    if isinstance(value, dict):
        for key, child in value.items():
            yield from flatten_json(child, f"{prefix}/{key}")
    elif isinstance(value, list):
        for index, child in enumerate(value):
            yield from flatten_json(child, f"{prefix}/{index}")
    else:
        yield prefix, value


def compare_json(old_body, new_body):
    old_flat = dict(flatten_json(json.loads(old_body)))
    new_flat = dict(flatten_json(json.loads(new_body)))
    revised = [
        {"path": path, "old": old_flat[path], "new": new_flat[path]}
        for path in old_flat
        if path in new_flat and old_flat[path] != new_flat[path]
    ]
    return {
        "old_leaves": len(old_flat),
        "new_leaves": len(new_flat),
        "paths_only_in_retained": len([path for path in old_flat if path not in new_flat]),
        "paths_only_in_fresh": len([path for path in new_flat if path not in old_flat]),
        "revised_values_count": len(revised),
        "revised_values_sample": revised[:5],
    }


def zip_members(body):
    """Member name -> (size, CRC) for a zip container (xlsx, ods and zip)."""
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        return {info.filename: (info.file_size, info.CRC) for info in archive.infolist()}


def xlsx_cells(body):
    """Sheet name -> {cell reference: raw value}, shared strings resolved."""
    spreadsheet = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    office_rel = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}"
    package_rel = "{http://schemas.openxmlformats.org/package/2006/relationships}"
    cells = {}
    with zipfile.ZipFile(io.BytesIO(body)) as archive:
        names = archive.namelist()
        strings = []
        if "xl/sharedStrings.xml" in names:
            root = ElementTree.fromstring(archive.read("xl/sharedStrings.xml"))
            for item in root.iter(spreadsheet + "si"):
                strings.append("".join(node.text or "" for node in item.iter(spreadsheet + "t")))
        targets = {}
        rels = ElementTree.fromstring(archive.read("xl/_rels/workbook.xml.rels"))
        for rel in rels.iter(package_rel + "Relationship"):
            target = rel.get("Target").lstrip("/")
            targets[rel.get("Id")] = target if target.startswith("xl/") else "xl/" + target
        workbook = ElementTree.fromstring(archive.read("xl/workbook.xml"))
        for sheet_node in workbook.iter(spreadsheet + "sheet"):
            member = targets.get(sheet_node.get(office_rel + "id"))
            if member not in names:
                continue
            sheet = {}
            root = ElementTree.fromstring(archive.read(member))
            for cell in root.iter(spreadsheet + "c"):
                value = cell.find(spreadsheet + "v")
                if value is None or value.text is None:
                    continue
                text = value.text
                if cell.get("t") == "s":
                    text = strings[int(text)]
                sheet[cell.get("r")] = text
            cells[sheet_node.get("name")] = sheet
    return cells


def compare_container(old_body, new_body, suffix):
    result = {}
    try:
        old_members, new_members = zip_members(old_body), zip_members(new_body)
    except zipfile.BadZipFile:
        result["cell_comparison"] = "binary changed, cell comparison not done"
        return result
    changed = sorted(
        name
        for name in old_members
        if name in new_members and old_members[name] != new_members[name]
    )
    result["members_changed"] = changed[:20]
    result["members_changed_count"] = len(changed)
    result["members_only_in_retained"] = sorted(set(old_members) - set(new_members))[:20]
    result["members_only_in_fresh"] = sorted(set(new_members) - set(old_members))[:20]
    if suffix != ".xlsx":
        result["cell_comparison"] = "binary changed, cell comparison not done"
        return result
    old_cells, new_cells = xlsx_cells(old_body), xlsx_cells(new_body)
    revised, added, removed, per_sheet = [], 0, 0, {}
    for sheet in sorted(set(old_cells) | set(new_cells)):
        before, after = old_cells.get(sheet, {}), new_cells.get(sheet, {})
        sheet_added = len([ref for ref in after if ref not in before])
        sheet_removed = len([ref for ref in before if ref not in after])
        sheet_revised = [
            {"sheet": sheet, "cell": ref, "old": value, "new": after[ref]}
            for ref, value in before.items()
            if ref in after and after[ref] != value
        ]
        added += sheet_added
        removed += sheet_removed
        revised.extend(sheet_revised)
        if sheet_added or sheet_removed or sheet_revised:
            per_sheet[sheet] = {
                "cells_only_in_fresh": sheet_added,
                "cells_only_in_retained": sheet_removed,
                "revised_cells": len(sheet_revised),
            }
    result["cell_comparison"] = {
        "sheets_only_in_retained": sorted(set(old_cells) - set(new_cells)),
        "sheets_only_in_fresh": sorted(set(new_cells) - set(old_cells)),
        "sheets_with_differences": per_sheet,
        "cells_only_in_fresh": added,
        "cells_only_in_retained": removed,
        "revised_cells_count": len(revised),
        "revised_cells_sample": revised[:5],
    }
    return result


def characterise(workdir, results_path):
    receipts = json.loads(RECEIPTS.read_text())
    records = json.loads(Path(results_path).read_text())
    output = []
    for record in records:
        if record["classification"] != "CHANGED":
            continue
        receipt = receipts[record["id"]]
        old_body = (FETCHED / receipt["file"]).read_bytes()
        fresh_path = Path(workdir) / record["id"] / Path(receipt["file"]).name
        if not fresh_path.is_file():
            output.append({"id": record["id"], "error": "fresh download not kept"})
            continue
        new_body = fresh_path.read_bytes()
        if sha256_bytes(new_body) != record["fresh_sha256"]:
            output.append({"id": record["id"], "error": "kept download does not match result"})
            continue
        suffix = Path(receipt["file"]).suffix.lower()
        item = {
            "id": record["id"],
            "file": receipt["file"],
            "url": record["url"],
            "retained_bytes": len(old_body),
            "fresh_bytes": len(new_body),
            "last_modified": record.get("last_modified"),
            "retained_at_utc": receipt["retrieved"],
        }
        try:
            if suffix == ".html":
                old_links, new_links = data_links(old_body), data_links(new_body)
                item["kind"] = "html"
                item["data_links_retained"] = len(old_links)
                item["data_links_fresh"] = len(new_links)
                item["data_links_removed"] = sorted(old_links - new_links)
                item["data_links_added"] = sorted(new_links - old_links)
                item["data_link_set_changed"] = old_links != new_links
                item.update(compare_visible_text(old_body, new_body))
            elif suffix == ".csv":
                item["kind"] = "csv"
                item.update(compare_csv(old_body, new_body))
            elif suffix == ".json":
                item["kind"] = "json"
                item.update(compare_json(old_body, new_body))
            elif suffix == ".xml":
                item["kind"] = "xml"
                old_lines = old_body.decode("utf-8", "replace").splitlines()
                new_lines = new_body.decode("utf-8", "replace").splitlines()
                item["lines_changed"] = [
                    {"old": before.strip(), "new": after.strip()}
                    for before, after in zip(old_lines, new_lines)
                    if before != after
                ][:5]
                item["line_count_changed"] = len(old_lines) != len(new_lines)
            else:
                item["kind"] = suffix.lstrip(".")
                item.update(compare_container(old_body, new_body, suffix))
        except Exception as error:
            item["error"] = f"{type(error).__name__}: {error}"
        output.append(item)
    print(json.dumps(output, indent=1))
    return 0


def _squash(text):
    return re.sub(r"\s+", "", text)


def check_quotes(workdir, results_path):
    """Are the passages quoted in builder/explain.py still on the page now served?

    builder/explain.py is parsed with ast and never imported or executed.
    """
    receipts = json.loads(RECEIPTS.read_text())
    records = {record["id"]: record for record in json.loads(Path(results_path).read_text())}
    tree = ast.parse((ROOT / "builder" / "explain.py").read_text())
    output = []
    for node in ast.walk(tree):
        if not isinstance(node, ast.Call) or getattr(node.func, "id", "") != "dict":
            continue
        fields = {keyword.arg: keyword.value for keyword in node.keywords}
        if "source" not in fields or "quote" not in fields:
            continue
        source_id = ast.literal_eval(fields["source"])
        quotes = ast.literal_eval(fields["quote"])
        receipt, record = receipts.get(source_id), records.get(source_id)
        if receipt is None or record is None or not receipt["file"].endswith(".html"):
            continue
        fresh_path = Path(workdir) / source_id / Path(receipt["file"]).name
        if record["classification"] == "UNREACHABLE" or not fresh_path.is_file():
            output.append({"source": source_id, "line": node.lineno, "result": "not checked"})
            continue
        old_text = _squash(" ".join(visible_text((FETCHED / receipt["file"]).read_bytes())))
        new_text = _squash(" ".join(visible_text(fresh_path.read_bytes())))
        for quote in quotes:
            output.append(
                {
                    "source": source_id,
                    "line": node.lineno,
                    "url": record["url"],
                    "quote_start": quote[:70],
                    "in_retained_page": _squash(quote) in old_text,
                    "in_fresh_page": _squash(quote) in new_text,
                }
            )
    missing = [item for item in output if item.get("in_fresh_page") is False]
    print(json.dumps({"quotes_checked": len(output), "missing_from_fresh_page": missing}, indent=1))
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--verify-retained", action="store_true")
    parser.add_argument("--only", help="comma-separated source IDs")
    parser.add_argument("--workdir", help="download directory (outside the repository and /tmp)")
    parser.add_argument("--out", help="result JSON path; default only for a full run")
    parser.add_argument("--characterise", metavar="DIR", help="describe CHANGED sources in DIR")
    parser.add_argument("--check-quotes", metavar="DIR", help="check explainer quotes in DIR")
    parser.add_argument("--results", default=str(DEFAULT_OUT), help="results for --characterise")
    args = parser.parse_args()
    if args.verify_retained:
        return verify_retained()
    if args.characterise:
        return characterise(args.characterise, args.results)
    if args.check_quotes:
        return check_quotes(args.check_quotes, args.results)
    only = {part.strip() for part in args.only.split(",") if part.strip()} if args.only else None
    # A partial run never overwrites the committed full-run result by default.
    out_path = args.out or (None if only else str(DEFAULT_OUT))
    return run_drift(only, safe_workdir(args.workdir), out_path)


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Add one snapshot to the data block embedded in a report.

Some reports keep their time series inside the page, in a block like

    <script type="application/json" id="some-id">{"snapshots": [{"time": "...", ...}, ...], ...}</script>

and draw their charts from it. This script puts one more snapshot into that
block. It does not care what the snapshot contains or where it came from; the
report's own section in README.md says which fields its chart reads.

    python tools/add_snapshot.py <report.html> <snapshot.json>
    python tools/add_snapshot.py <report.html> <snapshot.json> --block some-id
    python tools/add_snapshot.py <report.html> <snapshot.json> --dry-run

The snapshot file is one JSON object with a "time" field ("YYYY-MM-DDTHH:MM").
A snapshot with the same "time" as a stored one replaces it; otherwise it is
added, and the list is kept in time order. Nothing else in the page changes.
--block is only needed when the page has more than one such block.
Python 3.8+, standard library only.
"""
import argparse
import json
import re
import sys

BLOCK = re.compile(r'(<script type="application/json" id="([^"]+)">)(.*?)(</script>)', re.S)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("report", help="the report's HTML file")
    ap.add_argument("snapshot", help="JSON file holding one snapshot object")
    ap.add_argument("--block", help="id of the data block; default: the only block that has a snapshots list")
    ap.add_argument("--dry-run", action="store_true", help="print what would change, write nothing")
    args = ap.parse_args()

    snap = json.load(open(args.snapshot, encoding="utf-8"))
    if not isinstance(snap, dict) or not isinstance(snap.get("time"), str):
        sys.exit('the snapshot must be one JSON object with a "time" string')

    doc = open(args.report, encoding="utf-8", newline="").read()
    found = []
    for m in BLOCK.finditer(doc):
        try:
            body = json.loads(m.group(3))
        except ValueError:
            continue
        if isinstance(body, dict) and isinstance(body.get("snapshots"), list) and args.block in (None, m.group(2)):
            found.append((m, body))
    if len(found) != 1:
        ids = ", ".join(m.group(2) for m, _ in found) or "none"
        sys.exit(f"expected exactly one data block with a snapshots list, found: {ids} (use --block)")
    m, body = found[0]

    old = [s for s in body["snapshots"] if s.get("time") != snap["time"]]
    replaced = len(old) != len(body["snapshots"])
    if old:
        ref = max(old, key=lambda s: s.get("time", ""))
        gone, new = sorted(set(ref) - set(snap)), sorted(set(snap) - set(ref))
        if gone or new:
            print(f"note: fields differ from the snapshot of {ref.get('time')}: missing {gone or '-'}, extra {new or '-'}")
    body["snapshots"] = sorted(old + [snap], key=lambda s: s.get("time", ""))
    print(f"block {m.group(2)}: snapshot {snap['time']} {'replaces the stored one' if replaced else 'added'}; "
          f"{len(body['snapshots'])} in total: " + ", ".join(s.get("time", "?") for s in body["snapshots"]))
    if args.dry_run:
        return
    text = json.dumps(body, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    doc = doc[:m.start(3)] + text + doc[m.end(3):]
    open(args.report, "w", encoding="utf-8", newline="").write(doc)
    print("updated", args.report)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
from __future__ import annotations
import argparse, datetime as dt, shutil, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from triage_hints import categorize, extract_ids, search_keys

ROOT = Path(__file__).resolve().parents[1]

def cmd_triage(ticket_path: Path) -> None:
    text = ticket_path.read_text(encoding="utf-8")
    print(f"Ticket: {ticket_path}")
    print("\n== Category hints ==")
    hints = categorize(text)
    for h in hints or []:
        print(f"- {h.category}\t(weight={h.weight})\t{h.reason}")
    if not hints: print("- (none)")
    print("\n== Extracted ids ==")
    ids = extract_ids(text)
    if not ids: print("- (none)")
    for k, vs in ids.items(): print(f"- {k}: {', '.join(vs)}")
    print("\n== Suggested grep keys ==")
    for k in search_keys(text)[:20]: print(f"- {k}")
    top = hints[0].category if hints else "API"
    print("\n== Next actions ==")
    print(f"- Primary category: {top}")
    print("- Fill templates/triage-report.md before coding")

def _read(path: Path) -> str:
    try: return path.read_text(encoding="utf-8")
    except Exception: return ""

def cmd_trace(root: Path, url: str) -> None:
    root = root.resolve(); print(f"Scan root: {root}")
    java_files = list(root.rglob("*.java")); js_files = list(root.rglob("*.js"))
    xml_files = list(root.rglob("*.xml"))
    print("\n== Frontend transport hits ==")
    for f in js_files:
        text = _read(f)
        if url in text:
            print(f"- {f.relative_to(root)}")
            for line in text.splitlines():
                if any(k in line for k in ("parameterMap", "organizationCode", "orgCode", url)):
                    print(f"    {line.strip()[:160]}")
    print("\n== Controller mapping hits ==")
    for f in java_files:
        text = _read(f)
        if url in text or url.strip("/").split("/")[-1] in text and "Controller" in f.name:
            print(f"- {f.relative_to(root)}")
    print("\n== Service / org field usage ==")
    for f in java_files:
        text = _read(f)
        if "orgCode" in text or "organizationCode" in text:
            print(f"- {f.relative_to(root)}")
            for i, line in enumerate(text.splitlines(), 1):
                if "orgCode" in line or "organizationCode" in line:
                    print(f"    L{i}: {line.strip()[:160]}")
    print("\n== MyBatis XML ==")
    for f in xml_files:
        text = _read(f)
        if "select" in text.lower() or "org_code" in text:
            print(f"- {f.relative_to(root)}")
            for i, line in enumerate(text.splitlines(), 1):
                if any(k in line for k in ("id=", "org_code", "orgCode", "organizationCode", "<select", "<if")):
                    print(f"    L{i}: {line.strip()[:160]}")
    print("\n== Suspected contract mismatch ==")
    fe = any("organizationCode" in _read(f) for f in js_files)
    be = any('get("orgCode")' in _read(f) for f in java_files)
    if fe: print("- Frontend sends organizationCode")
    if be: print("- Backend reads orgCode")
    if fe and be: print("→ HYPOTHESIS: organizationCode ≠ orgCode 字段契约断裂")

def cmd_scaffold(ticket_path: Path, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    key = ticket_path.stem
    for name in ("triage-report.md", "task-summary.md"):
        src = ROOT / "templates" / name
        dst = out_dir / f"{key}-{name}"
        shutil.copyfile(src, dst); print(f"Wrote {dst}")

def main() -> None:
    ap = argparse.ArgumentParser(description="Jira quick-repair helper CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p1 = sub.add_parser("triage"); p1.add_argument("--ticket", required=True, type=Path)
    p2 = sub.add_parser("trace"); p2.add_argument("--root", required=True, type=Path); p2.add_argument("--url", default="/api/policy/query")
    p3 = sub.add_parser("scaffold"); p3.add_argument("--ticket", required=True, type=Path); p3.add_argument("--out", required=True, type=Path)
    args = ap.parse_args()
    if args.cmd == "triage": cmd_triage(args.ticket)
    elif args.cmd == "trace": cmd_trace(args.root, args.url)
    elif args.cmd == "scaffold": cmd_scaffold(args.ticket, args.out)

if __name__ == "__main__":
    main()

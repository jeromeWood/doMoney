#!/usr/bin/env python3
from __future__ import annotations
import argparse, re
from dataclasses import dataclass

@dataclass
class Hint:
    category: str
    reason: str
    weight: int

PATTERNS = [
    (r"权限|看不到|无数据|机构|数据范围|dataScope|orgCode", "AUTH", 3, "权限/机构相关措辞"),
    (r"Grid|列表|空白|列|Kendo|导出", "UI", 2, "列表/前端展示措辞"),
    (r"500|异常|NullPointer|SQLException|堆栈|ORA-|MySQL", "SQL", 3, "异常/SQL 信号"),
    (r"状态|不允许|批改|保全|endorse|提交失败", "SVC", 3, "状态机/批改措辞"),
    (r"超时|慢|性能", "SQL", 2, "性能信号"),
    (r"导入|批处理|定时|夜间|batch", "BATCH", 3, "批量任务信号"),
    (r"配置|开关|仅测试|仅生产|环境", "CFG", 2, "环境差信号"),
    (r"只有.*单|个别|特定保单|脏数据", "DATA", 2, "个案数据信号"),
    (r"接口|报错|入参|返回码|HTTP", "API", 2, "接口契约信号"),
]
ID_PATTERNS = {
    "policyNo": re.compile(r"(?i)policy[_ ]?no[=:：\s]*([A-Za-z0-9_-]+)"),
    "endorseNo": re.compile(r"(?i)endorse[_ ]?no[=:：\s]*([A-Za-z0-9_-]+)"),
    "batchId": re.compile(r"(?i)batch[_ ]?id[=:：\s]*([A-Za-z0-9_-]+)"),
    "url": re.compile(r"(https?://\S+|/[a-zA-Z0-9_./-]{6,})"),
}

def categorize(text: str) -> list[Hint]:
    scores: dict[str, Hint] = {}
    for pattern, cat, weight, reason in PATTERNS:
        if re.search(pattern, text, flags=re.I):
            prev = scores.get(cat)
            if not prev or weight > prev.weight:
                scores[cat] = Hint(cat, reason, weight)
            else:
                scores[cat] = Hint(cat, f"{prev.reason}; {reason}", prev.weight + 1)
    return sorted(scores.values(), key=lambda h: (-h.weight, h.category))

def extract_ids(text: str) -> dict[str, list[str]]:
    out: dict[str, list[str]] = {}
    for name, cre in ID_PATTERNS.items():
        found = cre.findall(text)
        if found:
            vals, seen, uniq = [], set(), []
            for f in found:
                vals.append(f if isinstance(f, str) else f[0])
            for v in vals:
                if v not in seen:
                    seen.add(v); uniq.append(v)
            out[name] = uniq[:8]
    return out

def search_keys(text: str) -> list[str]:
    keys = []
    for m in re.findall(r"[\u4e00-\u9fff]{2,12}", text):
        if m not in keys: keys.append(m)
        if len(keys) >= 12: break
    for m in re.findall(r"[A-Za-z][A-Za-z0-9_]{3,}", text):
        if m.lower() in {"http", "https", "null", "true", "false"}: continue
        if m not in keys: keys.append(m)
        if len(keys) >= 24: break
    return keys

def main() -> None:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--text"); g.add_argument("--file")
    args = ap.parse_args()
    text = args.text if args.text else open(args.file, encoding="utf-8").read()
    print("== Category hints ==")
    hints = categorize(text)
    for h in hints or []:
        print(f"- {h.category}\t(weight={h.weight})\t{h.reason}")
    if not hints: print("- (none)")
    print("\n== Extracted ids ==")
    ids = extract_ids(text)
    if not ids: print("- (none)")
    for k, vs in ids.items(): print(f"- {k}: {', '.join(vs)}")
    print("\n== Suggested grep keys ==")
    for k in search_keys(text): print(f"- {k}")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Collect public official documents from Beijing's policy document listing.

Uses only the public policy-document HTML pages. Raw responses are retained as
evidence; parsed text is a convenience copy, not an authoritative publication.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import html
import json
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

from lxml import html as lh

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://www.beijing.gov.cn/zhengce/zhengcefagui/"
RAW = ROOT / "raw" / "beijing"
UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
      "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36")


def clean(s: str) -> str:
    s = (s or "").replace("\u3000", " ").replace("\xa0", " ")
    s = s.replace("\u200b", "").replace("\ufeff", "")
    s = re.sub(r"[ \t\r\f\v]+", " ", s)
    lines = [x.strip() for x in s.splitlines()]
    return "\n".join(x for x in lines if x)


def sha256_text(s: str) -> str:
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


def fetch(url: str, retries: int = 3, timeout: int = 35) -> bytes:
    last = None
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers={
                "User-Agent": UA, "Accept": "text/html,application/xhtml+xml",
                "Accept-Language": "zh-CN,zh;q=0.9",
            })
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                body = resp.read()
                if resp.status != 200:
                    raise RuntimeError(f"HTTP {resp.status}")
                return body
        except Exception as e:  # network errors, including transient 5xx
            last = e
            time.sleep(0.7 * (attempt + 1))
    raise RuntimeError(f"fetch failed {url}: {last}")


def parse_list(raw: bytes) -> list[dict]:
    s = raw.decode("utf-8")
    rx = re.compile(
        r'<li><i class="flag">([^<]+)</i><a href="([^"]+)"[^>]+title="([^"]+)"[^>]*>.*?</a><span>([^<]+)</span></li>',
        re.S)
    out, seen = [], set()
    for flag, href, title, date in rx.findall(s):
        if href in seen:
            continue
        seen.add(href)
        out.append({
            "id": "BJ-" + Path(href).stem,
            "source": "beijing.gov.cn",
            "collection": "政策文件",
            "list_url": BASE,
            "url": href if href.startswith("http") else BASE + href.lstrip("./"),
            "title": html.unescape(title).replace("\u200b", "").strip(),
            "list_date": date,
            "list_flag": flag,
            "year": int(date[:4]),
        })
    return out


def parse_article(raw: bytes, meta: dict) -> dict:
    text = raw.decode("utf-8")
    doc = lh.fromstring(text)

    def meta_content(name: str) -> str:
        xs = doc.xpath(f'//meta[@name="{name}"]/@content')
        return clean(xs[0]) if xs else ""

    fields = {}
    for li in doc.xpath("//li[span]"):
        label_match = re.match(r"\s*\[([^\]]+)\]", li.text_content())
        if label_match:
            fields[label_match.group(1)] = clean(li.text_content()).replace(
                label_match.group(0), "", 1).strip()
    main_nodes = doc.xpath('//*[@id="mainText"]')
    paragraphs = []
    if main_nodes:
        for p in main_nodes[0].xpath(".//p"):
            t = clean(p.text_content())
            if t:
                paragraphs.append(t)
        if not paragraphs:
            t = clean(main_nodes[0].text_content())
            if t:
                paragraphs = [t]
    body = "\n".join(paragraphs)
    # The raw extraction above intentionally keeps the page's paragraph order.
    warnings = []
    if not main_nodes:
        warnings.append("missing_mainText")
    if len(body) < 100:
        warnings.append("short_body")
    pdf_links = re.findall(r'href="([^"]+\.(?:pdf|wps|docx?)(?:\?[^"]*)?)"', text, re.I)
    out = dict(meta)
    out.update({
        "page_title": clean(meta_content("ArticleTitle")),
        "publish_date_iso": meta_content("PubDate"),
        "listed_content_source": meta_content("ContentSource"),
        "meta_keywords": meta_content("Keywords"),
        "meta_description": meta_content("Description"),
        "org": fields.get("发文机构", ""),
        "joint_org": fields.get("联合发文单位", ""),
        "document_no": fields.get("发文字号", ""),
        "written_date": fields.get("成文日期", ""),
        "published_date": fields.get("发布日期", ""),
        "effective_date": fields.get("实施日期", ""),
        "validity": fields.get("有效性", ""),
        "file_source": fields.get("文件来源", ""),
        "subject": fields.get("主题分类", ""),
        "fields": fields,
        "paragraphs": paragraphs,
        "body": body,
        "body_chars": len(re.sub(r"\s", "", body)),
        "attachment_links": sorted(set(pdf_links)),
        "warnings": warnings,
    })
    return out


def get_one(meta: dict) -> dict:
    rid = meta["id"]
    raw_path = RAW / (rid + ".html")
    if raw_path.exists():
        raw = raw_path.read_bytes()
        cache = "disk"
    else:
        raw = fetch(meta["url"])
        raw_path.write_bytes(raw)
        cache = "network"
    rec = parse_article(raw, meta)
    rec["raw_file"] = str(raw_path.relative_to(ROOT))
    rec["raw_bytes"] = len(raw)
    rec["raw_sha256"] = hashlib.sha256(raw).hexdigest()
    rec["fetched_at"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
    rec["cache"] = cache
    return rec


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--list-file", default=str(ROOT / "scripts" / "probe-beijing.html"))
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--year", type=int, default=0)
    ap.add_argument("--out", default=str(ROOT / "beijing_collected.jsonl"))
    args = ap.parse_args()
    RAW.mkdir(parents=True, exist_ok=True)
    source = Path(args.list_file)
    items = parse_list(source.read_bytes())
    if args.year:
        items = [x for x in items if x["year"] == args.year]
    if args.limit:
        items = items[:args.limit]
    failures = []
    done = 0
    with open(args.out, "w", encoding="utf-8") as f:
        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(get_one, x): x for x in items}
            for fut in concurrent.futures.as_completed(futs):
                x = futs[fut]
                try:
                    rec = fut.result()
                    f.write(json.dumps(rec, ensure_ascii=False) + "\n")
                    f.flush()
                    done += 1
                    if done % 25 == 0:
                        print(f"done {done}/{len(items)}", flush=True)
                except Exception as e:
                    failures.append({"id": x["id"], "url": x["url"], "error": str(e)})
                    print("FAIL", x["id"], e, file=sys.stderr, flush=True)
    print(json.dumps({"downloaded": done, "failures": len(failures)}, ensure_ascii=False))
    if failures:
        (ROOT / "beijing_failures.json").write_text(
            json.dumps(failures, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()

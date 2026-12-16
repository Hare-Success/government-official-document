#!/usr/bin/env python3
"""Read public NPC 'resolutions and decisions' index and full-text pages."""
from __future__ import annotations
import concurrent.futures, hashlib, json, re, sys, time, urllib.request
from pathlib import Path
from lxml import html as lh

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw" / "npc"
INDEX = "http://www.npc.gov.cn/npc/c2/c12435/c12489/"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36"

def get(url: str) -> bytes:
    for n in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=35) as r:
                return r.read()
        except Exception as e:
            last = e
            time.sleep(1+n)
    raise last

def clean(s: str) -> str:
    return "\n".join(x.strip() for x in re.sub(r"[ \u3000\t\xa0]+", " ", s or "").splitlines() if x.strip()).replace("\u200b", "")

def main():
    RAW.mkdir(parents=True, exist_ok=True)
    items, seen = [], set()
    for p in range(0, 22):
        url = INDEX + ("" if p == 0 else f"index_{p}.html")
        raw = get(url)
        (ROOT / "scripts" / f"npc_index_{p:02d}.html").write_bytes(raw)
        doc = lh.fromstring(raw)
        # index has hrefs containing dated path segments tYYYYMMDD_NNNNNN
        for a in doc.xpath("//a[@href]"):
            href = a.get("href", "")
            m = re.search(r"/t(\d{6})\d{2}_\d+\.html", href)
            if not m:
                continue
            title = clean(a.text_content())
            if not title or href in seen:
                continue
            if not m.group(1).startswith("2026"):
                continue
            seen.add(href)
            items.append({"kind": "npc_resolution_decision", "title": title, "date": m.group(1),
                          "url": urllib.parse.urljoin(url, href), "index_url": url})
        time.sleep(0.4)
    print("2026 item candidates", len(items), flush=True)
    def one(it):
        raw = get(it["url"])
        d = lh.fromstring(raw)
        title_meta = d.xpath("string(//title)").split("_中国人大网")[0].strip()
        # Published page text copied from Xinhua; avoid only an accompanying analysis.
        candidates = d.xpath('//div[contains(@class,"TRS_Editor")]')
        for e in candidates:
            for bad in e.xpath(".//style|.//script"):
                bad.drop_tree()
        candidates = [e for e in candidates if len(clean(e.text_content())) > 30]
        # Some pages have two editors (share vs main content); use the longest non-style text.
        body = max([clean(e.text_content()) for e in candidates], key=len, default="")
        # remove the leading Xinhua dateline only when present? Keep it as part of public text.
        lines = body.splitlines()
        h1s = [clean(e.text_content()) for e in d.xpath("//h1") if clean(e.text_content())]
        hdr = h1s[0] if h1s else title_meta
        fulltitle = title_meta or hdr
        date_t = ""
        for e in d.xpath("//*[contains(text(),'来源')]")[:8]:
            s = clean(e.text_content())
            mt = re.search(r"(20\d{2}年\d{1,2}月\d{1,2}日)", s)
            if mt:
                date_t = mt.group(1); break
        return {**it, "page_title": title_meta, "h1": hdr, "body": body, "body_chars": len(re.sub(r"\s", "", body)),
                "origin_date_text": date_t, "base_news_source": "新华网" if "新华网" in "".join(d.xpath("//body//text()")) else "",
                "raw_file": str((ROOT / "raw" / "npc" / ("NPC-" + hashlib.sha256(it["url"].encode()).hexdigest()[:12] + ".html")).relative_to(ROOT)),
                "raw_sha256": hashlib.sha256(raw).hexdigest(), "url": it["url"],
                "warnings": ([] if len(body) >= 100 else ["short_body"])}
    results, fails = [], []
    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
        futs = {ex.submit(one, it): it for it in items}
        for i, fut in enumerate(concurrent.futures.as_completed(futs), 1):
            it = futs[fut]
            try:
                rec = fut.result()
                (ROOT / "raw" / "npc" / Path(rec["raw_file"]).name).write_bytes(get(it["url"]))
                results.append(rec)
            except Exception as e:
                fails.append({"url": it["url"], "error": str(e)})
            if i % 10 == 0: print("fetched", i, "/", len(items), flush=True)
    (ROOT / "npc_2026.jsonl").write_text("\n".join(json.dumps(x, ensure_ascii=False) for x in results) + "\n", encoding="utf-8")
    (ROOT / "npc_failures.json").write_text(json.dumps(fails, ensure_ascii=False, indent=2), encoding="utf-8")
    print("documents", len(results), "failures", len(fails), flush=True)

if __name__ == "__main__":
    import urllib.parse
    main()

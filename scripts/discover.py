"""Daily discovery only. RSS candidates must be independently verified before database entry."""
import datetime as dt
import hashlib
import json
import re
import time
import urllib.request
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
JST = dt.timezone(dt.timedelta(hours=9))
today = dt.datetime.now(JST).date()

def load(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default

def write(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(".tmp")
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    tmp.replace(path)

def parse_feed(payload, query):
    result = []
    for item in ET.fromstring(payload).findall("./channel/item"):
        title = (item.findtext("title") or "").strip()[:500]
        link = (item.findtext("link") or "").strip()
        source = (item.findtext("source") or "").strip()
        if not title or not link.startswith("https://"):
            continue
        key = re.sub(r"\s+", " ", title.casefold()).strip()
        result.append({
            "id": hashlib.sha256(key.encode()).hexdigest()[:24],
            "title": title, "url": link, "publisher": source,
            "published": item.findtext("pubDate"), "query": query,
            "first_seen": today.isoformat(), "status": "unverified"
        })
    return result

def fetch(query, japanese):
    params = {"q": query, "hl": "ja" if japanese else "en-US",
              "gl": "JP" if japanese else "US", "ceid": "JP:ja" if japanese else "US:en"}
    url = "https://news.google.com/rss/search?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; PublicResearchRSS/1.0)"})
    with urllib.request.urlopen(request, timeout=25) as reply:
        payload = reply.read(2_000_000)
    return parse_feed(payload, query)

def selftest():
    sample = b'<rss><channel><item><title>Deal</title><link>https://example.com/deal</link><source>Example</source></item></channel></rss>'
    result = parse_feed(sample, "test")
    assert len(result) == 1 and result[0]["status"] == "unverified"
    assert result[0]["id"] == parse_feed(sample, "other")[0]["id"]

def main():
    selftest()
    names = [x["name"] for x in load(ROOT / "config" / "investors.json", {})["investors"]]
    # Five rotating groups of ten, plus broad cross-sector queries every day.
    start = (today.toordinal() % 5) * 10
    selected = names[start:start+10]
    queries = [(f'"{name}" Japan (acquires OR acquisition OR investment OR sale) when:14d', False) for name in selected]
    queries += [
        ('Japan ("private equity" OR "sovereign wealth fund") (acquisition OR stake OR divestment) when:14d', False),
        ('日本 (外資ファンド OR 海外投資ファンド) (買収 OR 出資 OR 売却) when:14d', True),
        ('Japan (logistics OR hotel OR data center OR infrastructure) fund acquisition when:14d', False),
        ('日本 (投資ファンド OR 外資) (TOB OR 非公開化 OR 事業買収) when:14d', True),
    ]
    queue_path = DATA / "candidates.json"
    queue = load(queue_path, {"schema_version": 1, "description": "Unverified search feed leads, not verified deals.", "records": []})
    seen = {x["id"] for x in queue["records"]}
    errors = []
    counts = []
    added = 0
    for query, japanese in queries:
        try:
            items = fetch(query, japanese)
            counts.append({"query": query, "result_count": len(items)})
            for candidate in items:
                if candidate["id"] not in seen:
                    queue["records"].append(candidate)
                    seen.add(candidate["id"])
                    added += 1
        except Exception as exc:
            errors.append({"query": query, "error": type(exc).__name__ + ": " + str(exc)[:250]})
        time.sleep(1)
    if added or not queue_path.exists():
        write(queue_path, queue)
    log = {"date_jst": today.isoformat(), "queries_attempted": len(queries), "queries_succeeded": len(counts),
           "new_candidates": added, "total_candidates": len(queue["records"]),
           "selected_investors": selected, "results": counts, "errors": errors,
           "status": "failed" if not counts else ("partial" if errors else "ok")}
    write(DATA / "runs" / (today.isoformat() + ".json"), log)
    print(json.dumps(log, ensure_ascii=False))
    # Preserve even full failure in logs; workflow checks after commit.

if __name__ == "__main__":
    main()

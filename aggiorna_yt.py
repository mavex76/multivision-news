#!/usr/bin/env python3
"""Aggiorna yt.json con la diretta YouTube in corso di ogni canale usato da index.html."""
import json, re, urllib.request, datetime, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
handles = sorted(set(re.findall(r"'yt:(@[\w.-]+)'", open("index.html", encoding="utf-8").read())))
try:
    data = json.load(open("yt.json", encoding="utf-8"))
except Exception:
    data = {"ids": {}}
ids = {h: v for h, v in data.get("ids", {}).items() if h in handles}
for h in handles:
    try:
        req = urllib.request.Request(f"https://www.youtube.com/{h}/live", headers={
            "User-Agent": "Mozilla/5.0 (Macintosh) Chrome/131", "Cookie": "SOCS=CAI; CONSENT=YES+",
            "Accept-Language": "en-US,en;q=0.9"})
        html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", "ignore")
        m = re.search(r'<link rel="canonical" href="https://www\.youtube\.com/watch\?v=([\w-]{11})', html)
        if m and '"isLiveNow":true' in html:
            ids[h] = m.group(1)
        print(h, ids.get(h))
    except Exception as e:
        print(h, "errore:", e)
json.dump({"updated": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "ids": ids},
          open("yt.json", "w", encoding="utf-8"), indent=2)

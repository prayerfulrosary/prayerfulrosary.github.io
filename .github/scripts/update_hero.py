#!/usr/bin/env python3
"""Point the homepage hero at the newest daily Holy Rosary video.

Reads the public channel feed, takes the newest entry whose title starts
"The Holy Rosary:", and rewrites two marked blocks in index.html:
  <!-- HERO:START ... --> ... <!-- HERO:END -->        the visible hero copy + player
  <!-- HERO-LD:START ... --> ... <!-- HERO-LD:END -->  VideoObject data for Google
Writes the file only when something changed. If the feed fails or has no rosary,
it exits 0 and leaves the last good hero in place. Stdlib only.

Usage: python3 update_hero.py [index.html] [--feed FILE] [--today YYYY-MM-DD]
"""
import datetime, html, json, re, sys, urllib.request, xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

CHANNEL = "UCARDoc95JIqikDLC-ZRR5Hw"
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL}"
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "m": "http://search.yahoo.com/mrss/"}
MYSTERIES = ("Joyful", "Sorrowful", "Glorious", "Luminous")
TITLE_RE = re.compile(r"^The Holy Rosary:\s*(Joyful|Sorrowful|Glorious|Luminous) Mysteries\s*[–-]\s*"
                      r"(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday),\s*([A-Z][a-z]+ \d{1,2}, \d{4})"
                      r"(?:\s*\|\s*(.+))?$")
ET_TZ = ZoneInfo("America/Toronto")
SUB = "https://www.youtube.com/@PRAYERFULROSARY?sub_confirmation=1"


def newest_rosary(xml_text):
    root = ET.fromstring(xml_text)
    best = None
    for e in root.findall("a:entry", NS):
        title = (e.findtext("a:title", "", NS) or "").strip()
        m = TITLE_RE.match(title)
        if not m:
            continue
        item = {"id": e.findtext("yt:videoId", "", NS), "title": title,
                "published": e.findtext("a:published", "", NS),
                "desc": (e.findtext("m:group/m:description", "", NS) or "").strip(),
                "mystery": m.group(1), "weekday": m.group(2),
                "date": datetime.datetime.strptime(m.group(3), "%B %d, %Y").date(),
                "day_name": (m.group(4) or "").strip()}
        if best is None or item["published"] > best["published"]:
            best = item
    return best


def label_for(video_date, today):
    if video_date == today:
        return "Today's Holy Rosary"
    if video_date == today + datetime.timedelta(days=1):
        return "Tomorrow's Holy Rosary"
    return "The latest Holy Rosary"


def render(v, today):
    e = html.escape
    mys = v["mystery"]
    date_txt = v["date"].strftime("%A, %B ") + str(v["date"].day) + v["date"].strftime(", %Y")
    sub = date_txt + (f" · {v['day_name']}" if v["day_name"] else "")
    thumb = f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg"
    watch = f"https://www.youtube.com/watch?v={v['id']}"
    copy = f'''    <div class="hero-copy">
      <p class="label label--gold" data-feed="label">{e(label_for(v["date"], today))}</p>
      <p class="plate plate--{mys.lower()}" data-feed="plate">{e(v["weekday"])} · {mys} Mysteries</p>
      <h1 id="today-title" data-feed="title">The Holy Rosary: {mys} Mysteries</h1>
      <p class="sub" data-feed="date">{e(sub)}</p>

      <div class="player" id="player" data-video-id="{e(v["id"])}" data-feed="video">
        <button class="player-facade" type="button" aria-label="Play the Holy Rosary: {mys} Mysteries">
          <img src="{thumb}" alt="Video thumbnail: {mys} Mysteries, {e(date_txt)}" width="1280" height="720" fetchpriority="high" data-feed="thumb">
          <span class="play" aria-hidden="true">
            <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3.5v17l14-8.5z"/></svg>
          </span>
          <span class="player-caption" aria-hidden="true"><b>Pray along</b> · Full Holy Rosary</span>
        </button>
      </div>

      <div class="hero-cta">
        <a class="btn btn--gold" href="{watch}" target="_blank" rel="noopener" data-feed="watch">Pray along on YouTube</a>
        <a class="btn btn--outline" href="{SUB}" target="_blank" rel="noopener">Subscribe · 90K+ praying with us</a>
        <p class="hero-note">A new rosary every day at 6 PM ET</p>
      </div>
    </div>
'''
    desc = re.sub(r"\s+", " ", v["desc"])[:300] or v["title"]
    ld = {"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": desc,
          "thumbnailUrl": [thumb, f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg"],
          "uploadDate": v["published"], "embedUrl": f"https://www.youtube.com/embed/{v['id']}",
          "contentUrl": watch, "publisher": {"@id": "https://prayerfulrosary.ca/#org"}}
    ld_txt = '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False).replace("</", "<\\/") + "\n</script>\n"
    return copy, ld_txt


def splice(text, start_tag, end_tag, body):
    s = text.index(start_tag)
    s = text.index("-->", s) + 3
    s = text.index("\n", s) + 1
    e = text.index(end_tag, s)
    return text[:s] + body + text[e:]


def update_links(index_path, v):
    """Point the "pray today" card on links.html (the link-in-bio page) at the same video."""
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(index_path)), "links.html")
    if not os.path.exists(p):
        return
    text = open(p, encoding="utf-8").read()
    if "<!-- LINK-TODAY:START" not in text:
        return
    e = html.escape
    card = (f'  <a class="today" href="https://www.youtube.com/watch?v={e(v["id"])}">'
            f'<img src="https://i.ytimg.com/vi/{e(v["id"])}/maxresdefault.jpg" alt="The Holy Rosary: {v["mystery"]} Mysteries" width="1280" height="720">'
            f'<span>Pray the {v["mystery"]} Mysteries · {e(v["weekday"])}</span></a>\n')
    new = splice(text, "<!-- LINK-TODAY:START", "<!-- LINK-TODAY:END", card)
    if new != text:
        open(p, "w", encoding="utf-8").write(new)
        print("links.html -> " + v["id"])


ARCH_MY = re.compile(r"\b(Joyful|Sorrowful|Glorious|Luminous)\b", re.I)
ARCH_DT = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December) ?(\d{1,2})[,.]? (\d{4})", re.I)


def update_archive(index_path, xml_text):
    """Add every daily rosary in the feed to rosaries.json (date -> video), used by the week calendar.
    Existing dates are never overwritten, so a hand fix stays put."""
    import os
    p = os.path.join(os.path.dirname(os.path.abspath(index_path)), "rosaries.json")
    data = json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {}
    before = dict(data)
    for e in ET.fromstring(xml_text).findall("a:entry", NS):
        t = (e.findtext("a:title", "", NS) or "").strip()
        tl = t.lower()
        if "rosary" not in tl or "#shorts" in tl or t.startswith("LIVE") or "kids" in tl:
            continue
        m, d = ARCH_MY.search(t), ARCH_DT.search(t)
        if not (m and d):
            continue
        month = datetime.datetime.strptime(d.group(1).capitalize(), "%B").month
        day = datetime.date(int(d.group(3)), month, int(d.group(2))).isoformat()
        data.setdefault(day, {"id": e.findtext("yt:videoId", "", NS), "mystery": m.group(1).capitalize()})
    if data != before:
        with open(p, "w", encoding="utf-8") as f:
            json.dump(dict(sorted(data.items())), f, separators=(",", ":"))
        print(f"rosaries.json +{len(data) - len(before)}")


def main(argv):
    path, feed_file, today = "index.html", None, None
    args = iter(argv)
    for a in args:
        if a == "--feed": feed_file = next(args)
        elif a == "--today": today = datetime.date.fromisoformat(next(args))
        else: path = a
    today = today or datetime.datetime.now(ET_TZ).date()
    try:
        if feed_file:
            xml_text = open(feed_file, encoding="utf-8").read()
        else:
            req = urllib.request.Request(FEED, headers={"User-Agent": "prayerfulrosary-site-hero/1.0"})
            xml_text = urllib.request.urlopen(req, timeout=30).read().decode("utf-8")
        v = newest_rosary(xml_text)
        update_archive(path, xml_text)
    except Exception as ex:  # keep the last good hero
        print(f"feed unavailable, hero unchanged: {ex}")
        return 0
    if not v:
        print("no rosary in feed, hero unchanged")
        return 0
    text = open(path, encoding="utf-8").read()
    copy, ld = render(v, today)
    new = splice(text, "<!-- HERO:START", "<!-- HERO:END", copy)
    new = splice(new, "<!-- HERO-LD:START", "<!-- HERO-LD:END", ld)
    if new != text:
        open(path, "w", encoding="utf-8").write(new)
    update_links(path, v)
    if new != text:
        print(f"hero -> {v['id']} {v['title']}")
    else:
        print(f"hero already current: {v['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

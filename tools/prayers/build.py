"""Render prayers/<slug>.html and prayers/index.html from prayers.py.
Run from the repo root: python3 tools/prayers/build.py
Shared look: the homepage <style> block is copied to assets/site/site.css (font URLs made relative)."""
import html, json, os, re, sys
sys.path.insert(0, os.path.dirname(__file__))
from prayers import PRAYERS

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
BASE = "https://prayerfulrosary.ca"
idx = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
css = re.search(r"<style>(.*?)</style>", idx, re.S).group(1)
css = css.replace('url("assets/site/', 'url("')
open(os.path.join(ROOT, "assets/site/site.css"), "w", encoding="utf-8").write(css)

def fix_links(block):
    block = re.sub(r'href="#(today|live|app|books)"', r'href="/#\1"', block)
    block = block.replace('href="#prayers"', 'href="/prayers/"')
    block = re.sub(r'(href|src)="(?!https?:|/|#|mailto)([^"]+)"', r'\1="/\2"', block)
    return block
HDR = fix_links(re.search(r'<header class="hdr">.*?</header>', idx, re.S).group(0))
FTR = fix_links(re.search(r'<footer class="footer">.*?</footer>', idx, re.S).group(0))
MENU_JS = re.search(r"/\* Mobile menu \*/.*?\}\)\(\);", idx, re.S).group(0)

EXTRA_CSS = """
.pg{background:var(--paper);color:var(--ink)}
.pg-hero{background:linear-gradient(180deg,var(--night) 0%,var(--night-2) 100%);color:var(--ivory);padding:clamp(40px,6vw,72px) 0 clamp(32px,4vw,48px)}
.pg-hero h1{font-family:var(--f-display);font-weight:700;font-size:clamp(30px,4.6vw,52px);line-height:1.1;margin:10px 0 16px}
.pg-hero .lede{max-width:720px;color:var(--ivory-soft);font-size:clamp(17px,1.6vw,19px);margin:0}
.crumbs{font-family:var(--f-label);font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--gold)}
.crumbs a{color:var(--gold-light)}
.facts{display:flex;flex-wrap:wrap;gap:10px 28px;margin:22px 0 0;padding:0;list-style:none;font-family:var(--f-label);font-size:13px;color:var(--ivory-soft)}
.facts b{color:var(--gold-light);font-weight:800;letter-spacing:.08em;text-transform:uppercase;font-size:11px;margin-right:6px}
.pg-body{max-width:780px;margin:0 auto;padding:clamp(36px,5vw,64px) var(--gutter)}
.pg-body h2{font-family:var(--f-display);font-size:clamp(24px,2.6vw,32px);margin:0 0 18px}
.steps{list-style:none;counter-reset:s;margin:0 0 44px;padding:0}
.steps>li{counter-increment:s;position:relative;padding:0 0 22px 58px;border-left:1px solid var(--paper-line);margin-left:20px}
.steps>li:last-child{border-left-color:transparent}
.steps>li::before{content:counter(s);position:absolute;left:-20px;top:-4px;width:40px;height:40px;border-radius:50%;background:var(--garnet);color:var(--ivory);font:700 17px/40px var(--f-display);text-align:center}
.steps h3{font-family:var(--f-body);font-size:19px;font-weight:700;margin:2px 0 4px}
.steps p{margin:0 0 8px;color:var(--ink-soft)}
.words{margin:8px 0 0;padding:16px 20px;background:var(--paper-2);border-left:3px solid var(--gold);border-radius:0 var(--r) var(--r) 0;font-style:italic;color:var(--ink)}
.notes{margin:0 0 44px}
.notes h3{font-family:var(--f-display);font-size:20px;margin:26px 0 6px}
.notes p{margin:0;color:var(--ink-soft)}
.vid{background:var(--night);padding:clamp(36px,5vw,64px) 0}
.vid .wrap{max-width:980px}
.vid h2{font-family:var(--f-display);color:var(--ivory);font-size:clamp(24px,2.6vw,32px);margin:0 0 6px}
.vid p{color:var(--ivory-soft);margin:0 0 6px}
.more{padding:clamp(36px,5vw,56px) 0;background:var(--paper-2)}
.more ul{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:14px}
.more a.card{display:block;padding:18px 20px;background:var(--paper);border:1px solid var(--paper-line);border-radius:var(--r);color:var(--ink);transition:border-color .2s,transform .2s}
.more a.card:hover{border-color:var(--gold);transform:translateY(-2px)}
.more .card h3{font-family:var(--f-display);font-size:18px;margin:4px 0 4px}
.more .card p{margin:0;font-size:15px;color:var(--ink-soft)}
.hub-grid{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:16px}
.app-cta{margin:0 0 8px;padding:22px 24px;border:1px solid var(--gold);border-radius:var(--r-lg);background:var(--paper-2)}
.app-cta p{margin:0 0 12px}
"""

def esc(s): return html.escape(s, quote=True)

def page(title, desc, canon, body, ld, og_img):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title if len(title) > 50 else title + " | Prayerful Rosary")}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#1A0F08">
<link rel="icon" href="/assets/site/app-icon.png">
<link rel="apple-touch-icon" href="/assets/site/app-icon.png">
<meta property="og:type" content="article">
<meta property="og:site_name" content="Prayerful Rosary">
<meta property="og:url" content="{canon}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{og_img}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/site/site.css">
<style>{EXTRA_CSS}</style>
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False)}
</script>
</head>
<body>
{HDR}
<main class="pg">
{body}
</main>
{FTR}
<script>
{MENU_JS}
/* Video facade: load the youtube-nocookie player only on click */
document.querySelectorAll('.player[data-video-id]').forEach(function(p){{
  var b=p.querySelector('.player-facade');if(!b)return;
  b.addEventListener('click',function(){{
    var f=document.createElement('iframe');
    f.src='https://www.youtube-nocookie.com/embed/'+encodeURIComponent(p.dataset.videoId)+'?autoplay=1&rel=0';
    f.title=b.getAttribute('aria-label');f.allow='accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture; fullscreen';f.allowFullscreen=true;
    p.innerHTML='';p.appendChild(f);
  }});
}});
</script>
</body>
</html>
"""

def iso_dur(sec):
    m, s = divmod(int(sec), 60); return f"PT{m}M{s}S"

VID = {}
tsv = os.path.join(os.path.dirname(__file__), "videos.tsv")
for line in open(tsv, encoding="utf-8"):
    vid, up, dur, *t = line.rstrip("\n").split("\t")
    VID[vid] = dict(upload=f"{up[:4]}-{up[4:6]}-{up[6:]}", dur=int(dur), title="\t".join(t).replace(" — ", ": ").replace("—", ", "))

BY = {p["slug"]: p for p in PRAYERS}
os.makedirs(os.path.join(ROOT, "prayers"), exist_ok=True)
APP = ('<div class="app-cta"><p><b>Pray it anywhere.</b> The Prayerful Rosary app has the Rosary, chaplets and novenas with guided audio, on iPhone and Android.</p>'
       '<a class="btn btn--ink" href="https://apps.apple.com/app/id6782238801?pt=128712478&amp;ct=website-prayers&amp;mt=8" target="_blank" rel="noopener">App Store</a> '
       '<a class="btn btn--ink" href="https://play.google.com/store/apps/details?id=com.prayerfulrosary.app&amp;utm_source=website&amp;utm_medium=prayers" target="_blank" rel="noopener">Google Play</a></div>')

for p in PRAYERS:
    v = VID[p["video"]]
    canon = f"{BASE}/prayers/{p['slug']}.html"
    thumb = f"https://i.ytimg.com/vi/{p['video']}/hqdefault.jpg"
    steps = "".join(
        f"<li><h3>{esc(h)}</h3>" + (f"<p>{esc(x)}</p>" if x else "") +
        (f'<p class="words">{esc(w)}</p>' if w else "") + "</li>"
        for h, x, w in p["steps"])
    notes = "".join(f"<h3>{esc(h)}</h3><p>{esc(t)}</p>" for h, t in p["extra"])
    rel = "".join(
        f'<li><a class="card" href="/prayers/{r}.html"><span class="label label--garnet">{BY[r]["kind"]}</span>'
        f'<h3>{esc(BY[r]["name"])}</h3><p>{esc(BY[r]["desc"][:90].rsplit(" ",1)[0])}…</p></a></li>' for r in p["related"])
    body = f"""<section class="pg-hero"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> · <a href="/prayers/">Prayers</a> · {p['kind']}</p>
<h1>{esc(p['h1'])}</h1>
<p class="lede">{esc(p['intro'])}</p>
<ul class="facts"><li><b>Time</b>{esc(p['minutes'])}</li><li><b>You need</b>{esc(p['need'])}</li><li><a class="textlink" href="#video">Skip to the video</a></li></ul>
</div></section>
<div class="pg-body">
<h2>How to pray it, step by step</h2>
<ol class="steps">{steps}</ol>
<div class="notes">{notes}</div>
{APP}
</div>
<section class="vid" id="video"><div class="wrap">
<p class="label label--gold">Pray along with us</p>
<h2>{esc(p['name'])}: video</h2>
<p>Pray the whole {p['kind'].lower()} with Mark and Elena. {round(v['dur']/60)} minutes.</p>
<div class="player" data-video-id="{p['video']}">
<button class="player-facade" type="button" aria-label="Play the {esc(p['name'])} video">
<img src="{thumb}" alt="{esc(p['name'])} video from Prayerful Rosary" width="480" height="360" loading="lazy">
<span class="play" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M8 5v14l11-7z"/></svg></span>
</button></div>
<p style="margin-top:14px"><a class="textlink" href="https://www.youtube.com/watch?v={p['video']}" target="_blank" rel="noopener">Watch on YouTube</a></p>
</div></section>
<section class="more"><div class="wrap"><h2 style="font-family:var(--f-display)">More prayers</h2><ul>{rel}</ul></div></section>"""
    howto = {"@type": "HowTo", "name": p["h1"], "description": p["desc"],
             "step": [{"@type": "HowToStep", "position": i + 1, "name": h,
                       "text": " ".join(x for x in (t, w) if x)} for i, (h, t, w) in enumerate(p["steps"])]}
    video = {"@type": "VideoObject", "name": v["title"], "description": p["desc"],
             "thumbnailUrl": [thumb], "uploadDate": v["upload"], "duration": iso_dur(v["dur"]),
             "embedUrl": f"https://www.youtube.com/embed/{p['video']}",
             "contentUrl": f"https://www.youtube.com/watch?v={p['video']}",
             "publisher": {"@type": "Organization", "name": "Prayerful Rosary", "url": BASE + "/"}}
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Prayers", "item": BASE + "/prayers/"},
        {"@type": "ListItem", "position": 3, "name": p["name"], "item": canon}]}
    ld = {"@context": "https://schema.org", "@graph": [howto, video, crumbs]}
    with open(os.path.join(ROOT, "prayers", p["slug"] + ".html"), "w", encoding="utf-8") as f:
        f.write(page(p["title"], p["desc"], canon, body, ld, thumb))

# hub
groups = ""
for kind, label in (("Rosary", "The Rosary"), ("Chaplet", "Chaplets"), ("Litany", "Litanies"), ("Novena", "Novenas")):
    cards = "".join(
        f'<li><a class="card" href="/prayers/{p["slug"]}.html"><span class="label label--garnet">{kind}</span>'
        f'<h3>{esc(p["name"])}</h3><p>{esc(p["minutes"])} · step-by-step guide and video</p></a></li>'
        for p in PRAYERS if p["kind"] == kind)
    groups += f'<h2 style="margin-top:34px">{label}</h2><ul class="hub-grid">{cards}</ul>'
body = f"""<section class="pg-hero"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> · Prayers</p>
<h1>Catholic Prayers: How to Pray Them</h1>
<p class="lede">Step-by-step guides to the Rosary, chaplets, litanies and novenas, each with a Prayerful Rosary video to pray along with.</p>
</div></section>
<div class="more" style="background:var(--paper)"><div class="wrap">{groups}</div></div>"""
canon = BASE + "/prayers/"
ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Catholic Prayers", "url": canon,
      "hasPart": [{"@type": "WebPage", "name": p["h1"], "url": f"{BASE}/prayers/{p['slug']}.html"} for p in PRAYERS]}
with open(os.path.join(ROOT, "prayers", "index.html"), "w", encoding="utf-8") as f:
    f.write(page("Catholic Prayers: Rosary, Chaplets, Litanies, Novenas",
                 "How to pray the Rosary, the Divine Mercy Chaplet, the St. Michael Chaplet, litanies and novenas, step by step, each with a video to pray along with.",
                 canon, body, ld, BASE + "/marketing-assets/og-cover.jpg"))
# contact page (Web3Forms: the inbox address lives only in the Web3Forms account, never in this page)
W3F_KEY = open(os.path.join(os.path.dirname(__file__), "web3forms_key.txt")).read().strip()
CONTACT_CSS = """
.cform{display:grid;gap:18px;margin:0 0 18px}
.cform label{display:grid;gap:6px;font-family:var(--f-label);font-weight:800;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--ink-soft)}
.cform input,.cform select,.cform textarea{font:17px/1.5 var(--f-body);color:var(--ink);background:#fff;border:1px solid var(--paper-line);border-radius:var(--r);padding:12px 14px;width:100%;box-sizing:border-box}
.cform input:focus,.cform select:focus,.cform textarea:focus{outline:2px solid var(--gold);outline-offset:1px;border-color:var(--gold)}
.cform textarea{min-height:170px;resize:vertical}
.cform .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.cform .btn{justify-self:start;background:var(--garnet);color:var(--ivory);cursor:pointer}
.cform .btn:disabled{opacity:.6;cursor:wait}
.cmsg{margin:0 0 18px;padding:14px 18px;border-radius:var(--r);display:none}
.cmsg.ok{display:block;background:#EEF5EC;border:1px solid #9FC29A}
.cmsg.err{display:block;background:#FBEDEC;border:1px solid #D9A19C}
.small{font-size:14px;color:var(--ink-soft)}
"""
body = f"""<section class="pg-hero"><div class="wrap">
<p class="crumbs"><a href="/">Home</a> · Contact</p>
<h1>Contact Prayerful Rosary</h1>
<p class="lede">Questions about the app, the books or the daily rosary, a prayer intention, or a note for Mark and Elena. We read every message.</p>
</div></section>
<div class="pg-body">
<div class="cmsg" id="cmsg" role="status" aria-live="polite"></div>
<form class="cform" id="cform" action="https://api.web3forms.com/submit" method="POST">
<input type="hidden" name="access_key" value="{W3F_KEY}">
<input type="hidden" name="from_name" value="prayerfulrosary.ca contact form">
<label>Your name<input name="name" autocomplete="name" required maxlength="100"></label>
<label>Your email<input type="email" name="email" autocomplete="email" required maxlength="200"></label>
<label>Topic<select name="subject">
<option>General question</option><option>The Prayerful Rosary app</option><option>Books</option>
<option>Prayer intention</option><option>YouTube or live streams</option><option>Partnership or media</option></select></label>
<label>Message<textarea name="message" required maxlength="5000"></textarea></label>
<div class="hp" aria-hidden="true"><label>Leave this empty<input type="checkbox" name="botcheck" tabindex="-1" autocomplete="off"></label></div>
<button class="btn" type="submit">Send message</button>
</form>
<p class="small">To share a prayer intention publicly, you can also leave it in the comments of any daily rosary on <a href="https://www.youtube.com/@PRAYERFULROSARY">YouTube</a>.</p>
<p class="small">Your name, email and message are delivered to us by Web3Forms, a form delivery service, and are used only to reply to you. We never add you to a mailing list.</p>
</div>
<style>{CONTACT_CSS}</style>
<script>
(function(){{
  var f=document.getElementById('cform'),m=document.getElementById('cmsg');
  f.addEventListener('submit',function(e){{
    e.preventDefault();
    var b=f.querySelector('button');b.disabled=true;b.textContent='Sending...';m.className='cmsg';
    fetch(f.action,{{method:'POST',headers:{{'Accept':'application/json'}},body:new FormData(f)}})
      .then(function(r){{return r.json();}})
      .then(function(j){{
        if(j.success){{f.reset();f.style.display='none';m.className='cmsg ok';m.textContent='Thank you. Your message was sent, and we will reply as soon as we can. God bless.';}}
        else throw new Error(j.message||'failed');
      }})
      .catch(function(){{m.className='cmsg err';m.textContent='Sorry, the message did not send. Please try again in a moment.';}})
      .finally(function(){{b.disabled=false;b.textContent='Send message';}});
  }});
}})();
</script>"""
canon = BASE + "/contact.html"
ld = {"@context": "https://schema.org", "@type": "ContactPage", "name": "Contact Prayerful Rosary", "url": canon}
with open(os.path.join(ROOT, "contact.html"), "w", encoding="utf-8") as f:
    f.write(page("Contact Prayerful Rosary",
                 "Send Prayerful Rosary a message: questions about the app, the books or the daily rosary videos, a prayer intention, or a partnership request.",
                 canon, body, ld, BASE + "/marketing-assets/og-cover.jpg"))
print("built", len(PRAYERS) + 2, "pages")

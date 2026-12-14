"""Assemble the 美業 AI 輿情 talk deck (forked from meet-taipei/) from the canonical deck's CSS/JS + deck-body.html.
Run from anywhere: python beauty-ai/src/build.py  ->  beauty-ai/index.html (GitHub Pages). CSS/JS come from the repo root index.html (the canonical deck), so the look stays in sync."""
import re, shutil
from pathlib import Path
HERE = Path(__file__).parent; ROOT = HERE.parent.parent
REPO = HERE.parent
B = "https://accucrazy.github.io/turncloud-presentation/img/"
try:
    canon = (ROOT / "index.html").read_text(encoding="utf-8")
except FileNotFoundError:  # sparse checkout without the root deck: read it from git
    import subprocess
    canon = subprocess.run(["git", "-C", str(ROOT), "show", "HEAD:index.html"], check=True, capture_output=True).stdout.decode("utf-8")
css = re.search(r"<style>(.*?)</style>", canon, re.S).group(1) + "\n" + (HERE / "mt.css").read_text() + "\n" + (HERE / "bt.css").read_text()
js = re.findall(r"<script[^>]*>(.*?)</script>", canon, re.S)[-1]
body = (HERE / "deck-body.html").read_text().replace("{B}", B)
# page numbers: renumber every <span class="pg"> sequentially so slides can be added/removed freely
_total = len(re.findall(r'<div class="slide[ "]', body)); _n = [0]
def _pg(m):
    _n[0] += 1; return f'<span class="pg">{_n[0] + 1:02d} / {_total}</span>'  # cover has no pg; numbering starts at 02
body = re.sub(r'<span class="pg">[^<]*</span>', _pg, body)
pre = canon[canon.index("<body") + len("<body>"):]
pre = pre[:pre.index('<div class="slide')]  # rotate-prompt + <div class="deck">

tail = canon[canon.index("</template>") + len("</template>"):canon.index("</body>")]
tail = re.sub(r"<script.*?</script>", "", tail, flags=re.S)
tail = tail.replace("<strong>TPC × TURNCLOUD</strong> · KEYNOTE · 2026", "<strong>TPC × TURNCLOUD</strong> · AI 輿情 · 2026")
hashnav = """
/* deep link #s12 -> slide 12; keep the hash in sync */
(function(){
  function fromHash(){ var m = location.hash.match(/^#s(\\d+)$/); if (m && typeof go === 'function') go(Math.max(0, Math.min(slides.length - 1, parseInt(m[1], 10) - 1))); }
  window.addEventListener('hashchange', fromHash); fromHash();
  if (typeof go === 'function') { var _go = go; go = function(i){ _go(i); try { history.replaceState(null, '', '#s' + (i + 1)); } catch (e) {} }; }
})();
/* in-slide steps: a slide with data-steps="N" takes N extra clicks (adds .s1, .s2 …) before moving on;
   coming back from the next slide shows it fully revealed */
(function(){
  function setStep(s, n){ s.dataset.at = n; for (var k = 1; k <= 4; k++) s.classList.toggle('s' + k, n >= k); }
  var _go = go;
  go = function(i){
    var j = Math.max(0, Math.min(slides.length - 1, i)), t = slides[j];
    if (t && t.dataset.steps) setStep(t, j < cur ? +t.dataset.steps : 0);
    _go(i);
  };
  next = function(){
    var s = slides[cur], n = +(s.dataset.steps || 0), at = +(s.dataset.at || 0);
    if (at < n) { setStep(s, at + 1); return; }
    go(cur + 1);
  };
  if (slides[cur] && slides[cur].dataset.steps) setStep(slides[cur], 0);
})();
"""
TITLE = "使用 AI 輿情，讓口袋公司每天自動幫你規劃內容 — Ian Wu · The Pocket Company"
head = f"""<!DOCTYPE html>
<!--
  美業 AI 輿情 deck — assembled by beauty-ai/src/build.py from deck-body.html + the canonical deck's CSS/JS.
  Canonical image assets are referenced by absolute GitHub Pages URL; new assets live in ./img/.
-->
<html lang="zh-Hant">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+TC:wght@300;400;500;700;900&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
{css}
</style>
</head>
<body>
"""
full = head + pre + body + "\n" + tail + "<script>\n" + js + "\n" + hashnav + "</script>\n</body>\n</html>\n"
REPO.mkdir(parents=True, exist_ok=True); (REPO / "img").mkdir(exist_ok=True)
(REPO / "index.html").write_text(full, encoding="utf-8")
n = len(re.findall(r'<div class="slide', body))
print("slides", n, "| repo index.html", len(full), "bytes | assets", sorted(p.name for p in (REPO / "img").iterdir()))

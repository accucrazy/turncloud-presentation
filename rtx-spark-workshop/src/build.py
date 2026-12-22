#!/usr/bin/env python3
"""Build rtx-spark-workshop/index.html (NVIDIA RTX Spark Workshop · 通路夥伴場, 60 min).

Same framework as brand-ai-workshop/: the repo-root AI Training deck (ai-training.html)
supplies CSS, chrome and navigation plus the slides listed in ORDER as ("orig", n);
new slides come from src/new-slides.html. CSS = brand-ai-workshop/src/workshop.css
(shared ws- classes, e.g. the timer) + src/ian.css (the look of Ian's own AI Talk deck);
JS = brand-ai-workshop/src/workshop.js.

    python3 rtx-spark-workshop/src/build.py

Edit src/, then rebuild. Do not hand-edit index.html.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent
ROOT = OUT_DIR.parent
BASE = ROOT / "ai-training.html"
SHARED = ROOT / "brand-ai-workshop" / "src"

TITLE = "當算力走到辦公桌的邊緣 — NVIDIA RTX Spark Workshop · Ian Wu"
CORNER = "<strong>THE POCKET COMPANY</strong> · NVIDIA RTX SPARK WORKSHOP"

# ("new", key) = block from new-slides.html; ("orig", n) = slide n (1-based) of ai-training.html
ORDER = [("new", k) for k in (
    "cover", "agenda", "speaker", "nvidia", "clients", "tpc", "spark_me", "warmup",
    # 01 Pandora: what it is, a year of volume, how customers changed, their doubts
    "ch_mind", "pandora", "mind_volume", "mind_shift", "voices",
    # 02 Ian's own ideas: open source caught up, compute spreads to the creative trades,
    # the edge is the desk, cloud says NO, compute sovereignty, "does your agency have compute?"
    "ch_sell", "ace_board", "ace_mv", "os_volume", "music_voice", "content_mkt",
    "edge_desk", "imac", "blocked", "sovereignty", "three_customers", "agency",
    # 03 how an ad agency started selling computers: AI is now a computer you talk to, the brand's AI hub, our own channel,
    # software + hardware, the first deals
    "ch_pc", "ai_chat", "ai_hub", "proof", "cost", "bundle", "deal",
    # 04 work with Accucrazy
    "ch_collab", "collab", "faq", "recap", "thanks",
)]

# AA-Music-Vocal v1.1 (2026-12), top 10: rank, model, Elo, ±
ACE = [(1, "ACE Music v1", 1159, 16), (2, "Suno v6", 1147, 15), (3, "Suno v6-mini", 1139, 15),
       (4, "Mureka V9.5", 1101, 15), (5, "Migu Music v1.0", 1088, 17), (6, "Mureka V9", 1061, 15),
       (7, "Lyria 3.5", 1056, 15), (8, "Lyria 3 Pro", 1051, 15), (9, "Eleven Music v2.5", 1023, 15),
       (10, "Eleven Music v2", 1008, 15)]
ACE_LO, ACE_HI = 980, 1180

# Pandora pool, Taiwan, posts per month Jan-Nov 2026; (month index, label) are highlighted
BARS = {
    "mind": ([53, 40, 31, 31, 47, 150, 72, 89, 76, 163, 89], 180, {5: "COMPUTEX", 9: "RTX Spark 開賣"}),
    "os": ([13, 17, 6, 20, 23, 34, 101, 62, 43, 55, 67], 120, {6: "Kimi K3 開源"}),
}


def ace_html() -> str:
    pct = lambda v: f"{(v - ACE_LO) / (ACE_HI - ACE_LO) * 100:.1f}%"
    rows = []
    for n, name, v, ci in ACE:
        on = n == 1
        tag = "<em>開源</em>" if on else ""
        rows.append(
            f'<div class="ia-ace-row{" on" if on else ""}" title="{name}：{v} ±{ci}">'
            f'<span class="rk">{n}</span><span>{name}{tag}</span>'
            f'<div class="ia-ace-t"><i class="ia-ace-ci" style="--lo:{pct(v - ci)};--hi:{pct(v + ci)}"></i>'
            f'<i class="ia-ace-dot" style="--x:{pct(v)}"></i></div><span class="val">{v}</span></div>')
    ticks = "".join(f'<span style="left:{pct(t)}">{t}</span>' for t in (1000, 1050, 1100, 1150))
    return ('<div class="ia-ace-rows">' + "".join(rows) + '</div>'
            f'<div class="ia-ace-ax"><span></span><span></span><div>{ticks}</div><span></span></div>')


def bars_html(key: str) -> str:
    vals, top, marks = BARS[key]
    out = [f'<div class="ia-bars" style="--max:{top}">']
    for i, v in enumerate(vals):
        if i in marks:
            out.append(f'<div class="on" style="--v:{v}" title="{i + 1} 月：{v} 篇"><b>{v}<small>{marks[i]}</small></b></div>')
        else:
            out.append(f'<div style="--v:{v}" title="{i + 1} 月：{v} 篇"></div>')
    out.append('</div><div class="ia-months">' + "".join(f"<span>{i} 月</span>" for i in range(1, 12)) + "</div>")
    return "".join(out)


SLIDE_RE = re.compile(r'<div[^>]*class="slide[ "]')


def orig_slides(s: str) -> list[str]:
    starts = [m.start() for m in SLIDE_RE.finditer(s)]
    deck_end = s.find("<!-- ─── Nav UI ─── -->")
    out = []
    for i, a in enumerate(starts):
        b = starts[i + 1] if i + 1 < len(starts) else deck_end
        block = s[a:b]
        if i + 1 == len(starts):
            block = block[: block.rstrip().rfind("</div>")].rstrip()
        block = re.sub(r"\n\s*<!-- ═+.*?═+ -->\s*$", "", block.rstrip(), flags=re.S)
        out.append(block.rstrip() + "\n")
    return out


def new_slides(text: str) -> dict[str, str]:
    parts = re.split(r"<!-- @slide (\w+) -->\n", text)
    return {parts[i]: parts[i + 1].strip() + "\n" for i in range(1, len(parts), 2)}


def main() -> None:
    s = BASE.read_text(encoding="utf8")
    origs = orig_slides(s)
    news = new_slides((HERE / "new-slides.html").read_text(encoding="utf8"))
    css = (SHARED / "workshop.css").read_text(encoding="utf8") + "\n" + (HERE / "ian.css").read_text(encoding="utf8")

    blocks = []
    for kind, key in ORDER:
        if kind == "orig":
            b = origs[key - 1]
            b = b.replace('class="slide cover active"', 'class="slide cover"')
            b = re.sub(r"""(["'(])img/""", r"\1../img/", b)       # shared assets live at repo root
            if key == 4:   # Jeff Fisher met us at the RTX Spark launch, not DGX Spark
                assert b.count("DGX Spark") == 2, "nvidia_wall wording changed"
                b = b.replace("DGX Spark", "RTX Spark")
            if key == 29:
                assert 'data-slide="onprem_why"' in b, "slide 29 is no longer onprem_why"
            b = re.sub(r'<span class="pg">\d+ / \d+</span>', '<span class="pg">{{PG}}</span>', b)
        else:
            b = news[key]
            b = b.replace("<!--ACE-->", ace_html())
            for k in BARS:
                b = b.replace(f"<!--BARS:{k}-->", bars_html(k))
        blocks.append(b)

    n = len(blocks)
    blocks = [b.replace("{{PG}}", f"{i:02d} / {n}").replace("{{N}}", f"{i:02d}") for i, b in enumerate(blocks, 1)]
    assert sum('class="slide cover active"' in b for b in blocks) == 1

    head_end = s.find("<body>")
    deck_open = s.find('<div class="deck">') + len('<div class="deck">')
    nav = s.find("<!-- ─── Nav UI ─── -->")
    head = s[:head_end]
    head = head[head.find("<!DOCTYPE"):]
    head = re.sub(r"<title>.*?</title>", f"<title>{TITLE}</title>", head)
    i = head.rfind("</style>")
    head = head[:i] + "\n" + css + head[i:]

    tail = s[nav:]
    tail = re.sub(r'<div class="brand-corner">.*?</div>', f'<div class="brand-corner">{CORNER}</div>', tail)
    extra_js = (SHARED / "workshop.js").read_text(encoding="utf8")
    tail = tail.replace("</body>", f"<script>\n{extra_js}</script>\n</body>")

    banner = ("<!--\n  ⚠ 自動產出 — 請勿直接編輯本檔。\n"
              "  改內容：rtx-spark-workshop/src/（new-slides.html · ian.css · build.py 的 ORDER）\n"
              "  重建：python3 rtx-spark-workshop/src/build.py\n-->\n")
    html = banner + head + s[head_end:deck_open] + "\n\n" + "\n\n".join(blocks) + "\n</div>\n\n" + tail
    (OUT_DIR / "index.html").write_text(html, encoding="utf8")
    print(f"wrote {OUT_DIR / 'index.html'}: {n} slides, {len(html)//1024} KB")


if __name__ == "__main__":
    main()

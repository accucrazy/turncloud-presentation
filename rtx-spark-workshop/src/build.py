#!/usr/bin/env python3
"""Build rtx-spark-workshop/index.html (NVIDIA RTX Spark Workshop · 通路夥伴場, 60 min).

Same framework as brand-ai-workshop/: the repo-root AI Training deck (ai-training.html)
supplies CSS, chrome and navigation plus the slides listed in ORDER as ("orig", n);
new slides come from src/new-slides.html. CSS = brand-ai-workshop/src/workshop.css
(shared ws- classes) + src/rtx.css; JS = brand-ai-workshop/src/workshop.js.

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

TITLE = "AI PC 到底能幹嘛？先聽懂客人，再用 RTX 做給他看 — NVIDIA RTX Spark Workshop · Ian Wu"
CORNER = "<strong>THE POCKET COMPANY</strong> · NVIDIA RTX SPARK WORKSHOP"

# ("new", key) = block from new-slides.html; ("orig", n) = slide n (1-based) of ai-training.html
ORDER = [
    ("new", "cover"), ("new", "agenda"),
    ("orig", 2), ("orig", 4),                       # speaker, NVIDIA wall
    ("new", "spark_me"), ("new", "warmup"),
    # PART 01 Pandora: what it is, a year of volume, the mindset shifts, the three doubts
    ("new", "ch_mind"), ("new", "pandora"), ("new", "mind_volume"), ("new", "mind_shift"), ("new", "voices"),
    # PART 02 Ian's own concepts: open source caught up (ACE Music, open-source volume, AI music),
    # compute spreads to five creative fields, the edge is the desk, cloud says NO, compute sovereignty
    # mapped to the three customer types, "does your agency have compute?"
    ("new", "ch_sell"), ("new", "ace_board"), ("new", "os_volume"), ("new", "music_voice"),
    ("new", "five_fields"), ("new", "edge_desk"), ("orig", 29), ("new", "sovereignty"), ("new", "agency"),
    # PART 03 demos and role play
    ("new", "ch_demo"), ("new", "demo_formula"), ("new", "demo_a"), ("new", "demo_b"), ("new", "demo_c"),
    ("new", "roleplay"),
    # PART 04 work with Accucrazy
    ("new", "ch_collab"), ("new", "proof"), ("new", "collab"),
    ("new", "faq"), ("new", "recap"), ("new", "thanks"),
]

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
    css = (SHARED / "workshop.css").read_text(encoding="utf8") + "\n" + (HERE / "rtx.css").read_text(encoding="utf8")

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
        blocks.append(b)

    n = len(blocks)
    blocks = [b.replace("{{PG}}", f"{i:02d} / {n}") for i, b in enumerate(blocks, 1)]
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
              "  改內容：rtx-spark-workshop/src/（new-slides.html · rtx.css · build.py 的 ORDER）\n"
              "  重建：python3 rtx-spark-workshop/src/build.py\n-->\n")
    html = banner + head + s[head_end:deck_open] + "\n\n" + "\n\n".join(blocks) + "\n</div>\n\n" + tail
    (OUT_DIR / "index.html").write_text(html, encoding="utf8")
    print(f"wrote {OUT_DIR / 'index.html'}: {n} slides, {len(html)//1024} KB")


if __name__ == "__main__":
    main()

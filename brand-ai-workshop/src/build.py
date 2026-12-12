#!/usr/bin/env python3
"""Build brand-ai-workshop/index.html (品牌的 AI 內容力 · 2026-12-12).

Base: the repo-root AI Training deck (ai-training.html): its CSS, chrome and
navigation script, plus the lecture slides listed in ORDER as ("orig", n).
New slides come from src/new-slides.html, extra CSS from src/workshop.css.

    python3 brand-ai-workshop/src/build.py

Edit src/, then rebuild. Do not hand-edit index.html.
"""
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = HERE.parent
ROOT = OUT_DIR.parent
BASE = ROOT / "ai-training.html"

TITLE = "品牌的 AI 內容力｜社群、短影音與一頁式網站速成 — Ian Wu"
CORNER = "<strong>THE POCKET COMPANY</strong> · 品牌的 AI 內容力 · 2026.12.12"

# ("new", key) = block from new-slides.html; ("orig", n) = slide n (1-based) of ai-training.html
ORDER = [
    ("new", "cover"), ("new", "agenda"), ("new", "blake"),
    ("orig", 2), ("orig", 3), ("orig", 4),            # speaker, company, NVIDIA wall
    ("new", "warmup"),
    ("orig", 5),                                      # PART 01 chapter (eyebrow rewritten below)
    *[("orig", n) for n in range(6, 14)],             # Canva AI Talk p.12-19
    ("new", "pain"), ("new", "safe"),
    ("new", "ch_copy"),
    ("orig", 18), ("orig", 20), ("orig", 21), ("orig", 22),   # Moana, CL, Threads trends, 嘟嘟嘟 example
    ("new", "copy_formula"), ("new", "copy_live"),
    ("new", "ch_visual"),
    ("orig", 26), ("orig", 27), ("orig", 23), ("new", "haoxiao_now"), ("orig", 25),  # Banana, Motion Lab, 好肖嗎 x3 (results page refreshed 12/12)
    ("new", "image_formula"), ("new", "video_card"), ("new", "video_group"),
    ("new", "ch_web"),
    ("new", "vibe"), ("new", "web_prompt"), ("new", "claude_steps"), ("new", "web_live"), ("new", "web_demo"),
    ("new", "recap"), ("new", "thanks"),
]

SLIDE_RE = re.compile(r'<div[^>]*class="slide[ "]')


def orig_slides(s: str) -> list[str]:
    starts = [m.start() for m in SLIDE_RE.finditer(s)]
    deck_end = s.find("<!-- ─── Nav UI ─── -->")
    out = []
    for i, a in enumerate(starts):
        b = starts[i + 1] if i + 1 < len(starts) else deck_end
        block = s[a:b]
        # keep only up to the slide's own closing tag: drop trailing comments / the deck's </div>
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
    css = (HERE / "workshop.css").read_text(encoding="utf8")

    blocks = []
    for kind, key in ORDER:
        if kind == "orig":
            b = origs[key - 1]
            b = b.replace('class="slide cover active"', 'class="slide cover"')
            b = re.sub(r"""(["'(])img/""", r"\1../img/", b)       # shared assets live at repo root
            if key == 5:
                b = b.replace("PART 01 · BEFORE AI AGENTS", "PART 01 · 開場：品牌行銷的 AI 趨勢與痛點")
            if key == 3:   # logo wall: v2 adds NVIDIA, MSI and 特力屋 (same file as meet-taipei/ and funs/)
                old = "../img/clients_logos.jpg"
                assert old in b, "company slide logo wall moved"
                b = b.replace(old, "img/clients-logos-v2.jpg")
            if key == 4:   # Jeff Fisher met us at the RTX Spark launch, not DGX Spark
                assert b.count("DGX Spark") == 2, "nvidia_wall wording changed"
                b = b.replace("DGX Spark", "RTX Spark")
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
    extra_js = (HERE / "workshop.js").read_text(encoding="utf8")
    tail = tail.replace("</body>", f"<script>\n{extra_js}</script>\n</body>")

    banner = ("<!--\n  ⚠ 自動產出 — 請勿直接編輯本檔。\n"
              "  改內容：brand-ai-workshop/src/（new-slides.html · workshop.css · workshop.js · build.py 的 ORDER）\n"
              "  重建：python3 brand-ai-workshop/src/build.py\n-->\n")
    html = banner + head + s[head_end:deck_open] + "\n\n" + "\n\n".join(blocks) + "\n</div>\n\n" + tail
    (OUT_DIR / "index.html").write_text(html, encoding="utf8")
    print(f"wrote {OUT_DIR / 'index.html'}: {n} slides, {len(html)//1024} KB")


if __name__ == "__main__":
    main()

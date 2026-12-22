"""Cover image for the RTX Spark workshop deck, made with local MiniMax-H3-Image (ComfyUI API).
The five official TPC agent cutouts are passed as <Picture 1..5> so the miniatures keep their look.
Usage: ~/Projects/ComfyUI/.venv/bin/python gen.py <out_dir> 1792 2304 11   (prompt read from prompt.txt next to this file; the cover uses seed 11)"""
import json, sys, time, urllib.request
from pathlib import Path
from PIL import Image

COMFY = "http://127.0.0.1:8188"
COMFY_DIR = Path.home() / "Projects/ComfyUI"
AGENTS = Path.home() / "Projects/turncloud-presentation/brand/agents"
ORDER = ["pandora", "moana", "banana", "adriana", "stacy"]
HERE = Path(__file__).resolve().parent


def ref(name: str) -> str:
    im = Image.open(AGENTS / f"{name}.png").convert("RGBA")
    pad = 60
    bg = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (236, 236, 236, 255))
    bg.alpha_composite(im, (pad, pad))
    fn = f"tpc-cover-ref-{name}.png"
    bg.convert("RGB").save(COMFY_DIR / "input" / fn)
    return fn


def post(path, body):
    req = urllib.request.Request(COMFY + path, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=60))


def graph(prompt, refs, w, h, seed):
    g = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": "minimax_h3_image_pruned_int8_convrot.safetensors", "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors", "type": "minimax", "device": "default"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": "minimax_h3_image_vae_fp16.safetensors"}},
        "5": {"class_type": "MiniMaxH3ImageConditioning", "inputs": {"clip": ["2", 0], "vae": ["3", 0], "prompt": prompt, "width": w, "height": h}},
        "6": {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": ["5", 0]}},
        "7": {"class_type": "KSampler", "inputs": {"model": ["1", 0], "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["5", 1],
                                                   "seed": seed, "steps": 6, "cfg": 1.0, "sampler_name": "euler", "scheduler": "simple", "denoise": 1.0}},
        "8": {"class_type": "VAEDecode", "inputs": {"samples": ["7", 0], "vae": ["3", 0]}},
        "9": {"class_type": "SaveImage", "inputs": {"images": ["8", 0], "filename_prefix": f"tpc-cover/c-{seed}"}},
    }
    for i, fn in enumerate(refs, 1):
        g[f"L{i}"] = {"class_type": "LoadImage", "inputs": {"image": fn}}
        g["5"]["inputs"][f"images.image_{i}"] = [f"L{i}", 0]
    return g


def wait(pid, timeout_s=5400):
    end = time.time() + timeout_s
    while time.time() < end:
        h = json.load(urllib.request.urlopen(f"{COMFY}/history/{pid}", timeout=30)).get(pid)
        if h and h.get("status", {}).get("completed"):
            im = h["outputs"]["9"]["images"][0]
            return COMFY_DIR / "output" / im.get("subfolder", "") / im["filename"]
        if h and h.get("status", {}).get("status_str") == "error":
            raise RuntimeError(json.dumps(h["status"])[:900])
        time.sleep(4)
    raise TimeoutError(pid)


def main():
    out, w, h, seeds = Path(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), [int(s) for s in sys.argv[4:]]
    out.mkdir(parents=True, exist_ok=True)
    prompt = (HERE / "prompt.txt").read_text().strip()
    refs = [ref(n) for n in ORDER]
    t0 = time.time()
    pids = [(s, post("/prompt", {"prompt": graph(prompt, refs, w, h, s)})["prompt_id"]) for s in seeds]
    for s, pid in pids:
        src = wait(pid)
        dst = out / f"cover-{s}.png"
        Image.open(src).convert("RGB").save(dst)
        print(f"{dst}  {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main()

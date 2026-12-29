"""Make sound effects from text with Stable Audio 3 Small SFX, through ComfyUI on this PC.

Start ComfyUI first. See "Local sound and music" in INSTALL.md for the two model files.

    python generate_sounds.py OUTPUT_FOLDER jobs.json
    python generate_sounds.py OUTPUT_FOLDER jobs.json --server http://127.0.0.1:8197

jobs.json lists a file name, a description, a length in seconds and a seed for each sound:

    [["page_1", "one soft paper page turn, close, dry, quiet room", 1.0, 1],
     ["page_2", "one soft paper page turn, close, dry, quiet room", 1.0, 2]]

Writes stereo FLAC files at 44.1 kHz. Lengths under one second are raised to one second. Trim them later.
"""
import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


def workflow(name, prompt, seconds, seed):
    def node(kind, **inputs):
        return {"class_type": kind, "inputs": inputs}

    return {
        "1": node("CheckpointLoaderSimple", ckpt_name="stable_audio_3_small_sfx.safetensors"),
        "2": node("CLIPLoader", clip_name="t5gemma_b_b_ul2.safetensors", type="stable_audio", device="default"),
        "3": node("CLIPTextEncode", clip=["2", 0], text=prompt),
        "4": node("CLIPTextEncode", clip=["2", 0], text=""),
        "5": node("EmptyLatentAudio", seconds=max(1.0, float(seconds)), batch_size=1),
        "6": node(
            "KSampler", model=["1", 0], positive=["3", 0], negative=["4", 0], latent_image=["5", 0],
            seed=int(seed), steps=8, cfg=1, sampler_name="lcm", scheduler="simple", denoise=1,
        ),
        "7": node("VAEDecodeAudio", samples=["6", 0], vae=["1", 2]),
        "8": node("SaveAudio", audio=["7", 0], filename_prefix="sound_effects/" + name),
    }


def main():
    parser = argparse.ArgumentParser(description="Make sound effects from text through a local ComfyUI.")
    parser.add_argument("output", type=Path)
    parser.add_argument("jobs", type=Path)
    parser.add_argument("--server", default="http://127.0.0.1:8188")
    args = parser.parse_args()

    jobs = json.loads(args.jobs.read_text(encoding="utf-8"))
    names = [job[0] for job in jobs]
    if len(set(names)) != len(names) or not all(re.fullmatch(r"[\w-]+", name) for name in names):
        sys.exit("Give each sound its own name, using only letters, numbers, - and _.")

    def get(path):
        return urllib.request.urlopen(args.server + path, timeout=60).read()

    def queue(graph):
        body = json.dumps({"prompt": graph}).encode()
        request = urllib.request.Request(args.server + "/prompt", body, {"Content-Type": "application/json"})
        try:
            return json.load(urllib.request.urlopen(request, timeout=60))["prompt_id"]
        except urllib.error.HTTPError as error:
            sys.exit("ComfyUI refused the job. Check the two model files.\n" + error.read().decode()[:1500])
        except urllib.error.URLError:
            sys.exit("No ComfyUI at " + args.server + ". Start it, or give its address with --server.")

    args.output.mkdir(parents=True, exist_ok=True)
    waiting = [(name, queue(workflow(name, prompt, seconds, seed))) for name, prompt, seconds, seed in jobs]
    for name, job in waiting:
        started = time.time()
        while True:
            entry = json.loads(get("/history/" + job)).get(job)
            status = entry["status"] if entry else {}
            if status.get("status_str") == "error":
                sys.exit(name + " failed.\n" + json.dumps(status)[:1500])
            if status.get("completed"):
                break
            if time.time() - started > 300:
                sys.exit("Gave up waiting for " + name + ".")
            time.sleep(0.3)
        audio = entry["outputs"]["8"]["audio"][0]
        query = urllib.parse.urlencode({key: audio[key] for key in ("filename", "subfolder", "type")})
        (args.output / (name + ".flac")).write_bytes(get("/view?" + query))
        print("made", name, flush=True)


main()

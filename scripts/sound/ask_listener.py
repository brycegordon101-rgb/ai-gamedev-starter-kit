"""Ask a local listening model which description fits a sound. A rough check, never a judge of quality.

Start llama-server with Qwen2.5-Omni first. See "Local sound and music" in INSTALL.md.

    python ask_listener.py clip.wav "paper page turning, wood knock, door closing"
    python ask_listener.py clip.wav "paper page turning, wood knock" --server http://127.0.0.1:8199

It asks the same question three times with the options shuffled. Trust an answer only if all three agree.
Very short sounds are nearly always heard as a snap or knock. Repeat them for a few seconds in one WAV first.
"""
import argparse
import base64
import json
import random
import sys
import urllib.error
import urllib.request
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Ask a local listening model what a WAV sounds like.")
    parser.add_argument("clip", type=Path)
    parser.add_argument("options", help="two or more choices, separated by commas")
    parser.add_argument("--server", default="http://127.0.0.1:8080")
    args = parser.parse_args()

    options = [option.strip() for option in args.options.split(",") if option.strip()]
    if len(options) < 2:
        sys.exit("Give at least two choices, separated by commas.")
    audio = {"data": base64.b64encode(args.clip.read_bytes()).decode(), "format": "wav"}
    for turn in range(3):
        random.Random(turn).shuffle(options)
        text = "Which one of these is the sound in the recording? Options: " + ", ".join(options)
        content = [
            {"type": "input_audio", "input_audio": audio},
            {"type": "text", "text": text + ". Reply with one option only."},
        ]
        body = {"messages": [{"role": "user", "content": content}], "temperature": 0, "max_tokens": 12}
        request = urllib.request.Request(
            args.server + "/v1/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"}
        )
        try:
            reply = json.load(urllib.request.urlopen(request, timeout=120))
        except urllib.error.URLError as error:
            sys.exit("No answer from " + args.server + ". " + str(error))
        print(reply["choices"][0]["message"]["content"].strip(". \n").lower())


main()

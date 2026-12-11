"""Turn a coding video into notebook cells with GPT-6.3 Astra's video input (Responses API, server-side video tool).

Usage:
    pip install openai
    export OPENAI_API_KEY=...            # your own key
    python video_to_notebook.py tutorial.mp4            # rebuild the code cells (+ on-screen questions)
    python video_to_notebook.py tutorial.mp4 --audio    # questions answered from the narration

Writes <video>.astra.json (cells + answers) and <video>.ipynb (the rebuilt notebook).
Always run the code and compare it with the source: the model samples frames, it does not watch every one.
"""
import json
import sys
from pathlib import Path

from openai import OpenAI

MODEL = "gpt-6.3-astra"

FRAMES = """You are watching a screen-recorded coding tutorial. You have only the video.
Task A. Reconstruct every code cell the presenter runs, in order, exactly as typed on screen (including shell lines
that start with !). Do not add code that is not shown.
Task B. List the key outputs shown after each cell, each with the timestamp (mm:ss) where you saw it.
Return ONLY JSON: {"cells": ["...", "..."], "answers": [{"q": "...", "answer": "...", "timestamp": "mm:ss"}]}"""

AUDIO = """You are given a narrated coding tutorial. Answer ONLY from what the narrator SAYS (use the audio track).
Summarise each main idea the narrator explains, with the timestamp (mm:ss) where it is said.
Return ONLY JSON: {"answers": [{"q": "idea", "answer": "...", "timestamp": "mm:ss"}]}"""


def main(video: Path, audio: bool):
    client = OpenAI()
    f = client.files.create(file=video.open("rb"), purpose="user_data")
    try:
        resp = client.responses.create(
            model=MODEL,
            tools=[{"type": "video_read", "execution": "server"}],
            input=[{"role": "user", "content": [
                {"type": "input_video_reference", "file_id": f.id},
                {"type": "input_text", "text": AUDIO if audio else FRAMES},
            ]}],
        )
    finally:
        client.files.delete(f.id)
    text = resp.output_text
    j = json.loads(text[text.index("{"): text.rindex("}") + 1])
    video.with_suffix(".astra.json").write_text(json.dumps(j, indent=1))
    if j.get("cells"):
        nb = {"nbformat": 4, "nbformat_minor": 5, "metadata": {},
              "cells": [{"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [],
                         "source": c} for c in j["cells"]]}
        video.with_suffix(".ipynb").write_text(json.dumps(nb, indent=1))
    print(f"{len(j.get('cells', []))} cells, {len(j.get('answers', []))} answers; usage: {resp.usage}")


if __name__ == "__main__":
    main(Path(sys.argv[1]), "--audio" in sys.argv)

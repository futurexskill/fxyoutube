# Claude tested GPT-6.3 Astra: a coding tutorial, rebuilt from the video alone

Resources for the FutureX Skills video. The test: give GPT-6.3 Astra (OpenAI, released December 11, 2026) a
12-minute PySpark-in-Google-Colab tutorial (video only: no transcript, no notebook) and ask it to rebuild every code
cell and answer questions about the screen and the narration.

| File | What it is |
|---|---|
| [`video_to_notebook.py`](video_to_notebook.py) | Upload a video, one Responses API request with the `video_read` tool, get the cells back as a notebook |
| [`results.md`](results.md) | What happened in our two runs: how the model watched, scores, time and cost |

The tutorial's real notebook is in [`../pyspark-google-colab`](../pyspark-google-colab/) for comparison.

```bash
pip install openai
export OPENAI_API_KEY=...        # your own key
python video_to_notebook.py my-tutorial.mp4
python video_to_notebook.py my-tutorial.mp4 --audio
```

Three lessons: say what you need (ask it to listen if the answer is spoken), it samples (point it at the moments
that matter), and verify (run the code, compare with the source).

More courses: https://futurexskills.com

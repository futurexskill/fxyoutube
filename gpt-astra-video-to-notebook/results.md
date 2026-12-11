# Results (2026-12-11, model `gpt-6.3-astra`, video 11:52, 1080p, 34.6 MB)

## Run 1: rebuild the code + six on-screen questions
- How it watched: 1 frame every 30 s at 480×270 (24 frames), then 7 zoomed full-resolution reads at the code and
  outputs (6:45, 7:45, 8:26–8:34, 9:45, 10:49). It read no audio in this run.
- Code: 6 of 6 cells identical to the real notebook (same order, same spacing).
- Questions: 6 of 6 correct (Java 21.0.13.1 + PySpark 4.0.5, `local[*]`, the CSV URL, the schema, the Germany row
  where avg skips NULL, the SQL result France = 2), each with a timestamp at the right moment.
- Time and cost: 52 s; 10,616 input + 1,400 output tokens ≈ $0.14 at $8 / $40 per million.

## Run 2: five questions answerable only from the narration
- It switched to audio and listened in 21 short pieces.
- 5 of 5 correct, including the last sentence word for word.
- Time and cost: 60 s; 12,402 input + 1,974 output tokens ≈ $0.18.

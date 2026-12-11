# Delta Lake OPTIMIZE, VACUUM and liquid clustering

Resources for the FutureX Skills video **"Delta Lake OPTIMIZE, VACUUM and Liquid Clustering: Hands-On Lab (Databricks)"**.

| File | What it is |
|---|---|
| [`delta-lake-optimize-vacuum-liquid-clustering.ipynb`](delta-lake-optimize-vacuum-liquid-clustering.ipynb) | The full Delta maintenance notebook with exercises and solutions. OPTIMIZE and VACUUM are part 1, liquid clustering part 2 |

Tested on Databricks Free Edition, 2026-12-10 (serverless, Unity Catalog schema `workspace.maint`).

## Run it on Databricks Free Edition
1. Sign up for Databricks Free Edition (free, no cloud account needed).
2. **Workspace → Import → URL**, paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/delta-lake-optimize-vacuum-liquid-clustering/delta-lake-optimize-vacuum-liquid-clustering.ipynb`
   (or download the file and import it).
3. Attach **Serverless** compute and run the cells from the top. Parts 3 and 4 (MERGE and Change Data Feed) are the
   topic of another video.

## What you'll build
- 20 single-row appends = 20 small files, then **OPTIMIZE** compacts them into one (same 20 rows)
- The table history: every write is a version, and old files keep time travel working
- **VACUUM** with `DRY RUN`, the 7-day default retention, and `delta.deletedFileRetentionDuration`
- **Liquid clustering**: `CLUSTER BY`, changing keys with `ALTER TABLE`, `CLUSTER BY AUTO`, and why a table can't be
  partitioned and clustered at the same time

## Exam note
OPTIMIZE, VACUUM and liquid clustering are part of the Databricks Certified Data Engineer Associate exam. The
exam-style question in the video is an original practice question, not a real exam question.

More: https://futurexskills.com

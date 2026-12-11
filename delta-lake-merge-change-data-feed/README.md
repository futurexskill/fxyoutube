# Delta Lake MERGE INTO and Change Data Feed

Resources for the FutureX Skills video **"Delta Lake MERGE INTO and Change Data Feed: Hands-On Lab (Databricks)"**.

| File | What it is |
|---|---|
| [`delta-lake-merge-change-data-feed.ipynb`](delta-lake-merge-change-data-feed.ipynb) | The full Delta maintenance notebook with exercises and solutions. MERGE is part 3, Change Data Feed part 4 |

Tested on Databricks Free Edition, 2026-12-10 (serverless, Unity Catalog schema `workspace.maint`).
The emails in the sample data are made up.

## Run it on Databricks Free Edition
1. Sign up for Databricks Free Edition (free, no cloud account needed).
2. **Workspace → Import → URL**, paste
   `https://raw.githubusercontent.com/futurexskill/fxyoutube/main/delta-lake-merge-change-data-feed/delta-lake-merge-change-data-feed.ipynb`
   (or download the file and import it).
3. Attach **Serverless** compute and run the setup cell at the top, then jump to **3. MERGE** and **4. Change Data
   Feed**. (Parts 1 and 2, OPTIMIZE, VACUUM and liquid clustering, are the topic of another video.)
4. Run MERGE exercise 1 (the same MERGE a second time) before part 4, as in the video: the stream counts that rerun.

## What you'll build
- A `customers` table with Change Data Feed turned on
- **MERGE INTO**: update, delete and insert in one statement, written by the Databricks AI assistant and checked
- `WHEN NOT MATCHED BY SOURCE` for full snapshots, and why running a MERGE twice is safe
- **Change Data Feed**: `table_changes`, change types with pre- and post-images, and a stream with `readChangeFeed`
- Why versions are always read from the table history (Free Edition runs automatic OPTIMIZE)

## Exam note
MERGE and Change Data Feed are part of the Databricks Certified Data Engineer Associate exam. The exam-style question
in the video is an original practice question, not a real exam question.

More: https://futurexskills.com

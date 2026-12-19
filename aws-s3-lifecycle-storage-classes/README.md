# S3 storage classes + lifecycle rules

## What you build
A versioned S3 bucket with a few log files in different storage classes, one object moved to Glacier Instant Retrieval,
and two lifecycle rules: `logs-tiering` (prefix `logs/`: Standard-IA at 30 days, Glacier Instant Retrieval at 90, Deep Archive
at 180, expire at 365, old versions deleted 30 days after they become noncurrent, unfinished multipart uploads after 7 days)
and `tmp-cleanup` (tag `retention=temp`: expire after 1 day). Then you clean everything up.

- Region: US East (N. Virginia), us-east-1. CloudShell + the S3 console.
- Cost: under a cent (a few hundred KB for less than an hour, a few dozen requests; no transition runs on the same day).
  **Delete everything at the end.**
- Tested in December 2026.

## Prices and minimums (us-east-1, per GB-month, December 2026: check the S3 pricing page)
| Class | Price | Minimum stay | Minimum billable size | Read |
|---|---|---|---|---|
| S3 Standard | $0.023 | none | none | milliseconds |
| Standard-IA | $0.0125 | 30 days | 128 KB | milliseconds (retrieval fee) |
| One Zone-IA | $0.01 | 30 days | 128 KB | milliseconds, one AZ |
| Glacier Instant Retrieval | $0.004 | 90 days | 128 KB | milliseconds (retrieval fee) |
| Glacier Flexible Retrieval | $0.0036 | 90 days | +40 KB metadata | minutes to hours |
| Glacier Deep Archive | $0.00099 | 180 days | +40 KB metadata | within 12 hours |

Lifecycle rules don't transition objects smaller than 128 KB by default (`TransitionDefaultMinimumObjectSize` =
`all_storage_classes_128K`), and every transition is charged per request.

## Files
- `cloudshell-commands.sh`: every CLI command from the lab, in order, plus a CLI way to empty and delete a versioned bucket.
- `lifecycle.json`: the two rules as JSON, for `aws s3api put-bucket-lifecycle-configuration --lifecycle-configuration file://lifecycle.json`.

## Steps
1. **Classes** – CloudShell: create the bucket, turn on versioning, make the files, upload one log as Standard and one with
   `--storage-class STANDARD_IA`, list them. Console: select `app-2026-12-01.log` → Actions → Edit storage class → Glacier Instant
   Retrieval → Save; turn on Show versions (the old Standard copy is now a noncurrent version). Read the S3 pricing page.
2. **Lifecycle** – Bucket → Management → Create lifecycle rule `logs-tiering` with the settings above (the console won't let you
   tick "Delete expired object delete markers" together with "Expire current versions"). Then `tmp-cleanup` with the tag filter
   (tag and size filters disable the delete-marker / multipart action). Tag `tmp/scratch.csv` with `retention=temp` and read
   the rules back with `get-bucket-lifecycle-configuration`.
3. **Clean-up** – `delete-bucket-lifecycle`; Empty the bucket (removes every version); delete the bucket; `list-buckets` shows no
   `dea-n11` bucket.

## Try it yourself
- Add a minimum object size filter to a rule, and see which actions it disables.
- Upload a file with `--storage-class INTELLIGENT_TIERING` and read its monitoring fee on the pricing page.
- Open S3 Storage Lens (free dashboard) and find the biggest prefixes in your account.

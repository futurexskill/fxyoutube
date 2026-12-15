# Apache NiFi for beginners: your first data pipeline (sort files by name)

Files and steps for the FutureX Skills video. Tested on Apache NiFi 2.13.0. Free to use.

Import `flow.json` (drag a Process Group onto the canvas → upload icon next to Name), copy the three sample CSV files into the input folder from the steps below, and start the processors. `try-it/` has two extra files for the exercises.


## What and why
A real use case: store order files arrive with the region in the name (`orders_east_store1.csv`). We want each file
renamed with today's date and written to a folder per region, and anything without a known region kept aside.
Expression Language does three jobs here: extract the region from the filename, build the new filename, and
choose the output folder inside the PutFile Directory property.

## Get the flow
Build it with the steps below, or import `flow.json` (Process Group icon → upload icon next to Name).
Folders: create `/tmp/nifi-labs/018/in` and copy the three CSV files from this folder into it.
On Windows change the paths (for example `C:\nifi-labs\018\...`).

## Steps
1. Process Group `018-expression-language-use-case`.
2. **GetFile** `Read Order Files`: Input Directory `/tmp/nifi-labs/018/in`.
3. **UpdateAttribute** `Set Region and Date`:
   | Property | Value |
   |---|---|
   | `region` | `${filename:substringAfter('_'):substringBefore('_')}` |
   | `filename` | `${filename:substringBefore('.csv')}_${now():format('yyyyMMdd')}.csv` |
4. **RouteOnAttribute** `Route by Region`: Routing Strategy `Route to Property name`, add
   `east` = `${region:equals('east')}` and `west` = `${region:equals('west')}`. Each property becomes a relationship
   (`east`, `west`, plus the built-in `unmatched`).
5. **PutFile** `Write by Region`: Directory `/tmp/nifi-labs/018/out/${region}`, Conflict Resolution Strategy `replace`,
   auto-terminate `success` and `failure`.
6. **PutFile** `Write Unmatched`: Directory `/tmp/nifi-labs/018/out/unmatched`, Conflict Resolution Strategy `replace`,
   auto-terminate `success` and `failure`.
7. Connect: Read Order Files → Set Region and Date (`success`) → Route by Region (`success`);
   Route by Region → Write by Region (tick `east` and `west`); Route by Region → Write Unmatched (`unmatched`).

## Run and check
Start the whole group. Expected (date = today):
- `out/east/orders_east_store1_YYYYMMDD.csv`
- `out/west/orders_west_store2_YYYYMMDD.csv`
- `out/unmatched/returns_store3_YYYYMMDD.csv` (its name has only one `_`, so `region` = `store3.csv`, not a region)
All queues end at 0.

## Try it yourself
- Add a `north` route and a file `orders_north_store4.csv`.
- Make the region match case-insensitive with `${region:toLower():equals('east')}` and test with `orders_EAST_store5.csv`.
- Use RouteOnAttribute's Routing Strategy `Route to 'matched' if all match` and explain the difference.

## Version
Tested on NiFi 2.13.0.
